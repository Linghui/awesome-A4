#!/usr/bin/env python3
"""Render each language from the same print geometry; do not mirror the paper."""
import html
import json
import re
from pathlib import Path

here = Path(__file__).resolve().parent
source = (here / "template.html").read_text(encoding="utf-8")
for path in sorted((here / "translations").glob("*.json")):
    language = path.stem
    labels = json.loads(path.read_text(encoding="utf-8"))
    if language == "ar":
        labels.update(direction="rtl")
    else:
        labels.update(direction="ltr")
    labels.update(lang=language)
    output = re.sub(r"@@(\w+)@@", lambda m: html.escape(labels[m[1]]), source)
    edition = here / "editions" / language
    edition.mkdir(parents=True, exist_ok=True)
    (edition / "source.html").write_text(output, encoding="utf-8")

    # Keep the legacy HTML URL synchronized with the English edition.
    if language == "en":
        (here / "source.html").write_text(output, encoding="utf-8")
