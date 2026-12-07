from pathlib import Path
from html import escape
import re,json
from fractions import Fraction
D=Path(__file__).resolve().parent
data=(('A',(2,3,4)),('B',(0,3,6)))
assert [sum(p) for _,p in data]==[9,9]
assert [Fraction(sum(p),len(p)) for _,p in data]==[3,3]
assert [max(p)-min(p) for _,p in data]==[2,6]
X=tuple(11+v*23 for v in range(7))
def axis(vals):
 ticks=''.join(f'<path d="M{x} 10V15" stroke="#444" stroke-width=".65"/><text x="{x}" y="20" text-anchor="middle" direction="ltr" font-family="sans-serif" font-size="5">{v}</text>' for v,x in enumerate(X))
 dots=''.join(f'<circle cx="{X[v]}" cy="5.1" r="2.35" fill="#1a1a1a"/>' for v in vals)
 return f'<svg viewBox="0 0 160 22" aria-hidden="true" direction="ltr"><path d="M{X[0]} 12H{X[-1]}" stroke="#333" stroke-width=".7"/>{ticks}{dots}</svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#181818;font:11.35pt/1.42 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,h3,p{margin:0}h1{font-size:23pt;line-height:1.3}h2{font-size:13.3pt;margin-bottom:.7mm}header{border-block-end:.4mm solid #333;padding-bottom:2.3mm;margin-bottom:3mm}.print{font-size:9pt;margin-top:.75mm}.plots{margin-top:2mm;border:.27mm solid #555;padding:1.7mm 2.5mm}.plot+.plot{border-block-start:.22mm solid #777;margin-top:1mm;padding-top:1mm}.plot h3{font-size:10.7pt}.plot svg{display:block;width:100%;height:21mm}.mean{margin:3.1mm 0 3.7mm}.mean p+p{margin-top:1.5mm}.questions{padding-inline-start:6mm;margin:1.25mm 0 3mm}.questions li+li{margin-top:1.1mm}.key{border-block-start:.4mm dashed #555;padding-top:2mm;font-size:10pt}.key h2{font-size:11.2pt}.key ol{margin:0;padding-inline-start:6mm}.key li+li{margin-top:.85mm}footer{font-size:8.5pt;margin-top:2.5mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.49}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  v=escape(d[k])
  return re.sub(r'[0-9]+(?: [÷=−] [0-9]+)*|(?<![A-Za-z])[AB](?![A-Za-z])',lambda q:f'<bdi dir="ltr">{q[0]}</bdi>',v) if l=='ar' else v
 plots=''.join(f'<div class="plot"><h3>{e("group")} <bdi dir="ltr">{k}</bdi></h3>{axis(values)}</div>' for k,values in data)
 def items(key):
  return ''.join(f'<li>{e(key+str(n))}</li>' for n in range(1,4))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('readhead')}</h2><p>{e('read')}</p><div class="plots">{plots}</div></section><section class="mean"><h2>{e('whyhead')}</h2><p>{e('why')}</p><p>{e('range')}</p></section><section><h2>{e('tryhead')}</h2><ol class="questions">{items('q')}</ol></section><section class="key"><h2>{e('answerhead')}</h2><ol>{items('a')}</ol></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
