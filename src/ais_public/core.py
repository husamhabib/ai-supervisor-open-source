"""Bounded, local, deterministic work verification demonstration.

No shell execution, network, AI provider credentials, or access to other repos.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Task:
    task_id: str
    description: str
    expected: str


@dataclass(frozen=True)
class Result:
    task_id: str
    status: str
    evidence: str


class Store:
    def __init__(self, database: Path) -> None:
        self.database = database
        self.database.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS tasks (
                task_id TEXT PRIMARY KEY, description TEXT NOT NULL,
                expected TEXT NOT NULL, status TEXT NOT NULL,
                evidence TEXT NOT NULL DEFAULT ''
            )""")

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.database)

    def submit(self, task: Task) -> bool:
        with self._connect() as conn:
            cursor = conn.execute(
                "INSERT OR IGNORE INTO tasks(task_id, description, expected, status) VALUES (?, ?, ?, 'PENDING')",
                (task.task_id, task.description, task.expected),
            )
            return cursor.rowcount == 1

    def get(self, task_id: str) -> Result | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT task_id, status, evidence FROM tasks WHERE task_id = ?", (task_id,)
            ).fetchone()
        return Result(*row) if row else None

    def expected(self, task_id: str) -> str | None:
        with self._connect() as conn:
            row = conn.execute("SELECT expected FROM tasks WHERE task_id = ?", (task_id,)).fetchone()
        return row[0] if row else None

    def finish(self, result: Result) -> None:
        with self._connect() as conn:
            cursor = conn.execute(
                "UPDATE tasks SET status = ?, evidence = ? WHERE task_id = ? AND status = 'PENDING'",
                (result.status, result.evidence, result.task_id),
            )
            if cursor.rowcount != 1:
                raise ValueError("Unknown or already completed task")

    def all(self) -> list[Result]:
        with self._connect() as conn:
            rows = conn.execute("SELECT task_id, status, evidence FROM tasks ORDER BY task_id").fetchall()
        return [Result(*row) for row in rows]


def verify_answer(store: Store, task_id: str, proposed_answer: str) -> Result:
    """Do not trust agent prose: compare against owner-specified exact acceptance data.

    This is an intentionally narrow demo, NOT a general-purpose verification harness.
    """
    expected = store.expected(task_id)
    if expected is None:
        raise ValueError("Unknown task")
    digest = hashlib.sha256(proposed_answer.encode("utf-8")).hexdigest()
    accepted = proposed_answer == expected
    evidence = json.dumps({"sha256": digest, "check": "exact-match", "accepted": accepted}, sort_keys=True)
    result = Result(task_id, "ACCEPTED" if accepted else "REJECTED", evidence)
    store.finish(result)
    return result
