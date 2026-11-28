#!/usr/bin/env python3
from pathlib import Path

informe = Path("docs/informe.md")
sprint = Path("docs/sprints/sprint-03.md")
outcome = Path("docs/00-student-outcome.md")
chapter = Path("docs/06-capitulo-vi-product-implementation.md")

text = informe.read_text(encoding="utf-8")
sp = sprint.read_text(encoding="utf-8")

idx = sp.find('<a id="s-6-2-3"></a>')
if idx < 0:
    raise SystemExit("sprint-03.md missing s-6-2-3")
body = sp[idx:].replace("../../assets/", "../assets/")

marker = '<a id="s-6-3"></a>'
if marker not in text:
    raise SystemExit("marker 6.3 not found in informe")
if '<a id="s-6-2-3"></a>' in text:
    raise SystemExit("6.2.3 already present in informe")

text = text.replace(marker, body + "\n" + marker, 1)

toc_old = """            - [6.2.2.9. Team Collaboration Insights during Sprint](#s-6-2-2-9)
    - [6.3. Validation Interviews](#s-6-3)"""
toc_new = """            - [6.2.2.9. Team Collaboration Insights during Sprint](#s-6-2-2-9)
        - [6.2.3. Sprint 3](#s-6-2-3)
            - [6.2.3.1. Sprint Planning 3](#s-6-2-3-1)
            - [6.2.3.2. Aspect Leaders and Collaborators](#s-6-2-3-2)
            - [6.2.3.3. Sprint Backlog 3](#s-6-2-3-3)
            - [6.2.3.4. Development Evidence for Sprint Review](#s-6-2-3-4)
            - [6.2.3.5. Testing Suite Evidence for Sprint Review](#s-6-2-3-5)
            - [6.2.3.6. Execution Evidence for Sprint Review](#s-6-2-3-6)
            - [6.2.3.7. Services Documentation Evidence for Sprint Review](#s-6-2-3-7)
            - [6.2.3.8. Software Deployment Evidence for Sprint Review](#s-6-2-3-8)
            - [6.2.3.9. Team Collaboration Insights during Sprint](#s-6-2-3-9)
    - [6.3. Validation Interviews](#s-6-3)"""
if toc_old not in text:
    raise SystemExit("TOC block not found in informe")
text = text.replace(toc_old, toc_new, 1)
informe.write_text(text, encoding="utf-8")
print("informe.md: Sprint 3 template inserted")

# Update student outcome TOC
out = outcome.read_text(encoding="utf-8")
toc_old_out = """            - [6.2.2.9. Team Collaboration Insights during Sprint](informe.md#s-6-2-2-9)
    - [6.3. Validation Interviews](informe.md#s-6-3)"""
toc_new_out = """            - [6.2.2.9. Team Collaboration Insights during Sprint](informe.md#s-6-2-2-9)
        - [6.2.3. Sprint 3](informe.md#s-6-2-3)
            - [6.2.3.1. Sprint Planning 3](informe.md#s-6-2-3-1)
            - [6.2.3.2. Aspect Leaders and Collaborators](informe.md#s-6-2-3-2)
            - [6.2.3.3. Sprint Backlog 3](informe.md#s-6-2-3-3)
            - [6.2.3.4. Development Evidence for Sprint Review](informe.md#s-6-2-3-4)
            - [6.2.3.5. Testing Suite Evidence for Sprint Review](informe.md#s-6-2-3-5)
            - [6.2.3.6. Execution Evidence for Sprint Review](informe.md#s-6-2-3-6)
            - [6.2.3.7. Services Documentation Evidence for Sprint Review](informe.md#s-6-2-3-7)
            - [6.2.3.8. Software Deployment Evidence for Sprint Review](informe.md#s-6-2-3-8)
            - [6.2.3.9. Team Collaboration Insights during Sprint](informe.md#s-6-2-3-9)
    - [6.3. Validation Interviews](informe.md#s-6-3)"""
if toc_old_out in out and '<a id="s-6-2-3"' not in out:
    outcome.write_text(out.replace(toc_old_out, toc_new_out, 1), encoding="utf-8")
    print("00-student-outcome.md: TOC updated")
else:
    print("00-student-outcome.md: skipped (already updated or block missing)")

# Append skeleton pointer in chapter 06 before 6.3 if missing
ch = chapter.read_text(encoding="utf-8")
if '<a id="s-6-2-3"></a>' not in ch:
    ch_marker = '<a id="s-6-3"></a>'
    insert = (
        '<a id="s-6-2-3"></a>\n'
        "### 6.2.3. Sprint 3\n\n"
        "Plantilla del Sprint 3: ver [`docs/sprints/sprint-03.md`](./sprints/sprint-03.md) "
        "y la sección equivalente en `informe.md`.\n\n"
    )
    if ch_marker in ch:
        chapter.write_text(ch.replace(ch_marker, insert + ch_marker, 1), encoding="utf-8")
        print("06-capitulo-vi: pointer to Sprint 3 template added")
    else:
        print("06-capitulo-vi: 6.3 marker not found")
else:
    print("06-capitulo-vi: Sprint 3 already present")
