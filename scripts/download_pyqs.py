#!/usr/bin/env python3
"""Download official GATE DA question papers and answer keys."""
from hashlib import sha256
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data" / "previous-year-papers"
FILES = {
    "GATE_DA_2024_Paper.pdf": "https://gate2027.iitm.ac.in/static/doc/download/2024/DA24S1.pdf",
    "GATE_DA_2024_Final_Answer_Key.pdf": "https://gate2027.iitm.ac.in/static/doc/download/2024/DAFinalAnswerKey.pdf",
    "GATE_DA_2025_Paper.pdf": "https://gate2027.iitm.ac.in/static/doc/download/2025/DA2025.pdf",
    "GATE_DA_2025_Final_Answer_Key.pdf": "https://gate2027.iitm.ac.in/static/doc/download/2025_Key/DA_Keys.pdf",
    "GATE_DA_2026_Paper.pdf": "https://gate2027.iitm.ac.in/static/doc/download/2026/QPs/DA.pdf",
    "GATE_DA_2026_Final_Answer_Key.pdf": "https://gate2027.iitm.ac.in/static/doc/download/2026/Keys/DA_Keys.pdf",
}

def main():
    DEST.mkdir(parents=True, exist_ok=True)
    hashes = []
    for name, url in FILES.items():
        target = DEST / name
        if target.exists() and target.stat().st_size > 1000:
            data = target.read_bytes()
            if data.startswith(b"%PDF"):
                print(f"Already present: {name}")
                hashes.append(f"{sha256(data).hexdigest()}  {name}")
                continue
        print(f"Downloading {name}")
        request = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; GATE-DA-study/1.0)"})
        try:
            with urlopen(request, timeout=60) as response:
                data = response.read()
            if not data.startswith(b"%PDF") or len(data) < 1000:
                raise ValueError("Response is not a valid-looking PDF; verify the official URL.")
            target.write_bytes(data)
            digest = sha256(data).hexdigest()
            hashes.append(f"{digest}  {name}")
            print(f"Saved {target} ({len(data):,} bytes)")
        except Exception as exc:
            print(f"FAILED {name}: {exc}")
    (DEST / "SHA256SUMS.txt").write_text("\n".join(hashes) + "\n", encoding="utf-8")
    print(f"\nManifest written to {DEST / 'SHA256SUMS.txt'}")

if __name__ == "__main__":
    main()