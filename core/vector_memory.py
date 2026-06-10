import json
import sqlite3
from pathlib import Path
from datetime import datetime as dt
from typing import List, Dict

class VectorMemory:
    def __init__(self, sid="default"):
        self.sid = sid
        self.dir = Path("data/memory")
        self.dir.mkdir(parents=True, exist_ok=True)
        self.db = self.dir / f"{sid}.db"
        self.conn = sqlite3.connect(str(self.db))
        self.cur = self.conn.cursor()
        self.cur.execute("CREATE TABLE IF NOT EXISTS mem (id INTEGER PRIMARY KEY, content TEXT, meta TEXT, ts TEXT)")
        self.conn.commit()
    
    def add(self, content: str, meta=None):
        self.cur.execute("INSERT INTO mem (content, meta, ts) VALUES (?, ?, ?)", (content, json.dumps(meta or {}), dt.now().isoformat()))
        self.conn.commit()
    
    def search(self, q: str, lim=5) -> List[Dict]:
        self.cur.execute("SELECT content, meta, ts FROM mem WHERE content LIKE ? LIMIT ?", (f"%{q}%", lim))
        return [{"content": r[0], "meta": json.loads(r[1]) if r[1] else {}, "ts": r[2]} for r in self.cur.fetchall()]
    
    def recent(self, lim=10) -> List[Dict]:
        self.cur.execute("SELECT content, meta, ts FROM mem ORDER BY ts DESC LIMIT ?", (lim,))
        return [{"content": r[0], "meta": json.loads(r[1]) if r[1] else {}, "ts": r[2]} for r in self.cur.fetchall()]
    
    def stats(self) -> Dict:
        self.cur.execute("SELECT COUNT(*) FROM mem")
        return {"total": self.cur.fetchone()[0], "backend": "sqlite"}
