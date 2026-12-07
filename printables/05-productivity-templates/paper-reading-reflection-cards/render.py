#!/usr/bin/env python3
"""Render self-contained A4 reading cards in all complete locales."""
import html
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent
SLUG = "paper-reading-reflection-cards"
LANGS = ("en", "zh", "fr", "es", "sw", "pt", "ar")
ICONS = (
    '<circle cx="8" cy="8" r="4.5"/><path d="m11.5 11.5 5 5"/>',
    '<path d="M4 4h12v12H4zM7 8h6M7 12h4"/>',
    '<path d="M6 7a4 4 0 0 1 8 0c0 3-4 3-4 6"/><circle cx="10" cy="16" r=".5"/>',
    '<path d="M8 6H6a4 4 0 0 0 0 8h2m4-8h2a4 4 0 0 1 0 8h-2m-5-4h6"/>',
)
STYLE = """@page{size:A4;margin:0}
*{box-sizing:border-box}
html{color:#161616;background:#fff}
body{margin:0;padding:12mm;font:11pt/1.28 "Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif}
h1{font-size:22pt;line-height:1.16;margin:0 0 2.2mm}
p{margin:0 0 2mm}
.example{border-inline-start:1pt solid;padding-inline-start:2.5mm;margin-block:2mm}
.print{font-size:9.5pt;margin-block-end:3mm}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border:1pt dashed #555}
article{position:relative;padding:5.3mm;min-height:97mm;break-inside:avoid}
article:nth-child(odd){border-inline-end:1pt dashed #555}
article:nth-child(-n+2){border-block-end:1pt dashed #555}
h2{display:flex;align-items:center;gap:2.5mm;margin:0 0 3mm;font-size:14pt;line-height:1.2}
svg{width:6mm;height:6mm;flex:none}
.prompt{min-height:18mm}
.titleline{font-size:9pt;min-height:15mm;border-block-end:.65pt solid #666;padding-block-start:3mm}
.lines{height:40mm;display:grid;grid-template-rows:repeat(4,1fr)}
.lines i{border-block-end:.65pt solid #666}
footer{display:flex;justify-content:space-between;gap:3mm;margin-block-start:2.5mm;font-size:9pt}
"""
def enc(text):
    return html.escape(text, quote=True)
def page(lang, t):
    cards = []
    for category, icon in enumerate(ICONS, 1):
        cards.append(f"""
<article><h2><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5"
stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icon}</svg>{enc(t[f'c{category}'])}</h2>
<p class="prompt">{enc(t[f'p{category}'])}</p>
<div class="titleline">{enc(t['label'])}</div>
<div class="lines" aria-hidden="true"><i></i><i></i><i></i><i></i></div></article>""")
    return f"""<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
<head><meta charset="utf-8"><title>{enc(t['title'])} · AwesomeA4</title><style>{STYLE}</style></head>
<body><main><header><h1>{enc(t['heading'])}</h1><p>{enc(t['lead'])}</p>
<p class="example">{enc(t['example'])}</p><p class="print">{enc(t['instructions'])}</p></header>
<div class="grid">{''.join(cards)}</div>
<footer><span>{enc(t['cut'])}</span><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>
"""
def main():
    by_lang = {l: json.loads((ROOT / 'translations' / f'{l}.json').read_text('utf-8')) for l in LANGS}
    meta = dict(id=SLUG, category='05-productivity-templates', license='CC0-1.0', pages=1,
                orientation='portrait', print_mode='single-sided', tools_needed=['scissors','pen'],
                ink_friendly=True, created_at='2026-12-07', tags=['reading','reflection','cards'], languages=list(LANGS))
    meta['i18n'] = {l: {k: t[k] for k in ('title','summary','instructions')} for l,t in by_lang.items()}
    for l in ('en','zh'):
        for key, value in meta['i18n'][l].items():
            meta[f'{key}_{l}'] = value
    (ROOT / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1)+'\n', 'utf-8')
    for language, entry in by_lang.items():
        out = ROOT / 'editions' / language / 'source.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(language, entry), 'utf-8')
if __name__ == '__main__':
    main()
