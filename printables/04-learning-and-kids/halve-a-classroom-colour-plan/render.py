from pathlib import Path
from html import escape
from fractions import Fraction
from math import gcd
import json,re
D=Path(__file__).resolve().parent
raw=(12,8);halved=tuple(x//2 for x in raw)
assert halved==(6,4) and all(a*2==b for a,b in zip(halved,raw)) and gcd(*raw)==2*gcd(*halved)
assert Fraction(*raw)==Fraction(*halved)==Fraction(3,2)
assert tuple(Fraction(x,2) for x in (8,6))==(4,3)
assert tuple(Fraction(x,2) for x in (5,7))==(Fraction(5,2),Fraction(7,2))
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.25pt/1.36 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.32}h2{font-size:13pt}header{border-block-end:.4mm solid #444;margin-bottom:3mm;padding-bottom:2.4mm}.print{font-size:9pt;margin-top:1mm}section{margin-bottom:3.7mm}table{width:100%;border-collapse:collapse;margin-top:2.2mm}th,td{border:.25mm solid #555;text-align:center;padding:1.7mm 2.4mm}th:first-child{text-align:start}.icon{vertical-align:middle;width:7mm;height:7mm;margin-inline-end:2mm}.questions{padding-inline-start:6mm;margin:1.2mm 0 0}.questions li{margin-bottom:2.5mm;padding-bottom:3mm;border-block-end:.22mm solid #888}.plan td{height:13mm}.key{border-block-start:.4mm dashed #444;padding-top:2mm;font-size:10pt}.key h2{font-size:11.2pt}.key p+p{margin-top:1.2mm}footer{font-size:8.5pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.48}'''
art=('M5 6h14M5 12h14M5 18h14','M7 7h.1M17 7h.1M12 12h.1M7 17h.1M17 17h.1')
def icon(n):
 return f'<svg viewBox="0 0 24 24" class="icon" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="1" fill="none" stroke="#222" stroke-width="1.2"/><path d="{art[n]}" stroke="#222" stroke-width="{1.2 if n==0 else 2.3}" stroke-linecap="round"/></svg>'
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  v=escape(d[k])
  return re.sub(r'[0-9]+(?:½)?',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',v) if l=='ar' else v
 th=[icon(i)+e(k) for i,k in enumerate(('stripes','dots'))]
 cells=''.join(f'<tr><th scope="row">{name}</th><td><bdi dir="ltr">{a}</bdi></td><td><bdi dir="ltr">{b}</bdi></td></tr>' for name,a,b in zip(th,raw,halved))
 blank=''.join(f'<tr><th scope="row">{name}</th><td></td><td></td></tr>' for name in th)
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print">{escape(d['instructions'])}</p></header><section><h2>{e('examplehead')}</h2><p>{e('example')}</p><table><thead><tr><th></th><th scope="col">{e('plan10')}</th><th scope="col">{e('plan5')}</th></tr></thead><tbody>{cells}</tbody></table></section><section><h2>{e('tryhead')}</h2><ol class="questions"><li>{e('q1')}</li><li>{e('q2')}</li></ol></section><section><h2>{e('ownhead')}</h2><p>{e('own')}</p><table class="plan"><thead><tr><th></th><th scope="col">{e('start')}</th><th scope="col">{e('half')}</th></tr></thead><tbody>{blank}</tbody></table></section><section class="key"><h2>{e('answers')}</h2><p>{'١. ' if l=='ar' else ''}{e('a1')}</p><p>{'٢. ' if l=='ar' else ''}{e('a2')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
