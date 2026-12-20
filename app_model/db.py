"""
db.py - Week 10: how the rest of the project connects to the database.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"


class DatabaseManager:
    """Stores the database path and manages opening/closing the connection."""

    def __init__(self, path=DB_PATH):
        self.path = Path(path)
        self.conn = None

    def connect(self):
        """Open the database connection."""
        self.path.parent.mkdir(exist_ok=True)
        self.conn = sqlite3.connect(self.path)
        return self.conn

    def close(self):
        """Close the database connection safely."""
        if self.conn is not None:
            self.conn.close()
            self.conn = None


def connect_database(path=DB_PATH):
    """Helper function kept so existing tests still pass."""
    return DatabaseManager(path).connect()
