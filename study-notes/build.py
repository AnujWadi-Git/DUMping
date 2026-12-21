#!/usr/bin/env python3
"""Assemble index.html from template.html and the markdown files in notes/.

Each note becomes a <script type="text/plain" id="note-<id>"> block that the page renders with marked.
Run:  python3 build.py
"""
from pathlib import Path

root = Path(__file__).parent
template = (root / "template.html").read_text(encoding="utf-8")

blocks = []
for md in sorted((root / "notes").glob("*.md")):
    stem = md.stem                       # day-01 -> day-1, dsa -> dsa
    if stem.startswith("day-"):
        note_id = "day-" + str(int(stem.split("-")[1]))
    else:
        note_id = stem
    text = md.read_text(encoding="utf-8")
    assert "</script" not in text.lower(), f"{md.name} contains a script terminator"
    blocks.append(f'<script type="text/plain" id="note-{note_id}">\n{text}\n</script>')

out = template.replace("<!--NOTES-->", "\n".join(blocks))
(root / "index.html").write_text(out, encoding="utf-8")
print(f"wrote index.html with {len(blocks)} notes, {len(out)//1024} KB")
