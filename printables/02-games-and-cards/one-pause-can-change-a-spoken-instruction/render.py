"""Rebuild seven A4 localized speaking or finger-tracing game sheets."""
from html import escape
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parent
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.5pt/1.42 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #222;padding-block:3mm;margin-bottom:3mm}
h1{font-size:22pt;line-height:1.24}
header p{margin-top:1mm}
.play{margin-top:1.5mm}
.visual{margin:1.8mm 0;padding:.9mm 2.2mm;border-inline-start:.8mm solid #333}
.dialog{margin:3.5mm 0}
.card{border:1px solid #777;padding:3.8mm 3mm;display:grid;grid-template-columns:10mm 1fr;gap:2mm;align-items:center}
.card+.card{margin-top:2.6mm}
.card b{font-size:14pt}
.speech{display:flex;align-items:center;gap:2.5mm;font-size:13pt;flex-wrap:wrap}
.speech span{white-space:nowrap}
.bar{font-size:15pt;line-height:1em;font-weight:700}
.ask{margin-bottom:2.5mm}
.key{border-top:1px dashed #555;padding-top:1.6mm}
h2{font-size:13pt;margin-bottom:.8mm}
.key p+p{margin-top:1mm}
.again{background:#eee;margin:3mm 0 2.5mm;padding:1mm 2.2mm}
footer{border-top:1px solid #777;padding-top:1.45mm;font-size:8.9pt}
@media screen and (max-width:500px){main{padding:2mm}.card{grid-template-columns:7mm 1fr;padding:1.9mm}.speech{font-size:11pt}.speech span{white-space:normal}}
"""

def page(t,l):
    v=lambda k:re.sub(r'(?<![A-Za-z0-9])([AB])(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',escape(t[k],quote=True))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    dialogue=''.join(f'<div class="card" data-line="{k}"><b><bdi dir="ltr">{k}</bdi></b>'
                   f'<p class="speech"><span>{v(k.lower()+"1")}</span><span class="bar" aria-hidden="true">|</span>'
                   f'<span>{v(k.lower()+"2")}</span></p></div>' for k in 'AB')
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main><header><h1>{v('title')}</h1><p>{v('summary')}</p></header>
<p>{v('stage')}</p><p class="play">{v('play')}</p><p class="visual">{v('visual')}</p><div class="dialog">{dialogue}</div>
<p class="ask">{v('ask')}</p><section class="key"><h2>{v('key')}</h2><p>{v('ka')}</p><p>{v('kb')}</p></section>
<p class="again">{v('again')}</p><footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
