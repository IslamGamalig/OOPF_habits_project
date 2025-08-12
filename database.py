import sqlite3
from datetime import datetime

class Database:
    """SQLite Database wrapper for the habit tracker used in tests and CLI."""
    def __init__(self, db_name="habit_tracker.db"):
        self.db_name = db_name
        # persistent connection (tests may access self.conn / self.cursor)
        self.conn = sqlite3.connect(self.db_name, timeout=10, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self._create_tables()

    def _get_conn(self):
        return self.conn

    def _create_tables(self):
        conn = self._get_conn()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS habits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                periodicity TEXT NOT NULL,
                creation_date TEXT NOT NULL
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS completions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                habit_id INTEGER,
                completion_date TEXT NOT NULL,
                FOREIGN KEY(habit_id) REFERENCES habits(id)
            )
        """)
        conn.commit()

    def add_habit(self, name, periodicity):
        try:
            creation_date = datetime.now().isoformat()
            conn = self._get_conn()
            cur = conn.cursor()
            cur.execute("INSERT INTO habits (name, periodicity, creation_date) VALUES (?, ?, ?)", (name, periodicity, creation_date))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get_all_habits(self):
        conn = self._get_conn()
        cur = conn.cursor()
        cur.execute("SELECT id, name, periodicity, creation_date FROM habits ORDER BY id ASC")
        rows = cur.fetchall()
        return [dict(r) for r in rows]

    def get_habit_by_name(self, name):
        conn = self._get_conn()
        cur = conn.cursor()
        cur.execute("SELECT id, name, periodicity, creation_date FROM habits WHERE name = ?", (name,))
        row = cur.fetchone()
        return dict(row) if row else None

    def complete_habit(self, habit_id):
        completion_date = datetime.now().isoformat()
        conn = self._get_conn()
        cur = conn.cursor()
        cur.execute("INSERT INTO completions (habit_id, completion_date) VALUES (?, ?)", (habit_id, completion_date))
        conn.commit()
        return True

    def get_completions(self, habit_id):
        conn = self._get_conn()
        cur = conn.cursor()
        cur.execute("SELECT completion_date FROM completions WHERE habit_id = ? ORDER BY completion_date ASC", (habit_id,))
        return [r[0] for r in cur.fetchall()]

    def delete_habit(self, name):
        habit = self.get_habit_by_name(name)
        if habit:
            conn = self._get_conn()
            cur = conn.cursor()
            cur.execute("DELETE FROM completions WHERE habit_id = ?", (habit['id'],))
            cur.execute("DELETE FROM habits WHERE id = ?", (habit['id'],))
            conn.commit()
            return True
        return False

    def close(self):
        try:
            if hasattr(self, 'conn') and self.conn:
                self.conn.close()
                self.conn = None
                self.cursor = None
            return True
        except Exception:
            return False
