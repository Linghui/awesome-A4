from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
CSS="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:10.9pt/1.42 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:15mm}h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.16}h2{font-size:11.5pt}header{margin-bottom:4mm;border-bottom:.25mm solid #777;padding-bottom:3mm}header p{margin-top:1mm}.spec,footer{font-size:9.4pt}figure{text-align:center;margin:2mm 0}.values{width:100%;border-collapse:collapse;margin:4mm 0;text-align:center;font-size:11.5pt;direction:ltr}.values th,.values td{border:.25mm solid #666;padding:1mm 2mm}.values th:first-child{width:32mm}.values thead{background:#eee}section{margin:4mm 0;border:.25mm solid #777;padding:3mm}p+p{margin-top:2mm}.rtl{font:10.6pt/1.52 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2,html[lang=zh-Hans] th{font-weight:400}"""
def n(v,l):
 return str(v).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')) if l=='ar' else str(v)
def table(l,d,title):
 head='<th></th>'+''.join(f'<th scope="col">{ch}</th>' for ch in 'ABCDEF')
 rows=[]
 for i,values in enumerate(((3,3,2,2,1,1),(1,1,3,3,2,2)),1):
  rows.append(f'<tr><th scope="row" dir="{d}">{title} {n(i,l)}</th>'+''.join(f'<td>{n(x,l)}</td>' for x in values)+'</tr>')
 return '<table class="values"><thead><tr>'+head+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table>'
def cards():
 marks=['M-4 -4h8v8h-8Z','M0 -5L5 0 0 5 -5 0Z','M0 -5L5 4 -5 4Z','M-4 0H4M0 -4V4','M-4 -4L4 4M4 -4L-4 4','M-4 -2H4M-4 2H4']
 parts=[]
 for i,ch in enumerate('ABCDEF'):
  x=1+i*27
  parts.append(f'<rect x="{x}" y="1" width="24" height="34" rx="2" fill="none" stroke="#333" stroke-width=".35" stroke-dasharray="1.4 1"/>')
  parts.append(f'<text x="{x+12}" y="28" text-anchor="middle">{ch}</text><path d="{marks[i]}" transform="translate({x+12} 13)" fill="none" stroke="#333" stroke-width=".8" stroke-linecap="round"/>')
 return '<figure dir="ltr"><svg xmlns="http://www.w3.org/2000/svg" width="162mm" height="36mm" viewBox="0 0 162 36" font-family="Arial,sans-serif" font-size="6" aria-hidden="true">'+''.join(parts)+'</svg></figure>'
for f in sorted((R/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr'
 t=json.loads(f.read_text(encoding='utf8'))
 def e(k):return escape(t[k])
 p=R/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{CSS}</style><main class="{d}"><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="spec">{e('instructions')}</p></header><p>{e('play')}</p>{table(l,d,e('player'))}<p>{e('check')}</p><section><p>{e('replay')}</p><p>{e('limit')}</p></section><h2>{e('keep')}</h2>{cards()}<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>''',encoding='utf8')
