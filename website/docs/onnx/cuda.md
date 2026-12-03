---
title: NVIDIA CUDA runtime
---

The `gpu` extra declares Windows and Linux x64 dependencies for CUDA 13 and
cuDNN 9. Compatible native CPython 3.15 ONNX Runtime 1.33 GPU wheels are not yet
available in the local wheelhouse. The complete lock cannot currently resolve,
so `uv sync --locked --extra gpu` is not a verified installation procedure.

Build and validate the GPU wheel and its runtime libraries before selecting
`ONNX_PROVIDER=CUDAExecutionProvider`.

Use a driver compatible with the locked CUDA runtime. The CUDA number printed by
`nvidia-smi` describes driver capability, not proof that every required library is
installed or discoverable.

## Provider selection

The runtime preloads CUDA libraries. TensorRT is not selected automatically.
An explicit unavailable provider or a CUDA session that falls back to CPU is an
error. Set `ONNX_PROVIDER=CPUExecutionProvider` only when CPU is intentional.

The CPU and GPU ONNX distributions install overlapping `onnxruntime` module
files. If a CPU reinstall overwrites the GPU module, reinstall
`onnxruntime-gpu` last in that environment. Do not delete DLLs from system folders
or disable provider validation to make a diagnostic look green.

## Evidence to retain

Record driver version, runtime package versions, model hash, requested provider,
active session providers, sample count, finite-output check, and inference time.
Test the production precision format; CPU FP32 success does not certify GPU INT8.

Source: [session creation](https://github.com/DarbotLM/kokoro-onnx/blob/main/src/kokoro_onnx/session.py).
