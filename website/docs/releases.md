---
title: Releases, downloads, and checksums
---

Use the fork release pages, not similarly named upstream PyPI/npm packages:

| Fork | Release page | Typical Python artifact |
| --- | --- | --- |
| DarbotLM FONNX | [Downloads](https://github.com/DarbotLM/fonnx/releases) | `onnxruntime-1.33.0-cp315-cp315-win_amd64.whl`, `onnx-1.24.0-cp315-cp315-win_amd64.whl` |
| Kokoro ONNX | [Downloads](https://github.com/DarbotLM/kokoro-onnx/releases) | `kokoro_onnx-0.6.1-py3-none-any.whl` |
| Kokoro | [Downloads](https://github.com/DarbotLM/kokoro/releases) | `kokoro-0.9.4-py3-none-any.whl` |
| Misaki | [Downloads](https://github.com/DarbotLM/misaki/releases) | `misaki-0.9.4+py315.1-py3-none-any.whl` |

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
  Python 3.15.2 `kokoro-onnx 0.6.1` wheel/sdist targeting `onnxruntime>=1.33.0` and `numpy>=2.5.5`.
- [Kokoro release](https://github.com/DarbotLM/kokoro/releases/tag/py315-2026.12.02):
  Python 3.15.2 `kokoro 0.9.4` wheel/sdist with `torch>=2.15.0`, `transformers>=5.24.1`,
  `huggingface-hub>=2.4.0`, `onnx>=1.24.0`, and `onnxruntime>=1.33.0`.
- [Misaki release](https://github.com/DarbotLM/misaki/releases/tag/py315-2026.12.02):
  Python 3.15.2 `misaki 0.9.4+py315.1` wheel/sdist with `numpy>=2.5.5`, `spacy>=3.8.18`,
  `phonemizer>=3.6.0`, `torch>=2.15.0`, and `transformers>=5.24.1`.
- [Gen-Audio release](https://github.com/DarbotLM/gen-audio/releases/tag/v0.8.0):
  Python 3.15.2 `gen-audio 0.8.0` wheel/sdist and native Windows x64 desktop installers (`NSIS`, `MSI`, `MSIX`, `NuGet`) with `library_r5` 8-layer BitCube analysis.

## Archived Python 3.14 build (November 22, 2026)

The `py314-2026.11.22` releases supersede the package bytes from September:

- [ONNX release](https://github.com/DarbotLM/kokoro-onnx/releases/tag/py314-2026.11.22):
  corrected release/export workflow, export lowering and verification, and clean
  Python 3.14 package artifacts.
- [Kokoro release](https://github.com/DarbotLM/kokoro/releases/tag/py314-2026.11.22):
  corrected real-valued STFT reconstruction, Python wheel/source distribution,
  npm package, production web-demo ZIP, checksums, and provenance.
- [Misaki release](https://github.com/DarbotLM/misaki/releases/tag/py314-2026.11.22):
  paired Python wheel/source distribution, checksums, and provenance.

The Python package versions remain `0.6.1`, `0.9.4`, and `0.9.4+py314.1`; the
release tag records a corrected immutable build. The corrected Kokoro source
must be used to export a fresh ONNX graph; installing the Python package does
not modify an older model file.

## September 17, 2026 build

The `py314-2026.09.17` releases are published:

- [ONNX release](https://github.com/DarbotLM/kokoro-onnx/releases/tag/py314-2026.09.17):
  Python wheel, source distribution, checksums, and provenance.
- [Kokoro release](https://github.com/DarbotLM/kokoro/releases/tag/py314-2026.09.17):
  Python wheel/source distribution, `kokoro-js-1.2.1.tgz`, production web-demo ZIP,
  checksums, and provenance.
- [Misaki release](https://github.com/DarbotLM/misaki/releases/tag/py314-2026.09.17):
  Python wheel, source distribution, checksums, and provenance.

These are **prereleases**, built from clean committed snapshots. Known
CustomSTFT and macOS INT8 limitations prevent a blanket production certification.
The browser build uses stable React 19.3 and Vite 8.3; the prerelease label refers
to the fork stack's remaining validation gates, not to those frontend packages.

Release tags distinguish fork builds even when the Python package version is
unchanged. Record both the source commit and asset checksum. A prerelease label
means production acceptance remains incomplete; do not infer stability from the
wheel filename.

## Verify and install

Download the wheel, source distribution if needed, and `SHA256SUMS.txt`.
Compare each downloaded artifact against the checksum manifest:

```powershell
Get-FileHash .\kokoro_onnx-0.6.1-py3-none-any.whl -Algorithm SHA256
```

Install the paired Python artifacts together in a Python 3.15 environment:

```powershell
python -m pip install ".\misaki-0.9.4+py315.1-py3-none-any.whl" ".\kokoro-0.9.4-py3-none-any.whl" ".\kokoro_onnx-0.6.1-py3-none-any.whl"
```

A `py3-none-any` wrapper wheel does not make its native dependencies universal.
Consult the [platform matrix](compatibility.md). Model weights, voice banks,
spaCy models, and dictionaries remain separate downloads.

## Clean-build policy

Build from the tagged source in an isolated directory, not a stale `dist` folder.
Publish only explicitly selected artifacts and checksums. Do not overwrite an
existing release asset without an intentional correction process. Release notes
must disclose known STFT and model/provider limitations.
