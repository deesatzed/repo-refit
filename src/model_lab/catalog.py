"""Small SQLite catalog for model revisions and discovery cursors."""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

from .schemas import ModelCandidate


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


class Catalog:
    def __init__(self, path: Path | str):
        self.path = str(path)
        if self.path != ":memory:":
            Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(self.path)
        self.connection.row_factory = sqlite3.Row
        self._initialize()

    def _initialize(self) -> None:
        self.connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS model_candidates (
                repo_id TEXT NOT NULL,
                revision TEXT NOT NULL,
                payload TEXT NOT NULL,
                first_seen_at TEXT NOT NULL,
                last_seen_at TEXT NOT NULL,
                seen INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (repo_id, revision)
            );
            CREATE TABLE IF NOT EXISTS catalog_state (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            """
        )
        self.connection.commit()

    def close(self) -> None:
        self.connection.close()

    def upsert(self, candidate: ModelCandidate, *, mark_seen: bool = True) -> None:
        revision = candidate.revision or "unknown"
        payload = json.dumps(candidate.to_dict(), sort_keys=True)
        now = _now()
        self.connection.execute(
            """
            INSERT INTO model_candidates
                (repo_id, revision, payload, first_seen_at, last_seen_at, seen)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(repo_id, revision) DO UPDATE SET
                payload = excluded.payload,
                last_seen_at = excluded.last_seen_at,
                seen = CASE WHEN excluded.seen = 1 THEN 1 ELSE model_candidates.seen END
            """,
            (candidate.repo_id, revision, payload, now, now, int(mark_seen)),
        )
        self.connection.commit()

    def has_revision(self, repo_id: str, revision: str | None) -> bool:
        row = self.connection.execute(
            "SELECT 1 FROM model_candidates WHERE repo_id = ? AND revision = ? AND seen = 1",
            (repo_id, revision or "unknown"),
        ).fetchone()
        return row is not None

    def set_state(self, key: str, value: str) -> None:
        self.connection.execute(
            "INSERT INTO catalog_state(key, value) VALUES (?, ?) "
            "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (key, value),
        )
        self.connection.commit()

    def get_state(self, key: str) -> str | None:
        row = self.connection.execute(
            "SELECT value FROM catalog_state WHERE key = ?", (key,)
        ).fetchone()
        return str(row["value"]) if row else None

    def list_candidates(self, limit: int | None = None) -> list[ModelCandidate]:
        sql = "SELECT payload FROM model_candidates ORDER BY last_seen_at DESC"
        params: tuple[object, ...] = ()
        if limit is not None:
            sql += " LIMIT ?"
            params = (limit,)
        rows = self.connection.execute(sql, params).fetchall()
        return [ModelCandidate.from_dict(json.loads(row["payload"])) for row in rows]

    def find(self, repo_id: str, revision: str | None = None) -> ModelCandidate | None:
        if revision:
            row = self.connection.execute(
                "SELECT payload FROM model_candidates WHERE repo_id = ? AND revision = ?",
                (repo_id, revision),
            ).fetchone()
        else:
            row = self.connection.execute(
                "SELECT payload FROM model_candidates WHERE repo_id = "
                "? ORDER BY last_seen_at DESC LIMIT 1",
                (repo_id,),
            ).fetchone()
        return ModelCandidate.from_dict(json.loads(row["payload"])) if row else None

    def upsert_many(self, candidates: Iterable[ModelCandidate], *, mark_seen: bool = True) -> None:
        for candidate in candidates:
            self.upsert(candidate, mark_seen=mark_seen)
