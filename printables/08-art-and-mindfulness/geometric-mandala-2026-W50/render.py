import json
from html import escape
from pathlib import Path

root = Path(__file__).resolve().parent
template = (root / 'template.html').read_text(encoding='utf-8')
for f in sorted((root / 'translations').glob('*.json')):
    lang = f.stem
    copy = json.loads(f.read_text(encoding='utf-8'))
    page = template
    for key, value in {**copy, 'lang': lang, 'dir': 'rtl' if lang == 'ar' else 'ltr'}.items():
        page = page.replace('{{'+key+'}}', escape(value))
    dest = root / 'editions' / lang / 'source.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(page, encoding='utf-8')
