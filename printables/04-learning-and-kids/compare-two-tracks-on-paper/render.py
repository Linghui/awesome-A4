from pathlib import Path
from html import escape
import json, re
D=Path(__file__).resolve().parent
rows={'A':(1,3,5,7),'B':(1,4,7,10)}
spacing=lambda xs: tuple(b-a for a,b in zip(xs,xs[1:]))
assert spacing(rows['A'])==(2,2,2) and spacing(rows['B'])==(3,3,3)
assert (sum(spacing(rows['A'])),sum(spacing(rows['B'])))==(6,9)
assert sum(spacing(rows['B']))-sum(spacing(rows['A']))==3
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:white;font:11.35pt/1.43 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.34}h2{font-size:13pt}header{border-block-end:.4mm solid #444;padding-block-end:2.4mm;margin-bottom:3.2mm}.print{font-size:9pt;margin-top:.6mm}section{margin-bottom:3.3mm}.tracks{padding:1.8mm 2mm;margin-top:3mm;border:.26mm solid #555}.track+.track{border-top:.24mm solid #999;margin-top:1mm;padding-top:1mm}.track h3{font-size:10.5pt;margin:0;padding-inline-start:1.5mm}.track svg{display:block;width:100%;height:24mm}.qs{margin:1.6mm 0 0;padding-inline-start:6mm}.qs li{margin-bottom:2mm;border-block-end:.22mm solid #999;padding-bottom:4.8mm}.key{border-block-start:.4mm dashed #444;padding-top:2mm;font-size:10pt}.key h2{font-size:11.15pt;margin-bottom:1mm}.key ol{margin:0;padding-inline-start:5.7mm}.key li+li{margin-top:.7mm}footer{font-size:8.5pt}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.52}'''
def svg(xs,rtl):
    assert min(xs)>=0 and max(xs)<=11
    segments='M4 3H114M4 17H114'+''.join(f'M{4+10*i} 3V17' for i in range(12))
    body=f'<path d="{segments}" stroke="#676767" stroke-width=".42" fill="none"/>'
    body+=''.join(f'<circle cx="{4+10*i}" cy="10" r="2.05" fill="#202020"/>' for i in xs)
    return f'<svg viewBox="0 0 118 20" aria-hidden="true"><g{(" transform=\"translate(118 0) scale(-1 1)\"" if rtl else "")}>{body}</g></svg>'
for f in sorted((D/'translations').glob('*.json')):
    l=f.stem;d=json.loads(f.read_text())
    def e(k):
        s=escape(d[k])
        return re.sub(r'(?<![A-Za-z])[AB](?![A-Za-z])|[0-9]+(?: \+ [0-9]+)*', lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    trails=''.join(f'<section class="track"><h3>{e("trail")} <bdi dir="ltr">{name}</bdi></h3>{svg(points,l=="ar")}</section>' for name,points in rows.items())
    q=''.join(f'<li>{e(f"q{i}")}</li>' for i in (1,2,3))
    a=''.join(f'<li>{e(f"a{i}")}</li>' for i in (1,2,3))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('readhead')}</h2><p>{e('rules')}</p><div class="tracks">{trails}</div></section><section><h2>{e('tryhead')}</h2><ol class="qs">{q}</ol></section><section class="key"><h2>{e('answers')}</h2><ol>{a}</ol></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
