"""SQLite 数据库管理"""
import sqlite3
import json
import os
from config import DB_PATH


class Database:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self.conn = None

    def connect(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self._init_tables()
        return self

    def _init_tables(self):
        c = self.conn.execute
        c("""CREATE TABLE IF NOT EXISTS patterns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            pattern_text TEXT NOT NULL,
            keywords TEXT NOT NULL,
            real_intent TEXT NOT NULL,
            severity INTEGER DEFAULT 5,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        c("""CREATE TABLE IF NOT EXISTS cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            pua_types TEXT NOT NULL,
            analysis TEXT,
            resolution TEXT,
            source TEXT,
            url TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        c("""CREATE TABLE IF NOT EXISTS laws (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            content TEXT NOT NULL,
            explanation TEXT,
            applicable_situations TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        c("""CREATE TABLE IF NOT EXISTS psychology (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            theory_name TEXT NOT NULL,
            description TEXT NOT NULL,
            mechanisms TEXT,
            related_patterns TEXT,
            refs TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        c("""CREATE TABLE IF NOT EXISTS strategies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pua_type TEXT NOT NULL,
            category TEXT NOT NULL,
            content TEXT NOT NULL,
            example_dialogue TEXT,
            effectiveness TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        c("""CREATE TABLE IF NOT EXISTS scenarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            options_json TEXT NOT NULL,
            correct_answer INTEGER NOT NULL,
            explanation TEXT,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        c("""CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            agent_type TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )""")
        self.conn.commit()

    # ── CRUD ──

    def search_patterns(self, text: str, limit: int = 5) -> list:
        """根据输入文本模糊匹配话术模式"""
        c = self.conn.execute
        rows = c(
            "SELECT * FROM patterns WHERE ? LIKE '%' || keywords || '%' "
            "OR ? LIKE '%' || pattern_text || '%' ORDER BY severity DESC LIMIT ?",
            (text, text, limit),
        ).fetchall()
        return [dict(r) for r in rows]

    def get_all_patterns(self) -> list:
        return [dict(r) for r in self.conn.execute("SELECT * FROM patterns").fetchall()]

    def get_cases_by_type(self, pua_type: str, limit: int = 5) -> list:
        rows = self.conn.execute(
            "SELECT * FROM cases WHERE pua_types LIKE ? LIMIT ?",
            (f"%{pua_type}%", limit),
        ).fetchall()
        return [dict(r) for r in rows]

    def get_all_cases(self, limit: int = 20) -> list:
        rows = self.conn.execute("SELECT * FROM cases ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]

    def get_laws_by_situation(self, situation: str) -> list:
        rows = self.conn.execute(
            "SELECT * FROM laws WHERE applicable_situations LIKE ?",
            (f"%{situation}%",),
        ).fetchall()
        return [dict(r) for r in rows]

    def get_all_laws(self) -> list:
        return [dict(r) for r in self.conn.execute("SELECT * FROM laws").fetchall()]

    def get_psychology_by_pattern(self, pattern_type: str) -> list:
        rows = self.conn.execute(
            "SELECT * FROM psychology WHERE related_patterns LIKE ?",
            (f"%{pattern_type}%",),
        ).fetchall()
        return [dict(r) for r in rows]

    def get_all_psychology(self) -> list:
        return [dict(r) for r in self.conn.execute("SELECT * FROM psychology").fetchall()]

    def get_strategies_by_type(self, pua_type: str) -> list:
        rows = self.conn.execute(
            "SELECT * FROM strategies WHERE pua_type LIKE ?", (f"%{pua_type}%",)
        ).fetchall()
        return [dict(r) for r in rows]

    def get_all_strategies(self) -> list:
        return [dict(r) for r in self.conn.execute("SELECT * FROM strategies").fetchall()]

    def get_scenarios(self, category: str = None) -> list:
        if category:
            rows = self.conn.execute(
                "SELECT * FROM scenarios WHERE category=? ORDER BY id", (category,)
            ).fetchall()
        else:
            rows = self.conn.execute("SELECT * FROM scenarios ORDER BY id").fetchall()
        return [dict(r) for r in rows]

    def save_chat(self, session_id: str, role: str, content: str, agent_type: str = None):
        self.conn.execute(
            "INSERT INTO chat_history (session_id, role, content, agent_type) VALUES (?,?,?,?)",
            (session_id, role, content, agent_type),
        )
        self.conn.commit()

    def close(self):
        if self.conn:
            self.conn.close()
