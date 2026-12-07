#!/usr/bin/env python3
import json
from html import escape
from pathlib import Path
P=Path(__file__).resolve().parent
WORDS={p.stem:json.loads(p.read_text(encoding="utf-8")) for p in sorted((P/"translations").glob("*.json"))}
assert set(WORDS)==set("en zh es fr sw pt ar".split())
assert all(len(x)==17 for x in WORDS.values())
meta=json.loads((P/'meta.json').read_text())
assert set(meta['languages'])==set(WORDS) and set(meta['i18n'])==set(WORDS)
CSS="""
@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;color:#151515;background:white}
body{font:11pt/1.32 "Noto Sans","Noto Sans CJK SC","Noto Naskh Arabic",sans-serif}
.sheet{position:relative;width:210mm;height:297mm;padding:12mm}
h1{margin:0;font-size:23pt;line-height:1.16}p{margin:.8mm 0 2mm}
ol{margin:1mm 0 0;padding-inline-start:6mm}li{padding-inline-start:1mm;margin-bottom:1.5mm}
.intro{height:104mm;overflow:visible}
.frame,.strip{position:absolute;direction:ltr;left:12mm;width:186mm}
.frame{top:126mm;height:63mm}.strip{top:209mm;height:34mm}
.art{width:100%;height:100%;position:absolute;inset:0}
.caption,.legend,.center,.edge,.speech,.practice,.foot{position:absolute}
.caption{top:115mm;inset-inline:12mm;font-weight:bold}.legend{top:199mm;inset-inline:12mm;font-weight:bold}
.center,.edge,.speech{text-align:center}.center{left:76.5mm;top:24mm;width:33mm;font-size:9pt}
.edge{top:14mm;width:20mm;font-size:8pt}.left{left:65mm}.right{left:101mm}
.speech{top:1.9mm;width:30mm;height:30mm;display:flex;flex-direction:column;justify-content:center;padding:0 1mm;font-size:10pt;line-height:1.14}
.speech span{display:block;font-size:8.4pt;font-weight:bold;margin-bottom:1.35mm}
.practice{top:255mm;inset-inline:12mm;border-top:1pt solid #555;padding-top:4mm}
.foot{top:277mm;inset-inline:12mm;font-size:8pt;color:#333}
"""
FRAME="""<svg class="art" viewBox="0 0 186 63" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="black" stroke-width=".32"><rect x=".25" y=".25" width="185.5" height="62.5" rx="1.5"/><rect x="76.5" y="16" width="33" height="31" stroke-dasharray="1.6 1.2"/><path d="M74 12.5v38 M112 12.5v38" stroke-width=".55" stroke-dasharray="2 1.1"/>
<path d="M17 34q8-13 16-13t16 13q-4-3-8 0q-4-3-8 0q-4-3-8 0q-4-3-8 0zm16-13v-2m0 13v11q0 5 4 5q4 0 4-3" stroke-width=".65"/><path d="M147 19q-4 6 0 7q4-1 0-7zm11 5q-4 6 0 7q4-1 0-7zm12-6q-4 6 0 7q4-1 0-7zm-17 21q-4 6 0 7q4-1 0-7zm13-3q-4 6 0 7q4-1 0-7z"/></g></svg>"""
STRIP="""<svg class="art" viewBox="0 0 186 34" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><rect x=".25" y=".25" width="185.5" height="33.5" rx="1" fill="none" stroke="black" stroke-width=".34"/><path d="M25 2v30 M59 2v30 M93 2v30 M127 2v30 M161 2v30" stroke="#888" stroke-width=".25" stroke-dasharray=".5 1"/></svg>"""
def build(l,w):
    w=list(map(escape,w))
    rtl=l=='ar'
    direction='rtl' if rtl else 'ltr'
    captions='أبأب' if rtl else 'ABAB'
    numerals='١٢٣٤' if rtl else '1234'
    # Strip is 186mm long; panels have a 34mm pitch. Keep both tabs in front.
    indices=list(range(4))
    if rtl: indices.reverse()
    blocks=''.join(f'<div class="speech" dir="{direction}" style="left:{27+34*k}mm"><span>{numerals[i]} · {captions[i]}</span>{w[13+i]}</div>' for k,i in enumerate(indices))
    return f'''<!doctype html><html lang="{l}" dir="{direction}"><meta charset="utf-8"><title>{w[0]}</title><style>{CSS}</style>
<body><main class="sheet"><section class="intro"><h1>{w[0]}</h1><p>{w[1]}</p><p><strong>{w[2]}</strong></p>
<ol>{''.join('<li>'+v+'</li>' for v in w[3:7])}</ol></section>
<div class="caption">{w[8]}</div><div class="frame">{FRAME}<div class="center">{w[9]}</div><div class="edge left" style="left:53mm">{w[10]}</div><div class="edge right" style="left:113mm">{w[10]}</div></div>
<div class="legend">{w[11]} · <bdi>{'→' if rtl else '←'}</bdi> {w[12]}</div><div class="strip">{STRIP}{blocks}</div>
<div class="practice">{w[7]}</div><footer class="foot">awesome-A4 · CC0 1.0</footer></main></body></html>'''
for l,w in WORDS.items():
    out=P/'editions'/l/'source.html';out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(build(l,w),encoding='utf-8')
