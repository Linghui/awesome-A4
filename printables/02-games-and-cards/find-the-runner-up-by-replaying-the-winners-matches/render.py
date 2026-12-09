from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
data={l:json.loads((p/'translations'/f'{l}.json').read_text()) for l in ('en','zh','es','fr','sw','pt','ar')};values=dict(zip('ABCDEFGH',[14,31,22,8,27,36,19,25])); lost={k:[] for k in values}
row=list(values)
while len(row)>1:
 out=[]
 for a,b in zip(row[::2],row[1::2]):
  w,l=(a,b) if values[a]>values[b] else (b,a);lost[w].append(l);out.append(w)
 row=out
assert row==['F'] and lost['F']==list('EHB') and max(lost['F'],key=values.get)=='B'
chart='<svg viewBox="0 0 153 78" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g fill="#111" font-family="sans-serif" font-size="5">'
for i,a in enumerate(values):chart+=f'<text x="5" y="{8+9*i}">{a}</text>'
chart+='</g><path fill="none" stroke="#222" stroke-width=".62" d="'
for i in range(4):
 y=6+18*i;chart+=f'M14 {y}H33V{y+9}H14 M33 {y+4.5}H64 '
for i in range(2):
 y=10.5+36*i;chart+=f'M64 {y}H82V{y+18}H64 M82 {y+9}H110 '
chart+='M110 19.5H120V55.5H110 M120 37.5H149"/></svg>'
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#191919;font:11pt/1.35 'Noto Sans',sans-serif}main{width:210mm;padding:14mm 15mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.16}h2{font-size:12pt}header{border-bottom:.3mm solid #444;padding-bottom:3mm;margin-bottom:3.2mm}p+p,h1+p{margin-top:1.4mm}.board{padding:2.5mm 4mm;margin:4mm 0;border:.28mm solid #555}.board svg{display:block;width:100%;height:75mm}.headings{display:grid;grid-template-columns:1.33fr 1.13fr 1fr;padding:0 3mm;text-align:center}.lower{border-top:.3mm dashed #555;padding-top:3mm}.table{display:grid;grid-template-columns:repeat(8,1fr);text-align:center;margin:2mm 0 4mm}.table span{border:.2mm solid #666;padding:1mm;font-size:10pt}footer{margin-top:3mm;font-size:9pt}html[lang=zh] main{padding-top:19mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] main{padding-top:18mm}html[lang=ar] body{font-family:'Noto Sans Arabic','Noto Sans',sans-serif;line-height:1.45}"""
i18n={}
for l,v in data.items():
 assert len(v)==12
 def e(i):
  s=escape(v[i]);return re.sub(r'[A-H]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 f=p/'editions'/l;f.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 headings=''.join(f'<bdi dir="{di}">{e(i)}</bdi>' for i in range(9,12))
 vals=''.join(f'<span>{lab} · {num}</span>' for lab,num in values.items())
 (f/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset="UTF-8"><title>{escape(v[0])}</title><style>{style}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p>{e(4)}</p><p>{e(5)}</p><section class="board" dir="ltr"><div class="headings">{headings}</div>{chart}</section><section class="lower"><h2>{e(6)}</h2><div dir="ltr" class="table">{vals}</div><h2>{e(7)}</h2><p>{e(8)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''+chr(10))
 i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pencil','scrap paper'],ink_friendly=True,tags=['tournament reasoning','family games','algorithms','reusable'],created_at='2026-12-09',languages=list(data),i18n=i18n)
for l,v in i18n.items():
 for k,s in v.items():m[k+'_'+l]=s
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+chr(10))
