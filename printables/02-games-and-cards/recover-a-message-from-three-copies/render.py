import json,re
from pathlib import Path
from html import escape
p=Path(__file__).resolve().parent
css='@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:13pt/1.43 "Noto Sans",sans-serif}h1{font-size:25pt;font-weight:400;margin:0 0 4mm}p{margin:0 0 5mm}.sub{font-size:11pt}.code{width:124mm;max-width:100%;margin:4mm auto}svg{width:100%;display:block}footer{border-top:1px dashed #888;padding-top:4mm;margin-top:5mm}body{font-family:"Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}html[lang="zh-Hans"] body{font-family:"Noto Sans CJK SC",sans-serif}'
art='<svg viewBox="0 0 190 121" dir="ltr" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"><path d="M18 28h152v72H18zM56 28v72m38-72v72m38-72v72M18 52h152m-152 24h152" stroke="#555" fill="none"/><text x="37" y="19" text-anchor="middle" font-size="12" font-weight="700">1</text><path d="M33 36l8 8m0-8l-8 8" stroke="#222" stroke-width="2.15" fill="none"/><circle cx="37" cy="64" r="4.8" stroke="#222" stroke-width="2.15" fill="none"/><path d="M33 84l8 8m0-8l-8 8" stroke="#222" stroke-width="2.15" fill="none"/><text x="75" y="19" text-anchor="middle" font-size="12" font-weight="700">2</text><path d="M71 36l8 8m0-8l-8 8" stroke="#222" stroke-width="2.15" fill="none"/><circle cx="75" cy="64" r="4.8" stroke="#222" stroke-width="2.15" fill="none"/><circle cx="75" cy="88" r="4.8" stroke="#222" stroke-width="2.15" fill="none"/><text x="113" y="19" text-anchor="middle" font-size="12" font-weight="700">3</text><path d="M109 36l8 8m0-8l-8 8" stroke="#222" stroke-width="2.15" fill="none"/><path d="M109 60l8 8m0-8l-8 8" stroke="#222" stroke-width="2.15" fill="none"/><circle cx="113" cy="88" r="4.8" stroke="#222" stroke-width="2.15" fill="none"/><text x="151" y="19" text-anchor="middle" font-size="12" font-weight="700">4</text><circle cx="151" cy="40" r="4.8" stroke="#222" stroke-width="2.15" fill="none"/><circle cx="151" cy="64" r="4.8" stroke="#222" stroke-width="2.15" fill="none"/><path d="M147 84l8 8m0-8l-8 8" stroke="#222" stroke-width="2.15" fill="none"/></svg>'

for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 def e(s):
  x=escape(s)
  return re.sub(r'× ○ × ○|A4|[×○14]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',x) if dr=='rtl' else x
 title,sub,setup,task,again,check=map(e,json.loads(f.read_text()))
 d=p/'editions'/l;d.mkdir(parents=True,exist_ok=True)
 (d/'source.html').write_text(f'<!doctype html><html lang="{loc}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{setup}</p><div class="code">{art}</div><p>{task}</p><p>{again}</p><footer>{check}</footer></html>',encoding='utf-8')
