"""Rebuild the seven localized no-cut paper game HTML assets."""
from pathlib import Path
from html import escape
import json,re
ROOT=Path(__file__).resolve().parent
BASE=((-1,0),(0,0),(1,0),(1,-1))
def rotate(cells):
    return tuple((-y,x) for x,y in cells)
STATES={'A':BASE}
for a,b in zip('ABC','BCD'):
    STATES[b]=rotate(STATES[a])
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.5pt/1.43 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #171717;padding-block:3mm;margin-bottom:3mm}
h1{font-size:22pt;line-height:1.24}
header p{margin-top:1mm}
.rule p+p{margin-top:1.6mm}
.mainboard{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2mm;direction:ltr;margin:3mm 0}
.card{border:1px solid #777;padding:1.3mm 3mm;display:grid;grid-template-columns:14mm 1fr;align-items:center}
.card figcaption{font-size:14pt;font-weight:bold}
.card svg{display:block;margin:auto;height:39mm;width:auto;max-width:100%}
.rounds{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm}
.rounds section{border-top:1px solid #666;padding-top:1.4mm}
h2{font-size:12.5pt;margin-bottom:.6mm;line-height:1.32}
.answer{background:#ededed;padding:.7mm 1.5mm;margin-top:1.3mm}
.after{border-inline-start:.95mm solid #333;margin:4mm 0 2.5mm;padding-inline-start:2mm}
footer{border-top:1px solid #777;padding-top:1.4mm;font-size:8.8pt}
@media screen and (max-width:520px){main{padding:2mm}.card{grid-template-columns:9mm 1fr}.card svg{height:24mm}.rounds{grid-template-columns:1fr}}
"""
def svg(k):
    # Draw all four squares from the same lattice with the same center.
    cells=''.join(f'<rect x="{29+12*x}" y="{29+12*y}" width="12" height="12"/>' for x,y in STATES[k])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 70 70" aria-hidden="true" data-state="{k}">'
            f'<g stroke="#1d1d1d" stroke-width=".9" fill="#efefef">{cells}</g>'
            '<circle cx="35" cy="35" r="2.7" fill="white" stroke="#151515" stroke-width="1.1"/></svg>')
def page(t,l):
    e=lambda k:re.sub(r'(?<![A-Za-z])([A-D])(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',escape(t[k],quote=True))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    cards=''.join(f'<figure class="card"><figcaption><bdi dir="ltr">{k}</bdi></figcaption>{svg(k)}</figure>' for k in STATES)
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main>
<header><h1>{e('title')}</h1><p>{e('summary')}</p></header><div class="rule"><p>{e('orientation')}</p><p>{e('steps')}</p><p>{e('undo')}</p></div>
<div class="mainboard">{cards}</div><div class="rounds">
<section><h2>{e('worked')}</h2><p>{e('round1')}</p><p class="answer">{e('answer1')}</p></section>
<section><h2>{e('challenge')}</h2><p>{e('round2')}</p><p class="answer">{e('answer2')}</p></section></div>
<p class="after">{e('after')}</p><footer>{e('instructions')} · <bdi>CC0 1.0</bdi></footer>
</main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
