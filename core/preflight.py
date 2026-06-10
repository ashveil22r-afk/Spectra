import socket
import urllib.request
from typing import List, Dict

class PreFlightRecon:
    def __init__(self, target: str):
        self.target = target
        self.results = []
    
    def run(self) -> List[Dict]:
        self.results = []
        self.results.append(self._http())
        self.results.append(self._ports())
        return self.results
    
    def _http(self) -> Dict:
        try:
            url = f"https://{self.target}" if not self.target.startswith("http") else self.target
            req = urllib.request.Request(url, headers={"User-Agent": "Spectra"})
            with urllib.request.urlopen(req, timeout=5) as r:
                return {"type": "http", "status": "ok", "details": f"HTTP {r.status}"}
        except Exception as e:
            return {"type": "http", "status": "err", "details": str(e)}
    
    def _ports(self) -> Dict:
        ports = [80, 443, 22, 8080]
        open_p = []
        host = self.target.replace("https://", "").replace("http://", "").split("/")[0]
        for p in ports:
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(1)
                if s.connect_ex((host, p)) == 0:
                    open_p.append(p)
                s.close()
            except:
                pass
        return {"type": "ports", "status": "ok", "details": f"Open: {open_p}"}
