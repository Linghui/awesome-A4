from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
L=('en','zh','es','fr','sw','pt','ar')
m=dict(id=p.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['archaeology','logic','family game','reusable'],created_at='2026-12-09',languages=L,i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.55 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p,figure{margin:0}h1{font-size:23pt;line-height:1.22}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:5mm}section{margin-top:5mm}.specimens{display:grid;gap:2.8mm;grid-template-columns:repeat(4,minmax(0,1fr));direction:ltr;margin:4mm 0}figure{border:.25mm solid #555;padding:2mm 0;text-align:center}svg{width:100%;height:37mm;display:block}figcaption{font-size:10pt;font-weight:700}.answer{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}'''
fits=[(65,10),(65,23),(73,42),(60,56),(65,68)]
different=[(65,10),(65,23),(57,42),(71,56),(65,68)]
def specimen(edge,band,right,label):
 # common diagram scale and orientation: the horizontal offsets are from the actual shared outline.
 a=[*edge, (108,68),(108,10)] if right else [(20,10),*edge,(20,68)]
 contour='M'+' L'.join(f'{x} {y}' for x,y in a)+' Z'
 (x1,y1),(x2,y2)=next((z,q)for z,q in zip(edge,edge[1:]) if z[1]<=band<=q[1])
 cut=x1+(x2-x1)*(band-y1)/(y2-y1)
 return f'<figure><svg viewBox="14 4 100 70" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><path d="{contour}" fill="none" stroke="#222" stroke-width="1.8"/><path d="M{cut if right else 20} {band}H{108 if right else cut}" stroke="#222" stroke-width="2.2"/></svg><figcaption><bdi>{label}</bdi></figcaption></figure>'
options=[(fits,48,'A'),(fits,32,'B'),(different,32,'C')]
assert [key for e,y,key in options if e==fits and y==32]==['B']
for l in L:
 v=json.loads((p/'translations'/f'{l}.json').read_text());assert len(v)==10
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 def e(i):return re.sub(r'[ABC]',lambda x:'<bdi dir="ltr">'+x.group()+'</bdi>',escape(v[i])) if i==7 and l=='ar' else escape(v[i])
 pieces=specimen(fits,32,False,e(5))+''.join(specimen(s,b,True,k) for s,b,k in options)
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p><div class="specimens">{pieces}</div></section><section class="answer"><h2>{e(6)}</h2><p>{e(7)}</p></section><section><h2>{e(8)}</h2><p>{e(9)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
