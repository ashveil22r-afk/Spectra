import os
from typing import Optional, Callable, List, Dict
from .governance import GovernanceEngine
from .memory import Memory
from .tools import ToolRegistry
from .llm import LLMClient

class SpectraAgent:
    def __init__(self, provider="auto"):
        self.governance = GovernanceEngine()
        self.memory = Memory()
        self.tools = ToolRegistry()
        self.llm = LLMClient()
        self.mode = "chill"
        self.target = ""
        self.findings = []
        self.tools_run = 0
        self.provider = self._detect(provider)
    
    def _detect(self, pref):
        if pref != "auto":
            return pref
        if os.getenv("GEMINI_API_KEY"):
            return "gemini"
        if os.getenv("OPENAI_API_KEY"):
            return "openai"
        if os.getenv("ANTHROPIC_API_KEY"):
            return "anthropic"
        return "none"
    
    def set_mode(self, m):
        if m.lower() in ["chill", "hunt", "research"]:
            self.mode = m.lower()
    
    def set_target(self, t):
        self.target = t
    
    def process(self, inp: str, cb=None) -> str:
        risk = self.governance.classify("chat", inp)
        if not self.governance.is_allowed(risk, self.mode):
            return "[GOVERNANCE] Blocked"
        
        self.memory.add_message("user", inp)
        
        if self.llm.providers:
            resp = f"[Spectra] LLM: {inp[:80]}..."
        else:
            resp = self._gen(inp)
        
        self.memory.add_message("assistant", resp)
        return resp
    
    def _gen(self, inp: str) -> str:
        l = inp.lower().strip()
        if "target" in l:
            return f"Target: {self.target or 'specify'}"
        if "mode" in l:
            return f"Mode: {self.mode.upper()}"
        if "scan" in l and self.mode == "hunt":
            self.tools_run += 1
            return "Recon started"
        return f"[Spectra] Processed: {inp[:100]}..."
