from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;max-width:100%;padding:12mm 16mm;font:10.75pt/1.44 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,ol{margin:0}h1{font-size:23pt;line-height:1.21}h2{font-size:13pt}
header{padding-bottom:2.4mm;border-bottom:.35mm solid #333}.sub{font-size:11.6pt;margin-top:1mm}.print{font-size:9.8pt;margin-top:1.9mm}
section{margin-top:4.4mm;break-inside:avoid}.board{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2.3mm;margin-top:1.4mm}
.card{border:.3mm solid #444;border-radius:1mm;padding:2mm}.card svg{width:34mm;height:25mm;display:block;margin:1.2mm auto;max-width:100%}
.marker{border:.25mm solid #444;display:inline-block;min-inline-size:5.1mm;text-align:center;padding:0 .75mm;font-weight:650}
.card p{border-top:.2mm solid #777;padding-top:1.4mm}
ol{padding-inline-start:6mm;margin-top:1.1mm}li+li{margin-top:1.2mm}
.key{border-top:.31mm dashed #555;padding-top:1.9mm}.recap{border-inline-start:.4mm solid #555;padding-inline-start:2mm;margin-top:2.8mm}
.credit{font-family:'Noto Sans',sans-serif;white-space:nowrap}footer{margin-top:2.1mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
drawings=(
   '<circle cx="49" cy="16" r="7"/><path d="m6 48 20-23 24 23m-8-8 13-12 19 20M6 48h68"/>',
   '<path d="M36 9c-6 20 9 34 23 27a20 20 0 1 1-23-27Zm25 4v12m-6-6h12"/>',
   '<path d="M9 27h62M14 27v17m52-17v17M21 27c4 0 5 11 11 11s7-11 13-11 7 11 13 11M5 49c6-3 12 3 18 0s12 3 18 0 12 3 18 0 12 3 16 1"/>',
)
def icon(i):
    return f'<svg data-card="{i+1}" viewBox="0 0 80 62" aria-hidden="true"><g stroke="#222" stroke-width="2.2" fill="none" stroke-linejoin="round" stroke-linecap="round">{drawings[i]}</g></svg>'
def text(s):
    return escape(s).replace('{Studio A}','<bdi class="credit" dir="ltr">Studio A</bdi>')
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    assert '{Studio A}' in t['cards'][0] and '{Studio A}' in t['answers'][0] and all('{Studio A}' not in s for s in t['cards'][1:])
    cards=''.join(f'<article class="card"><b class="marker">{escape(x)}</b>{icon(i)}<p>{text(z)}</p></article>' for i,(x,z) in enumerate(zip(t['markers'],t['cards'])))
    qs=''.join(f'<li>{text(z)}</li>' for z in t['tasks'])
    a=''.join(f'<li>{text(z)}</li>' for z in t['answers'])
    t={k:text(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l; direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['board']}</h2><div class="board">{cards}</div></section>
<section><h2>{t['try']}</h2><ol>{qs}</ol></section>
<section class="key"><h2>{t['key']}</h2><ol>{a}</ol></section>
<p class="recap">{t['recap']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
