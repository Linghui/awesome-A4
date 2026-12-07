from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#161616}
main{width:210mm;max-width:100%;padding:11mm 15mm;font:10.7pt/1.44 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
p,h1,h2,ol,figure{margin:0}h1{font-size:23pt;line-height:1.21}h2{font-size:13pt}
header{padding-bottom:2.6mm;border-bottom:.35mm solid #333}.sub{font-size:11.4pt;margin-top:1mm}.print{font-size:9.8pt;margin-top:1.7mm}
section{margin-top:4mm;break-inside:avoid}.tiles{display:flex;justify-content:center;gap:15mm;align-items:start;margin:2mm 0}
figure{text-align:center;min-width:39mm}.tiles svg{width:24mm;height:24mm;display:block;margin:auto}figcaption{margin-top:.6mm;font-weight:650}
ol{padding-inline-start:6mm;margin-top:1mm}li+li{margin-top:1.5mm}.key{border-top:.31mm dashed #555;padding-top:1.8mm}footer{margin-top:2.1mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] figcaption{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
# The same SVG geometry and the same explicit fill are used in every tile.
fill='#e0e0e0'
ink='#222222'
clues={
    'read':'<path d="M36 26c-7-5-15-6-23-4v28c8-2 16-1 23 4 7-5 15-6 23-4V22c-8-2-16-1-23 4zm0 0v28M20 30c4 0 7 1 11 3m-11 5c4 0 7 1 11 3m21-11c-4 0-7 1-11 3m11 5c-4 0-7 1-11 3"/>',
    'draw':'<path d="M20 53l5-14L50 14l8 8-25 25zm5-14 8 8m-12 2 3 3m20-32 8 8"/>',
}
def tile(key):
    symbol=f'<g fill="none" stroke="{ink}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">{clues[key]}</g>' if key else ''
    return f'<svg viewBox="0 0 72 72" aria-hidden="true"><rect width="72" height="72" fill="{fill}"/>{symbol}</svg>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    before='<div class="tiles">'+f'<figure>{tile(None)}</figure>'*2+'</div>'
    after='<div class="tiles">'+''.join(f'<figure>{tile(key)}<figcaption>{escape(z)}</figcaption></figure>' for key,z in zip(clues,t['labels']))+'</div>'
    tasks=''.join(f'<li>{escape(z)}</li>' for z in t['tasks'])
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l; direction='rtl' if l=='ar' else 'ltr'
    html=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['before']}</h2>{before}<p>{t['before_text']}</p></section>
<section><h2>{t['after']}</h2>{after}<p>{t['after_text']}</p></section>
<section><h2>{t['try']}</h2><ol>{tasks}</ol></section>
<section class="key"><h2>{t['key']}</h2><p>{t['answer']}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(html,encoding='utf-8')
