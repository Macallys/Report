#!/usr/bin/env python3
import re
from pathlib import Path

text = Path("docs/informe.md").read_text(encoding="utf-8")
protected: list[str] = []

def protect(m: re.Match[str]) -> str:
    protected.append(m.group(0))
    return f"P{len(protected)-1}"

t2 = re.sub(r"!\[[^\]]*\]\([^)]+\)|\[[^\]]*\]\([^)]+\)", protect, text)
for m in re.finditer(r"https?://[^\s<>)\]\"']+", t2):
    start = max(0, m.start() - 80)
    end = min(len(t2), m.end() + 40)
    print("---")
    print(repr(t2[start:end]))
