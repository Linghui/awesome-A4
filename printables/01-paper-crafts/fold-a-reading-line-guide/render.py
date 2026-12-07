"""Rebuild original seven localized worksheet HTML files."""
from html import escape
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent
PAPER_W=210
HEIGHTS=(297,148.5,74.25)
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:11pt/1.42 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #171717;padding-block:3mm;margin-bottom:4mm}
h1{font-size:23pt;line-height:1.25}
header p{margin-top:1mm}
h2{font-size:15pt;line-height:1.3;margin:2mm 0}
.cards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm}
.card{border:1px solid #777;padding:2.3mm 3mm;break-inside:avoid}
.card svg{display:block;height:49mm;width:100%;margin:.8mm auto 0}
.card figcaption{display:grid;grid-template-columns:5mm 1fr;gap:1.5mm;margin-top:.9mm}
.use{border-top:1px solid #555;margin-top:4mm;padding:1mm 0 0}
.example{border:1px solid #777;margin:2.5mm 0 0;padding:2.5mm 3mm}
.example p{padding:0 0 .5mm}
.lines{display:block;margin-top:2mm;border-inline-start:1px solid #777;padding-inline-start:3mm}
.lines p{padding:.5mm 0}
.marker{border-top:1.6px solid #151515;background:#eee;margin:.4mm 0 1mm;display:block;padding:.4mm 2mm;font-size:9pt}
footer{border-top:1px solid #777;margin-top:4mm;padding-top:1.5mm;font-size:9pt}
@media screen and (max-width:525px){main{padding:2mm}.card{padding:1.6mm}.card svg{height:34mm}}
"""

def fold_diagram(sheet_height):
    scale=100/PAPER_W
    h=sheet_height*scale
    top=(151-h)*.5
    mid=top+h*.5;bot=top+h
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 151 151" aria-hidden="true">
      <g fill="none" stroke="#242424" stroke-width="1.6">
      <rect x="11" y="{top:.5f}" width="100" height="{h:.5f}"/>
      <path d="M11 {mid:.5f}H111" stroke-dasharray="4 3"/>
      <path d="M112 {bot:.5f} C153 {bot:.5f} 153 {top:.5f} 119 {top:.5f}" stroke-dasharray="3 2"/>
      </g><path d="M112 {top:.5f}l9 -4v8z" fill="#242424"/>
    </svg>"""

def page(d,l):
    e=lambda k:escape(d[k],quote=True)
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    numerals=('١','٢') if l=='ar' else ('1','2')
    figs=''.join(f'<figure class="card">{fold_diagram(h)}<figcaption><b>{n}.</b><span>{e(k)}</span></figcaption></figure>'
                 for k,h,n in zip(('one','two'),HEIGHTS,numerals))
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e('title')}</title><style>{CSS}</style><main>
<header><h1>{e('title')}</h1><p>{e('summary')}</p></header>
<h2>{e('how')}</h2><div class="cards">{figs}</div>
<section class="use"><h2>{e('turn')}</h2><p>{e('use')}</p>
<div class="example"><p><b>{e('example')}</b></p><div class="lines">
<p>{e('line1')}</p><p>{e('line2')}</p><span class="marker">{e('label')}</span><p>{e('line3')}</p></div></div></section>
<footer>{e('instructions')} · <bdi>CC0 1.0</bdi></footer>
</main></html>
"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
