from pathlib import Path
from html import escape
from itertools import pairwise
import json,re
D=Path(__file__).resolve().parent
series=(('21435','12435','12345'),
        ('42513','24513','24153','21453','12453','12435','12345'))
def inversions(s):
    return sum(a>b for i,a in enumerate(s) for b in s[i+1:])
for stories, want in zip(series,(2,6)):
    assert len(stories)-1==inversions(stories[0])==want
    for a,b in pairwise(stories):
        points=[i for i,x in enumerate(a) if x!=b[i]]
        assert len(points)==2 and points[1]==points[0]+1
        i,j=points
        assert (a[i],a[j])==(b[j],b[i]) and inversions(a)-1==inversions(b)
def mini(s):
    return ''.join(f'<span class="little{" moved" if j<2 else ""}" aria-label="{i}">{i}</span>' for j,i in enumerate(s))
solution=lambda s:' &nbsp;→&nbsp; '.join(' '.join(v) for v in s)
def deck():
    keys=''.join(f'<g class="card" data-card="{i}"><text x="{18.6+(i-1)*37}" y="29.0" text-anchor="middle" font-family="sans-serif" font-size="22">{i}</text></g>' for i in range(1,6))
    vert=''.join(f'M{.5+i*37} .6V44.4' for i in range(1,5))
    return f'<svg class="deck" viewBox="0 0 186 45" direction="ltr" aria-hidden="true"><path d="M.5 .6H185.5V44.4H.5Z{vert}" stroke="#444" fill="none" stroke-width=".36" stroke-dasharray="2.2 1.15"/>{keys}</svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#181818;font:11.3pt/1.42 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:22.7pt;line-height:1.32}h2{font-size:13pt;margin-bottom:.65mm}header{border-block-end:.4mm solid #333;padding-bottom:2.25mm;margin-bottom:3mm}.print{font-size:9.1pt;margin-top:.65mm}.step{margin-bottom:3.2mm}.mini{direction:ltr;display:flex;gap:1.45mm;align-items:center;justify-content:center;margin:2.2mm 0 .8mm}.little{display:inline-grid;place-items:center;min-width:8.6mm;height:9mm;border:.23mm solid #777;font-size:11.8pt}.little.moved{border:.44mm solid #222}.arrow{padding:0 1.7mm;font-size:15pt}.key{border-block-start:.42mm dashed #555;padding-top:1.8mm;font-size:10.15pt;margin-top:3.3mm}.key h2{font-size:11.2pt}.solutions{margin-top:.95mm}.moves{direction:ltr;font:9.2pt/1.5 monospace;white-space:nowrap}.cut{border-block-start:.42mm dashed #555;margin-top:3mm;padding-top:1.45mm;font-size:9.3pt}.deck{width:100%;height:auto;display:block;margin-top:1.3mm}footer{font-size:8.3pt;margin-top:1.45mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.47}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  s=escape(d[k])
  return re.sub(r'[0-9](?: [0-9])*',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section class="step"><h2>{e('playhead')}</h2><p>{e('play')}</p></section><section class="step"><h2>{e('firsthead')}</h2><p>{e('first')}</p><div class="mini" dir="ltr">{mini(series[0][0])}<span class="arrow">→</span>{mini(series[0][1])}</div></section><section class="step"><h2>{e('nexthead')}</h2><p>{e('next')}</p></section><section class="key"><h2>{e('whyhead')}</h2><p>{e('why')}</p><p class="solutions">{e('solutions')}</p><p class="moves" dir="ltr">{solution(series[0])}</p><p class="moves" dir="ltr">{solution(series[1])}</p></section><section class="cut"><p>{e('cards')}</p>{deck()}</section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
