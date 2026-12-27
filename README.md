---
title: kokoro-onnx
description: Kokoro speech synthesis using ONNX Runtime on Python 3.15.
---

[Complete speech-stack wiki](https://darbotlm.github.io/kokoro-onnx/) |
[Fork releases](https://github.com/DarbotLM/kokoro-onnx/releases) |
[Latest Python 3.15.2 release](https://github.com/DarbotLM/kokoro-onnx/releases/tag/py315-2026.12.02)

![Python Version](https://img.shields.io/badge/python-3.15.2-blue)
[![PyPI Release](https://img.shields.io/pypi/v/kokoro-onnx.svg)](https://pypi.org/project/kokoro-onnx/)
[![Github Model Releases](https://img.shields.io/github/v/release/thewh1teagle/kokoro-onnx)](https://github.com/thewh1teagle/kokoro-onnx/releases)
[![License](https://img.shields.io/github/license/thewh1teagle/kokoro-onnx)](https://github.com/thewh1teagle/kokoro-onnx/blob/main/LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/thewh1teagle/kokoro-onnx?style=social)](https://github.com/thewh1teagle/kokoro-onnx/stargazers)
[![PyPI Downloads](https://img.shields.io/pypi/dm/kokoro-onnx?style=plastic)](https://pypi.org/project/kokoro-onnx/)

[![ONNX Runtime](https://img.shields.io/badge/ONNX%20Runtime-%E2%89%A51.33.0%20(cp315)-blue)](https://github.com/DarbotLM/fonnx)
![CPU](https://img.shields.io/badge/CPU-supported-brightgreen)
![GPU](https://img.shields.io/badge/GPU-supported-brightgreen)

TTS with onnx runtime based on [Kokoro-TTS](https://huggingface.co/spaces/hexgrad/Kokoro-TTS)

🚀 Version 1.0 models are out now! 🎉

<https://github.com/user-attachments/assets/00ca06e8-bbbd-4e08-bfb7-23c0acb10ef9>

## Features

- Supports multiple languages
- Realtime Voice Performance
- Offer multiple voices
- Lightweight: ~300MB (quantized: ~80MB)

## Setup

Install from this checkout on Windows x64 using the standard CPython 3.15.2
interpreter and the released CPU runtime:

```powershell
git clone https://github.com/DarbotLM/kokoro-onnx.git
cd kokoro-onnx
uv venv --python 3.15.2 --allow-existing .venv
uv pip install --python .venv --require-hashes -r requirements-windows-cpu.lock
uv pip install --python .venv .
uv pip check --python .venv
```

Download the ONNX model and voices described in the
[installation guide](https://darbotlm.github.io/kokoro-onnx/onnx/installation/),
then run `.venv\Scripts\python.exe examples\save.py` to generate a WAV.
For the corrected audio reconstruction, export a model from the sibling Kokoro
source using the [export workflow](BUILDING.md#audio-reconstruction).

## Examples

See [examples](examples)

### Python compatibility

The wrapper requires Python 3.15.2+, NumPy 2.5.5+, and ONNX Runtime 1.33+.
The Windows CPU lock targets standard CPython on x64. FONNX also publishes a
separate free-threaded wheel; its ABI requires separate inference verification.
See the [FONNX native wheels](https://github.com/DarbotLM/fonnx/releases/tag/py315-2026.12.02).

The supported Python 3.15 production artifact is the verified FONNX CPU wheel.
No compatible `onnxruntime-gpu` 1.33+ distribution is published for this
interpreter, so the package no longer advertises an unsatisfiable `gpu` extra.
`ONNX_PROVIDER` can still select any provider present in the installed runtime;
an unavailable requested provider fails explicitly rather than silently using
CPU. Set `ONNX_PROVIDER=CPUExecutionProvider` to select CPU intentionally.


The web demo uses Gradio 6.33+ and keeps text input, phoneme output, audio
playback/download, and optional 50/50 voice blending:

```console
uv run examples/app.py
```

See [BUILDING.md](BUILDING.md) for the current exporter and build-tool requirements.

## Voices

See the latest voices and languages in [Kokoro-82M/VOICES.md](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md)

Note: It's recommend to use misaki g2p package from v1.0, see [examples](examples)

## Contribute

See [CONTRIBUTE.md](CONTRIBUTE.md)

## License

- kokoro-onnx: MIT
- kokoro model: Apache 2.0
