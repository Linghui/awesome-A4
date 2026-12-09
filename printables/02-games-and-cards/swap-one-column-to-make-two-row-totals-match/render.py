from pathlib import Path
from html import escape
import json,re
p=Path(__file__).resolve().parent
m=dict(id=p.name,category='02-games-and-cards',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['arithmetic','family game','reusable'],created_at='2026-12-09',languages=[],i18n={})
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:12pt/1.53 "Noto Sans",sans-serif}main{width:210mm;padding:19mm 16mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.22}h2{font-size:13pt}p+p,h1+p,h2+p{margin-top:2mm}header{border-bottom:.4mm solid #444;padding-bottom:4mm;margin-bottom:4mm}section{margin-top:5mm}.boards{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:5mm 0}table{border-collapse:collapse;width:100%;table-layout:fixed;direction:ltr}caption{font-size:13pt;font-weight:700;direction:inherit;margin-bottom:2mm}th,td{text-align:center;height:12mm;border:.27mm solid #555}td{font-size:17pt;font-weight:650}th:first-child{width:30%}th{font-size:9pt}.answer{border-top:.3mm dashed #555;padding-top:3mm}footer{margin-top:4mm;font-size:9pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","Noto Sans",sans-serif}'''
data=(((4,6,2),(3,3,4)),((4,6,5),(3,3,3)))
for board,solution,target in zip(data,(0,1),(11,12)):
 results=[(sum(board[0])-board[0][i]+board[1][i],sum(board[1])-board[1][i]+board[0][i]) for i in range(3)]
 assert results[solution]==(target,target) and sum(a==b for a,b in results)==1
for line in (p/'copy.txt').read_text().splitlines():
 l,*v=line.split('|');assert len(v)==13
 q=p/'editions'/l;q.mkdir(parents=True,exist_ok=True);di='rtl' if l=='ar' else 'ltr'
 def e(i):return re.sub(r'[ABC]|\b(?:11|12)\b',lambda x:'<bdi dir="ltr">'+x.group()+'</bdi>',escape(v[i])) if i in(10,12) else escape(v[i])
 cards=[]
 for k,board in enumerate(data):
  rows=''.join(f'<tr><th scope="row"><bdi>{e(5+i)}</bdi></th>'+''.join(f'<td>{n}</td>' for n in row)+'</tr>' for i,row in enumerate(board))
  cards.append(f'<table><caption><bdi dir="{di}">{e(7+k)}</bdi></caption><thead><tr><th></th><th scope="col">A</th><th scope="col">B</th><th scope="col">C</th></tr></thead><tbody>{rows}</tbody></table>')
 (q/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{di}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p>{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p><div class="boards">{"".join(cards)}</div></section><section class="answer"><h2>{e(9)}</h2><p>{e(10)}</p></section><section><h2>{e(11)}</h2><p>{e(12)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
 (p/'translations'/f'{l}.json').write_text(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n')
 d=dict(title=v[0],summary=v[1],instructions=v[2]);m['languages'].append(l);m['i18n'][l]=d;m.update({k+'_'+l:x for k,x in d.items()})
(p/'meta.json').write_text(json.dumps(m,ensure_ascii=False,separators=(',',':'))+'\n')
