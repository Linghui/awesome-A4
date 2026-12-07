from pathlib import Path
from html import escape
from collections import Counter
import json
D=Path(__file__).resolve().parent
R=range(4)
BOARD={(x,y) for x in R for y in R}
OMIT=({(0,0),(3,3)},{(0,0),(3,0)})
TILES=[((1,0),(2,0))]+[((x,y),(x+1,y)) for y in range(1,4) for x in (0,2)]
shade=lambda p:sum(p)%2
counts=lambda g:Counter(map(shade,g))
assert [counts(BOARD-m) for m in OMIT]==[{0:6,1:8},{0:7,1:7}]
dist=lambda p,q:sum(abs(a-b) for a,b in zip(p,q))
assert all(shade(a)!=shade(b) for a in BOARD for b in BOARD if dist(a,b)==1)
assert len(TILES)==7 and all(dist(p,q)==1 for p,q in TILES)
assert Counter(p for tile in TILES for p in tile)==Counter(BOARD-OMIT[1])
def art(i,key):
    s=14; off=15
    cell=''
    for y in R:
        for x in R:
            u,v=off+x*s,off+y*s
            omitted=(x,y) in OMIT[i]
            fill='#fff' if omitted or not shade((x,y)) else '#c5c5c5'
            cell+=f'<rect x="{u}" y="{v}" width="{s}" height="{s}" fill="{fill}" stroke="#555" stroke-width=".55"/>'
            if omitted:
                cell+=f'<path d="M{u+3} {v+3}l8 8m0 -8l-8 8" stroke="#222" stroke-width="1.3"/>'
    labels=''.join(f'<text x="{off+7+n*s}" y="11">{a}</text><text x="9" y="{off+9+n*s}">{n+1}</text>' for n,a in enumerate('ABCD'))
    outlines=''
    if key and i==1:
        for (x,y),(x2,_) in TILES:
            u,v=off+x*s+.9,off+y*s+.9
            outlines+=f'<rect x="{u}" y="{v}" width="{(x2-x+1)*s-1.8}" height="{s-1.8}" rx="1.7" fill="none" stroke="#111" stroke-width="1.55"/>'
    return f'<svg viewBox="0 0 80 74" aria-hidden="true">{cell}{labels}{outlines}</svg>'
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#222;background:#fff;font:11pt/1.42 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:12mm}h1,h2,p,figure{margin:0}h1{font-size:23pt;line-height:1.22}.lead{font-size:12pt;margin-top:1.5mm}.print{font-size:9pt;margin-top:1.2mm}.guide{padding:2.5mm 0;border-block:1px solid #777;margin:3mm 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm}.diagram{text-align:center;border:1px solid #888;padding:2mm .8mm}.diagram svg{width:min(100%,62mm);display:block;margin:auto;direction:ltr}.diagram figcaption{font:700 12pt Arial,sans-serif}text{fill:#222;font:700 6px Arial,sans-serif;text-anchor:middle}.ask{margin-top:2.6mm;padding:2mm;border:1px solid #888}.pair{margin:1.5mm 0 2.7mm}.answer{border:1px dashed #555;padding:2.1mm 2.5mm}.answer h2{font-size:12pt;margin-bottom:1.6mm}.answer .diagram{border:0;padding:0}.answer svg{width:36mm}.status{margin:.9mm auto 0;font-size:9.5pt;max-width:75mm}.answer .why{font-size:10pt;margin-top:2mm}footer{margin-top:2mm;font-size:8pt}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    dr='rtl' if l=='ar' else 'ltr'
    e=lambda k:escape(t[k])
    def figs(key):
        out=[]
        for i,label in enumerate('AB'):
            status=f'<p class="status">{e(label.lower())}</p>' if key else ''
            out.append(f'<figure class="diagram"><figcaption><bdi dir="ltr">{label}</bdi></figcaption>{art(i,key)}{status}</figure>')
        return ''.join(out)
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="guide">{e('setup')}</p><div class="grid">{figs(False)}</div>
<p class="ask">{e('ask')}</p><p class="pair">{e('pair')}</p>
<section class="answer"><h2>{e('key')}</h2><div class="grid">{figs(True)}</div><p class="why">{e('why')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
