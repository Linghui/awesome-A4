from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
icons={
    'sun':'<circle cx="24" cy="24" r="10"/><path d="M24 3v5m0 32v5M3 24h5m32 0h5M9 9l4 4m22 22 4 4M39 9l-4 4M13 35l-4 4"/>',
    'moon':'<path d="M34 7A18 18 0 1 0 41 31 17 17 0 0 1 34 7Z"/>',
    'leaf':'<path d="M8 36C4 14 21 8 38 6c-1 11-5 32-24 31l-6-1Zm0 7L30 16m-12 18V24m6 4 9-2"/>',
    'drop':'<path d="M24 4C20 13 10 23 10 30a14 14 0 1 0 28 0C38 23 28 13 24 4Zm-8 26a8 8 0 0 0 8 8"/>',
    'shell':'<path d="M21 42v-5C9 38 3 32 5 25c-2-6 2-11 8-11 1-6 7-8 11-5 4-3 10-1 11 5 6 0 10 5 8 11 2 7-4 13-16 12v5Zm3-8V11m-4 24-7-19m15 19 7-19M17 36 7 26m24 10 10-10"/>',
    'mountain':'<path d="M3 39 17 21l5 6L32 9l13 30H3Zm23-19 4 3 3-5 4 3"/>'
}
order=('leaf','sun','moon','drop','shell','mountain','mountain','shell','drop','moon','sun','leaf')
assert all(order.count(x)==2 for x in icons)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#161616}main{width:210mm;max-width:100%;padding:12mm 15mm;font:10.55pt/1.39 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,p,ol{margin:0}h1{font-size:24pt;line-height:1.15}.sub{font-size:11.5pt;margin-top:1.2mm}.print{padding:1.4mm 0 2mm;border-bottom:.3mm solid #333;margin-top:1.6mm}
ol{padding-inline-start:5mm;margin-top:2mm}li+li{margin-top:1.15mm}.example{margin-top:2.4mm;border-inline-start:.44mm solid #3f3f3f;padding-inline-start:2mm}
.deck{display:grid;grid-template-columns:repeat(4,1fr);border-top:.28mm dashed #333;border-inline-start:.28mm dashed #333;margin-top:3.2mm;direction:ltr}
.card{height:41mm;border-inline-end:.28mm dashed #333;border-bottom:.28mm dashed #333;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1.2mm}
.card svg{width:24mm;height:24mm;display:block}.name{font-size:11pt;font-weight:650}
footer{margin-top:1.5mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] .name{font-weight:400}html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;j=json.loads(f.read_text());t={k:escape(s) for k,s in j.items() if k!='names'};lang='pt-BR' if l=='pt' else l
    context='rtl' if l=='ar' else 'ltr'; labels=dict(zip(icons,j['names']))
    deck=''.join(f'<div class="card" data-symbol="{name}"><svg viewBox="0 0 48 48" aria-hidden="true"><g fill="none" stroke="#161616" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{icons[name]}</g></svg><bdi class="name">{escape(labels[name])}</bdi></div>' for name in order)
    page=f"""<!doctype html><html lang="{lang}" dir="{context}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p></header>
<p class="print">{t['instructions']}</p><ol><li>{t['bank']}</li><li>{t['ask']}</li><li>{t['switch']}</li></ol><p class="example">{t['example']}</p>
<div class="deck">{deck}</div><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
