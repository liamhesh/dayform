#!/usr/bin/env python3
"""Add the Home Screen icon tags (icons/head.html) to index.html, once."""
from pathlib import Path

root = Path(__file__).resolve().parent.parent
page = root / "index.html"
html = page.read_bytes()
if b'id="app-icon"' not in html:
    anchor = b"<title>Dayform</title>\n"
    if html.count(anchor) != 1:
        raise SystemExit("add-icons: expected exactly one <title>Dayform</title> line in index.html")
    # After the title; the theme script follows, and the observer picks up its change.
    page.write_bytes(html.replace(anchor, anchor + (root / "icons/head.html").read_bytes()))
