"""Hugging Face model discovery with revision-pinned local state."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Iterable

from .catalog import Catalog
from .config import Settings
from .schemas import ModelCandidate


def _parse_date(value: str | None) -> datetime | None:
    if not value:
        return None
    candidate = value.replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(candidate)
    except ValueError:
        return None


def _model_date(candidate: ModelCandidate) -> datetime | None:
    dates = [
        parsed
        for parsed in (
            _parse_date(candidate.created_at),
            _parse_date(candidate.last_modified),
        )
        if parsed is not None
    ]
    return max(dates) if dates else None


class HuggingFaceDiscovery:
    def __init__(self, settings: Settings, catalog: Catalog, api: Any | None = None):
        self.settings = settings
        self.catalog = catalog
        self.api = api

    def _get_api(self) -> Any:
        if self.api is None:
            from huggingface_hub import HfApi

            self.api = HfApi(
                endpoint=self.settings.hf_endpoint,
                token=self.settings.hf_token,
            )
        return self.api

    def _list_models(
        self,
        *,
        search: str | None,
        author: str | None,
        pipeline_tag: str | None,
        library: str | None,
        min_parameters: int | None,
        max_parameters: int | None,
        limit: int,
    ) -> Iterable[Any]:
        filters: list[str] = []
        if library:
            filters.append(library)
        # HfApi accepts a parameter range string and a pipeline_tag directly.
        parameter_range = None
        if min_parameters is not None or max_parameters is not None:
            lower = f"{min_parameters or 0}"
            upper = f"{max_parameters or ''}"
            parameter_range = f"min:{lower},max:{upper}"

        kwargs = {
            "search": search,
            "author": author,
            "filter": filters or None,
            "pipeline_tag": pipeline_tag,
            "num_parameters": parameter_range,
            "sort": "createdAt",
            "limit": limit,
            "full": True,
            "cardData": True,
            "fetch_config": True,
            "token": self.settings.hf_token,
        }
        api = self._get_api()
        try:
            return api.list_models(**kwargs)
        except TypeError:
            # Keeps small fake clients and older hub clients usable in tests.
            fallback = {
                key: value
                for key, value in kwargs.items()
                if key in {"search", "author", "filter", "pipeline_tag", "limit", "sort"}
            }
            return api.list_models(**fallback)

    def discover(
        self,
        *,
        search: str | None = None,
        author: str | None = None,
        pipeline_tag: str | None = "text-generation",
        library: str | None = None,
        min_parameters: int | None = None,
        max_parameters: int | None = None,
        license_name: str | None = None,
        since: str | None = None,
        limit: int = 20,
        include_gated: bool = False,
        new_only: bool = False,
    ) -> list[ModelCandidate]:
        if limit < 1:
            raise ValueError("limit must be positive")
        since_date = _parse_date(since)
        candidates: list[ModelCandidate] = []

        for info in self._list_models(
            search=search,
            author=author,
            pipeline_tag=pipeline_tag,
            library=library,
            min_parameters=min_parameters,
            max_parameters=max_parameters,
            limit=limit,
        ):
            candidate = ModelCandidate.from_hf_info(info)
            if not candidate.repo_id:
                continue
            if candidate.gated and not include_gated:
                continue
            if license_name and candidate.license != license_name:
                continue
            if since_date:
                candidate_date = _model_date(candidate)
                if candidate_date is None or candidate_date < since_date:
                    continue
            if new_only and self.catalog.has_revision(candidate.repo_id, candidate.revision):
                continue
            candidates.append(candidate)

        # Sorting locally keeps fake/API implementations deterministic.
        candidates.sort(
            key=lambda item: (_model_date(item).timestamp() if _model_date(item) else float("-inf")),
            reverse=True,
        )
        candidates = candidates[:limit]
        self.catalog.upsert_many(candidates, mark_seen=True)
        if candidates:
            newest = candidates[0].created_at or candidates[0].last_modified
            if newest:
                self.catalog.set_state("last_discovery_at", newest)
        return candidates
