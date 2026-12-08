from pathlib import Path
from itertools import combinations
from html import escape
from xml.etree import ElementTree as ET
import json,re
board=[8,1,6,3,5,7,4,9,2];paths=[board[i:i+3] for i in (0,3,6)]+[board[i::3] for i in (0,1,2)]+[[board[0],board[4],board[8]],[board[2],board[4],board[6]]]
assert {tuple(sorted(t)) for t in paths}=={t for t in combinations(range(1,10),3) if sum(t)==15}
assert sum([8,1,6])==15 and len(set([8,4,1,2,6]))==5
def mat(xs):
 p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 111 55" dir="ltr" aria-hidden="true"><path d="M31 4h48v48H31z M47 4v48m16-48v48M31 20h48m-48 16h48" stroke="#222" stroke-width=".58" fill="none"/>']
 for i,x in enumerate(xs):
  xx=31+(i%3)*16; yy=4+(i//3)*16
  p.append(f'<text x="{xx+4.5:g}" y="{yy+6:g}" font-size="5.4" text-anchor="middle">{x}</text>')
 s=''.join(p)+'</svg>'.replace('\\/','/');ET.fromstring(s);return s
style='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.4pt/1.4 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.1;margin:0 0 4mm}p{margin:3.1mm 0}h2{font-size:13pt;margin:2.5mm 0;text-align:center}.mat svg{font-family:"Noto Sans",sans-serif;display:block;width:113mm;height:auto;margin:0 auto}.check{border-top:1px dashed #666;padding-top:2.2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,h,i=map(escape,ls)
 if l=='ar':
  c=c.replace('8 + 1 + 6 = 15','<bdi dir="ltr">8 + 1 + 6 = 15</bdi>')
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><h2>{h}</h2><div class="mat">{mat(range(1,10))}</div><p>{c}</p><p class="check">{d}</p><h2>{i}</h2><div class="mat">{mat(board)}</div></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
