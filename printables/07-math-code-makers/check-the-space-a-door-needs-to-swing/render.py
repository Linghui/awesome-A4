"""Generate seven original, localized A4 quarter-turn worksheets."""
from html import escape
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parent
HINGE=(24,74)
LENGTH=50
OBJECTS={'A':(44,45,56,56),'B':(56,16,68,27)}
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.5pt/1.41 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #222;padding-block:2.7mm;margin-bottom:2.8mm}
h1{font-size:22pt;line-height:1.23}
header p{margin-top:.8mm}
.legend{display:flex;flex-wrap:wrap;gap:.5mm 6mm;margin-top:1.8mm;margin-bottom:1.6mm}
.legend span{display:inline-block;border-inline-start:.52mm solid #555;padding-inline-start:1.6mm}
.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));direction:ltr;gap:2.5mm;margin-top:2.3mm}
figure{border:1px solid #777;text-align:center;padding:1.4mm 2mm}
figure svg{display:block;width:100%;max-width:74mm;height:auto;margin:auto}
figcaption{font-size:11pt;font-weight:500}
section{border-top:1px solid #777;margin-top:2.65mm;padding-top:1.2mm}
h2{font-size:13pt;line-height:1.33;margin:0 0 .5mm}
section p+p{margin-top:.6mm}
.answers{border-top:1px dashed #666}
.replay{margin-top:2mm}
.note{margin-top:1.6mm;background:#eee;padding:.8mm 2mm}
footer{border-top:1px solid #777;margin-top:2.7mm;padding-top:1.4mm;font-size:8.8pt}
@media screen and (max-width:530px){main{padding:2mm}.pair{gap:1.6mm}figure{padding:.6mm}figcaption{font-size:8pt}}
"""
def picture(k):
    x,y=HINGE;r=LENGTH
    a,b,c,d=OBJECTS[k]
    arc=f'M{x+r} {y}A{r} {r} 0 0 0 {x} {y-r}'
    shape=f'M{x} {y}L{x+r} {y}A{r} {r} 0 0 0 {x} {y-r}Z'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 96 92" aria-hidden="true" data-plan="{k}">
<defs><pattern id="sw{k}" width="3.4" height="3.4" patternUnits="userSpaceOnUse"><path d="M0 1.7h3.4" stroke="#ccc" stroke-width=".34"/></pattern></defs>
<path d="{shape}" fill="url(#sw{k})"/>
<path d="{arc}" data-tip-arc="1" stroke="#242424" fill="none" stroke-width=".95"/>
<path d="M{x+r} {y}H{x}V{y-r}" stroke="#444" stroke-width=".82" stroke-dasharray="1.8 1.5" fill="none" data-ends="1"/>
<circle cx="{x}" cy="{y}" r="2.1" fill="#181818" data-hinge="1"/>
<rect x="{a}" y="{b}" width="{c-a}" height="{d-b}" data-object="{k}" fill="white" stroke="#171717" stroke-width="1.05"/>
<g fill="#181818" font-size="5.7"><text x="{x+r+4}" y="{y+3}">1</text><text x="{x-6}" y="{y-r-4}">2</text></g></svg>"""

def page(t,l):
    e=lambda k:re.sub(r'(?<![A-Za-z0-9])([AB])(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',escape(t[k],quote=True))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    figs=''.join(f'<figure>{picture(k)}<figcaption dir="{"rtl" if l=="ar" else "ltr"}">{e(n)}</figcaption></figure>'
                 for k,n in (('A','left'),('B','right')))
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p></header>
<p>{e('model')}</p><div class="legend"><span>{e('hinge')}</span><span>{e('closed')}</span><span>{e('open')}</span></div>
<p>{e('trace')}</p><div class="pair">{figs}</div>
<section><h2>{e('ask')}</h2><p>{e('q1')}</p><p>{e('q2')}</p></section>
<section class="answers"><h2>{e('answers')}</h2><p>{e('a1')}</p><p>{e('a2')}</p></section>
<p class="replay">{e('replay')}</p><p class="note">{e('caution')}</p><footer>{e('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
