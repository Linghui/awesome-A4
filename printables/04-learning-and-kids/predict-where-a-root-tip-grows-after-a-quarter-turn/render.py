from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
choices={"A":16,"B":-16}
assert choices["A"]>0>choices["B"]
def art():
 z=[]
 def txt(x,y,s):return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="middle">{s}</text>'
 def panel(x,y,label,tilted,tip=0):
  z.append(f'<g transform="translate({x} {y})"><rect x="1" y="1" width="80" height="45" rx="3" fill="none" stroke="#555" stroke-width=".36"/>'+txt(8,7,label))
  z.append('<path d="M72 13v17m-2.7-3.1L72 30l2.7-3.1" fill="none" stroke="#222" stroke-width=".65" stroke-linejoin="round"/>')
  z.append('<g transform="translate(28 20)"><g'+(' transform="rotate(-90)"' if tilted else '')+'><rect x="-12" y="-10" width="26" height="30" rx="2.5" fill="none" stroke="#777" stroke-dasharray="1.5 1.1" stroke-width=".4"/><path d="M0 0C-4 -1 -5 -6 -1 -7C4 -8 6 -2 0 0Z" fill="white" stroke="#222" stroke-width=".65"/><path d="M0 0C-1.8 4 2.1 8 0 16" stroke="#222" fill="none" stroke-width=".76" stroke-linecap="round"/></g>')
  if tip:
   h=1 if tip>0 else -1
   z.append(f'<path d="M16 0C25 {2*h} 30 {4*h} 30 {16*h}" stroke="#222" stroke-width="1.09" stroke-linecap="round" fill="none"/>')
  z.append('</g></g>')
 panel(0,0,'1',False)
 panel(87,0,'2',True)
 panel(0,49,'A',True,choices['A']//16)
 panel(87,49,'B',True,choices['B']//16)
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 97" direction="ltr" aria-hidden="true"><g fill="#171717" font-family="Noto Sans,sans-serif" font-size="5">'+''.join(z)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:12pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:12mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.22}header{border-bottom:.35mm solid #333;padding-bottom:2.5mm;margin-bottom:3mm}header p,p+p{margin-top:2mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:96mm;margin:2mm 0;direction:ltr}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.51}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text());assert len(v)==7
 def e(i):
  s=escape(v[i])
  return re.sub(r'A4|[AB]|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{art()}<p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
