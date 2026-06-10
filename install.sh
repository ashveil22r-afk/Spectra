#!/usr/bin/env bash
set -e

echo "SPECTRA Installer"
echo "=================="

if ! command -v python3 &> /dev/null; then
    echo "Python 3.10+ required"
    exit 1
fi

echo "[*] Creating venv..."
python3 -m venv venv
source venv/bin/activate

echo "[*] Installing deps..."
pip install --upgrade pip -q
pip install rich textual python-dotenv pyyaml requests tenacity prompt-toolkit openai google-generativeai anthropic -q

echo "[*] Creating command..."
chmod +x spectra
if sudo ln -sf "$(pwd)/spectra" /usr/local/bin/spectra 2>/dev/null; then
    echo "[✓] Global command created"
else
    echo "[!] Use ./spectra"
fi

echo ""
echo "Done!"
echo "Run: spectra configure"
echo "Run: spectra"
