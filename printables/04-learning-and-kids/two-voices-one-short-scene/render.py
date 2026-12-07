from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;background:white;font:11.1pt/1.36 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}p,h1,h2{margin:0}h1{font-size:22pt;line-height:1.28}h2{font-size:13pt}header{border-bottom:.42mm solid #333;padding-bottom:2.3mm;margin-bottom:3mm}.print{font-size:9pt;margin-top:.8mm}.intro{margin-bottom:2.8mm}.legend{display:inline-flex;gap:7mm;margin:1.3mm 0}.shape{width:5.5mm;height:5.5mm;vertical-align:middle;flex-shrink:0}.lines{margin-top:1.7mm;margin-bottom:3mm;border:.24mm solid #555}.line{display:flex;gap:2.8mm;align-items:baseline;min-height:10.7mm;padding:1.45mm 2.2mm;font-size:12.15pt}.line+.line{border-top:.22mm solid #777}.line.circle p{font-size:13pt;font-weight:700}.line .shape{align-self:flex-start;margin-top:1.1mm}.after{border-block-start:.32mm solid #555;padding-top:1.5mm}footer{margin-top:2.5mm;font-size:8.5pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400!important}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
shapes=('<circle cx="9" cy="9" r="6.1"/>','<rect x="3" y="3" width="12" height="12" rx="0.6"/>')
def icon(i):
 return f'<svg class="shape" aria-hidden="true" viewBox="0 0 18 18" fill="none" stroke="#222" stroke-width="1.4">{shapes[i]}</svg>'
a11y={'en':('Circle','Square'),'zh':('圆形','方形'),'fr':('Cercle','Carré'),'es':('Círculo','Cuadrado'),'sw':('Duara','Mraba'),'pt':('Círculo','Quadrado'),'ar':('الدائرة','المربّع')}
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text());e=lambda k:escape(d[k])
 assert len(d['lines'])==10 and d['lines'][2]==d['lines'][4]==d['lines'][6]
 roles=tuple(i%2 for i in range(len(d['lines'])));assert roles.count(0)==roles.count(1)==5
 lines=''.join(f'<div class="line {"circle" if not role else "square"}" role="group" aria-label="{a11y[l][role]}">{icon(role)}<p>{escape(t)}</p></div>' for t,role in zip(d['lines'],roles))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e('title')}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{e('instructions')}</bdi></p></header><section class="intro"><h2>{e('choosehead')}</h2><div class="legend"><span>{icon(0)} {a11y[l][0]}</span><span>{icon(1)} {a11y[l][1]}</span></div><p>{e('choose')}</p></section><section class="intro"><h2>{e('quiethead')}</h2><p>{e('quiet')}</p></section><section><h2>{e('scene')}</h2><div class="lines">{lines}</div></section><section class="after"><h2>{e('afterhead')}</h2><p>{e('after')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
