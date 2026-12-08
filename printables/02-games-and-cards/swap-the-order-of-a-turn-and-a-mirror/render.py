import json
import re
from html import escape
from pathlib import Path
p=Path(__file__).resolve().parent
css='@page{size:A4;margin:15mm}body{font:14pt/1.4 "Noto Sans",sans-serif;color:#171717;margin:0}h1{font-size:26pt;font-weight:400;margin:0 0 4mm}.small{font-size:11pt}p{margin:0 0 6mm}.row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3mm;margin:5mm 0}svg{width:100%;display:block;border-bottom:1px solid #bbb}footer{border-top:1px dashed #777;padding-top:4mm;margin-top:6mm}'
art='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 132 120" aria-hidden="true"><g stroke="#161616" fill="none" stroke-linecap="round">\n <path d="M66 16 V105" stroke="#999" stroke-dasharray="3 4"/><circle cx="66" cy="60" r="3.5" fill="white"/>\n <path d="M66 54 L66 29 m6 6 l-6 -6 l-6 6" stroke-width="3.3"/><circle cx="92" cy="60" r="4.6" fill="#171717"/></g>\n <text x="10" y="114" style="font:700 10pt sans-serif">S</text></svg><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 132 120" aria-hidden="true"><g stroke="#161616" fill="none" stroke-linecap="round">\n <path d="M66 16 V105" stroke="#999" stroke-dasharray="3 4"/><circle cx="66" cy="60" r="3.5" fill="white"/>\n <path d="M60 60 L35 60 m6 -6 l-6 6 l6 6" stroke-width="3.3"/><circle cx="66" cy="86" r="4.6" fill="#171717"/></g>\n <text x="10" y="114" style="font:700 10pt sans-serif">A</text></svg><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 132 120" aria-hidden="true"><g stroke="#161616" fill="none" stroke-linecap="round">\n <path d="M66 16 V105" stroke="#999" stroke-dasharray="3 4"/><circle cx="66" cy="60" r="3.5" fill="white"/>\n <path d="M72 60 L97 60 m-6 6 l6 -6 l-6 -6" stroke-width="3.3"/><circle cx="66" cy="34" r="4.6" fill="#171717"/></g>\n <text x="10" y="114" style="font:700 10pt sans-serif">B</text></svg>'

for f in sorted((p/'translations').glob('*.json')):
 l=f.stem
 txt=json.loads(f.read_text())
 loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
 dr='rtl' if l=='ar' else 'ltr'
 def e(s):
  safe=escape(s)
  return re.sub(r'A4|[ABS12]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',safe) if dr=='rtl' else safe
 title,sub,setup,*tail=map(e,txt)
 out=p/'editions'/l
 out.mkdir(parents=True,exist_ok=True)
 html=f'<!doctype html><html lang="{loc}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css} .row{{direction:ltr}}</style><h1>{title}</h1><p class="small">{sub}</p><p>{setup}</p><div class="row">{art}</div>'
 html+=''.join(f'<p>{s}</p>' for s in tail[:-1])
 (out/'source.html').write_text(html+f'<footer>{tail[-1]}</footer></html>')
