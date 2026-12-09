from pathlib import Path
from fractions import Fraction
from html import escape
import json,re
p=Path(__file__).resolve().parent
lights={'A':-3,'B':3}; dots={'P':-9,'Q':-4,'R':0,'S':4,'T':9}
visible={d:''.join(l for l,x0 in lights.items() if abs(Fraction(x0+x,2))>2) for d,x in dots.items()}
assert visible=={'P':'AB','Q':'A','R':'','S':'B','T':'AB'}
assert {d for d,v in visible.items() if 'B' in v}==set('PST')
assert all(abs(Fraction(x0+x,2))!=2 for x0 in lights.values() for x in dots.values())
def intersects_band(x0,x1):
 endpoints=[x0+(x1-x0)*(y-9)/53 for y in (Fraction(348,10),Fraction(372,10))]
 lo,hi=sorted(endpoints)
 return lo<=2 and hi>=-2
assert {d:''.join(l for l,x0 in lights.items() if not intersects_band(x0,x)) for d,x in dots.items()}==visible

def diagram():
 sx=lambda x:60+5.5*x
 o='<path d="M5 62H115" fill="none" stroke="#222" stroke-width=".78"/>'
 o+='<rect x="49" width="22" height="2.4" y="34.8" fill="#222"/>'
 for a,x in lights.items():
  q=sx(x)
  o+=f'<path d="M{q-4} 9h8 M{q} 5v8 M{q-3} 6l6 6 M{q+3} 6l-6 6" fill="none" stroke="#171717" stroke-width=".67"/><text x="{q}" y="4.7">{a}</text>'
 for a,x in dots.items():
  q=sx(x);o+=f'<circle cx="{q}" cy="62" r="1.35" fill="#111"/><text x="{q}" y="69">{a}</text>'
 return f'<svg viewBox="0 0 120 73" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-family="sans-serif" font-weight="600" font-size="4.5">{o}</g></svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.16}h2{font-size:12.7pt;margin-bottom:1mm}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.3mm}header p:first-of-type{margin-top:1.7mm}header p+p{margin-top:1.2mm}.small,footer{font-size:9.5pt}.ray{border:.29mm solid #777;border-radius:1.8mm;margin:4mm 0;padding:3mm}.ray svg{display:block;width:100%;height:88mm}.group{margin-top:3.6mm}.key{border-top:.3mm dashed #555;padding-top:3mm;margin-top:3.8mm}footer{margin-top:3.8mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.43}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==11
 def e(i):
  s=escape(v[i]);return re.sub(r'[ABPQRST](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr';f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="ray" dir="ltr">{diagram()}</div><section class="group"><h2>{e(5)}</h2><p>{e(6)}</p></section><section class="key"><h2>{e(7)}</h2><p>{e(8)}</p></section><section class="group"><h2>{e(9)}</h2><p>{e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · Exploratorium reference</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['light and shadows','science','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
