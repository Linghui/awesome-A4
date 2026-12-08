from pathlib import Path
from html import escape
import json
p=Path(__file__).parent
D='ABC'
wins=[]
for pos in D:
 reveal=next(x for x in D if x not in ('A',pos))
 change=next(x for x in D if x not in ('A',reveal))
 wins.append(change==pos)
assert wins==[False,True,True]
board='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 110" dir="ltr" aria-hidden="true">'+''.join(f'<path d="M{x} 104V18Q{x+40} -6 {x+80} 18v86z" stroke="#444" stroke-width="1.6" fill="none"/><text x="{x+40}" y="40" font-size="20" text-anchor="middle">{d}</text><rect x="{x+8}" y="51" width="64" height="47" rx="3" stroke="#999" stroke-dasharray="3 3" stroke-width="1" fill="none"/>' for x,d in zip((13,125,237),D))+'</svg>'
star='<svg xmlns="http://www.w3.org/2000/svg" width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 3.1 6.2 6.9 1-5 4.8 1.2 6.8-6.2-3.2-6.2 3.2L7 14l-5-4.8 6.9-1z" fill="none" stroke="#222" stroke-width="1.4"/></svg>'
cards='<div>'+star+'</div><div></div><div></div>'
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.36 "Noto Sans",sans-serif;color:#171717}h1{font-size:23pt;line-height:1.12;margin:0 0 3mm}.sub{font-size:11pt}p{margin:0 0 3mm}.board{margin:3mm 0}.board svg{width:145mm;max-width:100%;display:block;margin:auto}.cut{display:grid;grid-template-columns:repeat(3,28mm);justify-content:center;gap:8mm;direction:ltr}.cut>div{border:1px dashed #777;height:20mm;display:grid;place-items:center}.key{border-top:1px dashed #777;margin-top:4mm;padding-top:3mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,strong){font-weight:400}'''
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,sub,setup,key,rule,trial,akey,answer,replay=map(escape,json.loads(f.read_text()))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{setup}</p><p><strong>{key}</strong> {rule}</p><div class="board">{board}</div><p>{trial}</p><div class="cut">{cards}</div><footer class="key"><p><strong>{akey}</strong> {answer}</p><p class="sub">{replay}</p></footer></html>''')
