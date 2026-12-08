from pathlib import Path
import json
from html import escape
from xml.etree import ElementTree as ET
def draw():
 s='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 48" dir="ltr" aria-hidden="true">
 <g fill="none" stroke="#181818" stroke-width=".75" stroke-linejoin="round" stroke-linecap="round">
 <path d="M20 24l4 16h24l4-16 M18 24h36 M12 22h48v2H12z M29 17l3-5h11l2 5v5H29z M29 17h16 M32 12v5 M7 41h59"/>
 <path d="M89 24l4 16h24l4-16 M87 24h36 M76 41h59 M97 17l3-5h11l2 5v5H97z M97 17h16 M100 12v5"/>
 <path d="M119 21h38v2h-38z M125 15h25m-4-3 4 3-4 3"/>
 </g></svg>''';ET.fromstring(s);return s
style='''@page{size:A4;margin:16mm}body{margin:0;color:#171717;font:13pt/1.4 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.1;margin:0 0 4mm}p{margin:4mm 0}.draw svg{display:block;width:157mm;height:auto;margin:2mm auto}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d=map(escape,ls)
 s=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="draw">{draw()}</div><p>{b}</p><p>{c}</p><p class="check">{d}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(s)
