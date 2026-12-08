from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json,re
def score(batter,bowler):
 s=0
 for a,b in zip(batter[:5],bowler[:5]):
  if a==b:break
  s+=a
 return s
assert score([3,2,1],[1,3,1])==5 and score([3]*6,[1]*6)==15 and score([1],[1])==0
def cards():
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 162 51" dir="ltr" aria-hidden="true">']
 for y in (4,28):
  for i in range(3):
   x=22+44*i
   s.append(f'<rect x="{x}" y="{y}" width="24" height="18" rx="1" fill="none" stroke="#444" stroke-width=".59" stroke-dasharray="1.3 .7"/><text x="{x+12}" y="{y+13}" font-size="9" font-weight="600" text-anchor="middle">{i+1}</text>')
 s.append('</svg>');u=''.join(s);ET.fromstring(u);return u
style='''@page{size:A4;margin:16mm}body{margin:0;color:#161616;font:12.4pt/1.41 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.1;margin:0 0 4mm}p{margin:3.8mm 0}.board svg{width:161mm;height:auto;display:block;margin:3mm auto;font-family:"Noto Sans",sans-serif}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d=map(escape,ls)
 if l=='ar':
  for v in ('3، 2، 1','1، 3، 1','3 + 2 = 5'):d=d.replace(v,f'<bdi dir="ltr">{v.replace("،",",")}</bdi>')
 s=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="board">{cards()}</div><p>{b}</p><p>{c}</p><p class="check">{d}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(s)
