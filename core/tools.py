from typing import Dict, Any
from enum import Enum

class ToolCategory(str, Enum):
    RECON = "recon"
    SCAN = "scan"

class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, Dict] = {}
        self._register()
    
    def _register(self):
        self.register("http_probe", self._http, ToolCategory.RECON, "HTTP probe")
        self.register("subdomain_enum", self._sub, ToolCategory.RECON, "Subdomain enum")
        self.register("param_discovery", self._param, ToolCategory.SCAN, "Param discovery")
    
    def register(self, name, func, cat, desc):
        self.tools[name] = {"func": func, "cat": cat, "desc": desc}
    
    def execute(self, name, **kw):
        if name not in self.tools:
            return {"error": "Tool not found"}
        try:
            return {"success": True, "result": self.tools[name]["func"](**kw)}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _http(self, target=""):
        return f"HTTP probe on {target}"
    
    def _sub(self, target=""):
        return f"Subdomains for {target}"
    
    def _param(self, url=""):
        return f"Params on {url}"
