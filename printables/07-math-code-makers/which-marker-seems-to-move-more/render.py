"""Render seven localized, self-contained A4 worksheets."""
from html import escape
from fractions import Fraction
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parent
VIEW={'a':-2,'b':2}
DEPTH={'circle':2,'square':4}
SCREEN=6
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.5pt/1.42 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #252525;padding-block:3mm;margin-bottom:3mm}
h1{font-size:22pt;line-height:1.23}
header p{margin-top:1mm}
.trace{margin-top:1.4mm}
.legend{display:flex;gap:3mm 8mm;flex-wrap:wrap;margin:3mm 0 1.5mm}
.legend span{display:inline-flex;align-items:center;gap:1.5mm}
.legend .shape{width:3mm;height:3mm;display:inline-block;border:.45mm solid #222}
.legend .circle{border-radius:100%}
.kicker{text-align:center;font-size:9pt;margin-bottom:.7mm}
.views{direction:ltr;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5mm}
.views figure{border:1px solid #777;text-align:center;padding:1.5mm 2mm}
.views svg{display:block;width:100%;height:auto}
.views figcaption{font-size:10pt;margin-top:1mm}
section{border-top:1px solid #777;margin-top:3mm;padding-top:1.5mm}
h2{font-size:13pt;margin:0 0 .5mm}
section p+p{margin-top:.8mm}
.key{border-top:1px dashed #777}
footer{border-top:1px solid #777;margin-top:3mm;padding-top:1.5mm;font-size:8.9pt}
@media screen and (max-width:530px){main{padding:2mm}.views figure{padding:.5mm}.views figcaption{font-size:8pt}}
"""
def project(observer,z):
    return observer*(1-Fraction(SCREEN,z))
def at(x,y):
    return 60+10*x,73-10*y
def shape(kind,x,y,s=1):
    if kind=='circle':
        return f'<circle cx="{x}" cy="{y}" r="{2.9*s:g}" fill="white" stroke="#161616" stroke-width=".83"/>'
    h=2.65*s
    return f'<rect x="{x-h:g}" y="{y-h:g}" width="{h*2:g}" height="{h*2:g}" fill="white" stroke="#161616" stroke-width=".83"/>'
def diagram(k):
    x=VIEW[k]
    ox,oy=at(x,0)
    labels=[]
    rays=[]
    endpoints=[]
    markers=[]
    for unit in range(-4,5):
        a,b=at(unit,SCREEN)
        unitlabel=str(unit) if unit==0 else ('+' if unit>0 else '−')+str(abs(unit))
        labels.append(f'<path d="M{a} {b-2.5:g}v5" stroke="#555" stroke-width=".52"/>'
                      f'<text x="{a}" y="{b-6}" fill="#222" stroke="none" text-anchor="middle" direction="ltr" font-size="4.6">{unitlabel}</text>')
    for kind,z in DEPTH.items():
        xu=project(x,z)
        assert xu.denominator==1
        px,py=at(int(xu),SCREEN);mx,my=at(0,z)
        dash=' stroke-dasharray="1.9 1.6"' if kind=='square' else ''
        rays.append(f'<path d="M{ox} {oy}L{px} {py}" data-ray="{kind}" data-projection="{xu}" stroke="#1c1c1c" stroke-width=".76"{dash}/>')
        endpoints.append(shape(kind,px,py,.69));markers.append(shape(kind,mx,my))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 80" aria-hidden="true" data-view="{k}">'
            '<path d="M15 13H105" stroke="#777" stroke-width=".8"/>'
            +''.join(labels+rays+markers+endpoints)+f'<circle cx="{ox}" cy="{oy}" r="2.9" fill="#151515"/></svg>')

def page(t,l):
    v=lambda k:re.sub(r'(?<![A-Za-z])([AB])(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',escape(t[k],quote=True))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    figs=''.join(f'<figure>{diagram(k)}<figcaption><bdi>{v("view"+k)}</bdi></figcaption></figure>' for k in VIEW)
    qa=lambda a:''.join(f'<p>{v(a+str(i))}</p>' for i in (1,2,3))
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main><header><h1>{v('title')}</h1><p>{v('summary')}</p></header>
<p>{v('setup')}</p><p class="trace">{v('trace')}</p><div class="legend">
<span><i class="shape circle" aria-hidden="true"></i>{v('near')}</span><span><i class="shape" aria-hidden="true"></i>{v('far')}</span>
</div><p class="kicker">{v('background')}</p><div class="views">{figs}</div>
<section><h2>{v('questions')}</h2>{qa('q')}</section><section class="key"><h2>{v('answers')}</h2>{qa('a')}</section>
<footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
