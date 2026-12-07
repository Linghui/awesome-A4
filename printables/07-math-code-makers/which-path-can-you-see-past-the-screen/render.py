"""Render seven localized A4 top-view visibility puzzles."""
from pathlib import Path
from html import escape
from fractions import Fraction
import json,re
ROOT=Path(__file__).resolve().parent
VIEWS={'A':(1,1),'B':(1,4)}
TARGETS={'P':(7,4),'Q':(7,0)}
WALL=(4,1,3)
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.5pt/1.42 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #222;padding-block:2.8mm;margin-bottom:2.8mm}
h1{font-size:22pt;line-height:1.24}
header p{margin-top:1mm}
.legend{border-inline-start:.8mm solid #333;margin:1.6mm 0;padding:1mm 2mm}
.pair{direction:ltr;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5mm;margin:2.8mm 0}
figure{border:1px solid #777;padding:1.1mm 2mm;text-align:center}
figure svg{display:block;width:100%;height:auto;margin:auto}
figcaption{font-size:11pt;font-weight:500}
section{border-top:1px solid #888;margin-top:2.7mm;padding-top:1.3mm}
h2{font-size:13pt;margin-bottom:.4mm}
section p+p{margin-top:.6mm}
.answers{border-top:1px dashed #666}
.reset{margin-top:2mm}
.note{background:#eee;padding:.8mm 2mm;margin-top:1.7mm}
footer{border-top:1px solid #777;margin-top:2.6mm;padding-top:1.4mm;font-size:8.8pt}
@media screen and (max-width:530px){main{padding:2mm}figure{padding:.7mm}.pair{gap:1.6mm}figcaption{font-size:8pt}}
"""

def intersects(v,t):
    x,y=v;a,b=t;s,lo,hi=WALL
    if not x<s<a: return False
    return lo<=y+(b-y)*Fraction(s-x,a-x)<=hi
def pos(x,y):
    return 15+13*x,94-18*y
def picture(view):
    x,y=VIEWS[view];ox,oy=pos(x,y);s,lo,hi=WALL;wx,wlo=pos(s,lo);_,whi=pos(s,hi)
    rays=[]
    for t,(a,b) in TARGETS.items():
        px,py=pos(a,b)
        dash=' stroke-dasharray="2 1.65"' if t=='Q' else ''
        rays.append(f'<path d="M{ox} {oy}L{px} {py}" data-target="{t}" stroke="#242424" stroke-width=".77"{dash}/>')
    px,py=pos(*TARGETS['P']);qx,qy=pos(*TARGETS['Q'])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 127 110" aria-hidden="true" data-view="{view}">'
            +''.join(rays)
            +f'<path d="M{wx} {wlo}V{whi}" data-screen="1" stroke="#141414" stroke-width="3.4"/>'
            +f'<circle cx="{ox}" cy="{oy}" r="2.65" fill="#171717"/>'
            +f'<rect x="{px-3}" y="{py-3}" width="6" height="6" fill="white" stroke="#171717" stroke-width=".9"/>'
            +f'<circle cx="{qx}" cy="{qy}" r="3.05" fill="white" stroke="#171717" stroke-width=".9"/>'
            +f'<g font-size="5.6" fill="#161616"><text x="{ox-13}" y="{oy+1.7:g}">{view}</text>'
            +f'<text x="{px+9}" y="{py+1.7:g}">P</text><text x="{qx+9}" y="{qy+1.7:g}">Q</text></g></svg>')

def page(t,l):
    v=lambda k:re.sub(r'(?<![A-Za-z0-9])([ABPQ])(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',escape(t[k],quote=True))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    figs=''.join(f'<figure>{picture(k)}<figcaption dir="{"rtl" if l=="ar" else "ltr"}">{v(k.lower()+"p")}</figcaption></figure>' for k in VIEWS)
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main><header><h1>{v('title')}</h1><p>{v('summary')}</p></header>
<p>{v('model')}</p><p class="legend">{v('legend')}</p><p>{v('trace')}</p><div class="pair">{figs}</div>
<section><h2>{v('questions')}</h2><p>{v('q1')}</p><p>{v('q2')}</p></section>
<section class="answers"><h2>{v('answers')}</h2><p>{v('a1')}</p><p>{v('a2')}</p></section>
<p class="reset">{v('reset')}</p><p class="note">{v('caution')}</p><footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
