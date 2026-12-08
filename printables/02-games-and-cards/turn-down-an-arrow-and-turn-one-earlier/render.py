from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
ARROWS=R.name.startswith('turn-down')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#151515;font:10.6pt/1.34 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.14}header{border-bottom:.25mm solid #555;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:1mm}h2{font-size:11pt;margin-top:2mm}.spec,footer{font-size:9pt}.answer{border:.24mm solid #777;padding:2mm 3mm;margin:2mm 0}.answer h2{margin-top:0}.slots{display:grid;direction:ltr;grid-template-columns:repeat(5,30mm);justify-content:center;margin:2mm 0}.slot{height:23mm;border:.25mm solid #555;border-right:0;display:grid;place-items:center}.edge{border-right:.25mm solid #555}.slots small{text-align:center;padding-top:1mm;font-size:9.1pt}.cuts{direction:ltr;display:flex;justify-content:center;margin:1mm 0 2.5mm}.token{width:19mm;height:19mm;border:.24mm dashed #444;border-right:0;display:grid;place-items:center}.token:last-child{border-right:.24mm dashed #444}figure{margin:3mm auto;text-align:center;direction:ltr}.rtl{font:10.5pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:2mm}"""
def n(v,l):
 return str(v).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(v)
def logo(up=True):
 if not ARROWS:return '<svg xmlns="http://www.w3.org/2000/svg" width="13mm" height="13mm" viewBox="0 0 16 16" aria-hidden="true"><path d="M1.5 5L5.2 8L8 3L10.8 8L14.5 5L13 12H3Z M3 14H13" fill="none" stroke="#151515" stroke-width=".75" stroke-linejoin="round"/></svg>'
 o='' if up else ' transform="rotate(180 8 8)"'
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="13mm" height="13mm" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 13.5V3M3.8 7L8 2.8L12.2 7" fill="none" stroke="#151515" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"{o}/></svg>'
def slots(l,ex=False):
 x=['<div class="slot'+(' edge' if j==4 else '')+'">'+(logo(j!=2) if ex else '')+'</div>' for j in range(5)]
 return '<div class="slots" dir="ltr">'+''.join(x)+''.join(f'<small>{n(j,l)}</small>' for j in range(1,6))+'</div>'
def chess(l):
 s=[]
 for k in range(5):
  a=10+21*k
  s.append(f'<path d="M{a} 10V94 M10 {a}H94" stroke="#555" stroke-width=".38"/>')
 for k in range(4):
  a=20.5+21*k
  s.append(f'<text x="{a}" y="6" text-anchor="middle">{n(k+1,l)}</text><text x="5.6" y="{a+1.5}" text-anchor="middle">{n(k+1,l)}</text>')
 return '<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="98mm" height="97mm" viewBox="0 0 98 97" font-family="Arial, Noto Sans Arabic, sans-serif" font-size="4.2" aria-hidden="true">'+''.join(s)+'</svg></figure>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 def block(k):return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
 board=slots(l) if ARROWS else chess(l)
 answer=block('check')+(slots(l,True) if ARROWS else '')
 cut=f'<h2>{e("cut")}</h2><div class="cuts" dir="ltr">'+('<div class="token">'+logo()+'</div>')*(5 if ARROWS else 4)+'</div>'
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
 <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>
 {block('setup')}{board}{block('play')}{block('end')}{cut}<section class="answer">{answer}</section>{block('replay')}
 <footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
