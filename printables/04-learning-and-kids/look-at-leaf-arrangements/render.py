"""Make each offline, translated worksheet as HTML. The official builder exports PDF/PNG."""
import json
from html import escape
from pathlib import Path

BASE = Path(__file__).resolve().parent
CSS = """
@page {size:A4;margin:10mm}
* {box-sizing:border-box}
html {font:11pt/1.38 'Noto Sans',sans-serif;color:#171717}
:lang(zh) {font-family:'Noto Sans CJK SC',sans-serif}
:lang(zh) h1,:lang(zh) h2,:lang(zh) h3,:lang(zh) strong {font-weight:400}
:lang(ar) {font-family:'Noto Sans Arabic',sans-serif}
body {margin:0}
main {max-width:190mm;margin:auto}
header {border-block:2px solid #171717;padding-block:3mm;margin-bottom:3mm}
h1,h2,h3,p {margin:0}
h1 {font-size:23pt;line-height:1.22}
header p {margin-top:1mm}
h2 {font-size:14pt;margin:3mm 0 1.3mm}
h3 {font-size:11.5pt;line-height:1.4}
p {margin:0}
.glance {padding:1.8mm 3mm;border-inline-start:1.2mm solid #222}
.grid {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2mm}
.guide > div,.fig {border:1px solid #777;padding:2mm;break-inside:avoid}
.guide p {font-size:10.1pt;line-height:1.39;margin-top:.7mm}
.match {margin:3.5mm 0 1.8mm}
.fig {position:relative;min-width:0;text-align:center}
.fig svg {display:block;width:100%;height:40mm;margin:0 auto}
.fig small {display:block;min-height:10mm;font-size:8.4pt;line-height:1.4}
figcaption {font-weight:bold}
.blank {display:block;border-bottom:1px solid #777;height:7mm;margin:0 2mm 1mm}
figure {margin:0}
.fold {border-block-start:1px dashed #555;margin-top:4mm}
.key {display:flex;flex-wrap:wrap;gap:2mm 8mm}
.observe {border-top:1px solid #777;margin-top:4mm}
.observe p+p {margin-top:2mm}
.write {border-bottom:1px solid #aaa;height:8mm}
footer {border-top:1px solid #777;margin-top:3mm;padding-top:1.5mm;font-size:9pt}
@media screen and (max-width:550px) {main {padding:2mm}.fig svg {height:30mm}}
"""

# Each petiole begins at the specified node. Coordinates are shared across locales.
def blade(x, y, angle, scale=1):
    return (f'<g transform="translate({x} {y}) rotate({angle}) scale({scale})">'
            '<path d="M0 0H13 M13 0Q30 -13 54 0Q30 13 13 0Z M13 0H48"/></g>')

NODES={
    'A':[(55,31,(-17,197)),(55,83,(-17,197))],
    'B':[(55,28,(-20,200,82)),(55,77,(-20,200,82))],
    'C':[(55,25,(-17,)),(55,57,(197,)),(55,89,(-17,))],
}
PATTERNS={'A':'opposite','B':'whorled','C':'alternate'}

def draw(label):
    nodes=NODES[label]
    shp=['<path d="M55 8V111" stroke-width="2.2"/>']
    for x,y,angles in nodes:
        for angle in angles:
            scale=.44 if angle==82 else .83
            shp.append(blade(x,y,angle,scale))
        shp.append(f'<circle cx="{x}" cy="{y}" r="2.2" fill="#171717"/>')
    if label=='B':
        shp.append('<rect x="113" y="31" width="60" height="61" rx="5" stroke-dasharray="2.6 2.6" stroke="#666"/>')
        for a in (-90,30,150):
            shp.append(blade(143,63,a,.49))
        shp.append('<circle cx="143" cy="63" r="2.7" fill="#171717"/>')
    box='0 0 176 116' if label=='B' else '0 0 110 116'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" aria-hidden="true">'
            '<g fill="none" stroke="#171717" stroke-width="1.45" stroke-linejoin="round" stroke-linecap="round">'
            +''.join(shp)+'</g></svg>')

def page(t, l):
    v=lambda k:escape(t[k],quote=True)
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    guide=''.join(f'<div><h3>{v(k)}</h3><p>{v(k+"_desc")}</p></div>' for k in ('alternate','opposite','whorled'))
    cards=''.join(f'<figure class="fig"><figcaption><bdi>{k}</bdi></figcaption>{draw(k)}<small>'
                  f'{v("above") if k=="B" else ""}</small><span class="blank"></span></figure>' for k in NODES)
    key=''.join(f'<span><bdi>{k}</bdi> · {v(PATTERNS[k])}</span>' for k in NODES)
    return f"""<!doctype html><html lang="{loc}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{v('title')}</title><style>{CSS}</style><main>
<header><h1>{v('title')}</h1><p>{v('summary')}</p></header><p class="glance">{v('start')}</p>
<h2>{v('guide')}</h2><div class="guide grid">{guide}</div>
<p class="match"><strong>{v('match')}</strong></p><div class="grid">{cards}</div>
<section class="fold"><h2>{v('answers')}</h2><div class="key">{key}</div></section>
<section class="observe"><h2>{v('observe')}</h2><p>{v('observe_desc')}</p><p>{v('alternative')}</p><div class="write"></div></section>
<footer>{v('instructions')} · <bdi>CC0 1.0</bdi></footer></main></html>
"""

if __name__=='__main__':
    for f in sorted((BASE/'translations').glob('*.json')):
        out=BASE/'editions'/f.stem
        out.mkdir(parents=True,exist_ok=True)
        (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
