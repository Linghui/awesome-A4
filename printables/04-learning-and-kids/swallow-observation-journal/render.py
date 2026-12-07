#!/usr/bin/env python3
"""Render local-language A4 observation cards from compact text and native vectors."""
from html import escape
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
LOCALES=('en','zh','fr','es','sw','pt','ar')
STYLE='''@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;color:#111;background:#fff;font:11pt/1.35 'Noto Sans','Noto Sans CJK SC',sans-serif}
[lang=ar] body{font:13pt/1.44 'Noto Naskh Arabic',sans-serif}
main{padding:12mm 13mm}
h1{font-size:23pt;line-height:1.12;margin:1mm 0 2mm}
h2{font-size:12pt;margin:0 0 1mm}
p{margin:1mm 0 2mm}
.kicker,.small,footer{font-size:.85em}
.kicker{font-weight:bold}
.mini{display:grid;grid-template-columns:repeat(3,1fr);gap:2.3mm;margin:3mm 0 4mm}
figure{margin:0;text-align:center;border:.6pt solid #555;padding:1.5mm}
svg{display:block;margin:0 auto;width:38mm;height:28mm}
figcaption{font-size:.87em;font-weight:bold;min-height:6mm}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm;margin:3mm 0 4mm;break-inside:avoid}
article{border:.7pt solid #555;padding:3mm}
.row{display:flex;align-items:baseline;gap:2mm;min-height:7mm;font-size:.89em}
.line{border-block-end:.6pt solid #666;flex:1;min-height:4mm}
.box{height:57mm;border:.65pt solid #555;margin:2mm 0}
.checkbox{display:inline-block;width:3.6mm;height:3.6mm;border:.7pt solid #555;vertical-align:middle;margin-inline-end:1.5mm}
.compare{height:18mm;background:linear-gradient(to bottom,transparent 49%,#666 49%,#666 50%,transparent 50%);border-block-end:.6pt solid #666}
footer{border-block-start:.6pt solid #555;margin-block-start:6mm;padding-block-start:2mm;display:flex;justify-content:space-between;gap:3mm}
'''
# Equal torso, head and wings; only the path from the tail opening to its return changes.
start='M50 9 C54 9 57 13 57 17 L67 23 Q81 16 94 17 Q89 29 62 36 L59 42'
end='L41 42 L38 36 Q11 29 6 17 Q19 16 33 23 L43 17 C43 13 46 9 50 9 Z'
tail={'fork':'L64 59 L50 51 L36 59','round':'L62 52 Q60 60 50 60 Q40 60 38 52','square':'L61 58 L39 58'}
def page(lang,t):
    t={k:escape(v) for k,v in t.items()}
    figs=''.join(f'<figure><svg viewBox="0 0 100 69" aria-hidden="true"><path d="{start} {v} {end}" fill="none" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg><figcaption>{t[k]}</figcaption></figure>' for k,v in tail.items())
    cards=''
    for key in ('first','second'):
        row=lambda k:f'<div class="row"><span>{t[k]}</span><i class="line"></i></div>'
        cards+=f'<article><h2>{t[key]}</h2>{row("date")}{row("where")}<div class="box"></div>{row("motion")}<div class="small"><i class="checkbox"></i>{t["miss"]}</div></article>'
    return f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}"><head><meta charset="utf-8">
<title>{t['title']} | AwesomeA4</title><style>{STYLE}</style></head>
<body><main><div class="kicker"><bdi>AWESOME A4 / CC0</bdi></div><h1>{t['title']}</h1>
<p class="small">{t['instructions']}</p><p>{t['tails']}</p><div class="mini">{figs}</div>
<p>{t['safe']}</p><p>{t['sketch']}</p><div class="grid">{cards}</div>
<strong>{t['compare']}</strong><div class="compare"></div><footer><span>{t['answer']}</span><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>'''
def main():
    data={}
    for lang in LOCALES:
        data[lang]=json.loads((ROOT/'translations'/f'{lang}.json').read_text())
        d=ROOT/'editions'/lang; d.mkdir(parents=True,exist_ok=True)
        (d/'source.html').write_text(page(lang,data[lang]),encoding='utf-8')
    fields=('title','summary','instructions')
    meta=dict(id=ROOT.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',
              print_mode='single-sided',tools_needed=['pencil'],ink_friendly=True,created_at='2026-12-07',
              tags=['birds','observing','nature'],languages=list(LOCALES),
              i18n={lang:{k:t[k] for k in fields} for lang,t in data.items()})
    for lang in ('en','zh'):
        for field in fields:
            meta[f'{field}_{lang}']=data[lang][field]
    (ROOT/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8')
if __name__=='__main__': main()
