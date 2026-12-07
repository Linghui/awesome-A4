"""Rebuild seven one-sided paper-planning worksheets."""
from pathlib import Path
from html import escape
import json,re
ROOT=Path(__file__).resolve().parent
ORDERS=((4,3,'three'),(3,4,'four'))

def pairs(pages):
    return tuple((i,i+1 if i+1<=pages else None) for i in range(1,pages+1,2))
def totals(n,p):
    return n*p,n*p,n*len(pairs(p))

CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.6pt/1.42 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b,:lang(zh) th{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #222;padding-block:2.8mm;margin-bottom:2.8mm}
h1{font-size:22pt;line-height:1.22}
header p{margin-top:1mm}
.rules{display:grid;grid-template-columns:repeat(2,1fr);gap:3mm;margin:2mm 0 3mm}
.rules p{border-inline-start:.65mm solid #555;padding-inline-start:1.5mm}
.diag{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm;margin-top:1.5mm}
table{border-collapse:collapse;inline-size:100%;font-variant-numeric:tabular-nums;table-layout:fixed}
th,td{border:1px solid #777;padding:1.25mm 1.5mm;text-align:start}
thead th{background:#eee;font-size:9.7pt;vertical-align:bottom}
figure{margin-top:.7mm}
figure figcaption{font-size:10.5pt;padding-bottom:.9mm;font-weight:500}
.diag th,.diag td{text-align:center;padding:1.05mm 1.25mm}
.side{display:inline-flex;border:.3mm solid #333;border-radius:.45mm;min-width:7mm;min-height:9mm;align-items:center;justify-content:center;font-weight:600}
.empty{border:.3mm dashed #666;padding:.55mm 1.2mm;border-radius:.5mm;display:inline-block;font-size:9.25pt}
.total{margin-top:3mm}
.total th:first-child{width:36%}.total td{text-align:center}
.question{border-top:1px solid #666;margin-top:3mm;padding-top:1.5mm}
.answer{background:#eee;margin-top:1.35mm;padding:.8mm 2mm}
.real{margin-top:2mm}
footer{border-top:1px solid #777;margin-top:2.6mm;padding-top:1.2mm;font-size:8.8pt}
@media screen and (max-width:530px){main{padding:2mm}th,td{padding:1mm;font-size:8pt}.diag{gap:1.6mm}}
"""

def table(t,n,p,k):
    e=lambda x:escape(t[x],quote=True)
    cell=lambda value:(f'<span class="side" data-page="{value}"><bdi>{value}</bdi></span>'
                       if value is not None else f'<span class="empty" data-page="blank">{e("blank")}</span>')
    rows=''.join(f'<tr><th scope="row"><bdi>{i}</bdi></th><td>{cell(f)}</td><td>{cell(b)}</td></tr>'
                 for i,(f,b) in enumerate(pairs(p),1))
    return (f'<figure data-copy-pages="{p}"><figcaption>{e(k)}</figcaption><table>'
            f'<thead><tr><th scope="col">{e("sheet")}</th><th scope="col">{e("front")}</th><th scope="col">{e("back")}</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></figure>')
def page(t,l):
    e=lambda k:escape(t[k],quote=True)
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    figs=''.join(table(t,n,p,k) for n,p,k in ORDERS)
    nums=''.join(f'<tr data-total="{n}x{p}"><th scope="row">{e(k)}</th>'
                 +''.join(f'<td><bdi>{v}</bdi></td>' for v in totals(n,p))+'</tr>' for n,p,k in ORDERS)
    labels=''.join(f'<th scope="col">{e(k)}</th>' for k in ('order','images','oneside','twoside'))
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e('title')}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p></header>
<p>{e('rule')}</p><div class="rules"><p>{e('one')}</p><p>{e('two')}</p></div><p>{e('proof')}</p>
<div class="diag">{figs}</div><table class="total"><thead><tr>{labels}</tr></thead><tbody>{nums}</tbody></table>
<p class="question">{e('q')}</p><p class="answer">{e('a')}</p><p class="real">{e('real')}</p>
<footer>{e('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
