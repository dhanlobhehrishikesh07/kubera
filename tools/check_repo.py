#!/usr/bin/env python3
"""Fail on broken links between files, or on tracked secret or market data files."""
import fnmatch, re, subprocess, sys, urllib.parse
from pathlib import Path

root = Path(__file__).resolve().parent.parent
tracked = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout.decode().split("\0")
secrets = [".env", ".env.*", "*.pem", "*.key", "*serviceaccount*.json", "client_secret*.json"]
data_dirs = ("DATA/raw/", "DATA/clean/", "DATA/frozen/", "DATA/logs/")
errors = []
for name in filter(None, tracked):
    base = name.rsplit("/", 1)[-1].lower()
    if base != ".env.example" and any(fnmatch.fnmatch(base, p) for p in secrets):
        errors.append(f"{name}: secret file must not be uploaded")
    if name.startswith(data_dirs) and base != ".gitkeep":
        errors.append(f"{name}: market data must not be uploaded")
    path = root / name
    if not path.is_file():
        continue
    text = path.read_text(encoding="utf-8", errors="ignore")
    if re.search(r"-----BEGIN [A-Z ]*PRIVATE KEY-----\r?\n", text):
        errors.append(f"{name}: contains a private key")
    if name.endswith(".md"):
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)
        for link in re.findall(r"\]\(([^)\s]+)\)", text):
            if link.startswith(("http:", "https:", "mailto:", "#")):
                continue
            if not (path.parent / urllib.parse.unquote(link.split("#")[0])).exists():
                errors.append(f"{name}: broken link {link}")
for e in errors:
    print("ERROR:", e)
print("repo check:", "FAILED" if errors else "OK")
sys.exit(1 if errors else 0)
