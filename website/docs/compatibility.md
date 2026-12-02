---
title: Compatibility and release gates
---

## Python platform matrix

| Target | Package support | Important qualification |
| --- | --- | --- |
| Windows x64, Python 3.15 | Native ONNX / NumPy wheels | PyPI PyTorch builds are CPU-only |
| Linux x64, Python 3.15 | CPU and NVIDIA runtime packages | GPU requires compatible driver and libraries |
| Linux ARM64, Python 3.15 | CPU ONNX wheels | The ONNX GPU extra excludes this architecture |
| Apple Silicon macOS 14+, Python 3.15 | CPU ONNX wheels | An INT8 inference regression remains under investigation |
| Intel macOS | Not supported by this fork's native-wheel matrix | No Python 3.15 ONNX Runtime wheels |
| Python 3.15.2 or newer | Build proper release |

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

The Kokoro web demo now pins stable React 19.3 and Vite 8.3, replacing the
earlier canary/beta versions. The documentation site and a2swe use stable
React 19.3 as well. Remotion packages must remain on the same stable version.


Release notes must identify the tested platform, source SHA, model/provider
coverage, skipped checks, and remaining limitations. Use prerelease labeling
when the intended production gates are not met.
