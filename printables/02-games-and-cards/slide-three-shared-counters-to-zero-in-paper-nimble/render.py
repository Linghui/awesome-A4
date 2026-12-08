from pathlib import Path
from html import escape
from functools import cache
import json,re
D=Path(__file__).resolve().parent
def moves(s):
    return [(i,n,tuple(sorted(s[:i]+(n,)+s[i+1:]))) for i,v in enumerate(s) for n in range(v)]
@cache
def win(s):return any(not win(t) for _,_,t in moves(s))
assert (1,1,4) in [t for _,_,t in moves((1,3,4))]
assert [t for _,_,t in moves((1,3,4)) if not win(t)]==[(1,2,3)] and not win((1,2,3))
def board():
    cells=[]
    for i in range(7):
        x=5+23*i
        hint=f'<circle cx="{x+11.5}" cy="6" r="2.6" fill="none" stroke="#555" stroke-width=".45"/>' if i in (1,3,4) else ''
        cells.append(f'{hint}<rect x="{x}" y="12" width="23" height="25" fill="none" stroke="#222" stroke-width=".45"/><text x="{x+11.5}" y="20" text-anchor="middle" font-size="5.5">{i}</text>')
    return '<svg viewBox="0 0 171 41" xmlns="http://www.w3.org/2000/svg" direction="ltr"><g font-family="DejaVu Sans, sans-serif">'+''.join(cells)+'</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#191919;font:12pt/1.48 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:25pt;line-height:1.25}header p{margin-top:1.5mm}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:4mm}.small,footer{font-size:9.3pt}svg{display:block;width:100%;height:44mm;direction:ltr;margin:4mm 0}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:3mm}footer{margin-top:4mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.55}'''
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem;v=json.loads(f.read_text());assert len(v)==6
    def e(i):
        s=escape(v[i]);return re.sub(r'A4|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p>{board()}<p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · Nimble · CC0 1.0</bdi></footer></main></html>\n''')
