from pathlib import Path
p=Path(__file__).parent
upper=2; lower=90; split=46
assert lower-split==split-upper==44
outline='M42 2Q56 2 62 14Q74 15 77 27Q80 41 66 47Q66 58 56 64L56 90H28V64Q17 59 17 47Q4 43 5 30Q6 17 20 15Q28 2 42 2Z'
def pieces():
 z=['<svg class="pieces" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 172 99" dir="ltr">']
 for i,l in enumerate('AB'):
  z.append(f'<g transform="translate({88*i} 2)"><path d="{outline}" fill="#fff" stroke="#151515" stroke-width=".6"/>')
  if i==0:z.append('<path d="M42 2v44" stroke="#222" stroke-width=".72"/>')
  else:z.append('<path d="M42 90V46" stroke="#222" stroke-width=".72"/>')
  z.append(f'<circle cx="42" cy="46" r="1.25" fill="white" stroke="#222" stroke-width=".5"/><text x="25" y="35" font-size="6.5">{l}</text></g>')
 return ''.join(z)+'</svg>'
def top_view():
 return '<svg class="joint" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 230 69" dir="ltr"><path d="M65 36h102M116 7v57" stroke="#222" stroke-width="2.4"/><path d="M116 27h9v9" fill="none" stroke="#666" stroke-width="1.2"/><text x="177" y="41" font-size="14">A</text><text x="125" y="14" font-size="14">B</text></svg>'
css='@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12.3pt/1.4 "Noto Sans",sans-serif}h1{font-size:23pt;font-weight:500;margin:0 0 3mm}p{margin:0 0 3mm}.sub{font-size:10.8pt}.joint{width:66mm;display:block;margin:1mm auto 2mm}.pieces{width:172mm;max-width:100%;display:block;margin:auto}'

import json
from html import escape
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; v=json.loads(f.read_text())
 title,sub,intro,play,note,reuse=map(escape,v)
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 dr='rtl' if lc=='ar' else 'ltr'
 out=p/'editions'/lc; out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}html[lang=ar] body{{font-family:"Noto Sans Arabic",sans-serif}}html[lang=zh-Hans] body{{font-family:"Noto Sans CJK SC",sans-serif}}html[lang=zh-Hans] h1{{font-weight:400}}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><p>{play}</p>{top_view()}<p class="sub">{note}</p>{pieces()}<p>{reuse}</p></html>''')
