import json,re
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
template=(root/'template.html').read_text(encoding='utf-8')
for f in sorted((root/'translations').glob('*.json')):
    lang=f.stem
    labels=json.loads(f.read_text(encoding='utf-8'))
    labels.update(lang=lang,dir='rtl' if lang=='ar' else 'ltr')
    page=re.sub(r'{{([a-z0-9]+)}}',lambda m:escape(labels[m[1]]),template)
    dest=root/'editions'/lang/'source.html'
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(page,encoding='utf-8')
