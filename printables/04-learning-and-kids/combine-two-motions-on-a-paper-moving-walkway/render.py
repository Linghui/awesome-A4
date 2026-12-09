from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
assert [2+a for a in (3,-3,-2)]==[5,-1,0] and -1+2==1
def track():
 o='<path d="M5 36H125 M5 34l-3 2 3 2 M125 34l3 2 -3 2" stroke="#222" stroke-width=".86" fill="none"/>'
 for i in range(-5,6):
  x=65+11*i
  o+=f'<path d="M{x} 32V40" stroke="#111" stroke-width="{1.15 if not i else .64}"/><text x="{x}" y="47">{str(i).replace("-",chr(8722))}</text>'
 o+='<path d="M65 22H87 M83 19l4 3 -4 3" stroke="#171717" stroke-width="1.17" fill="none"/><text x="76" y="16">+2</text>'
 return f'<svg viewBox="0 8 130 44" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-family="sans-serif" font-size="5.2">{o}</g></svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22.5pt;line-height:1.15}h2{font-size:12.7pt;margin-bottom:1mm}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.4mm}header p:first-of-type{margin-top:1.7mm}header p+p{margin-top:1.2mm}.small,footer{font-size:9.5pt}.track{border:.28mm solid #666;border-radius:1.8mm;margin:4mm 0;padding:3mm}.track svg{display:block;width:100%;height:60mm}.prompts p+p{margin-top:1.6mm}.answer{border-top:.3mm dashed #555;padding-top:3mm;margin-top:4.2mm}.end{margin-top:3.5mm}footer{margin-top:3.8mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.43}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text()); assert len(v)==13
 def e(i):
  s=escape(v[i]);return re.sub(r'[ABC](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr';f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="track" dir="ltr">{track()}</div><section class="prompts"><h2>{e(5)}</h2><p>{e(6)}</p><p>{e(7)}</p><p>{e(8)}</p></section><section class="answer"><h2>{e(9)}</h2><p>{e(10)}</p></section><section class="end"><h2>{e(11)}</h2><p>{e(12)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · OpenStax reference</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['motion','reference frames','reusable','numeracy'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
