from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
DATA=[
 (10,6,[(1,0),(2,1),(3,1),(1,2),(2,3),(3,4),(4,4),(1,5)]),
 (9,6,[(1,0),(0,1),(1,1),(2,2),(3,2),(0,4),(2,4),(1,5)])
]
def grid(c,r,orig,answer=False,rtl=False,wide=False):
    mirrors={(c-1-x,y) for x,y in orig}
    assert len(set(orig))==len(orig)==len(mirrors) and set(orig).isdisjoint(mirrors)
    assert all(0<=x<c and 0<=y<r for x,y in orig)
    assert set(orig)=={(c-1-x,y) for x,y in mirrors}
    if rtl: orig,mirrors=mirrors,orig
    shapes=[f'<rect x="{x+.09}" y="{y+.09}" width=".82" height=".82" fill="#222"/>' for x,y in sorted(orig)]
    if answer:
        shapes += [f'<rect x="{x+.09}" y="{y+.09}" width=".82" height=".82" fill="#333"/>' for x,y in sorted(mirrors)]
    shapes += [f'<path d="M{x},0v{r}" />' for x in range(c+1)]
    shapes += [f'<path d="M0,{y}h{c}" />' for y in range(r+1)]
    shapes += [f'<path d="M{c/2},0v{r}" stroke="#111" stroke-width=".12" stroke-dasharray=".26 .15"/>']
    return f'<svg class="{"wide" if wide else "small"}" viewBox="-.12 -.12 {c+.24} {r+.24}" role="presentation" xmlns="http://www.w3.org/2000/svg"><g stroke="#777" stroke-width=".045" fill="none">{"".join(shapes)}</g></svg>'
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#161616;font:11pt/1.4 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.55}h1,h2,p{margin:0}header{border-bottom:.4mm solid #222;padding-bottom:2mm;margin-bottom:2mm}h1{font-size:24pt;line-height:1.3}.summary{font-size:13pt}.print{font-size:9pt;margin-top:1mm}h2{font-size:11.5pt;margin:0 0 1mm;line-height:1.45}.pair{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:5mm;margin:4mm 0 3mm}.pair section{min-width:0}.pair h2{min-height:13mm}.small{display:block;margin-inline:auto;width:100%;height:43mm}.wide{display:block;margin:2mm auto 0;width:100%;height:55mm}h2 bdi{font-weight:500}.middle{font-size:9pt;text-align:center}.fold{margin:6mm 0 2.5mm;padding-top:1.5mm;border-top:.35mm dashed #333;text-align:center;font-size:9pt}.key{font-size:9pt}.keygrid{margin-top:2mm}.keygrid .small{height:33mm}.letter{text-align:center;font-size:9pt}footer{font-size:8pt;margin-top:3mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] bdi{font-weight:400}"""
for file in sorted((D/'translations').glob('*.json')):
    lang=file.stem;rtl=lang=='ar'
    t={k:escape(v) for k,v in json.loads(file.read_text()).items()}
    for k in ('a','b'):
        marker,copy=t[k].split(' · ',1)
        t[k]=f'<bdi dir="ltr">{marker}</bdi> · {copy}'
    a,b=(grid(*x,rtl=rtl) for x in DATA)
    ak,bk=(grid(*x,answer=True,rtl=rtl) for x in DATA)
    d=D/'editions'/lang;d.mkdir(parents=True,exist_ok=True)
    (d/'source.html').write_text(f"""<!doctype html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="summary">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<p>{t['play']}</p><div class="pair"><section><h2>{t['a']}</h2>{a}</section><section><h2>{t['b']}</h2>{b}<p class="middle">{t['middle']}</p></section></div>
<section><h2>{t['design']}</h2><p>{t['pass']}</p>{grid(23,7,[],wide=True)}</section>
<p class="fold">{t['fold']}</p><section><h2 class="key">{t['key']}</h2><div class="pair keygrid"><section><p class="letter"><bdi dir="ltr">A</bdi></p>{ak}</section><section><p class="letter"><bdi dir="ltr">B</bdi></p>{bk}</section></div></section>
<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
