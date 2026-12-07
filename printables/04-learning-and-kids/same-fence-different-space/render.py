from pathlib import Path
from html import escape
import re,json
D=Path(__file__).resolve().parent
cases=((5,1),(4,2),(3,3))
def bounds(w,h):
 cells={(x,y) for x in range(w) for y in range(h)}
 sides=sum((x+a,y+b) not in cells for x,y in cells for a,b in ((1,0),(-1,0),(0,1),(0,-1)))
 return sides,len(cells)
assert [bounds(*r) for r in cases]==[(12,5),(12,8),(12,9)]
assert bounds(1,5)==bounds(*cases[0])
U=10
def plot(w,h):
 w,h=w*U,h*U
 left=(58-w)/2;top=32-h
 inner=''.join(f'M{left+i} {top}v{h}' for i in range(U,w,U))+''.join(f'M{left} {top+i}h{w}' for i in range(U,h,U))
 return f'<svg viewBox="0 0 58 35" aria-hidden="true"><path d="{inner}" stroke="#666" stroke-width=".45" fill="none"/><rect x="{left}" y="{top}" width="{w}" height="{h}" stroke="#161616" stroke-width="1.1" fill="none" stroke-linejoin="round"/></svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#181818;font:11.6pt/1.43 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.3}h2{font-size:13.3pt;margin-bottom:.8mm}header{border-block-end:.4mm solid #333;padding-bottom:2.4mm;margin-bottom:3.1mm}.print{font-size:9.1pt;margin-top:.7mm}.plots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3mm;margin:2.5mm 0}.model{border:.23mm solid #777;text-align:center;padding:1.6mm 1mm;display:flex;flex-direction:column;align-items:center}.model svg{display:block;width:100%;height:auto}.model bdi{font-size:11pt;font-weight:700}.example{border-inline-start:.54mm solid #555;padding-inline-start:2.5mm;margin:2.4mm 0 3.5mm}.qs{margin:1.1mm 0 3.5mm;padding-inline-start:6mm}.qs li{margin-bottom:2mm}.key{border-block-start:.42mm dashed #444;padding-top:1.8mm;font-size:10.2pt}.key h2{font-size:11.1pt}.key ol{margin:0;padding-inline-start:5.8mm}.key li+li{margin-top:1.2mm}footer{font-size:8.6pt;margin-top:2.2mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  v=escape(d[k])
  return re.sub(r'[0-9]+(?: [+×=] [0-9]+)*|(?<![A-Za-z])[ABC](?![A-Za-z])',lambda q:f'<bdi dir="ltr">{q[0]}</bdi>',v) if l=='ar' else v
 models=''.join(f'<div class="model">{plot(w,h)}<bdi dir="ltr">{k}</bdi></div>' for k,(w,h) in zip('ABC',cases))
 q=''.join(f'<li>{e("q"+str(i))}</li>' for i in range(1,4));a=''.join(f'<li>{e("a"+str(i))}</li>' for i in range(1,4))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('rulehead')}</h2><p>{e('rules')}</p><div class="plots">{models}</div><p class="example">{e('example')}</p></section><section><h2>{e('tryhead')}</h2><ol class="qs">{q}</ol></section><section class="key"><h2>{e('answerhead')}</h2><ol>{a}</ol></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
