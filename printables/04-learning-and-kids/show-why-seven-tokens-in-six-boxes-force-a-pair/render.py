from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
LEAF=R.name.startswith('trace-')
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#151515;font:10.7pt/1.34 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:13mm 15mm}h1,h2,p,figure{margin:0}h1{font-size:21pt;line-height:1.12}header{border-bottom:.25mm solid #555;padding-bottom:2mm;margin-bottom:3mm}header p{margin-top:.95mm}h2{font-size:11pt;margin-top:2mm}.spec,footer{font-size:9pt}.answer{border:.24mm solid #777;padding:2mm 3mm;margin:2mm 0}.answer h2{margin-top:0}.boxes{display:grid;direction:ltr;grid-template-columns:repeat(3,49mm);justify-content:center;gap:2mm;margin:3mm 0}.boxedge{height:29mm;border:.3mm solid #555;border-radius:1.1mm}.cuts{direction:ltr;display:flex;justify-content:center;margin:2mm 0 3mm}.token{width:19mm;height:19mm;border:.24mm dashed #444;border-right:0;display:grid;place-items:center}.token:last-child{border-right:.24mm dashed #444}figure{margin:3mm auto;text-align:center;direction:ltr}.rtl{font:10.7pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2{font-weight:400}footer{margin-top:2mm}"""
ROUND='M-5 -17 Q0 -24 5 -17'
POINT='M-5 -17 L0 -25 L5 -17'
FANCY='L9 -15 L7 -12 L13 -8 L10 -6 L15 -2 L11 1 L15 5 L10 6 L13 11 L8 11 L9 16 L4 15 L0 18 L-4 15 L-9 16 L-8 11 L-13 11 L-10 6 L-15 5 L-11 1 L-15 -2 L-10 -6 L-13 -8 L-7 -12 L-9 -15Z'
SMOOTH='C19 -8 18 8 7 15 Q3 17 0 18 Q-3 17 -7 15 C-18 8 -19 -8 -5 -17Z'
def n(v,l):
 return str(v).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(v)
def leaves(l):
 z=[]
 for i,(tooth,point) in enumerate(((True,False),(False,True),(True,True),(False,False),(False,False))):
  x=21+34.5*i;y=29
  if i==4:
   form=ROUND;stem=''
   hidden='<rect x="-14.1" y="-17.2" width="28.2" height="37" rx=".8" fill="url(#cover)" stroke="#777" stroke-width=".45"/><text x="0" y="7.5" text-anchor="middle" font-size="7" fill="#111" style="paint-order:stroke;stroke:#fff;stroke-width:1.4">?</text>'
  else:
   form=(POINT if point else ROUND)+(FANCY if tooth else SMOOTH)
   stem='<path d="M0 -15 Q.8 3 0 22" stroke="#777" stroke-width=".43" fill="none"/>';hidden=''
  z.append(f'<g transform="translate({x} {y})"><path d="{form}" fill="white" stroke="#151515" stroke-width=".68" stroke-linejoin="round"/>{stem}{hidden}<text x="0" y="29" font-size="5.3" text-anchor="middle" fill="#111">{n(i+1,l)}</text></g>')
 defs='<defs><pattern id="cover" patternUnits="userSpaceOnUse" width="3.4" height="3.4" patternTransform="rotate(35)"><rect width="3.4" height="3.4" fill="white"/><path d="M1 0V3.4" stroke="#999" stroke-width=".33"/></pattern></defs>'
 return '<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="180mm" height="65mm" viewBox="0 0 180 65" font-family="Arial, Noto Sans Arabic, sans-serif" aria-hidden="true">'+defs+''.join(z)+'</svg></figure>'
def pieces():
 token='<div class="token"><svg xmlns="http://www.w3.org/2000/svg" width="15mm" height="15mm" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="5.8" fill="none" stroke="#151515" stroke-width=".7"/><circle cx="8" cy="8" r="1.3" fill="#151515"/></svg></div>'
 return '<div class="boxes" dir="ltr">'+'<div class="boxedge"></div>'*6+f'</div><div class="cuts" dir="ltr">{token*7}</div>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 def block(k):return f'<h2>{e(k+"head")}</h2><p>{e(k)}</p>'
 art=leaves(l) if LEAF else pieces()
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}">
 <header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header>
 {block('start')}{art}{block('play')}{'' if LEAF else block('example')}<div class="answer">{block('check')}</div>{block('replay')}
 <footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
