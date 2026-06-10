from .llm import LLMClient
from typing import Dict, List

class MultiAgentSystem:
    def __init__(self):
        self.llm = LLMClient()
        self.agents = {
            "strat": {"role": "Strategist", "p": "Create attack plans."},
            "recon": {"role": "Recon Lead", "p": "Analyze recon."},
            "exploit": {"role": "Exploit Analyst", "p": "Assess vulns."}
        }
    
    def consult(self, role: str, q: str) -> str:
        if role not in self.agents:
            return f"[Error] {role}"
        a = self.agents[role]
        if self.llm.providers:
            return self.llm.generate(q, a["p"])
        return f"[{a['role']}] {q[:80]}..."
    
    def collab(self, obj: str, findings=None) -> Dict:
        r = {}
        r["strat"] = self.consult("strat", f"Plan: {obj}")
        if findings:
            r["recon"] = self.consult("recon", str(findings))
            r["exploit"] = self.consult("exploit", str(findings))
        return r
    
    def status(self) -> str:
        return f"Team: {len(self.agents)} agents"
