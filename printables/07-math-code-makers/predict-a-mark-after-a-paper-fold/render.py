"""Rebuild the seven localized proof worksheets. Repository creates PDF/PNG."""
from pathlib import Path
from html import escape
import json, math, re
ROOT=Path(__file__).resolve().parent
INSET=10
PAPER_W=210
CREASES=(50,160)
STARTS=((22,27),(188,63))
TARGETS={'A':(78,27),'B':(99,27),'C':(78,43),'D':(111,63),'E':(132,79),'F':(132,63)}
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.5pt/1.41 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p{margin:0}
main{width:190mm;max-width:100%;margin-right:auto;margin-left:0}
header{border-block:2px solid #161616;padding-block:3mm;margin-bottom:3mm}
h1{font-size:22pt;line-height:1.28}
header p{margin-top:1mm}
.rules p+p{margin-top:1mm}
.choose{border-inline-start:1px solid #222;padding:1mm 2mm;margin:2mm 0;font-weight:500}
.board{position:relative;width:190mm;max-width:100%;aspect-ratio:190/92;margin-left:0;margin-right:auto}
.board svg{display:block;width:100%;height:auto}
.crease{position:absolute;top:0;transform:translateX(-50%);font-size:8.5pt;white-space:nowrap}
.left{left:21.052631579%}.right{left:78.947368421%}
.qs{display:grid;grid-template-columns:1fr 1fr;gap:2mm}
.qs p{border:1px solid #777;padding:1.3mm 2mm}
.test{margin:3mm 0 1.3mm;border-top:1px solid #777;padding-top:1.5mm}
.fold{border-block-start:1px dashed #555;margin-top:3mm;padding-top:1.5mm}
h2{font-size:13pt;margin-bottom:.8mm}
.answers{display:grid;grid-template-columns:1fr 1fr;gap:2mm}
footer{border-top:1px solid #777;margin-top:3mm;padding-top:1.5mm;font-size:9pt}
@media screen and (max-width:530px){main{padding:2mm}.crease{font-size:6.5pt}}
"""

def star(x,y):
    x-=INSET
    pts=[]
    for i in range(10):
        a=math.pi*(.2*i-.5)
        r=6.8 if i%2==0 else 3.2
        pts.append(f'{x+math.cos(a)*r:.3f},{y+math.sin(a)*r:.3f}')
    return f'<polygon points="{" ".join(pts)}" fill="none" stroke-width=".65"/><circle cx="{x}" cy="{y}" r=".8" fill="#161616"/>'

def board():
    creases=''.join(f'<path d="M{x-INSET} 6V88" stroke-dasharray="1.9 1.4" stroke-width=".49"/>' for x in CREASES)
    rows=''.join(f'<path d="M0 {y}H190" stroke="#aaa" stroke-width=".2"/>' for y in sorted({y for x,y in STARTS}|{y for x,y in TARGETS.values()}))
    targets=''
    for k,(x,y) in TARGETS.items():
        x-=INSET
        targets+=(f'<rect x="{x-5.6}" y="{y-5.6}" width="11.2" height="11.2" fill="white" stroke-width=".44"/>'
                  f'<circle cx="{x}" cy="{y}" r=".8" fill="#161616"/>'
                  f'<text x="{x}" y="{y-8:.2f}" fill="#161616" stroke="none" text-anchor="middle" '
                  f'font-size="4.6" font-weight="500">{k}</text>')
    stars=''.join(star(x,y) for x,y in STARTS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 190 92" width="190mm" height="92mm" aria-hidden="true">'
            f'<g fill="none" stroke="#161616">{rows}{creases}{targets}{stars}</g></svg>')

def page(t,lang):
    v=lambda k:escape(t[k],quote=True)
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(lang,lang)
    def label(n):return re.sub(r'\b([A-F])\b',r'<bdi dir="ltr">\1</bdi>',v(n))
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{v('title')}</title><style>{CSS}</style><main>
<header><h1>{v('title')}</h1><p>{v('summary')}</p></header><div class="rules"><p>{v('first')}</p><p>{v('second')}</p></div>
<p class="choose">{v('choose')}</p>
<div class="board">{board()}<span class="crease left">{v('left')}</span><span class="crease right">{v('right')}</span></div>
<div class="qs"><p>{label('question1')}</p><p>{label('question2')}</p></div>
<p class="test">{v('test')}</p><p>{v('fallback')}</p>
<section class="fold"><h2>{v('answers')}</h2><div class="answers"><p>{label('key1')}</p><p>{label('key2')}</p></div></section>
<footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>
"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
