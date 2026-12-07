"""Generate seven standalone localized A4 worksheets from the original fine image."""
from pathlib import Path
from html import escape
import json,re
BASE=Path(__file__).resolve().parent
FINE=tuple(tuple(map(int,r)) for r in (
'00000000','00000010','00110000','00110001',
'00111101','00111001','00000001','00000000'))
def coarsen(img):
    return tuple(tuple(int(sum(img[i*2+t][j*2+s] for t in range(2) for s in range(2))>=3)
                       for j in range(4)) for i in range(4))
COARSE=coarsen(FINE)
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.4pt/1.4 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #222;padding-block:2.6mm;margin-bottom:2.6mm}
h1{font-size:22pt;line-height:1.24}
header p{margin-top:1mm}
.rule{border-inline-start:1mm solid #444;padding:.7mm 2mm;margin:1.7mm 0}
.boards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));direction:ltr;gap:3mm;margin-block:2.3mm}
figure{text-align:center;border:1px solid #777;padding:1.8mm 0}
figure svg{width:75mm;max-width:92%;height:auto;display:block;margin:1mm auto 0}
figure figcaption{font-size:11pt}
.guide{margin-bottom:1.8mm}
bdi.token{white-space:nowrap}
section{border-top:1px solid #777;margin-top:2.8mm;padding-top:1.25mm}
section p+p{margin-top:.55mm}
h2{font-size:12.8pt;margin:0 0 .45mm}
.key{border-top:1px dashed #555}
.model{background:#eee;margin-top:1.7mm;padding:.8mm 2mm}
footer{border-top:1px solid #777;margin-top:2.7mm;padding-top:1.2mm;font-size:8.8pt}
@media screen and (max-width:530px){main{padding:2mm}.boards{gap:2mm}figure figcaption{font-size:8pt}}
"""

def grid(pixels):
    size=len(pixels)
    cell=64//size; x0=y0=9
    out=[]
    for i,row in enumerate(pixels):
        for j,val in enumerate(row):
            out.append(f'<rect x="{x0+j*cell}" y="{y0+i*cell}" width="{cell}" height="{cell}" '
                       f'data-row="{i}" data-col="{j}" data-fill="{val}" fill="{"#383838" if val else "white"}"/>')
    for i in range(size+1):
        c=x0+i*cell; y=y0+i*cell
        strong=(i==0 or i==size or (size==8 and i%2==0))
        stroke='#151515' if strong else '#555'
        w=.58 if strong else (.29 if size==8 else .45)
        out.append(f'<path d="M{c} {y0}V{y0+64}M{x0} {y}H{x0+64}" stroke="{stroke}" stroke-width="{w}"/>')
    for i,k in enumerate('ABCD'):
        xx=x0+8+16*i
        yy=y0+9.5+16*i
        out.append(f'<text x="{xx}" y="6" text-anchor="middle" fill="#222" font-size="4.8">{k}</text>'
                   f'<text x="4.7" y="{yy}" text-anchor="middle" fill="#222" font-size="4.8">{i+1}</text>')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 76 76" aria-hidden="true" data-grid="'+str(size)+'">'+''.join(out)+'</svg>'

def page(t,l):
    e=lambda k:re.sub(r'(?<![A-Za-z0-9])(?:C3|D3|8 × 8|4 × 4|2 × 2|A4)(?![A-Za-z0-9])',
                      r'<bdi class="token" dir="ltr">\g<0></bdi>',escape(t[k],quote=True))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    figs=''.join(f'<figure><figcaption><bdi>{e(n)}</bdi></figcaption>{grid(g)}</figure>' for n,g in (('fine',FINE),('coarse',COARSE)))
    lines=lambda a:''.join(f'<p>{e(a+str(i))}</p>' for i in (1,2,3))
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p></header>
<p>{e('same')}</p><p class="rule">{e('rule')}</p><div class="boards">{figs}</div>
<p class="guide">{e('guide')}</p><p>{e('play')}</p>
<section>{lines('q')}</section><section class="key"><h2>{e('answers')}</h2>{lines('a')}</section>
<p class="model">{e('model')}</p><footer>{e('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>"""

if __name__=='__main__':
    for f in sorted((BASE/'translations').glob('*.json')):
        out=BASE/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
