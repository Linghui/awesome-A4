from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json
def scale():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 163" dir="ltr" aria-hidden="true"><rect x="3" y="2" width="42" height="156" stroke="#333" stroke-width=".55" fill="none" stroke-dasharray="1.5 .8"/>']
 for n in range(6):
  y=148-n*24
  s.append(f'<path d="M8 {y}H40" stroke="#222" stroke-width=".62"/><text x="24" y="{y-2}" font-size="7.6" font-weight="700" text-anchor="middle">{n}</text>')
 s.append('</svg>');r=''.join(s);ET.fromstring(r);return r
style='''@page{size:A4;margin:16mm}body{margin:0;color:#171717;font:12.4pt/1.39 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.1;margin:0 0 4mm}p{margin:3.8mm 0}.layout{display:flex;align-items:start;gap:6mm}.body{flex:1}.strip svg{width:47mm;height:auto;display:block;font-family:"Noto Sans",sans-serif}.check{border-top:1px dashed #666;padding-top:2.1mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lg={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d=map(escape,ls)
 o=f'<!doctype html><html lang="{lg}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><div class="layout"><div class="body"><p>{a}</p><p>{b}</p><p>{c}</p><p class="check">{d}</p></div><div class="strip">{scale()}</div></div></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(o)
