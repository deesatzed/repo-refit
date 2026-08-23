from __future__ import annotations

import json
from pathlib import Path

from model_lab.compatibility import inspect_candidate, inspect_model_path
from model_lab.schemas import ModelCandidate


def test_inspect_model_path_requires_config_tokenizer_and_weights(tmp_path: Path):
    (tmp_path / "config.json").write_text(
        json.dumps({"model_type": "llama", "architectures": ["LlamaForCausalLM"]})
    )
    (tmp_path / "tokenizer.json").write_text("{}")
    (tmp_path / "model.safetensors").write_bytes(b"fixture")
    result = inspect_model_path(tmp_path)
    assert result.compatible is True
    assert result.architecture == "LlamaForCausalLM"


def test_inspect_candidate_flags_missing_files():
    result = inspect_candidate(
        ModelCandidate(
            repo_id="org/model",
            revision="sha",
            pipeline_tag="text-generation",
            risk_flags=["missing_config", "tokenizer_not_observed"],
            files=[],
        )
    )
    assert result.compatible is False
