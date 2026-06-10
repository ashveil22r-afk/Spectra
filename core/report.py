from datetime import datetime as dt
from pathlib import Path

class ReportGenerator:
    def __init__(self, agent):
        self.agent = agent
        self.dir = Path("reports")
        self.dir.mkdir(exist_ok=True)
    
    def generate(self, target="") -> str:
        ts = dt.now().strftime("%Y%m%d_%H%M%S")
        fn = f"report_{target.replace('.', '_') if target else 'unk'}_{ts}.md"
        fp = self.dir / fn
        with open(fp, "w") as f:
            f.write(self._build(target))
        return str(fp)
    
    def _build(self, target: str) -> str:
        lines = []
        lines.append("# SPECTRA Report")
        lines.append(f"**ID:** {dt.now().strftime('%Y%m%d_%H%M%S')}")
        lines.append(f"**Target:** {target or 'N/A'}")
        lines.append(f"**Mode:** {self.agent.mode.upper()}")
        lines.append(f"**Tools:** {self.agent.tools_run}")
        lines.append(f"**Findings:** {len(self.agent.findings)}")
        
        if self.agent.findings:
            lines.append("\n## Findings")
            for i, f in enumerate(self.agent.findings, 1):
                lines.append(f"\n{i}. {f.get('type', 'Unknown')}")
                lines.append(f"   - Conf: {f.get('conf', 'med')}")
                lines.append(f"   - Rec: {f.get('rec', 'Review')}")
        
        lines.append("\n## Recommendations")
        lines.append("1. Verify manually")
        lines.append("2. Implement controls")
        lines.append("3. Regular testing")
        
        lines.append("\n---\n*Spectra v2.0.0*")
        return "\n".join(lines)
