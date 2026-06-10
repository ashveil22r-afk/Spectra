import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict

class Memory:
    def __init__(self, sid="default"):
        self.sid = sid
        self.data_dir = Path("data/sessions")
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.file = self.data_dir / f"{sid}.json"
        self.history: List[Dict] = []
        self.findings: List[Dict] = []
        self._load()
    
    def _load(self):
        if self.file.exists():
            try:
                with open(self.file) as f:
                    data = json.load(f)
                    self.history = data.get("history", [])
                    self.findings = data.get("findings", [])
            except:
                pass
    
    def save(self):
        with open(self.file, "w") as f:
            json.dump({"history": self.history, "findings": self.findings}, f, indent=2)
    
    def add_message(self, role: str, content: str):
        self.history.append({"role": role, "content": content, "ts": datetime.now().isoformat()})
        self.save()
    
    def add_finding(self, finding: Dict):
        self.findings.append({**finding, "ts": datetime.now().isoformat()})
        self.save()
    
    def get_context(self) -> str:
        recent = self.history[-6:] if len(self.history) > 6 else self.history
        return "\n".join([f"{m['role']}: {m['content'][:200]}" for m in recent])
    
    def clear(self):
        self.history = []
        self.findings = []
        self.save()
