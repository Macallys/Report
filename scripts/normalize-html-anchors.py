#!/usr/bin/env python3
"""Convert HTML <a href="url">label</a> to show the full URL as link text."""

from __future__ import annotations

import re
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "docs" / "informe.md"

ANCHOR_RE = re.compile(
    r'<a\s+href="(https?://[^"]+)"[^>]*>(.*?)</a>',
    re.IGNORECASE | re.DOTALL,
)


def main() -> None:
    text = PATH.read_text(encoding="utf-8")

    def repl(m: re.Match[str]) -> str:
        url = m.group(1)
        return f'<a href="{url}">{url}</a>'

    text2, n = ANCHOR_RE.subn(repl, text)
    PATH.write_text(text2, encoding="utf-8")
    print(f"html anchors updated: {n}")


if __name__ == "__main__":
    main()
