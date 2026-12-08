from pathlib import Path
from html import escape
import json
p=Path(__file__).parent
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.38 "Noto Sans",sans-serif;color:#171717}h1{font-size:23pt;line-height:1.12;margin:0 0 3mm}.sub{font-size:11pt}p{margin:0 0 3mm}.pic{width:155mm;margin:4mm auto}.pic svg{display:block;width:155mm}.key{border-top:1px dashed #777;padding-top:3mm;margin-top:4mm}'''
grid=''.join(f'<rect x="{12+26*(i%3)}" y="{8+26*(i//3)}" width="26" height="26" fill="none" stroke="#555" stroke-width=".6"/>' for i in range(9))
tiles=[]
for i in range(8):
 x=103+27*(i%2);y=2+24*(i//2)
 lit=f'<circle cx="{x+10}" cy="{y+10}" r="4" fill="#222"/>' if i<4 else f'<path d="M{x+6} {y+14}l8-8m-5 10 7-7" stroke="#222" stroke-width="1.5"/>'
 tiles.append(f'<rect x="{x}" y="{y}" width="20" height="20" fill="white" stroke="#777" stroke-width=".4" stroke-dasharray="1.5 1"/>{lit}')
pic=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 155 96" dir="ltr" aria-hidden="true">{grid}{"".join(tiles)}</svg>'

css+='''html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,strong){font-weight:400}'''
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc)
 direction='rtl' if lc=='ar' else 'ltr'
 title,sub,setup,turn,rule,win,goal,ex,example,replay=map(escape,json.loads(f.read_text()))
 out=p/'editions'/lc
 out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{direction}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{setup}</p><p><strong>{turn}</strong> {rule}</p><div class="pic">{pic}</div><p><strong>{win}</strong> {goal}</p><footer class="key"><p><strong>{ex}</strong> {example}</p><p class="sub">{replay}</p></footer></html>''')
