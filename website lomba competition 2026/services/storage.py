"""
SQLite persistence layer for Research Lists, Saved Papers, Notes, Search History, and Settings.
"""

from __future__ import annotations

from contextlib import contextmanager
import json
import os
import sqlite3
from datetime import datetime, timezone
from typing import Any, Iterator

DEFAULT_DB_PATH = os.environ.get(
    "CONSENSUS_DB_PATH",
    os.path.join(os.path.dirname(os.path.dirname(__file__)), "consensus_data.db"),
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Storage:
    def __init__(self, db_path: str = DEFAULT_DB_PATH) -> None:
        self.db_path = db_path
        self._init_db()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS research_lists (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    description TEXT DEFAULT '',
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS saved_papers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    list_id INTEGER NOT NULL,
                    paper_id TEXT NOT NULL,
                    paper_json TEXT NOT NULL,
                    note TEXT DEFAULT '',
                    saved_at TEXT NOT NULL,
                    UNIQUE(list_id, paper_id),
                    FOREIGN KEY (list_id) REFERENCES research_lists(id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS search_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    query TEXT NOT NULL,
                    mode TEXT NOT NULL,
                    result_count INTEGER DEFAULT 0,
                    verdict TEXT DEFAULT '',
                    searched_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                """
            )
            # Ensure a default "Favorites / Favorit" list exists
            existing = conn.execute("SELECT COUNT(*) FROM research_lists").fetchone()[0]
            if existing == 0:
                conn.execute(
                    "INSERT INTO research_lists (name, description, created_at) VALUES (?, ?, ?)",
                    ("Koleksi Utama", "Daftar jurnal ilmiah tersimpan", _utc_now()),
                )

    # --- Lists ---
    def get_lists(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT l.id, l.name, l.description, l.created_at, COUNT(s.id) AS paper_count
                FROM research_lists l
                LEFT JOIN saved_papers s ON s.list_id = l.id
                GROUP BY l.id
                ORDER BY l.id ASC
                """
            ).fetchall()
            return [dict(r) for r in rows]

    def create_list(self, name: str, description: str = "") -> dict[str, Any]:
        clean_name = name.strip()
        if not clean_name:
            raise ValueError("List name is required.")
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO research_lists (name, description, created_at) VALUES (?, ?, ?)",
                (clean_name, description.strip(), _utc_now()),
            )
            row = conn.execute("SELECT * FROM research_lists WHERE id = ?", (cur.lastrowid,)).fetchone()
            out = dict(row)
            out["paper_count"] = 0
            return out

    def delete_list(self, list_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM research_lists WHERE id = ?", (list_id,))
            return cur.rowcount > 0

    # --- Saved Papers ---
    def get_saved_papers(self, list_id: int | None = None) -> list[dict[str, Any]]:
        with self._connect() as conn:
            if list_id is not None:
                rows = conn.execute(
                    """
                    SELECT s.id AS saved_id, s.list_id, l.name AS list_name, s.paper_id, s.paper_json, s.note, s.saved_at
                    FROM saved_papers s
                    JOIN research_lists l ON l.id = s.list_id
                    WHERE s.list_id = ?
                    ORDER BY s.id DESC
                    """,
                    (list_id,),
                ).fetchall()
            else:
                rows = conn.execute(
                    """
                    SELECT s.id AS saved_id, s.list_id, l.name AS list_name, s.paper_id, s.paper_json, s.note, s.saved_at
                    FROM saved_papers s
                    JOIN research_lists l ON l.id = s.list_id
                    ORDER BY s.id DESC
                    """
                ).fetchall()

            results = []
            for r in rows:
                paper = json.loads(r["paper_json"])
                results.append({
                    "saved_id": r["saved_id"],
                    "list_id": r["list_id"],
                    "list_name": r["list_name"],
                    "paper_id": r["paper_id"],
                    "note": r["note"],
                    "saved_at": r["saved_at"],
                    "paper": paper,
                })
            return results

    def save_paper(self, list_id: int, paper: dict[str, Any], note: str = "") -> dict[str, Any]:
        paper_id = str(paper.get("id") or paper.get("doi") or paper.get("title"))
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO saved_papers (list_id, paper_id, paper_json, note, saved_at)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(list_id, paper_id) DO UPDATE SET
                    paper_json = excluded.paper_json,
                    note = CASE WHEN excluded.note != '' THEN excluded.note ELSE saved_papers.note END
                """,
                (list_id, paper_id, json.dumps(paper, ensure_ascii=False), note, _utc_now()),
            )
            row = conn.execute(
                "SELECT id, list_id, paper_id, note, saved_at FROM saved_papers WHERE list_id = ? AND paper_id = ?",
                (list_id, paper_id),
            ).fetchone()
            return dict(row)

    def update_paper_note(self, saved_id: int, note: str) -> bool:
        with self._connect() as conn:
            cur = conn.execute("UPDATE saved_papers SET note = ? WHERE id = ?", (note, saved_id))
            return cur.rowcount > 0

    def remove_saved_paper(self, saved_id: int) -> bool:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM saved_papers WHERE id = ?", (saved_id,))
            return cur.rowcount > 0

    # --- Search History ---
    def add_history(self, query: str, mode: str, result_count: int, verdict: str = "") -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO search_history (query, mode, result_count, verdict, searched_at) VALUES (?, ?, ?, ?, ?)",
                (query.strip(), mode, result_count, verdict, _utc_now()),
            )

    def get_history(self, limit: int = 25) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, query, mode, result_count, verdict, searched_at FROM search_history ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]

    def clear_history(self) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM search_history")

    # --- Settings ---
    def get_settings(self) -> dict[str, str]:
        defaults = {"lang": "id", "theme": "light", "llm_api_key": ""}
        with self._connect() as conn:
            rows = conn.execute("SELECT key, value FROM settings").fetchall()
            for r in rows:
                defaults[r["key"]] = r["value"]
        return defaults

    def update_settings(self, updates: dict[str, str]) -> dict[str, str]:
        with self._connect() as conn:
            for k, v in updates.items():
                if k in ("lang", "theme", "llm_api_key"):
                    conn.execute(
                        "INSERT INTO settings (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                        (k, str(v)),
                    )
        return self.get_settings()
