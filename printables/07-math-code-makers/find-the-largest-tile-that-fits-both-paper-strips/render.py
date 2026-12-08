from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
from math import gcd
def run(a,b):
 while a!=b:
  if a>b:a-=b
  else:b-=a
 return a
assert run(18,12)==6 and run(20,14)==2
assert all(run(a,b)==gcd(a,b) for a in range(1,21) for b in range(1,21))
def art():
 x0,k=12,7.45
 def label(x,y,v):return f'<text x="{x}" y="{y}">{v}</text>'
 s=[]
 for lab,y in (('A',23),('B',42)):
  s.extend((label(5,y+5,lab),f'<path d="M{x0} {y}h149" stroke="#171717" stroke-width=".7"/>'))
  for i in range(21):
   x=x0+i*k
   s.extend((f'<path d="M{x} {y}v{5 if i%5==0 else 3.2}" stroke="#333" stroke-width=".42"/>',label(x,y+10,i)))
 for y,length,qty in ((62,18,3),(74,12,2)):
  s.append(f'<rect x="{x0}" y="{y}" width="{length*k}" height="8" fill="none" stroke="#222" stroke-width=".52"/>')
  for n in range(qty):
   x=x0+6*k*n
   if n:s.append(f'<path d="M{x} {y}v8" stroke="#222" stroke-width=".5"/>')
   s.append(label(x+3*k,y+6,'6'))
  s.append(label(x0+length*k+7,y+6,length))
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 9 173 76" direction="ltr" aria-hidden="true"><g font-size="4.5" text-anchor="middle" font-family="Noto Sans,sans-serif" fill="#252525">'+''.join(s)+'</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.6pt/1.40 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:25pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.5mm}svg{width:100%;height:80mm;display:block;direction:ltr;margin:3mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.48}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem; v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header>{art()}<p>{e(2)}</p><p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
