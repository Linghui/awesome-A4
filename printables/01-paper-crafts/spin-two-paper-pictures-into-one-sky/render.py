from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json
# Printed centers 37 and 99. Fold x=68, so the centers coincide.
assert 2*68-99==37
def image():
 s='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 136 62" dir="ltr" aria-hidden="true">
 <g stroke="#161616" fill="none" stroke-width=".58" stroke-linecap="round" stroke-linejoin="round">
 <rect x="6" y="4" width="124" height="54"/>
 <path d="M68 4v54" stroke="#666" stroke-dasharray="1.7 1.2"/>
 <path d="M37 54v4M99 54v4" stroke="#444"/>
 <path d="M24 31c-8 0-9-9-2-11 1-6 10-8 14-4 5-6 14-2 15 4 7 1 10 11 1 11z" stroke-width=".97"/>
 <path d="M87 34v4m12-4v4m12-4v4m-18 2v4m12-4v4m-18 1v4m12-4v4m12-4v4" stroke-width="1.1"/>
 </g></svg>''';ET.fromstring(s);return s
style='''@page{size:A4;margin:16mm}body{margin:0;color:#161616;font:13pt/1.42 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.08;margin:0 0 4mm}p{margin:4mm 0}.board svg{width:160mm;height:auto;display:block;margin:5mm auto 1mm}.caption{text-align:center;font-weight:600;margin-top:0}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,cap=map(escape,ls)
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><p>{c}</p><p>{d}</p><div class="board">{image()}</div><p class="caption">{cap}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
