#!/usr/bin/env python3
"""Check the seven committed printable source editions before PDF generation."""
import json, re
from pathlib import Path
root=Path(__file__).resolve().parent
meta=json.loads((root/'meta.json').read_text(encoding='utf-8'))
langs={'en','zh','es','fr','sw','pt','ar'}
assert set(meta['languages']) == langs and set(meta['i18n']) == langs, meta['id']
for lang in sorted(langs):
    page=(root/'editions'/lang/'source.html').read_text(encoding='utf-8')
    tag=re.search(r'<html\b[^>]*>',page,flags=re.I)
    assert tag and re.search(r'\blang=["\']'+lang+r'(?:-[^"\']+)?["\']',tag.group(),flags=re.I), (meta['id'],lang)
    if lang=='ar':
        assert re.search(r'\bdir=["\']rtl["\']',tag.group(),flags=re.I), meta['id']
