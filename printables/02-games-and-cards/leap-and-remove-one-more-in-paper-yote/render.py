from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json,re
def step(pos,own,action):
 mode,a,b=action
 assert 0<=b[0]<5 and 0<=b[1]<5 and b not in pos
 pos=dict(pos)
 if mode=='place':
  assert sum(q==own for q in pos.values())<6;pos[b]=own;return pos
 assert pos[a]==own
 mid=((a[0]+b[0])//2,(a[1]+b[1])//2)
 assert abs(a[0]-b[0])+abs(a[1]-b[1])==2 and (a[0]==b[0] or a[1]==b[1]) and pos[mid]!=own
 del pos[a];del pos[mid];pos[b]=own
 return pos
s={}
for i,b in enumerate(((0,1),(1,1),(4,4),(4,3))):s=step(s,i%2,('place',None,b))
s=step(s,0,('jump',(0,1),(2,1)));assert s[(4,3)]==1;del s[(4,3)]
assert s=={(4,4):0,(2,1):0}
def board():
 parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 93" dir="ltr" aria-hidden="true">','<path stroke="#222" fill="none" stroke-width=".6" d="']
 for i in range(6): parts.append(f"M{18+i*15} 13v75 M18 {13+i*15}h75 ")
 parts.append('"/>')
 for i in range(5):
  parts.append(f'<text x="{25.5+i*15}" y="8.7" text-anchor="middle" font-size="5">{chr(i+65)}</text><text x="12" y="{22+i*15}" text-anchor="middle" font-size="5">{i+1}</text>')
 for i in range(12):
  x=112+16*(i%3); y=17+15*(i//3)
  parts.append(f'<rect x="{x}" y="{y}" width="11" height="11" fill="none" stroke="#777" stroke-width=".35" stroke-dasharray="1 .8"/>')
  parts.append(f'<circle cx="{x+5.5}" cy="{y+5.5}" r="3" fill="none" stroke="#222" stroke-width=".75"/>' if i<6 else f'<rect x="{x+2.5}" y="{y+2.5}" width="6" height="6" fill="none" stroke="#222" stroke-width=".75"/>')
 s=''.join(parts)+'</svg>';ET.fromstring(s);return s
style='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.3pt/1.39 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.09;margin:0 0 4mm}p{margin:3mm 0}.mat svg{width:166mm;height:auto;display:block;margin:2mm auto;font-family:"Noto Sans",sans-serif}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,e=map(escape,ls)
 if l=='ar':d=re.sub(r'[A-E][1-5]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',d)
 s=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p><div class="mat">{board()}</div><p>{c}</p><p class="check">{d}</p><p>{e}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(s)
