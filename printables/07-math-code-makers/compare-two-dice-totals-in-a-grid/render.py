from pathlib import Path
from html import escape
from collections import Counter
import json
p=Path(__file__).parent
faces=range(1,7)
totals=Counter(a+b for a in faces for b in faces)
assert sum(totals.values())==36 and [totals[n] for n in [2,6,7,8,12]]==[1,5,6,5,1]
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.44 "Noto Sans",sans-serif;color:#181818}h1{font-size:23pt;line-height:1.09;margin:0 0 3mm}p{margin:2mm 0 4mm}figure{text-align:center;margin:4mm auto 5mm}table{border-collapse:collapse;direction:ltr;margin:2mm auto}th,td{font-size:16pt;width:14mm;height:11mm;text-align:center;padding:0}td{border:.35mm solid #555}th{font-weight:600;color:#353535}figcaption{font-size:10pt}.answer{border-top:1px dashed #777;padding-top:4mm;margin-top:6mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,strong){font-weight:400}'''
table='<table dir="ltr"><thead><tr><th>+</th>'+''.join(f'<th scope="col">{n}</th>' for n in faces)+'</tr></thead><tbody>'
for a in faces:
 table+=f'<tr><th scope="row">{a}</th>'+''.join(f'<td>{a+b}</td>' for b in faces)+'</tr>'
table+='</tbody></table>'
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc); direction='rtl' if lc=='ar' else 'ltr'
 title,intro,how,label,challenge,answer,redo=map(escape,json.loads(f.read_text()))
 dest=p/'editions'/lc;dest.mkdir(parents=True,exist_ok=True)
 (dest/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{direction}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{intro}</p><p>{how}</p><figure><figcaption>{label}</figcaption>{table}</figure><p>{challenge}</p><div class="answer"><p>{answer}</p><p>{redo}</p></div></html>''')
