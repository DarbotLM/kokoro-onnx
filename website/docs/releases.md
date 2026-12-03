---
title: Releases, downloads, and checksums
---

Use the fork release pages, not similarly named upstream PyPI/npm packages:

| Fork | Release page | Typical Python artifact |
| --- | --- | --- |
| DarbotLM FONNX | [Downloads](https://github.com/DarbotLM/fonnx/releases) | `onnxruntime-1.33.0-cp315-cp315-win_amd64.whl`, `onnx-1.24.0-cp315-cp315-win_amd64.whl` |
| Kokoro ONNX | [Downloads](https://github.com/DarbotLM/kokoro-onnx/releases) | `kokoro_onnx-0.9.5-py3-none-any.whl` |
| Kokoro | [Downloads](https://github.com/DarbotLM/kokoro/releases) | `kokoro-0.9.4-py3-none-any.whl` |
| Misaki | [Downloads](https://github.com/DarbotLM/misaki/releases) | `misaki-0.9.4+py315.2-py3-none-any.whl` |

## Kokoro ONNX 0.9.5

[Download Kokoro ONNX 0.9.5](https://github.com/DarbotLM/kokoro-onnx/releases/tag/v0.9.5).
The release contains the Python wheel, source distribution, Windows CPU
dependency lock, production website, checksums and build provenance. The Windows x64 CPU environment targets CPython
3.15.2, ONNX Runtime 1.33.0, NumPy 2.5.5 and phonemizer 3.6.0. See the
[platform matrix](compatibility.md) for native runtime availability on other systems.

## December 2, 2026 build (`py315-2026.12.02`)

The `py315-2026.12.02` release series upgrades the entire speech stack to
**CPython 3.15.2** with native `cp315` ONNX Runtime and ONNX wheels:

- [FONNX release](https://github.com/DarbotLM/fonnx/releases/tag/py315-2026.12.02):
  `fonnx-0.2.0-py3-none-any.whl` SDK/CLI (`fonnx info | doctor | verify`),
  LTO production `onnxruntime-1.33.0-cp315-cp315-win_amd64.whl` (`pybind11 3.1.0`,
  `CMake 4.5.1`, `Ninja 1.13.2`, no telemetry), native `onnx-1.24.0-cp315-cp315-win_amd64.whl`
  (`nanobind 3.1.0`), `thinc-10.0.0-cp315-cp315-win_amd64.whl`, uncapped
  `sympy-1.14.0-py3-none-any.whl` (`mpmath 1.4.1`), checksums, and provenance.
- [ONNX release](https://github.com/DarbotLM/kokoro-onnx/releases/tag/py315-2026.12.02):
  Python 3.15.2 `kokoro-onnx 0.9.4` wheel/sdist targeting `onnxruntime>=1.33.0` and `numpy>=2.5.5`.
- [Kokoro release](https://github.com/DarbotLM/kokoro/releases/tag/py315-2026.12.02):
  Python 3.15.2 `kokoro 0.9.4` wheel/sdist with `torch>=2.15.0`, `transformers>=5.25.1`,
  `huggingface-hub>=2.5.0`, `loguru>=0.8.0`, `onnx>=1.24.0`, and `onnxruntime>=1.33.0`.
- [Misaki release](https://github.com/DarbotLM/misaki/releases/tag/py315-2026.12.02):
  Python 3.15.2 `misaki 0.9.4+py315.2` wheel/sdist with `numpy>=2.5.5`, `spacy>=3.8.18`,
  `thinc>=10.0.0`, `phonemizer>=3.6.0`, `torch>=2.15.0`, `transformers>=5.25.1`, and `trf` extra (`spacy-curated-transformers>=0.3.1`).
- [Gen-Audio release](https://github.com/DarbotLM/gen-audio/releases/tag/v0.8.0):
  Python 3.15.2 `gen-audio 0.8.0` wheel/sdist and native Windows x64 desktop installers (`NSIS`, `MSI`, `MSIX`, `NuGet`) with `library_r5` 8-layer BitCube analysis.


## Verify and install

Download the wheel, source distribution if needed, and `SHA256SUMS.txt`.
Compare each downloaded artifact against the checksum manifest:

```powershell
Get-FileHash .\kokoro_onnx-0.9.5-py3-none-any.whl -Algorithm SHA256
```

Install the paired Python artifacts together in a Python 3.15 environment:

```powershell
python -m pip install ".\misaki-0.9.4+py315.2-py3-none-any.whl" ".\kokoro-0.9.4-py3-none-any.whl" ".\kokoro_onnx-0.9.5-py3-none-any.whl"
```

A `py3-none-any` wrapper wheel does not make its native dependencies universal.
Consult the [platform matrix](compatibility.md). Model weights, voice banks,
spaCy models, and dictionaries remain separate downloads.

## Clean-build policy

Build from the tagged source in an isolated directory, not a stale `dist` folder.
Publish only explicitly selected artifacts and checksums. Do not overwrite an
existing release asset without an intentional correction process. Release notes
must disclose known STFT and model/provider limitations.
