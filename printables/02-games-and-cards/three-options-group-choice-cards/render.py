"""Create seven printable, single-page vector A4 editions."""
from html import escape as h
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;color:#161616;background:#fff}
main{width:210mm;min-height:297mm;padding:12mm 13mm;font:11pt/1.4 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,h3,p{margin:0}
h1{font-size:26pt;line-height:1.2;margin-bottom:1.2mm}
h2{font-size:13pt;line-height:1.3;margin:0 0 1.5mm}
header{border-bottom:.35mm solid #222;padding-bottom:3.2mm;margin-bottom:3.2mm}
.lead{font-size:12pt;font-weight:650;margin-bottom:1.3mm}
.options,.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3mm}
.option{border:.27mm solid #666;border-radius:1.7mm;padding:1.8mm 2mm;min-height:30mm}
.option h3{font-size:10.8pt;margin:0 0 .5mm}
.option p,.card p,.print{font-size:9.7pt;line-height:1.4}
.option svg{display:block;width:9mm;height:8mm;margin-bottom:.7mm;fill:none;stroke:#222;stroke-width:1.55;stroke-linecap:round;stroke-linejoin:round}
.how{margin:4mm 0 3mm}
ol{margin:0;padding-inline-start:5mm}
li{padding-inline-start:.6mm;margin-bottom:1mm}
.demo{border-block:.29mm solid #555;padding:2mm 0;margin-bottom:4mm}
.demo h2{margin-bottom:.7mm}.demo p{font-size:10.25pt}
.card{height:76mm;border:.35mm solid #333;position:relative;display:grid;grid-template-rows:1fr 1fr}
.card .top,.card .bottom{padding:2.4mm}
.card .top{border-bottom:.31mm dashed #333}
.card strong{display:block;font-size:10pt}
.mark{display:flex;justify-content:space-between;gap:2mm;margin-top:4mm}
.mark bdi{display:grid;place-items:center;min-width:9mm;height:9mm;border:.25mm solid #555;border-radius:4.5mm;font-weight:600}
.fold{position:absolute;inset-inline-start:2.4mm;top:31mm;color:#333;font-size:7.5pt;line-height:1}
.answer{height:10mm;border-bottom:.22mm solid #777;margin-top:1mm}
footer{margin-top:3mm;font-size:8.7pt;border-top:.25mm solid #555;padding-top:1.5mm;display:flex;align-items:baseline;justify-content:space-between;gap:2mm}
footer p{font-size:8.7pt}
[dir=rtl] main{line-height:1.32}
"""
ICONS=[
'M3 3h8v3c5-3 7 5 0 4v4h4c-2-5 5-5 4 0h4V3H3z',
'M5 17 8 11 20 2l3 4-12 9-6 2ZM17 4l3 4',
'M3 3h20v11H11l-5 4v-4H3zM7 7h12m-12 3h9',
]
for f in sorted((ROOT/'translations').glob('*.json')):
    s=json.loads(f.read_text())
    t={k:h(v) for k,v in s.items()}
    code=f.stem
    lang='pt-BR' if code=='pt' else code
    direction='rtl' if code=='ar' else 'ltr'
    labels=('أ','ب','ج') if code=='ar' else ('A','B','C')
    options=''.join(f'<section class="option"><svg viewBox="0 0 26 21" aria-hidden="true"><path d="{icon}"/></svg>'
                    f'<h3><bdi>{label}</bdi> · {t[letter]}</h3><p>{t[letter+"d"]}</p></section>'
                    for icon,letter,label in zip(ICONS,'abc',labels,strict=True))
    marks=''.join(f'<bdi>{label}</bdi>' for label in labels)
    cards=(f'<section class="card"><div class="top"><strong>{t["choice"]}</strong><div class="mark">{marks}</div>'
           f'<span class="fold">{t["fold"]}</span></div><div class="bottom"><strong>{t["reason"]}</strong>'
           '<div class="answer"></div><div class="answer"></div></div></section>')*3
    steps=''.join(f'<li>{t[k]}</li>' for k in ('one','two','three','four'))
    dest=ROOT/'editions'/code
    dest.mkdir(parents=True,exist_ok=True)
    (dest/'source.html').write_text(f"""<!doctype html>
<html lang="{lang}" dir="{direction}"><meta charset="utf-8"><title>{t['title']}</title><style>{CSS}</style>
<body><main><header><h1>{t['title']}</h1><p class="lead">{t['intro']}</p><p>{t['setup']}</p></header>
<div class="options">{options}</div>
<section class="how"><h2>{t['how']}</h2><ol>{steps}</ol></section>
<section class="demo"><h2>{t['example']}</h2><p>{t['sample']}</p></section>
<h2>{t['cards']}</h2><div class="cards">{cards}</div>
<footer><p class="print">{t['print']}</p><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
</main></body></html>
""",encoding='utf-8')
