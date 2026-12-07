from pathlib import Path
from html import escape
import itertools,re,json
D=Path(__file__).resolve().parent
prepare={'A':2,'B':1}
def feasible(sa,sb):
 return min(sa-prepare['A'],sb-prepare['B'])>=0 and (sa+2<=sb or sb+2<=sa)
valid=[(max(a+3,b+3),a,b) for a,b in itertools.product(range(9),repeat=2) if feasible(a,b)]
assert min(valid)==(6,3,1)
assert min(n for n,a,b in valid if a<b)==7
assert min(prepare.values())+4+1==6
timeline={'A':((0,2,'prep'),(3,5,'stamp'),(5,6,'pack')),
          'B':((0,1,'prep'),(1,3,'stamp'),(3,4,'pack'))}
for k,steps in timeline.items():
 assert [(e-b,t) for b,e,t in steps]==[(prepare[k],'prep'),(2,'stamp'),(1,'pack')]
 assert all(a[1]<=b[0] for a,b in zip(steps,steps[1:]))
assert timeline['B'][1][1]==timeline['A'][1][0]
x=lambda n: 8+17*n
def ink(w,h,mode):
 s=''
 if mode=='stamp':
  s=''.join(f'<path d="M{x} {h}l{h+1} -{h}"/>' for x in range(-h,w+1,3))
 if mode=='pack':
  s=''.join(f'<circle cx="{x}" cy="{y}" r=".35" fill="#222"/>' for x in range(2,w,4) for y in range(2,h,3))
 return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" overflow="hidden" aria-hidden="true" stroke="#333" stroke-width=".38">{s}</svg>'
def block(w,h,mode):
 return ink(w,h,mode)+f'<rect x="0" y="0" width="{w}" height="{h}" fill="none" stroke="#242424" stroke-width=".55"/>'
def chart(t):
 ticks=''.join(f'<path d="M{x(i)} 6V35" stroke="#939393" stroke-width=".35"/><text x="{x(i)}" y="42" text-anchor="middle" font-family="sans-serif" font-size="4.7" direction="ltr">{i}</text>' for i in range(8))
 parts=[]
 for row,(key,steps) in enumerate(timeline.items()):
  y=7+row*14
  items=''.join(f'<g class="step {mode}" transform="translate({x(a)} {y})" data-start="{a}" data-end="{b}">{block(17*(b-a),11,mode)}</g>' for a,b,mode in steps)
  parts.append(f'<g data-person="{key}"><text x="3.1" y="{y+7.8}" text-anchor="middle" font-family="sans-serif" font-size="4.6">{key}</text>{items}</g>')
 return f'<svg class="timeline" viewBox="0 0 133 44" aria-hidden="true">{ticks}{"".join(parts)}<path d="M{x(0)} 35H{x(7)}" stroke="#666" stroke-width=".4"/></svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#181818;font:11.05pt/1.39 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}p,h1,h2{margin:0}h1{font-size:22.3pt;line-height:1.28}h2{font-size:13.1pt;margin-bottom:.7mm}header{border-block-end:.4mm solid #333;padding-bottom:2.35mm;margin-bottom:3.05mm}.print{font-size:9.15pt;margin-top:.7mm}.duration{border-collapse:collapse;width:100%;margin-top:1.8mm;font-size:9.9pt}.duration th,.duration td{border:.22mm solid #666;padding:.7mm 1.5mm;text-align:center}.duration th:first-child{width:22mm}.legend{display:flex;gap:6mm;margin:1.6mm 0;font-size:9.25pt}.legend span{display:inline-flex;align-items:center;gap:1mm}.legend .swatch{width:9mm;height:4.6mm}.viz{margin:2.4mm 0 3.45mm}.timeline{display:block;width:100%;height:50mm;border:.25mm solid #777;margin-top:1.6mm;direction:ltr}.axislabel{text-align:end;font-size:8.5pt}.prompt+p{margin-top:1.3mm}.key{border-block-start:.42mm dashed #555;padding-top:1.8mm;margin-top:3.6mm;font-size:10pt}.key h2{font-size:11.1pt}.key p+p{margin-top:.9mm}footer{font-size:8.4pt;margin-top:2mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.47}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  s=escape(d[k])
  return re.sub(r'(?<![A-Za-z])[AB](?![A-Za-z])|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 headings=''.join(f'<th scope="col">{e(k)}</th>' for k in ('prep','stamp','pack'))
 rows=''.join(f'<tr><th scope="row"><bdi dir="ltr">{k}</bdi></th><td>{v}</td><td>2</td><td>1</td></tr>' for k,v in prepare.items())
 legend=''.join(f'<span><svg viewBox="-1 -1 19 11" class="swatch" aria-hidden="true">{block(17,9,k)}</svg>{e(k)}</span>' for k in ('prep','stamp','pack'))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('head')}</h2><p>{e('intro')}</p><table class="duration"><thead><tr><th scope="col">{e('minute')}</th>{headings}</tr></thead><tbody>{rows}</tbody></table></section><section class="viz"><h2>{e('model')}</h2><p>{e('note')}</p><div class="legend">{legend}</div>{chart(d)}<p class="axislabel">{e('minute')}</p></section><section><h2>{e('tryhead')}</h2><p class="prompt">{e('q1')}</p><p>{e('q2')}</p></section><section class="key"><h2>{e('answerhead')}</h2><p>{e('a1')}</p><p>{e('a2')}</p><p>{e('a3')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
