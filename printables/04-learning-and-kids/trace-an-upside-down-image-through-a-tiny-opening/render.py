import json,re
from html import escape
from pathlib import Path
p=Path(__file__).resolve().parent
css='@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:13pt/1.43 "Noto Sans",sans-serif}h1{font-size:25pt;font-weight:400;margin:0 0 4mm}.sub{font-size:11pt}p{margin:0 0 5mm}svg{width:100%;display:block;margin:3mm 0}footer{border-top:1px dashed #888;margin-top:6mm;padding-top:4mm}body{font-family:"Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}html[lang="zh-Hans"] body{font-family:"Noto Sans CJK SC",sans-serif}'
art='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 150" dir="ltr" aria-hidden="true">\n <path d="M30 47L270 116" stroke="#202020" stroke-width="1.7" fill="none"/>\n <path d="M30 93L270 24" stroke="#202020" stroke-width="1.7" stroke-dasharray="4 2" fill="none"/>\n <path d="M110 18v45m0 14v49" stroke="#222" stroke-width="4" stroke-linecap="square"/>\n <path d="M190 20v103M270 16v111" stroke="#777" stroke-width="1.25"/>\n <path d="M30 40l7 13H23z" fill="white" stroke="#111" stroke-width="1.65"/><circle cx="30" cy="93" r="6.5" fill="white" stroke="#111" stroke-width="1.65"/>\n <circle cx="190" cy="47" r="3.2" fill="white" stroke="#222"/><circle cx="190" cy="93" r="3.2" fill="white" stroke="#222"/>\n <circle cx="270" cy="24" r="3.2" fill="white" stroke="#222"/><circle cx="270" cy="116" r="3.2" fill="white" stroke="#222"/>\n <g font-size="12" font-weight="700" text-anchor="middle" fill="#222"><text x="30" y="142">A</text><text x="110" y="142">B</text><text x="190" y="142">1</text><text x="270" y="142">2</text></g>\n </svg>'

for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 def e(s):
  z=escape(s)
  return re.sub(r'A4|[AB12]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',z) if dr=='rtl' else z
 title,sub,setup,task,answer,again=map(e,json.loads(f.read_text()))
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True)
 (d/'source.html').write_text(f'<!doctype html><html lang="{loc}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{setup}</p>{art}<p>{task}</p><footer><p>{answer}</p><p>{again}</p></footer></html>',encoding='utf-8')
