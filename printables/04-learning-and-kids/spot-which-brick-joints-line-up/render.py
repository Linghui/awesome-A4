from pathlib import Path
from html import escape
import json
p=Path(__file__).parent
rows_a=[(40,80,120)]*4
rows_b=[(40,80,120),(20,60,100,140)]*2
assert set.intersection(*map(set,rows_a))=={40,80,120}
assert not set.intersection(*map(set,rows_b))
def wall(rows):
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 164 56" aria-hidden="true"><g transform="translate(2 2)" fill="none" stroke="#333" stroke-width=".6"><rect width="160" height="52"/>'+''.join(f'<path d="M0 {j*13}H160"/>' for j in range(1,4))+''.join(f'<path d="M{x} {i*13}v13"/>' for i,xs in enumerate(rows) for x in xs)+'</g></svg>'
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.39 "Noto Sans",sans-serif;color:#171717}h1{font-size:23pt;line-height:1.12;margin:0 0 3mm}p{margin:3mm 0}figure{margin:4mm auto;width:143mm}figure svg{width:143mm;display:block}figcaption{text-align:center;font-weight:600;font-size:11pt;margin:0 0 1mm}.answer{border-top:1px dashed #555;padding-top:3mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,figcaption){font-weight:400}'''
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,start,task,cap_a,cap_b,answer,more=map(escape,json.loads(f.read_text()))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{start}</p><p>{task}</p><figure><figcaption>{cap_a}</figcaption>{wall(rows_a)}</figure><figure><figcaption>{cap_b}</figcaption>{wall(rows_b)}</figure><p class="answer">{answer}</p><p>{more}</p></html>''')
