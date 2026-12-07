"""Render the same fictional gauge data in all supported locales."""
from html import escape as h
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
values=(0,4,None,11,11)
assert tuple(values[j]-values[i] if values[i] is not None and values[j] is not None else None for i,j in [(0,1),(1,3),(3,4),(1,2)])==(4,7,0,None)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif;color:#171717}
main{width:210mm;height:297mm;padding:12mm 13mm;font-size:11pt;line-height:1.4}
h1{font-size:24pt;line-height:1.15;margin:1.4mm 0 2mm}h2{font-size:13pt;margin:5mm 0 2mm}
p{margin:0 0 2mm}.print{font-size:9pt;color:#444}header{border-bottom:.28mm solid;padding-bottom:3mm;margin-bottom:4mm}
.gauges{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:2.1mm;text-align:center;margin:3mm 0}
figure{margin:0;border:.3mm solid #555;border-radius:1.4mm;padding:1.2mm 1mm;min-height:60mm}
figcaption{font-size:10pt;font-weight:bold}.gauges svg{display:block;height:49mm;width:100%;margin:auto}
.missing{min-height:49mm;display:grid;align-content:center;justify-items:center;padding:1mm;font-size:9pt;line-height:1.2;overflow-wrap:anywhere}
.missing strong{font-size:22pt;font-weight:400}.missing span{display:block}
.tables{display:grid;grid-template-columns:1fr 1fr;gap:4mm}
table{width:100%;border-collapse:collapse;font-size:9.5pt;text-align:center}
th,td{border:.3mm solid #444;padding:1.5mm;min-width:12mm}
.response{border-bottom:.25mm solid #777;height:7mm;margin:2mm 0 4mm}
.answer{border:.3mm dashed #555;padding:2.4mm;font-size:9.2pt;margin-top:4mm}.answer b{display:block;margin-bottom:1mm}
footer{margin-top:4mm;color:#555;font-size:8.5pt}html[lang=zh] *{font-weight:400!important}
"""
def gauge(v):
 top=52-3.6*v
 fill=f'<rect x="9" y="{top:g}" width="19" height="{52-top:g}" fill="#d2d2d2"/><path d="M9 {top:g}H28" stroke="#333" stroke-width=".55"/>' if v else ""
 marks=[]
 for n in range(13):
  y=52-3.6*n
  marks.append(f'<path d="M28 {y:g}H{31.7 if n%2==0 else 30.1}"/>')
  if n%2==0:marks.append(f'<text x="35" y="{y+.9:g}" text-anchor="middle" stroke="none" fill="#171717" font-size="2.8">{n}</text>')
 return f'<svg viewBox="0 0 39 56" aria-hidden="true"><path d="M9 7V52H28V7" fill="none" stroke="#222" stroke-width=".5"/>{fill}<g stroke="#222" stroke-width=".33"><path d="M9 52H28"/>{"".join(marks)}</g></svg>'
for f in sorted((ROOT/'translations').glob('*.json')):
 lang=f.stem; t={k:h(v) for k,v in json.loads(f.read_text(encoding='utf-8')).items()}; rtl=lang=='ar'
 if rtl:
  for k in ('context','p1','p2','answer'):
   import re
   t[k]=re.sub(r'\b([A-E])\b',r'<bdi dir="ltr">\1</bdi>',t[k])
 labels='ABCDE'
 figures="".join(f'<figure><figcaption>{l}</figcaption>'+ (gauge(v) if v is not None else f'<div class="missing" dir="auto"><strong>?</strong><span>{t["missing"]}</span></div>')+'</figure>' for l,v in zip(labels,values))
 table1=f'<table aria-label="{t["order"]}"><tr><th></th>'+''.join(f'<th scope="col">{l}</th>' for l in labels)+f'</tr><tr><th scope="row">{t["level"]}</th>'+('<td>&nbsp;</td>'*5)+'</tr></table>'
 table2=f'<table aria-label="{t["interval"]}"><tr><th scope="row">{t["interval"]}</th>'+''.join(f'<th scope="col"><bdi dir="ltr">{l}</bdi></th>' for l in ('A–B','B–D','D–E','B–C'))+f'</tr><tr><th scope="row">{t["added"]}</th>'+('<td>&nbsp;</td>'*4)+'</tr></table>'
 page=f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><meta charset="utf-8"><title>{t["title"]}</title><style>{css}</style>
<main><header><p class="print">AwesomeA4 · {t["instructions"]}</p><h1>{t["title"]}</h1><p>{t["summary"]}</p></header>
<p>{t["context"]}</p><h2>{t["h1"]}</h2><p>{t["p1"]}</p><div class="gauges">{figures}</div>{table1}
<h2>{t["h2"]}</h2><p>{t["p2"]}</p>{table2}<div class="response"></div>
<section class="answer"><b>{t["check"]}</b>{t["answer"]}</section><footer>AwesomeA4 · CC0 1.0</footer></main></html>'''
 o=ROOT/'editions'/lang/'source.html';o.parent.mkdir(parents=True,exist_ok=True);o.write_text(page,encoding='utf-8')
