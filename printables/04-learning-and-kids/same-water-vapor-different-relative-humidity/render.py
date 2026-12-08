from pathlib import Path
from html import escape
import json
p=Path(__file__).parent
amount=8
assert (100*amount//20,100*amount//10,100*amount//8)==(40,80,100)
def grid(n):
 cells=''.join(f'<rect x="{12+29*(i%5)}" y="{5+24*(i//5)}" width="22" height="18" rx="2" fill="{("#454545" if i<amount else "white")}" stroke="#777"/>' for i in range(n))
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 165 100" dir="ltr" aria-hidden="true">{cells}</svg>'
css='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12pt/1.4 "Noto Sans",sans-serif}h1{font-size:23pt;line-height:1.2;margin:0 0 3mm}h2{font-size:12pt;margin:0 0 2mm}.sub{font-size:11pt}p{margin:0 0 3.8mm}.pair{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:4mm 0}.pair section{border:1px solid #aaa;border-radius:2mm;padding:3mm}.pair svg{display:block;width:100%;max-height:50mm}.pair h2{text-align:center}footer{border-top:1px dashed #777;padding-top:4mm;margin-top:5mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,h2,strong){font-weight:400}'''
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem; code={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,sub,intro,play,key,ans,replay,a,b=map(escape,json.loads(f.read_text()))
 o=p/'editions'/lc;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{code}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="sub">{sub}</p><p>{intro}</p><div class="pair"><section><h2>{a}</h2>{grid(20)}</section><section><h2>{b}</h2>{grid(10)}</section></div><p>{play}</p><footer><p><strong>{key}</strong> {ans}</p><p class="sub">{replay}</p></footer></html>''')
