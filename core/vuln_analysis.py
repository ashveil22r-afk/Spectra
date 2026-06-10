from typing import Dict, List

class VulnerabilityAnalyzer:
    def __init__(self):
        self.p = {
            "idor": ["user", "account", "id="],
            "sqli": ["'", "union"],
            "xss": ["<script>"],
            "auth": ["admin", "1=1"],
            "logic": ["price", "discount"]
        }
    
    def analyze(self, findings: List[Dict]) -> List[Dict]:
        vulns = []
        for f in findings:
            t = str(f).lower()
            for v, pats in self.p.items():
                if any(p in t for p in pats):
                    vulns.append({
                        "type": v.upper(),
                        "conf": "medium",
                        "ev": f,
                        "rec": f"Check {v}"
                    })
                    break
        return vulns
