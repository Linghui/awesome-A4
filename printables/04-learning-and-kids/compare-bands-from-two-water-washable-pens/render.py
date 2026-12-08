from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json,re
def scheme():
 s='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 139 53" dir="ltr" aria-hidden="true"><g stroke="#222" fill="none" stroke-width=".65"><path d="M44 28h49l-5 22H49z"/><rect x="64" y="5" width="10" height="38" fill="white"/><path d="M64 33h10" stroke-dasharray="1 .7"/><circle cx="69" cy="31.8" r="1.45" fill="#222"/><path d="M46 39h45" stroke-dasharray="2 1"/></g></svg>'''
 ET.fromstring(s);return s
style='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.3pt/1.4 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.09;margin:0 0 4mm}p{margin:3.8mm 0}.lab{border:1px solid #888;width:145mm;margin:4mm auto;padding-bottom:1.8mm;text-align:center}.lab svg{width:128mm;height:auto;display:block;margin:0 auto}.caption{margin:0;font-size:10.5pt}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 dl={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,e,f=map(escape,ls)
 if l=='ar':b,d=[re.sub('[AB]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',v) for v in (b,d)]
 s=f'<!doctype html><html lang="{dl}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><div class="lab">{scheme()}<p class="caption">{e} · {f}</p></div><p>{c}</p><p class="check">{d}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(s)
