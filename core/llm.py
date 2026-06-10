import os

class LLMClient:
    def __init__(self):
        self.providers = []
        if os.getenv("GEMINI_API_KEY"):
            self.providers.append("gemini")
        if os.getenv("OPENAI_API_KEY"):
            self.providers.append("openai")
        if os.getenv("ANTHROPIC_API_KEY"):
            self.providers.append("anthropic")
    
    def generate(self, prompt: str, system: str = "") -> str:
        if not self.providers:
            return "[Spectra] No LLM configured"
        return f"[LLM] Analysis: {prompt[:100]}..."
