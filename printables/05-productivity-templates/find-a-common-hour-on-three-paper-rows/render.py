from pathlib import Path
from html import escape
import re,json
r=['11011110','10111101','01111011']
def slots(rows):
 return [j for j in range(7) if all(row[j:j+2]=='11' for row in rows)]
assert slots(r)==[3]
assert slots(r[:2]+['01111111'])==[3,4]
times=['09:00','09:30','10:00','10:30','11:00','11:30','12:00','12:30']
def grid(rows,times,what):
 return '<table dir="ltr"><caption>'+what+'</caption><thead><tr><th></th>'+''.join(f'<th scope="col">{t}</th>' for t in times)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{a}</th>'+''.join(f'<td>{ {"0":"×","1":"○"," ":"&nbsp;"}[c]}</td>' for c in b)+'</tr>' for a,b in zip('ABC',rows))+'</tbody></table>'
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.36 "Noto Sans",sans-serif;color:#1b1b1b}h1{font-size:22pt;margin:0 0 3mm}p{margin:2.8mm 0}table{border-collapse:collapse;margin:4mm auto;width:100%;table-layout:fixed;font-size:11pt}tr td,tr th{height:10mm;text-align:center}td{border:1px solid #666;font-size:15pt}th:first-child{width:11mm}caption{font-size:11pt;font-weight:bold;margin-bottom:2mm}.check{border-top:1px dashed #777;padding-top:3mm}'''

css+='''html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,caption){font-weight:400}caption{unicode-bidi:plaintext}td{font-family:"Noto Sans",sans-serif}'''
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,intro,instructions,cap,answer,label,repeat=map(escape,json.loads(f.read_text()))
 if lc=='ar':answer=re.sub(r'\b([0-9]{2}:[0-9]{2})\b',lambda q:f'<bdi dir="ltr">{q[0]}</bdi>',answer)
 sample=grid(r,times,cap)
 blank=grid([' '*8]*3,['&nbsp;']*8,label)
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{intro}</p><p>{instructions}</p>{sample}<p class="check">{answer}</p>{blank}<p>{repeat}</p></html>''')
