"""Rebuild seven one-sided booklet-reading worksheet editions."""
from pathlib import Path
from html import escape
import json
ROOT=Path(__file__).resolve().parent
CASES={
 'left':dict(out=(4,1),inside=(2,3),wrong=(3,2),fold='left',spine='left'),
 'right':dict(out=(1,4),inside=(3,2),wrong=(2,3),fold='right',spine='right')
}
CSS="""
@page{size:A4;margin:10mm}
*{box-sizing:border-box}
html{font:10.6pt/1.4 'Noto Sans',sans-serif;color:#161616}
:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) b,:lang(zh) strong{font-weight:400}
:lang(ar){font-family:'Noto Sans Arabic',sans-serif}
body,h1,h2,p,figure{margin:0}
main{max-width:190mm;margin:auto}
header{border-block:2px solid #222;padding-block:3mm;margin-bottom:3mm}
h1{font-size:22pt;line-height:1.23}
header p{margin-top:1mm}
.flat{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm;margin:2.5mm 0}
.spread{display:grid;grid-template-columns:repeat(2,1fr);direction:ltr;border:1px solid #555;min-height:34mm}
.spread span{display:flex;flex-direction:column;text-align:center;gap:.45mm}
.spread span+span{border-left:1px dashed #555}
.spread i{font-style:normal;font-size:10pt;color:#333}
.spread b{font-size:23pt;line-height:1.1}
.spread small{font-size:8.7pt}
figcaption{margin-bottom:.7mm}
.flip{margin:1.2mm 0}
.fold{border-inline-start:.9mm solid #333;padding-inline-start:2mm}
.finish{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:5mm;margin:3mm 0;border-block:1px solid #777;padding:1.5mm 0}
.finish h2{font-size:12.8pt;line-height:1.25}
.finish p{direction:ltr;text-align:center;font-size:13pt;font-weight:600;white-space:nowrap}
.question h2{font-size:13pt;margin:0 0 1.2mm}
.incorrect{display:grid;grid-template-columns:.78fr 1.22fr;gap:3mm;align-items:center}
.answer{border-top:1px dashed #555;margin-top:2.8mm;padding-top:1.3mm}
.optional{margin-top:2mm}
footer{border-top:1px solid #777;margin-top:3mm;padding-top:1.3mm;font-size:8.8pt}
@media screen and (max-width:520px){main{padding:2mm}.flat,.incorrect{gap:1.6mm}.spread b{font-size:18pt}}
"""

def spread(t,nums,kind,l):
    inside=kind!='out'
    rtl=l=='ar'
    lang_dir='rtl' if rtl else 'ltr'
    caps={1:t['first'],4:t['last']}
    cells=''.join(f'<span data-page="{n}"><i aria-hidden="true">↑</i><b>{n}</b>'
                  f'<small dir="{lang_dir}">{escape(caps[n])}</small></span>'
                  if n in caps else f'<span data-page="{n}"><i aria-hidden="true">↑</i><b>{n}</b></span>' for n in nums)
    prefix=f'<figcaption>{escape(t["inside" if inside else "outside"])}</figcaption>' if kind!='wrong' else ''
    return f'<figure data-face="{kind}" data-pages="{nums[0]}|{nums[1]}">{prefix}<div class="spread">{cells}</div></figure>'

def page(t,l):
    v=lambda k:escape(t[k],quote=True)
    rtl=l=='ar'
    key='right' if rtl else 'left'
    x=CASES[key]
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    sequence='4 ← 3 ← 2 ← 1' if rtl else '1 → 2 → 3 → 4'
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{v('title')}</title><style>{CSS}</style><main data-binding="{key}" data-fold="{x['fold']}" data-top="up">
<header><h1>{v('title')}</h1><p>{v('summary')}</p></header><p>{v('model')}</p>
<div class="flat">{spread(t,x['out'],'out',l)}{spread(t,x['inside'],'in',l)}</div>
<p class="flip">{v('flip')}</p><p class="fold">{v('fold')}</p>
<section class="finish"><h2>{v('order')}</h2><p>{sequence}</p></section>
<section class="question"><h2>{v('wrong')}</h2><div class="incorrect">{spread(t,x['wrong'],'wrong',l)}<p>{v('question')}</p></div></section>
<p class="answer"><strong>{v('answer')}</strong></p><p class="optional">{v('test')}</p>
<footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>"""

if __name__=='__main__':
    for f in sorted((ROOT/'translations').glob('*.json')):
        out=ROOT/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
