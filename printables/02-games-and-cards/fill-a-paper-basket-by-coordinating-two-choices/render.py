from pathlib import Path
import json,re
from html import escape
m=(( (4,4),(0,2) ),( (2,0),(2,2) ))
assert all(m[1][c][0]==2 for c in range(2)) and all(m[r][1][1]==2 for r in range(2))
assert {(i,j) for i in range(2) for j in range(2) if m[i][j][0]>=m[1-i][j][0] and m[i][j][1]>=m[i][1-j][1]}=={(0,0),(1,1)}
style='''@page{size:A4;margin:16mm}body{margin:0;color:#161616;font:13pt/1.41 "Noto Sans",sans-serif}h1{font-size:24pt;line-height:1.1;margin:0 0 5mm}p{margin:4mm 0}table{border-collapse:collapse;margin:3mm auto;direction:ltr;width:100%;font-size:13pt}td,th{border:.25mm solid #444;text-align:center;padding:3mm}.check{border-top:1px dashed #666;padding-top:2.5mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
def matrix(lbl,dr):
 return f'<table><thead><tr><th dir="{dr}" scope="col">{lbl}</th><th scope="col">1</th><th scope="col">2</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row">{i+1}</th>'+''.join(f'<td>{a} · {b}</td>' for a,b in row)+'</tr>' for i,row in enumerate(m))+'</tbody></table>'
for f in sorted(Path('translations').glob('*.json')):
 l=f.stem;ls=json.loads(f.read_text(encoding='utf-8'))
 lang={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);dr='rtl' if l=='ar' else 'ltr'
 t,a,b,c,d,h=map(escape,ls)
 out=f'<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{t}</title><style>{style}</style><h1>{t}</h1><p>{a}</p><p>{b}</p>{matrix(h,dr)}<p>{c}</p><p class="check">{d}</p></html>'
 p=Path('editions')/l;p.mkdir(parents=True,exist_ok=True);(p/'source.html').write_text(out)
