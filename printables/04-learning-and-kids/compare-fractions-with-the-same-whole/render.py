from fractions import Fraction
from pathlib import Path
from html import escape
import re,json
D=Path(__file__).resolve().parent
whole=144
same=((1,2),(3,6),(2,3),(4,6))
length=[whole*Fraction(n,k) for n,k in same]
assert length==[72,72,96,96]
other=(72,108)
assert [w*Fraction(1,2) for w in other]==[36,54] and 36<54
def strip(w,n,d,l):
 filled=w*n//d; assert filled==w*Fraction(n,d)
 cuts=''.join(f'M{2+w*i/d:g} 1V8' for i in range(1,d))
 hatch=''.join(f'M{x} 8l7-7' for x in range(-6,2+filled,4))
 curve=f'<path d="{cuts}" fill="none" stroke="#333" stroke-width=".52"/><rect x="2" y="1" width="{w}" height="7" stroke="#202020" stroke-width=".7" fill="none"/>'
 wrapper=' transform="translate(152 0) scale(-1 1)"' if l=='ar' else ''
 return f'<svg viewBox="0 0 152 9" aria-hidden="true"><g{wrapper}><svg x="2" y="1" width="{filled}" height="7" viewBox="2 1 {filled} 7" overflow="hidden"><path d="{hatch}" fill="none" stroke="#444" stroke-width=".45"/></svg>{curve}</g></svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;background:#fff;font:11.25pt/1.39 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.28}h2{font-size:13.4pt;margin-bottom:.8mm}header{border-block-end:.4mm solid #555;padding-bottom:2.4mm;margin-bottom:3mm}.print{font-size:9pt;margin-top:.8mm}section{margin-bottom:3.6mm}.chart{margin:2.3mm 0;display:grid;gap:1.1mm}.row{display:grid;grid-template-columns:34mm 1fr;align-items:center;gap:1.5mm}.row svg{width:100%;height:auto;display:block}.row strong{font-size:10pt}.pair>div+div{margin-top:.8mm}.qs{margin:1.2mm 0 0;padding-inline-start:6mm}.qs li{margin-bottom:1.4mm}.key{border-block-start:.4mm dashed #555;padding-top:1.8mm;font-size:10.1pt}.key h2{font-size:11pt}footer{font-size:8.5pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.48}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  v=escape(d[k])
  return re.sub(r'[0-9]+/[0-9]+',lambda q:f'<bdi dir="ltr">{q[0]}</bdi>',v) if l=='ar' else v
 def row(label,graphic):
  return f'<div class="row"><strong>{label}</strong>{graphic}</div>'
 chart=''.join(f'<div class="pair">{row(f"<bdi dir=\"ltr\">{n}/{k}</bdi>",strip(whole,n,k,l))}{row(f"<bdi dir=\"ltr\">{m}/{j}</bdi>",strip(whole,m,j,l))}</div>' for (n,k),(m,j) in (same[:2],same[2:]))
 bigger=''.join(row(f"{e(k)} <bdi dir=\"ltr\">1/2</bdi>",strip(w,1,2,l)) for k,w in zip(('short','long'),other))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('equalhead')}</h2><p>{e('equal')}</p><div class="chart">{chart}</div><p>{e('equivalent')}</p></section><section><h2>{e('unequalhead')}</h2><p>{e('unequal')}</p><div class="chart">{bigger}</div></section><section><h2>{e('tryhead')}</h2><ol class="qs"><li>{e('q1')}</li><li>{e('q2')}</li><li>{e('q3')}</li></ol></section><section class="key"><h2>{e('answerhead')}</h2><p>{e('answer')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
