from pathlib import Path
from html import escape
import re,json
D=Path(__file__).resolve().parent
top=('circle','triangle','square');bottom=('triangle','square','circle');labels='ABC'
assert set(top)==set(bottom) and len(set(top))==len(top)==3 and all(a!=b for a,b in zip(top,bottom))
answers={x:(labels[top.index(x)],labels[bottom.index(x)]) for x in top}
assert answers=={'circle':('A','C'),'triangle':('B','A'),'square':('C','B')}
patterns={'circle':'<circle cx="15" cy="15" r="10"/>','triangle':'<path d="M15 4L26 24H4Z"/>','square':'<rect x="5" y="5" width="20" height="20"/>'}
def shape(key,t):
 return f'<svg viewBox="0 0 30 30" aria-label="{escape(t[key])}" role="img" fill="none" stroke="#171717" stroke-width="1.4" stroke-linejoin="round">{patterns[key]}</svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.6pt/1.43 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}p,h1,h2{margin:0}h1{font-size:23pt;line-height:1.3}h2{font-size:13.4pt;margin:0 0 .8mm}header{border-block-end:.4mm solid #333;padding-bottom:2.4mm;margin-bottom:3.1mm}.print{font-size:9pt;margin-top:.8mm}.rules p+p{margin-top:1.6mm}.board{width:100%;border-collapse:collapse;margin:4mm 0}.board th,.board td{border:.33mm solid #555;text-align:center;padding:2mm 2.6mm}.board .mode{width:26mm;font-size:11pt}.board td{width:53mm}.figure svg{display:block;width:30mm;height:30mm;margin:1mm auto}.word{font-size:13pt}.key{margin-top:4mm;border-block-start:.4mm dashed #444;padding-top:1.7mm;font-size:10.2pt}.key h2{font-size:11.1pt}.key table{border-collapse:collapse;width:100%;margin-top:1.6mm}.key th,.key td{border:.25mm solid #666;text-align:center;padding:1mm 2.5mm}footer{font-size:8.6pt;margin-top:2.1mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.49}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  v=escape(d[k])
  if l=='ar':
   if k=='try':v=v.replace('→','←')
   v=re.sub(r'(?<![A-Za-z])[ABC](?![A-Za-z])',lambda x:f'<bdi dir="ltr">{x[0]}</bdi>',v)
  return v
 heads=''.join(f'<th scope="col"><bdi dir="ltr">{s}</bdi></th>' for s in labels)
 icons=''.join(f'<td class="figure">{shape(k,d)}</td>' for k in top)
 words=''.join(f'<td class="word">{e(k)}</td>' for k in bottom)
 table=''.join(f'<tr><th scope="row">{e(k)}</th><td><bdi dir="ltr">{a}</bdi></td><td><bdi dir="ltr">{b}</bdi></td></tr>' for k,(a,b) in answers.items())
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section class="rules"><h2>{e('playhead')}</h2><p>{e('play')}</p><p>{e('pace')}</p></section><table class="board"><thead><tr><th></th>{heads}</tr></thead><tbody><tr><th class="mode" scope="row">{e('shape')}</th>{icons}</tr><tr><th class="mode" scope="row">{e('word')}</th>{words}</tr></tbody></table><section><h2>{e('tryhead')}</h2><p>{e('try')}</p></section><section class="key"><h2>{e('answerhead')}</h2><p>{e('answer')}</p><table><thead><tr><th></th><th scope="col">{e('shape')}</th><th scope="col">{e('word')}</th></tr></thead><tbody>{table}</tbody></table></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
