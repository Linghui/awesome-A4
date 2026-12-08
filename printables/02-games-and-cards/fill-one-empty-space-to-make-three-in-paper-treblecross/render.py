from pathlib import Path
from html import escape
from functools import cache
import json,re
D=Path(__file__).resolve().parent
def wins(n):
    masks=[7<<i for i in range(n-2)]
    def triple(s): return any(s&t==t for t in masks)
    @cache
    def win(s):return any(triple(t) or not win(t) for i in range(n) if not(s>>i&1) for t in [s|(1<<i)])
    assert [i for i in range(n) if triple((1<<2)|(1<<4)|(1<<i))]==[3]
    return [i+1 for i in range(n) if not win(1<<i)]
assert wins(7)==[4] and wins(9)==[1,4,5,6,9]
def board(n,letter):
    cells=''
    for i in range(n):
        x=19+i*16
        cells+=f'<rect x="{x}" y="5" width="16" height="19" fill="none" stroke="#333" stroke-width=".5"/><text x="{x+8}" y="11" text-anchor="middle" font-size="4">{i+1}</text>'
    return f'<svg viewBox="0 0 169 29" xmlns="http://www.w3.org/2000/svg" direction="ltr"><g font-family="DejaVu Sans, sans-serif"><text x="8" y="17" font-size="6">{letter}</text>{cells}</g></svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#191919;font:12pt/1.45 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.27}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:3mm}p+p{margin-top:2mm}h1+p{margin-top:1.5mm}.small,footer{font-size:9.4pt}svg{display:block;width:100%;height:33mm;direction:ltr}.boards{margin:3mm 0}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem;v=json.loads(f.read_text());assert len(v)==6
    def e(i):
        s=escape(v[i]);return re.sub(r'A4|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p><div class="boards">{board(7,'A')}{board(9,'B')}</div><p>{e(4)}</p><p class="key">{e(5)}</p><footer><bdi>AwesomeA4 · Treblecross · CC0 1.0</bdi></footer></main></html>\n''')
