from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
FLOAT=((16,20),(37,28),(28,37),(11,32),(23,24),(43,22),(17,43),(34,46),(12,51),(42,54),(25,55),(31,17))
BOTTOM=tuple((9+4.5*i,65) for i in range(9))
COUNTS={'A':(8,4),'B':(3,9),'C':(12,0)}
assert sorted(COUNTS,key=lambda k:COUNTS[k][1])==list('CAB')
assert all(n+m==12 and len(set(FLOAT[:n]+BOTTOM[:m]))==12 for n,m in COUNTS.values())
def art():
 g=[]
 for i,k in enumerate('ABC'):
  n,m=COUNTS[k]
  g.append(f'<g transform="translate({6+i*60},0)"><text x="27" y="8" text-anchor="middle" font-size="5.5">{k}</text>'
  '<path d="M4 12V67H50V12" fill="none" stroke="#222" stroke-width=".95"/><path d="M4 15H50" stroke="#666" stroke-width=".65"/>')
  for h,v in FLOAT[:n]+BOTTOM[:m]:
   g.append(f'<circle cx="{h}" cy="{v}" r="1.28" fill="#222"/>')
  g.append('</g>')
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 186 72" direction="ltr" aria-hidden="true"><g font-family="Noto Sans,sans-serif" fill="#222">'+''.join(g)+'</g></svg>'

css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.2}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p,p+p{margin-top:2.7mm}svg{width:100%;height:76mm;display:block;direction:ltr;margin:4mm 0}.small,footer{font-size:9.5pt}.key{border-top:.35mm dashed #555;margin-top:4mm;padding-top:2mm}footer{margin-top:4mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i]);return re.sub(r'A4|[ABC]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l; p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(6)}</p></header><p>{e(2)}</p>{art()}<p>{e(3)}</p><p class="key">{e(4)}</p><p>{e(5)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
