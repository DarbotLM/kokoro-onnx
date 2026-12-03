---
title: Building
description: Build the Python runtime and export Kokoro checkpoints to ONNX.
---

## Build the GitHub release

Use CPython 3.15.2 or newer on the 3.15 line. Commit the changes to release
and build from the clean checkout into a new directory under `dist`.

```powershell
.venv\Scripts\python.exe scripts\build_release.py --repo . --output dist\v0.9.5 --website
```

The command builds the wheel, source distribution and production website in
place. It records the source commit and SHA-256 digests alongside the artifacts.
Pass `--no-isolation` when the selected interpreter already has the standard
`build` frontend and Hatchling 1.33 installed.

## Windows x64 CPU installation and checks

```powershell
uv venv --python 3.15.2 --allow-existing .venv
uv pip install --python .venv --require-hashes -r requirements-windows-cpu.lock
uv pip install --python .venv .
uv pip check --python .venv
.venv\Scripts\ruff.exe check .
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Set `KOKORO_TEST_MODEL` and `KOKORO_TEST_VOICES` to the model and voice bank
to exercise synthesis and streaming. The optional voice converter additionally
uses PyTorch, requests and tqdm. The Windows CPU lock uses the public FONNX CPU
wheel. The all-platform resolver also needs a compatible `onnxruntime-gpu`
distribution and CPU distributions for each required OS and architecture.
See the [platform matrix](https://darbotlm.github.io/kokoro-onnx/compatibility/).

To regenerate the Windows CPU lock from the manifest and development group:

```powershell
uv pip compile pyproject.toml --group dev --python .venv --python-platform x86_64-pc-windows-msvc --generate-hashes --emit-find-links --no-header -o requirements-windows-cpu.lock
```

Model export uses Python 3.15.2 and the sibling `..\kokoro` and `..\misaki`
source checkouts. Their Python 3.15.2 builds must be ready before resolving the
export environment:

```console
uv run scripts/export.py --help
```

The exporter declares its PyTorch, ONNX, and ONNX Script requirements in the script metadata.


### Audio reconstruction

The exporter loads trained weights with native STFT, then lowers only the
transform to the sibling Kokoro checkout's real-valued `CustomSTFT`. Native
complex operations cannot be traced by this exporter. The lowering must preserve
reflection padding, centered Hann windows, one-sided Fourier weights and
squared-window overlap normalization. The exporter checks these semantics before
tracing; older approximate implementations fail instead of producing a bad model.

Exporting requires the corrected sibling Kokoro source. Updating the Python
runtime package alone does not repair an existing `.onnx` file. Export a fresh
full-precision graph using the original checkpoint and configuration:

```powershell
uv run scripts\export.py -c checkpoints\config.json -p checkpoints\kokoro-v1_0.pth -o kokoro-v1.0.onnx -v am_liam
```

The production graph retains normal random excitation and its three inputs:
`input_ids`, `style`, and floating-point `speed`. It contains no injected noise
inputs, noise removal, or post-synthesis cleanup filter. Full waveform samples
are not compared across runtimes because their random generators differ.

By default, the existing verifier checks duration parity, variable input lengths,
fractional speeds, finite/non-silent output, amplitude and raw DC offset.
Model replacement occurs only after all requested variants pass. A sibling
`.verification.json` records the output SHA-256 and measurements.
`--skip-verify` explicitly bypasses runtime verification and does not emit that
report; it is not appropriate for an a2swe production model.

For a2swe, update `library/assets/speech/models.json` when replacing model bytes,
then run its core `audio-render --root PROJECT --engine both --voice PROFILE`
command. Audio and comparison evidence go in the project's `qc/audio/PROFILE/`.
Its core checks the registered model hash before synthesis.
Existing rendered videos remain unchanged until regenerated.


```console
uv run --python 3.15 scripts/fetch_voices.py
```

## Gradio demo

The demo requires Gradio 6.33+ (below 7.0), installed by its inline script
dependencies:

```console
uv run examples/app.py
```

Download the model and voices listed in the script before launching. Gradio 6
receives its theme in `launch()`, not `Blocks()`. Importing the example no longer
loads a model or starts a server; `create_app(kokoro)` accepts an existing model.
The `/create` API still returns audio and phonemes, with optional 50/50 voice
blending. Select "None" in the blend dropdown to return to a single voice.

## Log

Enable log with

```console
LOG_LEVEL=DEBUG python main.py
```
