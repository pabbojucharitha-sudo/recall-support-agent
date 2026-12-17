
import sqlite3
from pathlib import Path
from datetime import datetime

# Database is automatically created in the project folder.
DB_PATH = Path(__file__).with_name("recall_memory.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Create the database tables if they don't exist."""

    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id TEXT NOT NULL,
                category TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id TEXT NOT NULL,
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS resolutions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id TEXT NOT NULL,
                issue TEXT NOT NULL,
                solution TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        conn.commit()


def add_memory(customer_id, content, category="history"):
    """Save a memory for a particular customer."""

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO memories
            (customer_id, category, content, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                customer_id,
                category,
                content,
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        conn.commit()


def get_memories(customer_id, limit=50):
    """Retrieve a customer's stored memories."""

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT category, content, created_at
            FROM memories
            WHERE customer_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (customer_id, limit),
        ).fetchall()

    return [dict(row) for row in rows]


def save_message(customer_id, role, message):
    """Save a conversation message."""

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO conversations
            (customer_id, role, message, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                customer_id,
                role,
                message,
                datetime.now().isoformat(timespec="seconds"),
            ),
        )
        conn.commit()


def get_recent_messages(customer_id, limit=12):
    """Get the most recent conversation messages."""

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT role, message, created_at
            FROM conversations
            WHERE customer_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (customer_id, limit),
        ).fetchall()

    return [dict(row) for row in reversed(rows)]


def save_resolution(customer_id, issue, solution):
    """Save a confirmed customer resolution."""

    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO resolutions
            (customer_id, issue, solution, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                customer_id,
                issue,
                solution,
                datetime.now().isoformat(timespec="seconds"),
            ),
        )

        conn.execute(
            """
            INSERT INTO memories
            (customer_id, category, content, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                customer_id,
                "successful_resolution",
                f"Issue: {issue}. Confirmed solution: {solution}",
                datetime.now().isoformat(timespec="seconds"),
            ),
        )

        conn.commit()


def get_resolutions(customer_id, limit=20):
    """Retrieve previously confirmed solutions for a customer."""

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT issue, solution, created_at
            FROM resolutions
            WHERE customer_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (customer_id, limit),
        ).fetchall()

    return [dict(row) for row in rows]


def get_shared_resolutions(limit=30):
    """Retrieve confirmed solutions across all customers."""

    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT customer_id, issue, solution, created_at
            FROM resolutions
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

    return [dict(row) for row in rows]


def clear_customer_conversations(customer_id):
    """Clear conversation messages without deleting customer memories."""

    with get_connection() as conn:
        conn.execute(
            "DELETE FROM conversations WHERE customer_id = ?",
            (customer_id,),
        )
        conn.commit()


# Initialize database automatically when imported.
init_db()
