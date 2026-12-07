from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#161616}
main{width:210mm;max-width:100%;padding:11mm 13mm;font:10.6pt/1.43 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,ol{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt}
header{padding-bottom:2.4mm;border-bottom:.35mm solid #333}.sub{font-size:11.4pt;margin-top:1mm}.print{font-size:9.8pt;margin-top:1.7mm}
section{margin-top:4mm;break-inside:avoid}.strip{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2mm;margin-top:1mm}
.event{display:flex;gap:2mm;align-items:center;border:.26mm solid #444;padding:1.4mm;font-size:9.8pt;min-height:17mm}.event svg{width:10mm;height:11mm;min-width:10mm}
.stories{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}.story{border:.28mm solid #555;padding:2.3mm}.story h2{font-size:12pt;margin-bottom:.65mm}
ol{padding-inline-start:6mm;margin-top:.6mm}li+li{margin-top:1mm}.key{border-top:.32mm dashed #555;padding-top:1.8mm}
.recap{border-inline-start:.4mm solid #555;padding-inline-start:1.9mm;margin-top:3mm}footer{margin-top:2mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
icons=(
 '<path d="M9 26h22l-3-4v-9a8 8 0 0 0-16 0v9zm8 4a3 3 0 0 0 6 0M5 10l-3-3m33 3 3-3"/>',
 '<path d="M10 5H30V25H10zm10 20v12"/>',
 '<path d="M7 19h25v17H7zm4 12 5-7 5 6 4-4 4 5M17 14l4-6 6 4M21 8c-9-3-13 1-14 5"/>',
)
def icon(i):
   return f'<svg viewBox="0 0 40 40" aria-hidden="true"><g stroke="#222" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">{icons[i]}</g></svg>'
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    events=''.join(f'<div class="event">{icon(i)}<p>{escape(z)}</p></div>' for i,z in enumerate(t['events']))
    task=''.join(f'<li>{escape(z)}</li>' for z in t['tasks'])
    ans=''.join(f'<li>{escape(z)}</li>' for z in t['answers'])
    t={k:escape(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l;direction='rtl' if l=='ar' else 'ltr'
    html=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['sequence']}</h2><div class="strip">{events}</div></section>
<section class="stories"><article class="story"><h2>{t['one']}</h2><p>{t['text_one']}</p></article><article class="story"><h2>{t['two']}</h2><p>{t['text_two']}</p></article></section>
<section><h2>{t['try']}</h2><ol>{task}</ol></section>
<section class="key"><h2>{t['key']}</h2><ol>{ans}</ol></section>
<p class="recap">{t['recap']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(html,encoding='utf-8')
