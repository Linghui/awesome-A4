from pathlib import Path
from html import escape
from itertools import product
import json
sums={a+b for a,b in product(range(1,4),repeat=2)}
assert sums==set(range(2,7))
def check(a,b,bid,bidder):
 return bidder if a+b>=bid else 1-bidder
assert check(2,3,5,1)==1 and check(2,1,5,1)==0
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.34 "Noto Sans",sans-serif;color:#171717}h1{font-size:23pt;line-height:1.08;margin:0 0 3mm}p{margin:3mm 0}.cards{display:grid;grid-template-columns:repeat(3,26mm);gap:1.5mm 3mm;justify-content:center;direction:ltr;margin:2mm auto 4mm}.card{border:1px dashed #777;display:grid;place-content:center;height:27mm;font-size:21pt;font-weight:600}.example{border-top:1px dashed #777;padding-top:3mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}.set{text-align:center;font-size:10pt;margin:3mm 0 0}.card{direction:ltr}'''
cards='<div class="cards">'+''.join(f'<span class="card">{n}</span>' for n in (1,2,3))+'</div>'
p=Path(__file__).parent
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,prep,play,challenge,one,two,example,replay=map(escape,json.loads(f.read_text()))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{prep}</p><p>{play}</p><p>{challenge}</p><p class="set">{one}</p>{cards}<p class="set">{two}</p>{cards}<p class="example">{example}</p><p>{replay}</p></html>''')
