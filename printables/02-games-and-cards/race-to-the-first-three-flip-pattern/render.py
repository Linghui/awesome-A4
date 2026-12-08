from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
def result(seq):
 window=[]
 for i,c in enumerate(seq[:12],1):
  window=(window+[c])[-3:]
  if ''.join(window) in ('CCT','TCC'):
   return i,'A' if ''.join(window)=='CCT' else 'B'
 return min(len(seq),12),None
assert result('CTCC')==(4,'B') and result('CCT')==(3,'A') and result('CT'*6)==(12,None)
def board():
 b='<svg viewBox="0 0 174 56" xmlns="http://www.w3.org/2000/svg"><g font-family="DejaVu Sans, sans-serif" text-anchor="middle" font-size="4">'
 def symbol(x,y,k):
  if k=='C': return f'<circle cx="{x}" cy="{y}" r="2.5" fill="none" stroke="#333" stroke-width=".5"/>'
  return f'<path d="M{x} {y-2.9}L{x+3} {y+2.5}H{x-3}Z" fill="none" stroke="#333" stroke-width=".5"/>'
 for j,(lab,pattern) in enumerate([('A','CCT'),('B','TCC')]):
  x=31+j*87
  b+=f'<text x="{x}" y="8">{lab}</text>'
  for i,k in enumerate(pattern): b+=symbol(x+10+10*i,6.5,k)
 for j,k in enumerate('CT'):
  y=15+j*13
  b+=symbol(28,y+6.4,k)
  for i in range(3):b+=f'<rect x="{38+38*i}" y="{y}" width="34" height="11.5" fill="none" stroke="#444" stroke-width=".45"/>'
 for i in range(12):
  x=6+13.5*i
  b+=f'<rect x="{x}" y="45" width="13" height="10" fill="none" stroke="#444" stroke-width=".32"/><text x="{x+6.5}" y="51.3">{i+1}</text>'
 return b+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#171717;font:11.6pt/1.43 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3.5mm}header p,p+p{margin-top:1.6mm}.small,footer{font-size:9.3pt}svg{width:100%;height:60mm;direction:ltr;display:block;margin:2mm 0}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.55}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{board()}<p>{e(4)}</p><p>{e(5)}</p><p class="key">{e(6)}</p><footer><bdi>AwesomeA4 · Penney’s game · CC0 1.0</bdi></footer></main></html>\n''')
