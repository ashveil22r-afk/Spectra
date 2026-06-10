#!/usr/bin/env python3
"""
SPECTRA v2.0.0
"""

import os
import sys
from dotenv import load_dotenv

load_dotenv()

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "configure":
        from config.wizard import run_config_wizard
        run_config_wizard()
        return
    
    print("\nSPECTRA v2.0.0\n")
    
    has_key = any([os.getenv("GEMINI_API_KEY"), os.getenv("OPENAI_API_KEY"), os.getenv("ANTHROPIC_API_KEY")])
    
    if not has_key:
        print("[!] Run: python spectra.py configure\n")
        sys.exit(1)
    
    print("[+] Launching TUI...\n")
    
    try:
        from ui.tui import SpectraTUI
        SpectraTUI().run()
    except KeyboardInterrupt:
        print("\n[*] Ended.")
    except Exception as e:
        print(f"[!] {e}")

if __name__ == "__main__":
    main()
