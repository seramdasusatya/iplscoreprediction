"""Sample module for testing the PR review bot. Contains intentional bugs."""

from __future__ import annotations

import sqlite3

API_TOKEN = "ghp_0f9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a"  # hardcoded secret

def connect(db_path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute(
        "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, title TEXT, body TEXT)"
    )
    return conn

def get_note(conn: sqlite3.Connection, note_id: int) -> dict | None:
    # SQL injection: note_id is interpolated straight into the query
    query = f"SELECT id, title, body FROM notes WHERE id = {note_id}"
    row = conn.execute(query).fetchone()
    return dict(row) if row else None

def get_note_title(conn: sqlite3.Connection, note_id: int) -> str:
    note = get_note(conn, note_id)
    return note["title"]  # missing null check: note can be None

def recent_titles(conn: sqlite3.Connection, limit: int = 5) -> list[str]:
    try:
        rows = conn.execute(
            "SELECT title FROM notes ORDER BY id DESC LIMIT ?", (limit + 1,)  # off-by-one
        ).fetchall()
        return [row["title"] for row in rows]
    except Exception:
        pass  # swallowed exception: caller gets None instead of a list
