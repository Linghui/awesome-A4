"""Render seven true localized A4 worksheets."""
from pathlib import Path
from html import escape
import json,math,re
ROOT=Path(__file__).resolve().parent
LAYOUT=((31,41,18,10,0.),(85,41,36,20,math.pi/20))
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.3pt/1.41 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #252525;padding-block:2.7mm;margin-bottom:2.8mm}
h1{font-size:22pt;line-height:1.23}
header p{margin-top:1mm}
figure{border:1px solid #999;margin:2.5mm 0}
.gears{position:relative;max-width:142mm;direction:ltr;margin:.5mm auto 0}
.gears svg{width:100%;height:auto;display:block}
.gears .start{position:absolute;top:.3mm;left:0;font:9pt 'Noto Sans',sans-serif;border-bottom:.25mm dotted #777}
:lang(ar) .gears .start{left:auto;right:0;font-family:'Noto Sans Arabic',sans-serif}
:lang(zh) .gears .start{font-family:'Noto Sans CJK SC',sans-serif}
.captions{display:grid;grid-template-columns:1fr 1fr;direction:ltr;margin:0 1.4mm 1.5mm;text-align:center;font-size:10pt}
.move{padding:1.4mm 2.3mm;border-inline-start:.8mm solid #222}
.questions,.answers{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.8mm 3mm;margin-top:2mm}
.questions p{border:1px solid #777;padding:1.2mm 2mm}
.extra{margin-top:2mm}
.key{border-block-start:1px dashed #777;margin-top:2.8mm;padding-top:1.4mm}
h2{font-size:13pt}
.why{margin-top:1.6mm;background:#eee;padding:1.1mm 2mm}
footer{border-top:1px solid #777;margin-top:2.6mm;padding-top:1.4mm;font-size:8.7pt}
@media screen and (max-width:520px){main{padding:2mm}.gears{margin-inline:2mm}.captions{font-size:8pt}}
"""

def position(cx,cy,r,a):
    return cx+r*math.cos(a),cy+r*math.sin(a)

def tooth_vertices(cx,cy,r,n,phase):
    pitch=2*math.pi/n
    return [
        position(cx,cy,r+delta,phase+(j+x)*pitch)
        for j in range(n)
        for x,delta in ((-.5,-2.6),(-.35,-2.6),(-.165,2.),(.165,2.),(.35,-2.6))
    ]

def svg():
    items=[]
    for cx,cy,r,n,phase in LAYOUT:
        points=tooth_vertices(cx,cy,r,n,phase)
        poly=' '.join(f'{x:.3f},{y:.3f}' for x,y in points)
        items.append(f'<polygon points="{poly}" data-teeth="{n}" stroke="#222" fill="white" stroke-width=".55" stroke-linejoin="round"/>')
        track=r*.64
        items.append(f'<circle cx="{cx}" cy="{cy}" r="{track:.2f}" stroke="#888" fill="none" stroke-width=".34"/>')
        for i in range(n):
            a=2*math.pi*i/n-math.pi/2
            x,y=position(cx,cy,track,a)
            xx,yy=position(cx,cy,track+2.65,a)
            if i==0:
                items.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="1.5" data-tick="{i}" fill="#191919"/>')
            else:
                items.append(f'<path d="M{x:.3f} {y:.3f}L{xx:.3f} {yy:.3f}" data-tick="{i}" stroke="#292929" stroke-width=".49"/>')
        items.append(f'<circle cx="{cx}" cy="{cy}" r="1.15" stroke="#292929" stroke-width=".55" fill="none"/>')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 126 82" aria-hidden="true">'+''.join(items)+'</svg>'

def page(t,l):
    e=lambda k:re.sub(r'(?<![A-Za-z])([AB])(?=\.)',r'<bdi dir="ltr">\1.</bdi>',escape(t[k],quote=True)).replace('</bdi>.','</bdi>')
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main>
<header><h1>{e('title')}</h1><p>{e('summary')}</p></header>
<p>{e('model')}</p><figure><div class="gears">{svg()}<p class="start"><bdi>{e('start')} · ●</bdi></p></div>
<figcaption class="captions"><bdi>{e('small')}</bdi><bdi>{e('large')}</bdi></figcaption></figure>
<p class="move">{e('step')}</p><div class="questions"><p>{e('first')}</p><p>{e('second')}</p></div>
<p class="extra">{e('extra')}</p><section class="key"><h2>{e('answers')}</h2><div class="answers"><p>{e('one')}</p><p>{e('two')}</p></div><p class="why">{e('why')}</p></section>
<footer>{e('instructions')} · <bdi>CC0 1.0</bdi></footer>
</main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
