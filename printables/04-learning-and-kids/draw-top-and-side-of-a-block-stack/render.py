from pathlib import Path
from html import escape
import json

D=Path(__file__).resolve().parent
H=((1,0,2),(2,3,2))  # y=0 front, y=1 rear; x=0..2 remain left-to-right in all editions.
CUBES={(x,y,z) for y,row in enumerate(H) for x,n in enumerate(row) for z in range(n)}
assert len(CUBES)==10 and all(z==0 or (x,y,z-1) in CUBES for x,y,z in CUBES)
TOP=[[any((x,y,z) in CUBES for z in range(4)) for x in range(3)] for y in (1,0)]
FRONT=[[any((x,y,z) in CUBES for y in range(2)) for x in range(3)] for z in (3,2,1,0)]
assert TOP==[[True,True,True],[True,False,True]]
assert FRONT==[[False,False,False],[False,True,False],[True,True,True],[True,True,True]]
assert [(x,y) for x,y,n in ((x,y,n) for y,row in enumerate(H) for x,n in enumerate(row)) if n==3]==[(1,1)]
def xy(x,y,z):return (25+27*x+15*y,102-11*y-22*z)
def poly(pts,fill):
    positions=' '.join(','.join(map(str,xy(*p))) for p in pts)
    return f'<polygon points="{positions}" fill="{fill}"/>'
def stack():
    layers=[]
    for y in (1,0):
        for x,h in enumerate(H[y]):
            # Paint front (y), right (x+1), and top faces from back to front.
            for z in range(h):
                layers.append(poly([(x,y,z),(x+1,y,z),(x+1,y,z+1),(x,y,z+1)],"#fff"))
                layers.append(poly([(x+1,y,z),(x+1,y+1,z),(x+1,y+1,z+1),(x+1,y,z+1)],"#f0f0f0"))
                layers.append(poly([(x,y,z+1),(x+1,y,z+1),(x+1,y+1,z+1),(x,y+1,z+1)],"#fff"))
    for y,row in enumerate(H):
        for x,h in enumerate(row):
            if h:
                a,b=xy(x+.5,y+.5,h)
                layers.append(f'<text x="{a}" y="{b}" stroke="none" fill="#222" dominant-baseline="central" text-anchor="middle" font-size="6">{h}</text>')
    # The arrow follows +y: front to rear, not side to side.
    a,b=xy(1.5,-1.35,0); c,e=xy(1.5,-.34,0)
    layers.append(f'<path d="M{a:.2f} {b:.2f} L{c:.2f} {e:.2f}" stroke-width="2" marker-end="url(#arrow)"/>')
    floor=''.join(poly([(x,y,0),(x+1,y,0),(x+1,y+1,0),(x,y+1,0)],"#fff") for y in (1,0) for x in range(3))
    return f'<svg viewBox="5 9 148 110" role="img"><defs><marker id="arrow" markerWidth="4" markerHeight="4" refX="3.7" refY="2" orient="auto"><path d="M0 0L4 2 0 4Z" fill="#222"/></marker></defs><g stroke="#aaa" stroke-width=".5" stroke-dasharray="2 1">{floor}</g><g stroke="#222" stroke-linejoin="round" font-family="Arial,sans-serif" fill="none" stroke-width=".85">{"".join(layers)}</g></svg>'

def grid(height_map, filled):
    n=len(height_map)
    bits=[]
    for j,row in enumerate(height_map):
        for i,occupied in enumerate(row):
            bits.append(f'<rect x="{i*12+1}" y="{j*12+1}" width="12" height="12" fill="{("#ddd" if occupied and filled else "#fff")}"/>')
            if occupied and filled:
                bits.append(f'<path d="M{i*12+2} {j*12+12} l10 -10 M{i*12+6} {j*12+12} l6 -6 M{i*12+2} {j*12+8} l6 -6" stroke="#777" stroke-width=".46"/>')
    return f'<svg aria-hidden="true" viewBox="0 0 38 {n*12+2}"><g stroke="#444" stroke-width=".45">{"".join(bits)}</g></svg>'

CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#202020;font:11pt/1.35 'Noto Sans','Noto Sans CJK SC',sans-serif}main{width:210mm;height:297mm;padding:10mm 12mm}h1,h2,h3,p{margin:0}h1{font-size:23pt;line-height:1.2}.lead{font-size:12pt;margin-top:1mm}.print{font-size:9pt;margin-top:1mm}.guide{border-block:1px solid;padding:2mm 0;margin:3mm 0;line-height:1.43}.block-picture{width:105mm;margin:0 auto 1.5mm;text-align:center;font-size:9pt}.block-picture svg{display:block;width:100%;height:auto;direction:ltr}.block-picture figcaption{margin-top:-2mm;text-align:center}.views,.answers{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}.view{border:1px solid #999;padding:1.5mm 3mm;text-align:center;display:flex;flex-direction:column;align-items:center}.view h2,.view h3{font-size:12pt;margin:0 0 1mm}.view span{font-size:9pt;display:block}.view svg{width:33mm;direction:ltr}.answer{border:1.2px dashed;padding:2mm 3mm;margin-top:2mm}.answer h2{font-size:11pt;margin-bottom:1mm}.answer .view{border:none;padding:0}.answer .view h3{font-size:9.5pt}.answer svg{width:18mm}.answer .view span{font-size:8pt}.reason,.challenge{font-size:9.5pt;margin-top:1.2mm}footer{font-size:8pt;margin-top:2mm}html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] h3{font-weight:400}html[dir=rtl] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}"""
for p in sorted((D/'translations').glob('*.json')):
    l=p.stem;t=json.loads(p.read_text());o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    e=lambda k: escape(t[k])
    dr='rtl' if l=='ar' else 'ltr'
    def views(answer):
        tag='h3' if answer else 'h2'
        return (f'<div class="view"><{tag}>{e("top")}</{tag}><span>{e("back")}</span>{grid(TOP,answer)}<span>{e("front")}</span></div>'
          f'<div class="view"><{tag}>{e("face")}</{tag}>{grid(FRONT,answer)}</div>')
    (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{dr}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style></head><body><main>
<header><h1>{e('title')}</h1><p class="lead">{e('summary')}</p><p class="print">{e('print')}</p></header>
<p class="guide">{e('guide')}</p>
<figure class="block-picture">{stack()}<figcaption>{e('front')}</figcaption></figure>
<section class="views">{views(False)}</section>
<section class="answer"><h2>{e('key')}</h2><div class="answers">{views(True)}</div><p class="reason">{e('reason')}</p><p class="challenge">{e('challenge')}</p></section>
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>""",encoding='utf-8')
