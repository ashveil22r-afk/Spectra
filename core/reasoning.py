from typing import List, Dict

class ReasoningEngine:
    def __init__(self, agent):
        self.agent = agent
        self.plan: List[Dict] = []
    
    def create_plan(self, obj: str) -> List[Dict]:
        self.plan = []
        if self.agent.llm.providers:
            txt = self.agent.llm.generate(f"Plan for: {obj}", "Return numbered steps only.")
            for i, line in enumerate([l.strip() for l in txt.split("\n") if l.strip()][:6], 1):
                self.plan.append({"step": i, "action": "llm", "desc": line[:100]})
        else:
            self.plan = [
                {"step": 1, "action": "http", "desc": "HTTP recon"},
                {"step": 2, "action": "sub", "desc": "Subdomains"},
                {"step": 3, "action": "param", "desc": "Parameters"},
                {"step": 4, "action": "analyze", "desc": "Analysis"}
            ]
        return self.plan
    
    def execute(self, target="") -> List[str]:
        res = []
        for s in self.plan:
            res.append(f"[Step {s['step']}] {s['desc']}")
            self.agent.tools_run += 1
        return res
