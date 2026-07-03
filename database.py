import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "rutinas.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            username    TEXT UNIQUE NOT NULL,
            hashed_password TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS muscle_groups (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT NOT NULL,
            description TEXT
        );

        CREATE TABLE IF NOT EXISTS goals (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT NOT NULL,
            description TEXT
        );

        CREATE TABLE IF NOT EXISTS exercises (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            name            TEXT NOT NULL,
            description     TEXT,
            muscle_group_id INTEGER NOT NULL,
            difficulty      TEXT DEFAULT 'intermedio',
            equipment       TEXT,
            instructions    TEXT,
            FOREIGN KEY (muscle_group_id) REFERENCES muscle_groups(id)
        );

        CREATE TABLE IF NOT EXISTS routines (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            name            TEXT NOT NULL,
            description     TEXT,
            goal_id         INTEGER NOT NULL,
            difficulty      TEXT DEFAULT 'intermedio',
            duration_weeks  INTEGER DEFAULT 4,
            created_at      TEXT DEFAULT (datetime('now')),
            created_by      INTEGER,
            FOREIGN KEY (goal_id) REFERENCES goals(id),
            FOREIGN KEY (created_by) REFERENCES users(id)
        );

        CREATE TABLE IF NOT EXISTS routine_exercises (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            routine_id      INTEGER NOT NULL,
            exercise_id     INTEGER NOT NULL,
            day             INTEGER NOT NULL,
            sets            INTEGER DEFAULT 3,
            reps            TEXT DEFAULT '12',
            rest_seconds    INTEGER DEFAULT 60,
            sort_order      INTEGER DEFAULT 0,
            FOREIGN KEY (routine_id) REFERENCES routines(id) ON DELETE CASCADE,
            FOREIGN KEY (exercise_id) REFERENCES exercises(id)
        );
    """)

    conn.commit()
    conn.close()
