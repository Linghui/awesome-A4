from pathlib import Path
from math import cos,sin,radians
from html import escape
import json,re
p=Path(__file__).resolve().parent
cx,cy=55,-14
def xy(r,deg):
 a=radians(deg);return cx+r*cos(a),cy+r*sin(a)
def fmt(q):return ' '.join(f'{i:.3f}' for i in q)
def bend(mirrored):
 a,b=138,42
 il,ir,ol,orr=xy(50,a),xy(50,b),xy(68,a),xy(68,b)
 inner,outer=xy(50,90)[1],xy(68,90)[1]
 assert inner==36 and outer==54
 water=f'<path d="M{fmt(il)} A50 50 0 0 0 {fmt(ir)} L{fmt(orr)} A68 68 0 0 1 {fmt(ol)} Z" fill="#e9e9e9" stroke="#181818" stroke-width=".67"/>'
 water+='<path d="M45 45H65 M60 42L65 45L60 48" fill="none" stroke="#171717" stroke-width=".8"/>'
 if mirrored:water='<g transform="translate(0 72) scale(1 -1)">'+water+'</g>'
 marks=[('A',inner,24),('B',outer,65)] if not mirrored else [('C',72-outer,7),('D',72-inner,48)]
 for label,bank,y in marks:
  tip=y+3.5 if y<bank else y-3.5
  water+=f'<path d="M55 {tip}V{bank}" stroke="#222" stroke-width=".48"/><circle cx="55" cy="{bank}" r=".85" fill="#171717"/><circle cx="55" cy="{y}" r="3.5" fill="white" stroke="#222" stroke-width=".5"/><text x="55" y="{y+1.65}">{label}</text>'
 return f'<svg viewBox="1 1 108 70" xmlns="http://www.w3.org/2000/svg"><g text-anchor="middle" font-family="sans-serif" font-weight="600" font-size="4.6">{water}</g></svg>'
style='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:11pt/1.37 'Noto Sans',sans-serif}main{width:210mm;padding:13mm}h1,h2,p{margin:0}h1{font-size:22.2pt;line-height:1.16}h2{font-size:12.7pt;margin-bottom:1mm}header{border-bottom:.3mm solid #555;padding-bottom:3mm;margin-bottom:3.4mm}header p:first-of-type{margin-top:1.8mm}header p+p{margin-top:1.2mm}.small,footer{font-size:9.5pt}.boards{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0}.boards article{border:.27mm solid #666;border-radius:1.7mm;padding:2.7mm}.boards svg{display:block;width:100%;height:62mm}.group{margin-top:3.6mm}.answer{border-top:.3mm dashed #555;padding-top:3mm;margin-top:3.7mm}footer{margin-top:3.5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.44}html[lang=ar] main{padding-top:18mm}'''
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==13
 def e(i):
  s=escape(v[i]);return re.sub(r'[ABCD](?![A-Za-z])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 di='rtl' if l=='ar' else 'ltr';f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True)
 def card(i,m):return f'<article><h2>{e(i)}</h2><div dir="ltr">{bend(m)}</div></article>'
 (f/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="boards">{card(7,False)}{card(8,True)}</div><section class="group"><h2>{e(5)}</h2><p>{e(6)}</p></section><section class="answer"><h2>{e(9)}</h2><p>{e(10)}</p></section><section class="group"><h2>{e(11)}</h2><p>{e(12)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0 · NPS / USGS</bdi></footer></main></html>"""+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['river geography','nature','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
