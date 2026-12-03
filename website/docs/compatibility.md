---
title: Compatibility and release gates
---

## Python platform matrix

| Target | Available native artifacts | Verification |
| --- | --- | --- |
| Windows x64, CPython 3.15.2 | ONNX Runtime 1.33 and ONNX 1.24 CPU wheels | Real speech and ONNX inference pass |
| Windows x64, CPython 3.15.2t | Free-threaded CPU wheels in the wheelhouse | Separate ABI; standard CPython checks do not validate it |
| Windows/Linux x64, GPU | Compatible ONNX Runtime 1.33 GPU wheels missing | GPU installation and inference remain unverified |
| Linux x64/ARM64 and macOS ARM64, CPU | Compatible local ONNX Runtime 1.33 wheels missing | Declared targets cannot currently resolve |

The Windows x64 CPU dependency lock is `requirements-windows-cpu.lock`.
The universal lock cannot resolve all declared targets until the native wheels
are available. PyPI supplies ONNX Runtime GPU 1.32.0; this fork requires at
least 1.33.0.

## Important package lines

The manifests and committed lockfiles are authoritative. The Python 3.15.2
baseline includes NumPy 2.5.5 (`cp315` & `cp315t`), ONNX Runtime 1.33.0 (`cp315`
& `cp315t` via [DarbotLM/fonnx](https://github.com/DarbotLM/fonnx/releases)),
ONNX 1.24.0 (`cp315` & `cp315t`), PyTorch 2.15.0, Transformers 5.24.1+,
Hugging Face Hub 2.4.0+, SymPy 1.14.0 (with `mpmath 1.4.1`), Hatchling 1.33+,
Gradio 6.33+, and TypeScript 7.0.2.
Misaki `0.9.4+py315.2` runs on **spaCy 3.8.20 + Thinc 10.0.0** (`cp315`) and
supports **both `trf=False` (`en_core_web_sm`) and `trf=True` (`en_core_web_trf`)**
via the `misaki[trf]` extra (`spacy-curated-transformers 0.3.1`,
`curated-transformers 0.1.1`, `curated-tokenizers 0.0.9`).

The Kokoro web demo pins stable **React 19.3.1**, **Vite 8.4.1**, and
**Motion 14.14**. The documentation site and a2swe use stable React 19.3.1 as
well. Remotion packages must remain on the same stable version.


Release notes must identify the tested platform, source SHA, model/provider
coverage, skipped checks, and remaining limitations. Use prerelease labeling
when the intended production gates are not met.
