from __future__ import annotations

from model_lab.mlx_adapter import MLXAdapter, RuntimeStatus, runtime_status


def test_runtime_status_is_reported_without_model_load():
    status = runtime_status()
    assert isinstance(status, RuntimeStatus)
    assert status.mlx_version is not None


def test_adapter_module_is_constructible_without_importing_runtime():
    adapter = MLXAdapter("/tmp/not-a-real-model")
    assert adapter.model is None
    assert adapter.tokenizer is None
