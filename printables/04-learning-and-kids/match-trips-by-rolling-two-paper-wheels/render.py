from pathlib import Path
from html import escape
from fractions import Fraction
from xml.etree import ElementTree as ET
import json
s,l=1,2
assert l/s==2 and Fraction(3*s,l)==Fraction(3,2)
def svg():
 p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 163 66" dir="ltr" aria-hidden="true">','<path d="M26 10v44 M132 10v44" stroke="#555" stroke-width=".5" stroke-dasharray="1.8 1.7"/><path d="M20 27h123m-123 23h123" stroke="#222" stroke-width=".55" fill="none"/>']
 for r,y in [(7,27),(3.5,50)]:
  p += [f'<circle cx="26" cy="{y-r}" r="{r}" fill="white" stroke="#111" stroke-width=".7"/><circle cx="26" cy="{y-.6}" r="1.0" fill="#111"/><path d="M46 {y-4}h69m-2 -1.8 2 1.8-2 1.8" stroke="#222" stroke-width=".55" fill="none"/>']
 # Diagram deliberately not a to-scale track for the displayed diameters.
 p+=['</svg>'];out=''.join(p);ET.fromstring(out);return out
style='''@page{size:A4;margin:16mm}body{margin:0;color:#161616;font:13pt/1.44 "Noto Sans",sans-serif}h1{font-size:25pt;line-height:1.07;margin:0 0 5mm}p{margin:4mm 0}.wheel svg{width:160mm;height:auto;display:block;margin:0 auto}.check{border-top:1px dashed #666;padding-top:3mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 loc=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(loc,loc);dr='rtl' if loc=='ar' else 'ltr'
 t,a,b,c,d,e=map(escape,ls)
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="wheel">{svg()}</div><p>{b}</p><p>{c}</p><p class="check">{d}</p><p>{e}</p></html>'
 p=Path('editions')/loc;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
