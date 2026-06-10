import json
from pathlib import Path
from datetime import datetime as dt
from typing import Dict, List, Optional

class Session:
    def __init__(self, sid: str, target="", mode="chill"):
        self.sid = sid
        self.target = target
        self.mode = mode
        self.created = dt.now().isoformat()
        self.turns = 0
    
    def to_dict(self) -> Dict:
        return {"sid": self.sid, "target": self.target, "mode": self.mode, "created": self.created, "turns": self.turns}

class SessionManager:
    def __init__(self):
        self.dir = Path("data/sessions")
        self.dir.mkdir(parents=True, exist_ok=True)
        self.current: Optional[Session] = None
    
    def create(self, target="", mode="chill") -> Session:
        sid = f"sess_{dt.now().strftime('%Y%m%d_%H%M%S')}"
        s = Session(sid, target, mode)
        self.current = s
        self._save(s)
        return s
    
    def _save(self, s: Session):
        with open(self.dir / f"{s.sid}.json", "w") as f:
            json.dump(s.to_dict(), f, indent=2)
    
    def list(self) -> List[Dict]:
        res = []
        for f in self.dir.glob("*.json"):
            try:
                with open(f) as file:
                    res.append(json.load(file))
            except:
                pass
        return res
