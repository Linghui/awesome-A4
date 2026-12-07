#!/usr/bin/env python3
"""Build seven self-contained, fully editable A4 HTML sheets."""
from pathlib import Path
from html import escape
import json
BASE=Path(__file__).resolve().parent
# Same index space as translations/clues. Board visual order reverses for Arabic.
SHAPES=['circle','triangle','square','circle','triangle','square','circle','triangle','square']
FILLS=['dots','lines','clear','lines','clear','dots','clear','dots','lines']
BOARD=[4,3,5,8,0,2,6,7,1]
assert sorted(BOARD)==list(range(9))
assert len(set(zip(SHAPES,FILLS)))==9
OUTLINES={'circle':'<circle cx="28" cy="28" r="19"/>','triangle':'<path d="M28 6 49 46H7Z"/>','square':'<rect x="9" y="9" width="38" height="38"/>'}
DOTS={'circle':[(28,19),(20,28),(36,28),(28,37)],'triangle':[(28,24),(21,37),(35,37)],'square':[(20,19),(36,19),(20,36),(36,36)]}
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#161616;background:white;font:10.6pt/1.31 Arial,"Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;height:297mm;padding:10mm 11mm;margin:auto}h1{font-size:24pt;line-height:1.12;margin:0 0 1mm}p{margin:0}.summary{font-size:12pt}.quick{border-bottom:1px solid #333;padding:1.6mm 0;margin-bottom:2.2mm;font-size:10pt;font-weight:bold}.r p+p{margin-top:1mm}.example{margin:2mm 0;font-size:10pt;border-inline-start:2px solid #333;padding-inline-start:2.4mm}.board{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,42mm);border:1.8px solid #222;margin:3mm auto;width:155mm}.cell{display:grid;place-items:center;border-inline-end:1px solid #444;border-bottom:1px solid #444;position:relative}.cell:nth-child(3n){border-inline-end:none}.cell:nth-child(n+7){border-bottom:none}.tick{width:5mm;height:5mm;border:1px solid #5a5a5a;position:absolute;inset-block-start:3mm;inset-inline-end:3mm}.cell svg{width:28mm;height:28mm}.cluebox{border:1px dashed #555;padding:2mm 3mm;margin-top:2.6mm}.cluebox h2{font-size:12pt;margin:0 0 .8mm}.clues{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.7mm 2mm;font-size:9.7pt}.clues p{display:flex;gap:1.3mm;align-items:baseline}.clues b{font-size:9pt;min-width:3.5mm}footer{margin-top:2.55mm;font-size:9pt}footer b{white-space:nowrap}html[dir=rtl] body{font-family:"DejaVu Sans","Noto Sans Arabic",sans-serif}html[dir=rtl] h1{line-height:1.3}'''
def icon(i):
    shape,fill=SHAPES[i],FILLS[i]
    o=OUTLINES[shape]
    if fill=='lines':
        decoration=f'<defs><clipPath id="s{i}">{o}</clipPath></defs><path clip-path="url(#s{i})" d="M0 7H56M0 17H56M0 27H56M0 37H56M0 47H56" stroke="#222" stroke-width="1.7"/>'
    elif fill=='dots':
        decoration=''.join(f'<circle cx="{x}" cy="{y}" r="2.5"/>' for x,y in DOTS[shape])
    else:
        decoration=''
    return f'<svg viewBox="0 0 56 56" aria-hidden="true">{decoration}<g stroke="#202020" stroke-linejoin="round" stroke-width="2.3" fill="none">{o}</g></svg>'
for p in sorted((BASE/'translations').glob('*.json')):
    l=p.stem; d=json.loads(p.read_text()); ar=l=='ar'; lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    e=lambda k:escape(d[k],quote=True)
    assert len(d['clues'])==9 and len(set(d['clues']))==9
    cells=''.join(f'<div class="cell" role="img" aria-label="{escape(d["clues"][i],quote=True)}"><span class="tick" aria-hidden="true"></span>{icon(i)}</div>' for i in BOARD)
    clues=''.join(f'<p><b>{chr(0x660+i) if ar else i}.</b><span>{escape(c)}</span></p>' for i,c in enumerate(d['clues'],1))
    target=BASE/'editions'/l; target.mkdir(parents=True,exist_ok=True)
    (target/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{'rtl' if ar else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main><h1>{e('title')}</h1><p class="summary">{e('summary')}</p><p class="quick">{e('quick')}</p><section class="r"><p>{e('r1')}</p><p>{e('r2')}</p><p>{e('r3')}</p></section><p class="example">{e('try')}</p><section class="board">{cells}</section><section class="cluebox"><h2>{e('cluehead')}</h2><div class="clues">{clues}</div></section><footer>{e('footer')} <b dir="ltr">A4 · CC0 1.0</b></footer></main></html>\n''')
