from pathlib import Path
from itertools import permutations
import json,re
from html import escape
p=Path(__file__).resolve().parent
order=[q for q in permutations('ABCD') if all(q.index(a)<q.index(b) for a,b in [('A','B'),('B','C'),('A','C'),('C','D')])]
assert order==[tuple('ABCD')]
def diagram():
 contact=53; fault_x=54; shift=13
 dike_x_at_contact=22.5+(90-contact)*56/71
 assert 4<dike_x_at_contact<fault_x and contact+shift<84
 # Before the fault two layers meet at y=53 and C crosses that boundary.
 # Crop at x=54, draw the right subsurface shifted downward by 13 units.
 A='M4 53H105V87H4Z'; C='M20 88L76 17L81 21L25 92Z'
 stripes=''.join(f'M{x} 93L{x+44} 49' for x in range(-42,107,4))
 dots=''
 for y in range(21,93,3):
  x=22.5+(90-y)*56/71
  for d in (-1.2,1.2):
   dots+=f'<circle cx="{x+d:.2f}" cy="{y}" r=".42"/>'
 rock=f'<path d="{stripes}" clip-path="url(#a)" fill="none" stroke="#777" stroke-width=".27"/><path d="M4 53H105" fill="none" stroke="#292929" stroke-width=".75"/><path d="{C}" fill="white" stroke="#222" stroke-width=".62"/><g fill="#111" clip-path="url(#c)">{dots}</g>'
 defs=f'<clipPath id="a"><path d="{A}"/></clipPath><clipPath id="c"><path d="{C}"/></clipPath><clipPath id="left"><path d="M4 13H54V84H4Z"/></clipPath><clipPath id="right"><path d="M54 13H103V84H54Z"/></clipPath>'
 return f'''<svg viewBox="0 0 107 88" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A B C D"><defs>{defs}</defs><g clip-path="url(#left)">{rock}</g><g clip-path="url(#right)"><g transform="translate(0 13)">{rock}</g></g><path d="M4 13H103V84H4Z" fill="none" stroke="#333" stroke-width=".62"/><path d="M54 11V84" stroke="#171717" stroke-width="1.35"/><g fill="white" stroke="#222" stroke-width=".44"><circle cx="16" cy="69" r="3.6"/><circle cx="16" cy="35" r="3.6"/><circle cx="92" cy="45" r="3.6"/><circle cx="54" cy="6" r="3.6"/></g><path d="M88.5 45L73 39.5" stroke="#222" stroke-width=".45"/><g text-anchor="middle" font-family="sans-serif" font-size="4.7" font-weight="600"><text x="16" y="70.6">A</text><text x="16" y="36.6">B</text><text x="92" y="46.6">C</text><text x="54" y="7.6">D</text></g></svg>'''
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.15}h2{font-size:12.7pt;margin-bottom:1mm}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.3mm}header p:first-of-type{margin-top:1.7mm}.small,footer{font-size:9.5pt}header p+p{margin-top:1mm}.panel{border:.26mm solid #777;border-radius:1.8mm;margin:4mm 0;padding:3mm}.panel svg{display:block;width:100%;height:93mm}.question p+p{margin-top:1.4mm}.rule{border-top:.3mm dashed #555;margin-top:3.8mm;padding-top:3mm}footer{margin-top:3.5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.46}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==11
 def e(i):
  s=escape(v[i]);return re.sub(r'[ABCD](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr';f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="panel" dir="ltr">{diagram()}</div><section class="question"><h2>{e(5)}</h2><p>{e(6)}</p><p dir="ltr" style="text-align:center">____ → ____ → ____ → ____</p></section><section class="rule"><h2>{e(7)}</h2><p>{e(8)}</p></section><section class="rule"><h2>{e(9)}</h2><p>{e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · NPS / USGS</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['geology','relative timing','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
