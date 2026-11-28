#!/usr/bin/env python3
"""Normalize all HTTP(S) URLs in informe.md to [url](url) form."""

from __future__ import annotations

import re
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "docs" / "informe.md"


def main() -> None:
    text = PATH.read_text(encoding="utf-8")
    original = text

    # 1) Markdown links with http(s): [label](url) -> [url](url)
    # Skip images ![alt](url)
    link_re = re.compile(r"(?<!!)\[([^\]]*)\]\((https?://[^)\s]+)\)")

    def repl_link(m: re.Match[str]) -> str:
        label, url = m.group(1), m.group(2)
        if label == url:
            return m.group(0)
        return f"[{url}]({url})"

    text, n1 = link_re.subn(repl_link, text)

    # 2) Protect existing markdown links/images, then wrap bare URLs
    protected: list[str] = []

    def protect(m: re.Match[str]) -> str:
        protected.append(m.group(0))
        return f"__PROTECT_{len(protected) - 1}__"

    text = re.sub(r"!\[[^\]]*\]\([^)]+\)|\[[^\]]*\]\([^)]+\)", protect, text)

    bare_re = re.compile(r"(?<![\"'=(])(https?://[^\s<>)\]\"']+)")

    def wrap_bare(m: re.Match[str]) -> str:
        url = m.group(1)
        trail = ""
        while url and url[-1] in ".,;:!?":
            trail = url[-1] + trail
            url = url[:-1]
        if not url:
            return m.group(0)
        return f"[{url}]({url}){trail}"

    text, n2 = bare_re.subn(wrap_bare, text)

    for i, chunk in enumerate(protected):
        text = text.replace(f"__PROTECT_{i}__", chunk)

    PATH.write_text(text, encoding="utf-8")
    print(f"labeled->full: {n1}")
    print(f"bare wrapped: {n2}")
    print(f"changed: {text != original}")
    print(f"chars before={len(original)} after={len(text)}")


if __name__ == "__main__":
    main()
