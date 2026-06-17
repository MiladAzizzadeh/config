#!/usr/bin/env bash
# Create data/todos.db with the tasks schema if it does not exist yet.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DB="$ROOT/data/todos.db"
PYTHON="$ROOT/.venv/bin/python"

if [[ ! -x "$PYTHON" ]]; then
  PYTHON="$(command -v python3)"
fi

mkdir -p "$ROOT/data"

exec "$PYTHON" - "$DB" <<'PY'
import sqlite3
import sys
from pathlib import Path

db = Path(sys.argv[1])
if db.exists():
    print(f"Database already exists: {db} (unchanged)", file=sys.stderr)
    raise SystemExit(0)

conn = sqlite3.connect(db)
conn.execute(
    """
    CREATE TABLE tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL CHECK (trim(title) != ''),
        done INTEGER NOT NULL DEFAULT 0 CHECK (done IN (0, 1)),
        priority INTEGER NOT NULL DEFAULT 3 CHECK (priority BETWEEN 1 AND 5)
    )
    """
)
conn.commit()
conn.close()
print(f"Created {db}")
PY
