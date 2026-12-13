import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / "autoviralai.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            platform TEXT NOT NULL,
            audience TEXT,
            tone TEXT,
            trend_research TEXT,
            caption TEXT,
            hashtags TEXT,
            strategy TEXT,
            status TEXT DEFAULT 'Draft',
            scheduled_at TEXT,
            created_at TEXT NOT NULL
        )""")
        conn.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id INTEGER NOT NULL,
            likes INTEGER DEFAULT 0,
            comments INTEGER DEFAULT 0,
            shares INTEGER DEFAULT 0,
            reach INTEGER DEFAULT 0,
            recorded_at TEXT NOT NULL,
            FOREIGN KEY(post_id) REFERENCES posts(id)
        )""")

def save_post(topic, platform, audience, tone, trend_research, caption, hashtags, strategy):
    with get_connection() as conn:
        cur = conn.execute("""
        INSERT INTO posts(topic, platform, audience, tone, trend_research, caption, hashtags, strategy, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'Draft', ?)
        """, (topic, platform, audience, tone, trend_research, caption, hashtags, strategy, datetime.now().isoformat(timespec="seconds")))
        return cur.lastrowid

def get_posts():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM posts ORDER BY id DESC").fetchall()
        return [dict(row) for row in rows]

def update_post_status(post_id, status, scheduled_at=None):
    with get_connection() as conn:
        conn.execute("UPDATE posts SET status=?, scheduled_at=? WHERE id=?", (status, scheduled_at, post_id))

def save_metrics(post_id, likes, comments, shares, reach):
    with get_connection() as conn:
        conn.execute("""
        INSERT INTO metrics(post_id, likes, comments, shares, reach, recorded_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (post_id, likes, comments, shares, reach, datetime.now().isoformat(timespec="seconds")))

def get_metrics():
    with get_connection() as conn:
        rows = conn.execute("""
        SELECT m.id, m.post_id, p.topic, p.platform, m.likes, m.comments, m.shares, m.reach, m.recorded_at
        FROM metrics m JOIN posts p ON p.id=m.post_id ORDER BY m.id DESC
        """).fetchall()
        return [dict(row) for row in rows]
