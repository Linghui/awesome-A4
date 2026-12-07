"""Generate seven reusable A4 paper-fold guides."""
from html import escape
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parent
STATES=(('R','U'),('L','U'),('L','D'),('R','D'),('R','U'))
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.35pt/1.36 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #222;padding-block:2.7mm;margin-bottom:2.5mm}
h1{font-size:22pt;line-height:1.24}
header p{margin-top:.8mm}
.intro p+p{margin-top:.55mm}
.plans{direction:ltr;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2mm 3mm;margin:2.5mm 0 1.1mm}
figure{border:1px solid #777;padding:.8mm 1.6mm;text-align:center}
figure svg{display:block;width:auto;max-width:100%;height:31mm;margin:0 auto .2mm}
figcaption{font-size:9.85pt;font-weight:500}
.legend{margin:1.2mm 0;font-size:9.7pt}
.steps p+p{margin-top:1.05mm}
.replay{margin-top:2mm;padding:.65mm 1.5mm;background:#eee}
footer{border-top:1px solid #777;margin-top:2.4mm;padding-top:1.25mm;font-size:8.8pt}
@media screen and (max-width:530px){main{padding:2mm}.plans{column-gap:1.6mm}.plans svg{height:24mm}}
"""
# Coordinates of shared square on diagrams: [50,64] by [34,48].
def cross(k,a,b):
    ra=(50,34,46,14) if a=='R' else (11,34,53,14)
    rb=(50,8,14,40) if b=='U' else (50,34,14,40)
    x,y,w,h=ra
    one=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="#222" stroke-width=".95"/>'
    x,y,w,h=rb
    two=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#strip{k})" stroke="#222" stroke-width=".95"/>'
    return (one+two if k!='a' else two+one)+ f'<g font-size="7"><text x="{84 if a=="R" else 16}" y="43.5">A</text><text x="54" y="{18 if b=="U" else 69}">B</text></g>'
def diagram(k):
    if k=='s':
        layer=cross(k,*STATES[0])+'<rect x="52.5" y="36.5" width="9" height="9" fill="none" stroke="#121212" stroke-width="1.1"/><path d="M53.5 37.5L60.5 44.5M60.5 37.5L53.5 44.5" stroke="#333" stroke-width=".68"/>'
    elif k=='a':
        layer=cross(k,*STATES[0])+'<path d="M64 34v14" stroke="#333" stroke-width="1.15" stroke-dasharray="1.9 1.4"/>'
        layer+='<path d="M92 54Q80 72 33 56" fill="none" stroke="#171717" stroke-width="1.12"/><path d="M28 54L35.5 53L33 58.6Z" fill="#171717"/>'
    elif k=='b':
        layer=cross(k,*STATES[1])+'<path d="M50 34h14" stroke="#333" stroke-width="1.15" stroke-dasharray="1.9 1.4"/>'
        layer+='<path d="M68 13Q87 29 69 58" fill="none" stroke="#171717" stroke-width="1.12"/><path d="M66.5 62.6L66 54.9L72.2 58Z" fill="#171717"/>'
    else:
        layer=''.join(f'<rect x="{45+1.35*i:g}" y="{27-1.6*i:g}" width="21" height="21" rx=".7" fill="white" stroke="#222" stroke-width=".78"/>' for i in range(7))
        layer+='<rect x="58" y="19" width="10" height="9" fill="none" stroke="#222" stroke-width=".84" stroke-dasharray="1.7 1.3"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 80" aria-hidden="true" data-step="{k}"><defs>
<pattern id="strip{k}" patternUnits="userSpaceOnUse" width="3.5" height="3.5"><rect width="3.5" height="3.5" fill="white"/><path d="M0 1.75h3.5" stroke="#aaa" stroke-width=".32"/></pattern></defs>{layer}</svg>"""

def page(t,l):
    v=lambda k:re.sub(r'(?<![A-Za-z0-9])([AB])(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',escape(t[k],quote=True))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    figs=''.join(f'<figure>{diagram(step)}<figcaption dir="{"rtl" if l=="ar" else "ltr"}">{v(label)}</figcaption></figure>'
                 for step,label in (('s','ja'),('a','fa'),('b','fb'),('o','fo')))
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main><header><h1>{v('title')}</h1><p>{v('summary')}</p></header>
<div class="intro"><p>{v('materials')}</p><p>{v('prepare')}</p><p>{v('join')}</p></div>
<div class="plans">{figs}</div><p class="legend">{v('labels')}</p>
<div class="steps"><p>{v('next')}</p><p>{v('finish')}</p><p>{v('use')}</p></div>
<p class="replay">{v('replay')}</p><footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
