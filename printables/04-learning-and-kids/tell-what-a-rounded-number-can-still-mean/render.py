from pathlib import Path
from html import escape
import re,json
D=Path(__file__).resolve().parent
def rounded(n):
 assert isinstance(n,int) and n>=0
 return ((n+5)//10)*10
assert [n for n in range(101) if rounded(n)==50]==list(range(45,55))
assert [n for n in range(101) if rounded(n)==30]==list(range(25,35))
assert tuple(map(rounded,(44,55,24,35)))==(40,60,20,40)
def axis():
 bits=[]
 for n in range(44,56):
  x=9+(n-44)*13
  paint='#1e1e1e' if rounded(n)==50 else '#fff'
  bits.append(f'<g data-count="{n}" data-possible="{str(rounded(n)==50).lower()}"><path d="M{x} 8V17" stroke="#4b4b4b" stroke-width=".56"/><circle cx="{x}" cy="12.5" r="2.55" stroke="#202020" fill="{paint}" stroke-width=".7"/><text x="{x}" y="24" text-anchor="middle" font-size="5.4" font-family="sans-serif">{n}</text></g>')
 return f'<svg viewBox="0 0 161 28" class="axis" direction="ltr" aria-hidden="true"><path d="M3 12.5H158" stroke="#505050" stroke-width=".55"/>{"".join(bits)}</svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#171717;font:11.65pt/1.43 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.28}h2{font-size:13.2pt;margin-bottom:.7mm}header{border-block-end:.4mm solid #333;padding-bottom:2.45mm;margin-bottom:3.15mm}.print{font-size:9.2pt;margin-top:.75mm}section{margin-bottom:3.65mm}.graph{border:.29mm solid #555;padding:2.1mm 2.5mm}.axis{width:100%;height:31mm;display:block;direction:ltr}.questions{margin:1.1mm 0 0;padding-inline-start:6mm}.questions li+li{margin-top:2.1mm}.key{border-block-start:.4mm dashed #444;padding-top:1.85mm;font-size:10.25pt}.key h2{font-size:11.2pt}.key ol{margin:0;padding-inline-start:6mm}.key li+li{margin-top:1.1mm}footer{font-size:8.5pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  s=escape(d[k])
  return re.sub(r'[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 def li(fields):
  return ''.join(f'<li>{e(k)}</li>' for k in fields)
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('rulehead')}</h2><p>{e('rule')}</p></section><section class="graph"><h2>{e('graphhead')}</h2><p>{e('graph')}</p>{axis()}</section><section><h2>{e('tryhead')}</h2><ol class="questions">{li(('q1','q2','q3'))}</ol></section><section class="key"><h2>{e('answerhead')}</h2><ol>{li(('a1','a2','a3'))}</ol></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
