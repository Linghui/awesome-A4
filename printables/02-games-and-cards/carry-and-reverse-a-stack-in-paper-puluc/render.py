from pathlib import Path
from html import escape
from xml.etree import ElementTree as ET
import json
scores=[4,0,2,3,5]
def move(s,homes,out,side,idx,n):
 s=dict(s);homes=list(homes);out=list(out)
 start,far,delta=(0,9,1) if side==0 else (9,0,-1)
 if idx==start:
  assert homes[side]>0;homes[side]-=1;piece=(side,)
 else:
  piece=s.pop(idx);assert piece[0]==side
 dst=idx+delta*n
 if (dst-far)*delta>=0:
  homes[side]+=piece.count(side);out[1-side]+=piece.count(1-side)
 else:
  other=s.get(dst,());assert not other or other[0]!=side
  s[dst]=piece+other
 return s,homes,out
s,h,o={},[3,3],[0,0]
for side,idx in ((0,0),(1,9),(0,3),(1,9)):s,h,o=move(s,h,o,side,idx,3)
assert s.get(6)==(1,0,1)
s,h,o=move(s,h,o,1,6,3);s,h,o=move(s,h,o,1,3,4)
assert h==[2,3] and o==[1,0] and not s
def art():
 p=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 174 44" dir="ltr" aria-hidden="true"><path d="M19 8h136v14H19z']
 for i in range(1,8):p.append(f' M{19+17*i} 8v14')
 p.append('" fill="none" stroke="#222" stroke-width=".58"/>')
 for i in range(8):p.append(f'<text x="{27.5+17*i}" y="16.9" text-anchor="middle" font-size="5">{i+1}</text>')
 p.append('<circle cx="9" cy="14" r="2.4" fill="none" stroke="#222"/><rect x="162" y="11" width="5.5" height="5.5" fill="none" stroke="#222"/><path d="M5 23h8m-2-2 2 2-2 2m157-2h-8m2-2-2 2 2 2" fill="none" stroke="#222" stroke-width=".67"/>')
 for i in range(6):
  x=36+17*i; y=30
  p.append(f'<rect x="{x}" y="{y}" width="11" height="11" fill="none" stroke="#666" stroke-width=".4" stroke-dasharray="1.2 .7"/>')
  p.append(f'<circle cx="{x+5.5}" cy="{y+5.5}" r="2.7" fill="none" stroke="#222" stroke-width=".75"/>' if i<3 else f'<rect x="{x+2.8}" y="{y+2.8}" width="5.4" height="5.4" fill="none" stroke="#222" stroke-width=".75"/>')
 u=''.join(p)+'</svg>';ET.fromstring(u);return u
style='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.4pt/1.36 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.09;margin:0 0 4mm}p{margin:3mm 0}.mat svg{width:167mm;height:auto;display:block;margin:2mm auto;font-family:"Noto Sans",sans-serif}table{border-collapse:collapse;margin:2mm auto;direction:ltr}td,th{width:20mm;text-align:center;border:.25mm solid #444;padding:1mm}.check{border-top:1px dashed #666;padding-top:2mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
table='<table><thead><tr>'+''.join(f'<th scope="col">{i}</th>' for i in range(5))+'</tr></thead><tbody><tr>'+''.join(f'<td>{n}</td>' for n in scores)+'</tr></tbody></table>'
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,e=map(escape,ls)
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><div class="mat">{art()}</div><p>{b}</p>{table}<p>{c}</p><p class="check">{d}</p><p>{e}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
