from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['family game','logic puzzle','chess','reusable'],created_at='2026-12-09',languages=[],i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.50 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,p{margin:0}h1{font-size:23pt;line-height:1.2}p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:4mm}table{border-collapse:collapse;margin:3mm auto;direction:ltr;text-align:center;table-layout:fixed}th{font-size:11pt;height:7mm}td{width:18mm;height:17mm;border:.3mm solid #555;font-size:19pt;font-weight:700}th:first-child{width:7mm}aside{text-align:center;margin:3mm 0 5mm}.solution{border-top:.31mm dashed #777;padding-top:3mm;margin-top:5mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}'''
steps={(x,y) for x in(-2,-1,1,2) for y in(-2,-1,1,2) if abs(x*y)==2}
def jump(x,y):return {(x+a,y+b) for a,b in steps if 1<=x+a<=5 and 1<=y+b<=5}
assert jump(1,1)&jump(4,4)=={(2,3),(3,2)}
board='<table dir="ltr"><tr><th></th>'+''.join(f'<th>{c}</th>' for c in 'ABCDE')+'</tr>'
icons={'A1':'●','D4':'★','B3':'×'}
for row in range(1,6):
 board+=f'<tr><th>{row}</th>'+''.join(f'<td>{icons.get(f"{c}{row}","")}</td>' for c in 'ABCDE')+'</tr>'
board+='</table>'
for line in (p/'copy.txt').read_text().splitlines():
 l,*v=line.split('|');assert len(v)==10
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 def e(i):return re.sub(r'A1 → C2 → D4|[A-E][1-5]',lambda x:'<bdi dir="ltr">'+x.group()+'</bdi>',escape(v[i]))
 legend=' · '.join(f'<bdi>{c} {e(i)}</bdi>' for c,i in [('●',7),('★',8),('×',9)])
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><p>{e(3)}</p><p><strong>{e(4)}</strong></p>{board}<aside>{legend}</aside><p class="solution">{e(5)}</p><p>{e(6)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 (p/'translations'/f'{l}.json').write_text(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['languages'].append(l);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
