from pathlib import Path
from html import escape
import re,json
D=Path(__file__).resolve().parent
cases=((4,9),(2,7),(3,9))
assert tuple(b-a for a,b in cases)==(5,5,6)
TICKS=tuple(range(2,11))
x=lambda v: 7+(v-2)*18
def ruler(a,b):
    assert a in TICKS and b in TICKS and a<b
    lines=''.join(f'<path d="M{x(n)} 8V14" stroke="#555" stroke-width=".53"/><text x="{x(n)}" y="19" text-anchor="middle" direction="ltr" font-family="sans-serif" font-size="5">{n}</text>' for n in TICKS)
    ends=''.join(f'<path d="M{x(v)} 2V8" stroke="#191919" stroke-width="1"/>' for v in (a,b))
    return f'<svg viewBox="0 0 158 21" direction="ltr" aria-hidden="true"><path d="M{x(TICKS[0])} 11H{x(TICKS[-1])}" stroke="#555" stroke-width=".6"/>{lines}<path d="M{x(a)} 3.4H{x(b)}" stroke="#151515" stroke-width="2.4"/>{ends}</svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#181818;font:11.5pt/1.42 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.31}h2{font-size:13.2pt;margin-bottom:.7mm}header{border-block-end:.4mm solid #333;padding-bottom:2.2mm;margin-bottom:3.1mm}.print{font-size:9.2pt;margin-top:.7mm}.models{border:.26mm solid #555;margin:2.5mm 0 3.4mm;padding:1.5mm 2.2mm}.model{display:grid;grid-template-columns:8mm 1fr;gap:2.3mm;align-items:center}.model+.model{border-block-start:.22mm solid #888;margin-top:.6mm;padding-top:.9mm}.model svg{width:100%;height:20mm;display:block}.model bdi{font-weight:bold}.qs{padding-inline-start:6mm;margin:1.1mm 0 3.7mm}.qs li+li{margin-top:1.35mm}.key{border-block-start:.42mm dashed #555;padding-top:2mm;font-size:10.1pt}.key h2{font-size:11.1pt}.key p+p{margin-top:1.3mm}footer{font-size:8.5pt;margin-top:2.3mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.5}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  v=escape(d[k])
  return re.sub(r'[0-9]+(?: [=−] [0-9]+)*|(?<![A-Za-z])[ABC](?![A-Za-z])',lambda q:f'<bdi dir="ltr">{q[0]}</bdi>',v) if l=='ar' else v
 models=''.join(f'<div class="model"><bdi dir="ltr">{k}</bdi>{ruler(a,b)}</div>' for k,(a,b) in zip('ABC',cases))
 q=''.join(f'<li>{e("q"+str(i))}</li>' for i in range(1,4))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('starthead')}</h2><p>{e('start')}</p><div class="models">{models}</div></section><section><h2>{e('tryhead')}</h2><ol class="qs">{q}</ol></section><section class="key"><h2>{e('answerhead')}</h2><p>{e('a1')}</p><p>{e('a2')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
