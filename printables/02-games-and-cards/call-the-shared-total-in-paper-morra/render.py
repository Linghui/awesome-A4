from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
def score(a,b,x,y):
 t=a+b
 return (int(x==t and y!=t),int(y==t and x!=t))
assert score(2,4,6,7)==(1,0) and score(2,4,6,6)==(0,0) and score(2,4,7,8)==(0,0)
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#fff;color:#171717;font:11.8pt/1.42 "Noto Sans",sans-serif}main{width:210mm;padding:13mm}h1,p{margin:0}h1{font-size:24pt;line-height:1.23}header{border-bottom:.35mm solid #333;padding-bottom:2mm;margin-bottom:4mm}header p,p+p{margin-top:1.7mm}.small,footer{font-size:9.4pt}.tracks{margin:3mm 0;display:grid;gap:2mm}.track{display:grid;grid-template-columns:28mm 1fr;gap:2mm;align-items:center}.nums{direction:ltr;display:grid;grid-template-columns:repeat(8,1fr);gap:1mm}.nums bdi{display:grid;place-items:center;min-height:13mm;border:.28mm solid #444}.track strong{font-size:10.5pt}.key{border-top:.35mm dashed #555;margin-top:3mm;padding-top:2.5mm}footer{margin-top:3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.53}'''
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem;v=json.loads(f.read_text());assert len(v)==10
    def e(i):
        s=escape(v[i]);return re.sub(r'A4|[0-9]+|[AB]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>' if 'إلى' not in m[0] else m[0],s) if l=='ar' else s
    tracks=''.join(f'<div class="track"><strong>{e(i)}</strong><div class="nums">'+''.join(f'<bdi>{j}</bdi>' for j in (range(1,9) if i==9 else range(4)))+'</div></div>' for i in (7,8,9))
    o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
    (o/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e(0)}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><p>{e(3)}</p><div class="tracks">{tracks}</div><p>{e(4)}</p><p class="key">{e(5)}</p><p>{e(6)}</p><footer><bdi>AwesomeA4 · Morra · CC0 1.0</bdi></footer></main></html>\n''')
