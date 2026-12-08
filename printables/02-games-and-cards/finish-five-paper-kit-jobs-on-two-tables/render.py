from pathlib import Path
from html import escape
import json
p=Path(__file__).parent
D={'A':2,'B':3,'C':2,'D':4,'E':1}
parents={'A':(),'B':(),'C':('A',),'D':('B',),'E':('C','D')}
start={'A':0,'B':0,'C':2,'D':3,'E':7}
assert all(start[z]>=start[x]+D[x] for z,ls in parents.items() for x in ls)
assert sum(D[k] for k in 'BDE')==max(start[k]+D[k] for k in start)==8
assert sum(D.values())==12
board=['<svg viewBox="0 0 355 105" xmlns="http://www.w3.org/2000/svg" dir="ltr" aria-hidden="true">']
for y,label in [(26,'1'),(64,'2')]:
 board.append(f'<text x="10" y="{y+12}" font-size="13">{label}</text>')
 for t in range(8):
  x=28+39*t
  board.append(f'<rect x="{x}" y="{y}" width="39" height="24" fill="none" stroke="#666" stroke-width=".65"/>')
for t in range(9):board.append(f'<text x="{28+39*t}" y="15" text-anchor="middle" font-size="11">{t}</text>')
board=''.join(board)+'</svg>'
tiles=['<svg viewBox="0 0 355 58" xmlns="http://www.w3.org/2000/svg" dir="ltr" aria-hidden="true">']
for k,x,y in [('A',28,1),('B',118,1),('C',247,1),('D',28,31),('E',196,31)]:
 w=39*D[k]
 tiles.append(f'<rect x="{x}" y="{y}" width="{w}" height="24" fill="none" stroke="#555" stroke-dasharray="2 2"/><text x="{x+w/2}" y="{y+16}" font-size="13" text-anchor="middle">{k} · {D[k]}</text>')
tiles=''.join(tiles)+'</svg>'
css='''@page{size:A4;margin:15mm}body{margin:0;color:#171717;font:12pt/1.38 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.18;margin:0 0 3mm}p{margin:0 0 3mm}.small{font-size:11pt}svg{display:block;width:100%;margin:2mm 0}footer{border-top:1px dashed #777;padding-top:3mm;margin-top:4mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,strong){font-weight:400}'''
for f in sorted((p/'translations').glob('*.json')):
 l=f.stem;code={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 title,sub,intro,key,rule,play,anskey,answer,replay=map(escape,json.loads(f.read_text()))
 o=p/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 (o/'source.html').write_text(f'''<!doctype html><html lang="{code}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="small">{sub}</p><p>{intro}</p><p><strong>{key}</strong> {rule}</p>{board}<p>{play}</p>{tiles}<footer><p><strong>{anskey}</strong> {answer}</p><p class="small">{replay}</p></footer></html>''')
