from typing import Dict, Any
from abc import ABC, abstractmethod

class Plugin(ABC):
    name = "base"
    desc = "Base plugin"
    ver = "1.0.0"
    
    @abstractmethod
    def execute(self, *args, **kwargs) -> Any:
        pass
    
    def info(self) -> Dict:
        return {"name": self.name, "desc": self.desc, "ver": self.ver}

class PluginManager:
    def __init__(self):
        self.plugins: Dict[str, Plugin] = {}
    
    def register(self, p: Plugin):
        self.plugins[p.name] = p
    
    def execute(self, name: str, *args, **kwargs) -> Any:
        if name in self.plugins:
            return self.plugins[name].execute(*args, **kwargs)
        return {"error": f"Plugin '{name}' not found"}
    
    def list(self) -> list:
        return [p.info() for p in self.plugins.values()]

plugin_manager = PluginManager()
