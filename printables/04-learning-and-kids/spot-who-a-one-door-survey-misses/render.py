from pathlib import Path
from html import escape
import re,json
D=Path(__file__).resolve().parent
routes={'A':('circle','triangle'),'B':('square','diamond')}
assert set(routes['A']).isdisjoint(routes['B'])
assert set(routes['A'])|set(routes['B'])=={'circle','triangle','square','diamond'}
names={'en':('Circle','Triangle','Square','Diamond'),'zh':('圆形','三角形','正方形','菱形'),'fr':('Cercle','Triangle','Carré','Losange'),'es':('Círculo','Triángulo','Cuadrado','Rombo'),'sw':('Duara','Pembetatu','Mraba','Rombi'),'pt':('Círculo','Triângulo','Quadrado','Losango'),'ar':('دائرة','مثلّث','مربّع','مُعيَّن')}
icons={'circle':'<circle cx="15" cy="15" r="10"/>','triangle':'<path d="M15 4 26 24H4Z"/>','square':'<rect x="5" y="5" width="20" height="20"/>','diamond':'<path d="M15 3 25 15 15 27 5 15Z"/>'}
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#181818;font:11.3pt/1.42 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,h3,p{margin:0}h1{font-size:22.5pt;line-height:1.28}h2{font-size:13pt;margin-bottom:.75mm}header{border-block-end:.4mm solid #444;padding-block-end:2.2mm;margin-bottom:3.1mm}.print{font-size:9pt;margin-top:.7mm}.map{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:2.5mm 0 3.7mm}.route{border:.32mm solid #555;padding:2mm 2.3mm}.route h3{font-size:11pt;border-block-end:.24mm solid #888;padding-bottom:1.2mm}.groups{display:grid;grid-template-columns:1fr 1fr;gap:2mm;margin-top:2mm}.shape{text-align:center;font-size:9.5pt}.shape svg{display:block;width:17mm;height:17mm;margin:0 auto .6mm}.plans{margin:1.2mm 0 3.5mm;padding-inline-start:6mm}.plans li+li{margin-top:1.3mm}.key{border-block-start:.4mm dashed #444;padding-top:1.7mm;font-size:10.15pt}.key h2{font-size:11.15pt}.key p+p{margin-top:1mm}footer{font-size:8.4pt;margin-top:2mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.48}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 labels=dict(zip(icons,names[l]))
 def e(k):
  v=escape(d[k])
  return re.sub(r'(?<![A-Za-z])[AB](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',v) if l=='ar' else v
 panels=''
 for door,shapes in routes.items():
  nodes=''.join(f'<div class="shape" data-shape="{g}"><svg viewBox="0 0 30 30" aria-hidden="true" stroke="#202020" stroke-width="1.35" fill="none" stroke-linejoin="round">{icons[g]}</svg>{escape(labels[g])}</div>' for g in shapes)
  panels+=f'<section class="route" data-door="{door}"><h3>{e("door")} <bdi dir="ltr">{door}</bdi></h3><div class="groups">{nodes}</div></section>'
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('readhead')}</h2><p>{e('read')}</p><div class="map">{panels}</div></section><section><h2>{e('tryhead')}</h2><ol class="plans"><li>{e('q1').split(':',1)[-1].strip() if l!='ar' else e('q1')}</li><li>{e('q2').split(':',1)[-1].strip() if l!='ar' else e('q2')}</li></ol><p>{e('q3')}</p></section><section class="key"><h2>{e('answerhead')}</h2><p>{e('a1')}</p><p>{e('a2')}</p><p>{e('a3')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
