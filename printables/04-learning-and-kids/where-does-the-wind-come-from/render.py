"""Rebuild the seven self-contained HTML sheets; repository builder creates PDF/PNG."""
from html import escape
from pathlib import Path
import json

BASE=Path(__file__).resolve().parent
FR_TO={'A':('east','west'),'B':('north','south'),'C':('west','east'),'D':('south','north')}
XY={'north':(60,11),'east':(88,26),'south':(60,41),'west':(32,26)}
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:11pt/1.38 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,figure,h1,h2,p{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #161616;padding-block:3mm;margin-bottom:3mm}
h1{font-size:23pt;line-height:1.26}
header p{margin-top:1mm}
.rule{padding:2mm 3mm;border-inline-start:1.2mm solid #222}
.prompt{margin:2.5mm 0 .8mm;font-weight:500}
.guide{font-size:10pt;margin-bottom:2mm}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2.5mm}
.card{padding:1.5mm 2.5mm 2mm;border:1px solid #777;break-inside:avoid}
.card figcaption{font-weight:bold}
.compass{position:relative;max-width:85mm;height:auto;aspect-ratio:120/52;margin:auto}
.compass svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.label{position:absolute;transform:translate(-50%,-50%);white-space:nowrap;font-size:9.3pt}
.north{left:50%;top:5%}.east{left:87.5%;top:50%}.south{left:50%;top:95%}.west{left:12.5%;top:50%}
.blank{display:block;border-bottom:1px solid #777;height:6mm;margin:0 10mm}
.fold{border-block-start:1px dashed #555;margin-top:3.5mm}
h2{font-size:13pt;margin:1.6mm 0 .6mm}
.key{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.6mm 3mm;font-size:10.25pt}
.challenge{border-top:1px solid #777;margin-top:3mm;padding-top:2.5mm;display:grid;grid-template-columns:1.2fr 1fr;gap:5mm;align-items:center}
.challenge .compass{width:100%;min-width:0}
footer{border-top:1px solid #777;margin-top:2.5mm;padding-top:1.5mm;font-size:9pt}
@media screen and (max-width:560px){main{padding:2mm}.label{font-size:7pt}.challenge{grid-template-columns:1fr}.challenge .compass{max-width:66mm}}
"""

def diagram(t,label):
    lines='<circle cx="60" cy="26" r="15" /><path d="M32 26h56M60 11v30" />'
    if label:
        origin,dest=FR_TO[label]
        x,y=XY[origin];q,r=XY[dest]
        delta=max(abs(q-x),abs(r-y))
        dx,dy=(q-x)/delta,(r-y)/delta
        ex,ey=q-2*dx,r-2*dy
        tx,ty=ex-8*dx,ey-8*dy
        wx,wy=-dy*4.6,dx*4.6
        arrow=(f'<path d="M{x} {y} L{tx:g} {ty:g}" stroke="#151515" stroke-width="2.6"/>'
               f'<path d="M{ex:g} {ey:g} L{tx+wx:g} {ty+wy:g} L{tx-wx:g} {ty-wy:g} Z" fill="#151515" stroke="none"/>'
               f'<circle cx="{x}" cy="{y}" r="3.1" fill="#151515" stroke="none"/>')
    else:
        arrow=''
    words=''.join(f'<span class="label {k}">{escape(t[k],quote=True)}</span>' for k in XY)
    return (f'<div class="compass" data-from="{origin if label else ""}" data-to="{dest if label else ""}">'
            '<svg viewBox="0 0 120 52" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            f'<g fill="none" stroke="#909090" stroke-width=".63">{lines}{arrow}</g></svg>{words}</div>')

def page(t,l):
    v=lambda k:escape(t[k],quote=True)
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    figs=''.join(f'<figure class="card"><figcaption><bdi>{k}</bdi></figcaption>{diagram(t,k)}<span class="blank"></span></figure>' for k in FR_TO)
    key=''.join(f'<p><b><bdi>{k}</bdi></b> · {v(k.lower())}</p>' for k in FR_TO)
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{v('title')}</title><style>{CSS}</style><main>
<header><h1>{v('title')}</h1><p>{v('summary')}</p></header><p class="rule">{v('rule')}</p>
<p class="prompt">{v('prompt')}</p><p class="guide">{v('orientation')}</p><div class="cards">{figs}</div>
<section class="fold"><h2>{v('answers')}</h2><div class="key">{key}</div></section>
<section class="challenge"><p>{v('challenge')}</p>{diagram(t,None)}</section>
<footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>
"""

if __name__=='__main__':
    for p in sorted((BASE/'translations').glob('*.json')):
        d=BASE/'editions'/p.stem
        d.mkdir(parents=True,exist_ok=True)
        (d/'source.html').write_text(page(json.loads(p.read_text()),p.stem),encoding='utf-8')
