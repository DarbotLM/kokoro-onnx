---
title: Start from reproducible checkouts
---

Use Git, uv, CPython 3.15.2, and Node.js 26 for the locally verified builds.
The Windows x64 CPU dependency lock records the public 1.33.0 ONNX Runtime
wheel and SHA-256 digests for its dependencies. From the repository root:

```powershell
uv venv --python 3.15.2 --allow-existing .venv
uv pip install --python .venv --require-hashes -r requirements-windows-cpu.lock
uv pip install --python .venv .
uv pip check --python .venv
```

Other platforms and GPU providers require native artifacts for their ABI.
See the [platform matrix](compatibility.md).

Clone the repositories as siblings so existing uv source mappings resolve:

```powershell
git clone https://github.com/DarbotLM/misaki.git
git clone https://github.com/DarbotLM/kokoro.git
git clone https://github.com/DarbotLM/kokoro-onnx.git
cd kokoro-onnx
uv build
```

The ONNX package itself does not require the other two repositories. They are
needed by the exporter and the language examples that use Misaki.

## First audio

Download a compatible ONNX model and voice bank using the commands in
[ONNX installation](onnx/installation.md), then run `.venv\Scripts\python.exe examples\save.py`.
For PyTorch inference, follow [Kokoro Python](kokoro/python.md).
Do not substitute the upstream PyPI release when a command specifies this fork.

## Existing environments

If both `phonemizer-fork` and `phonemizer` were installed, they may have
overwritten the same import package. The current forks share upstream
`phonemizer>=3.6.0`. In the relevant checkout:

```powershell
uv pip install --python .venv --require-hashes --reinstall-package phonemizer -r requirements-windows-cpu.lock
```

Include the extras or groups you need, such as `--extra en` in Misaki.
Prefer separate virtual environments for CPU/GPU ONNX and for model export.
Do not repair a project environment by replacing the global Python installation.
