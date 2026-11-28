#!/usr/bin/env python3
import re
from pathlib import Path

text = Path("docs/informe.md").read_text(encoding="utf-8")

left = []
for m in re.finditer(r"(?<!!)\[([^\]]*)\]\((https?://[^)\s]+)\)", text):
    if m.group(1) != m.group(2):
        left.append((m.group(1)[:80], m.group(2)[:100]))

print("remaining labeled != url:", len(left))
for a, b in left[:30]:
    print(" -", a, "=>", b)

protected: list[str] = []

def protect(m: re.Match[str]) -> str:
    protected.append(m.group(0))
    return f"P{len(protected)-1}"

t2 = re.sub(r"!\[[^\]]*\]\([^)]+\)|\[[^\]]*\]\([^)]+\)", protect, text)
bares = re.findall(r"https?://[^\s<>)\]\"']+", t2)
print("bare remaining:", len(bares))
for u in bares[:20]:
    print(" -", u[:120])
