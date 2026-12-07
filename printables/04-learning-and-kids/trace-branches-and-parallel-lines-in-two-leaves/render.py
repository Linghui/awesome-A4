from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
A_OUT='M48 5C41 20 19 39 20 66C21 88 32 102 48 108C64 102 75 88 76 66C77 42 56 19 48 5Z'
A_V=['M47 102C34 85 28 65 35 46Q41 29 47 20','M49 102C62 85 68 65 61 46Q55 29 49 20','M46 104C31 89 24 72 28 56Q32 46 38 34','M50 104C65 89 72 72 68 56Q64 46 58 34','M48 104C47 85 47 66 48 47Q49 31 48 16']
B_OUT='M47 8C41 20 24 14 15 33C2 45 4 69 18 87C25 99 37 105 47 108C60 106 72 99 81 88C93 74 95 49 80 34C71 24 56 20 47 8Z'
B_AXIS='M47 117V15'
Y=[35,48,61,75,89,99]
assert len(set(Y))==6 and len(A_V)==5
B_V=['M47 35Q38 33 30 27M47 35Q55 30 62 28',
     'M47 48Q33 44 22 34M47 48Q63 43 74 37',
     'M47 61Q30 58 15 48M47 61Q68 55 82 47',
     'M47 75Q31 71 13 64M47 75Q66 71 86 64',
     'M47 89Q30 87 21 81M47 89Q68 85 79 80',
     'M47 99Q36 96 30 93M47 99Q61 97 69 91']
assert all(d.count('M47 '+str(y))==2 for d,y in zip(B_V,Y))
B_SMALL=''
for d in B_V[1:5]:
 for branch in d.split('M')[1:]:
  a,b,c,dx,ex,ey=map(int,re.findall(r'\d+',branch))
  u=.55
  x=(1-u)**2*a+2*u*(1-u)*c+u*u*ex
  y=(1-u)**2*b+2*u*(1-u)*dx+u*u*ey
  B_SMALL+=f'M{x:.3f} {y:.3f}l{3 if x>47 else -3} -6'

def pic(k):
 branches=(A_V if k=='a' else B_V)
 outline=A_OUT if k=='a' else B_OUT
 stem='M48 109v8' if k=='a' else B_AXIS
 paths=''.join(f'<path d="{d}" stroke-width=".85"/>' for d in branches)
 tiny='' if k=='a' else f'<path d="{B_SMALL}" stroke-width=".55"/>'
 return f'<svg viewBox="0 0 96 124" role="presentation" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="#333" stroke-linecap="round" stroke-linejoin="round"><path d="{outline}" stroke-width="1.25"/>{paths}{tiny}<path d="{stem}" stroke-width="1.6"/></g></svg>'
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.45 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.52}p,h1,h2,ol,figure{margin:0}h1{font-size:23pt;line-height:1.24}.sub{font-size:13pt}.spec,footer{font-size:9pt}header{border-bottom:.37mm solid #333;margin-bottom:3mm;padding-bottom:2mm}.pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4mm;margin:3.5mm 0}.pair figure{border:.25mm solid #555;padding:2mm;text-align:center}.pair svg{display:block;width:100%;height:78mm;margin:2mm auto 0}.pair figcaption{font-size:11pt;font-weight:600}.questions{padding-inline-start:5.2mm;margin-top:2.6mm}.questions li+li{margin-top:1mm}.fold{border-top:.34mm dashed #444;text-align:center;font-size:9pt;margin-top:5mm;padding:1.5mm 0}.key{margin-top:1.5mm}.caveat{margin-top:2.4mm;font-size:10pt}footer{margin-top:3mm}html[lang=zh] h1,html[lang=zh] .pair figcaption{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 def iso(s):
  return re.sub(r'(?<![A-Za-z0-9])([AB]|A4)(?![A-Za-z0-9])',r'<bdi dir="ltr">\1</bdi>',s) if l=='ar' else s
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 panels=''.join(f'<figure><figcaption>{iso(t[k])}</figcaption>{pic(k)}</figure>' for k in 'ab')
 qa=''.join(f'<li>{t[k]}</li>' for k in ('qa','qb','qc'))
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="spec">{iso(t['instructions'])}</p></header>
<p>{t['intro']}</p><div class="pair">{panels}</div><p>{t['steps']}</p><ol class="questions">{qa}</ol>
<p class="fold">{t['fold']}</p><p class="key">{iso(t['key'])}</p><p class="caveat">{t['caveat']}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
