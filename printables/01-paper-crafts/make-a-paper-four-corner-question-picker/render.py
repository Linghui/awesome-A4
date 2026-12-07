"""Rebuild seven true localized, no-cut A4 paper games."""
from html import escape
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parent
PW=210
PH=297
INSET=10
LEG=91
# Every prompt's possible content (full bounding box) stays inside its uncreased triangle.
PROMPT_W=41
PROMPT_H=24
E=12
CORNERS={'A':(0,0),'B':(PW,0),'C':(0,PH),'D':(PW,PH)}
BUTTONS={'A':(36,94),'B':(174,94),'C':(36,197),'D':(174,197)}
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.5pt/1.44 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p{margin:0}
main{position:relative;width:190mm;height:276mm;margin:0}
.geometry{position:absolute;inset:0;width:190mm;height:277mm;display:block}
.zone{position:absolute;width:41mm;height:24mm;display:flex;align-items:center;line-height:1.35}
.zone p{font-size:10.5pt}
.button{position:absolute;width:13mm;height:7mm;border:.25mm solid #333;border-radius:2mm;text-align:center;
font-size:12pt;font-weight:600;line-height:6.3mm;transform:translateX(-50%)}
.center{position:absolute;left:2mm;right:2mm;top:94mm}
header{border-block:.55mm solid #222;padding-block:2mm;margin-bottom:2mm}
h1{font-size:20pt;line-height:1.18}
header p{margin-top:.7mm;font-size:10.5pt}
h2{font-size:12pt;margin-bottom:.6mm}
.center p+p{margin-top:1.35mm}
.notice{border-inline-start:.7mm solid #444;padding-inline-start:1.6mm}
footer{margin-top:2mm;padding-top:1mm;border-top:.25mm solid #777;font-size:8.7pt}
"""

def local_in(k,x,y):
    a,b=CORNERS[k]
    return (float(a+(-1 if a else 1)*x)-INSET,float(b+(-1 if b else 1)*y)-INSET)

def shapes():
    layers=[]
    for k in CORNERS:
        x,y=local_in(k,LEG,LEG)
        ax,ay=local_in(k,E,LEG-E)
        bx,by=local_in(k,LEG-E,E)
        layers.append(f'<path d="M{ax:g} {ay:g}L{bx:g} {by:g}" stroke-dasharray="1.7 1.3"/>')
        layers.append(f'<circle cx="{x:g}" cy="{y:g}" r="2.05"/>')
    return f'<svg aria-hidden="true" class="geometry" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 277"><g stroke="#222" fill="none" stroke-width=".37">{"".join(layers)}</g></svg>'

def page(t,l):
    def v(k):return re.sub(r'(?<![A-Za-z])([A-D])(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',escape(t[k],quote=True))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    prompts='';buttons=''
    for k,(x,y) in CORNERS.items():
        px=(PW-E-PROMPT_W if x else E)-INSET
        py=(PH-E-PROMPT_H if y else E)-INSET
        prompts+=f'<section class="zone" data-choice="{k}" style="left:{px:g}mm;top:{py:g}mm"><p>{v(k.lower())}</p></section>'
        bx,by=BUTTONS[k]
        buttons+=f'<span class="button" style="left:{bx-INSET:g}mm;top:{by-INSET:g}mm"><bdi dir="ltr">{k}</bdi></span>'
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main>{shapes()}{prompts}{buttons}
<section class="center"><header><h1>{v('title')}</h1><p>{v('summary')}</p></header>
<h2>{v('how')}</h2><p>{v('fold')}</p><p>{v('play')}</p><p>{v('again')}</p><p class="notice">{v('test')}</p>
<footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></section>
</main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
