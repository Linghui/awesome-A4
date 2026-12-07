"""Rebuild seven localized, printable HTML sheets. Builds PDF through repository tooling."""
from pathlib import Path
from html import escape
import json,re
ROOT=Path(__file__).resolve().parent

CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.5pt/1.44 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #151515;padding-block:3mm;margin-bottom:4mm}
h1{font-size:22pt;line-height:1.27}
header p{margin-top:1mm}
.first{border-inline-start:1mm solid #181818;padding:1mm 2mm;margin-bottom:2.5mm}
.settings{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.settings p{border:1px solid #777;padding:2.8mm 3mm}
h2{font-size:14pt;line-height:1.35;margin-bottom:1mm}
.proof{margin:3mm 0}
.proof ul{list-style:none;margin:0;padding:0;border-block-start:1px solid #777}
.proof li{display:grid;grid-template-columns:5mm 1fr;gap:2mm;align-items:start;padding:2mm 1mm;border-block-end:1px solid #bbb}
.tick{width:4mm;height:4mm;border:1px solid #555;margin-top:.6mm}
.measure{display:grid;grid-template-columns:1fr 65mm;column-gap:4mm;align-items:center;padding:2mm 3mm;border:1px dashed #777;margin-top:3mm}
.measure svg{width:62mm;height:12mm;margin:auto;display:block}
.decision{margin:3mm 0;border-inline-start:1.2mm solid #151515;padding:1mm 2mm}
footer{border-top:1px solid #777;padding-top:1.5mm;font-size:9pt}
@media screen and (max-width:530px){main{padding:2mm}.settings,.measure{grid-template-columns:1fr}}
"""

def fmt(txt):
    txt=escape(txt,quote=True)
    return re.sub(r'(?<![A-Za-z])(?:210 × 297|100\s*%|A4|PDF|50)',r'<bdi dir="ltr">\g<0></bdi>',txt)

def page(t,lang):
    v=lambda k:fmt(t[k])
    langtag={'zh':'zh-Hans','pt':'pt-BR'}.get(lang,lang)
    items=''.join(f'<li><span class="tick" aria-hidden="true"></span><p>{v(k)}</p></li>' for k in ('crop','contrast','orientation','legibility'))
    return f"""<!doctype html><html lang="{langtag}" dir="{'rtl' if lang=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title><style>{CSS}</style><main>
<header><h1>{v('title')}</h1><p>{v('summary')}</p></header>
<p class="first">{v('first')}</p><div class="settings"><p>{v('scale')}</p><p>{v('layout')}</p></div>
<section class="proof"><h2>{v('checks')}</h2><ul>{items}</ul></section>
<section class="measure"><div><h2>{v('measure')}</h2><p>{v('measure_help')}</p></div>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 62 12" width="62mm" height="12mm" aria-hidden="true">
<path d="M6 6H56 M6 1V11 M56 1V11" stroke="#151515" stroke-width=".45" fill="none"/>
</svg></section>
<p class="decision"><b>{v('decision')}</b></p><footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer>
</main></html>"""

if __name__=='__main__':
    for p in sorted((ROOT/'translations').glob('*.json')):
        d=ROOT/'editions'/p.stem
        d.mkdir(parents=True,exist_ok=True)
        (d/'source.html').write_text(page(json.loads(p.read_text()),p.stem),encoding='utf-8')
