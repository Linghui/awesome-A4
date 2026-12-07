from pathlib import Path
from html import escape
from fractions import Fraction
import re,json
D=Path(__file__).resolve().parent
units=(16,8); bar_ground=2; ground_dist=6
ax=[(u*ground_dist,u*bar_ground) for u in units]
assert ax==[(96,32),(48,16)]
assert all(Fraction(span,bar)*bar_ground==ground_dist for span,bar in ax)
assert Fraction(ax[1][0],ax[0][1])*bar_ground==3
assert 2*bar_ground==4
library='<path d="M-8-3 0-8 8-3ZM-6-3v8h12v-8M-2 5V0h4v5M-8 5H8"/>'
play='<path d="M-6 5 0-7 6 5M-3 0h6M-6 5H6M0-7h5m0 0 4 12"/><path d="M-1 1v3h2V1"/>'
def place(art,x,y):
 return f'<g transform="translate({x} {y})" stroke="#222" stroke-width=".7" stroke-linecap="round" stroke-linejoin="round" fill="none">{art}</g>'
def icon(art):
 return f'<svg viewBox="-9 -9 19 16" aria-hidden="true">{place(art,0,0)}</svg>'
def map_svg(u,l):
 s=15; span=u*ground_dist; bar=u*bar_ground; end=s+span
 groups=''.join(f'<path class="bracket" d="M{s+i*bar} 31v3h{bar}v-3" stroke="#474747" stroke-width=".45" fill="none"/>' for i in range(3))
 shape=f'<path class="route" d="M{s} 20H{end}" stroke="#333" stroke-width=".65"/><circle cx="{s}" cy="20" r="1.35"/><circle cx="{end}" cy="20" r="1.35"/>'
 shape+=place(library,s,11)+place(play,end,11)
 shape+=f'<path class="bar" d="M{s} 26H{s+bar}" stroke="#191919" stroke-width="1.65"/>{groups}'
 reflect=' transform="translate(126 0) scale(-1 1)"' if l=='ar' else ''
 return f'<svg viewBox="0 0 126 36" aria-hidden="true"><g{reflect}>{shape}</g></svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#171717;font:11.25pt/1.4 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}p,h1,h2,h3{margin:0}h1{font-size:23pt;line-height:1.28}h2{font-size:13pt;margin-bottom:.75mm}header{border-block-end:.4mm solid #333;padding-bottom:2.4mm;margin-bottom:3mm}.print{font-size:9pt;margin-top:.8mm}.legend{display:flex;align-items:center;gap:5.5mm;margin:1.4mm 0 2.3mm;font-size:9.4pt;flex-wrap:wrap}.legend span{display:inline-flex;gap:1.2mm;align-items:center}.legend svg{width:6.5mm;height:6.5mm}.legend i{width:8mm;border-top:.65mm solid #222}.models{border:.26mm solid #666;padding:1.3mm 2mm;margin:0 0 3mm}.model{display:grid;grid-template-columns:22mm 1fr;align-items:center;gap:1.6mm}.model+.model{border-block-start:.22mm solid #888}.model h3{font-size:10.6pt}.model svg{width:100%;height:34mm;display:block}.qs{margin:1.15mm 0 3.3mm;padding-inline-start:6mm}.qs li+li{margin-top:1.1mm}.key{border-block-start:.42mm dashed #555;padding-top:1.9mm;font-size:10.15pt}.key h2{font-size:11pt}.key ol{padding-inline-start:6mm;margin:0}.key li+li{margin-top:.75mm}footer{font-size:8.5pt;margin-top:2mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.48}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  v=escape(d[k])
  return re.sub(r'[0-9]+(?: [=×] [0-9]+)*|(?<![A-Za-z])[AB](?![A-Za-z])',lambda q:f'<bdi dir="ltr">{q[0]}</bdi>',v) if l=='ar' else v
 maps=''.join(f'<div class="model"><h3>{e("map")} <bdi dir="ltr">{k}</bdi></h3>{map_svg(u,l)}</div>' for k,u in zip('AB',units))
 def lis(k):
  return ''.join(f'<li>{e(k+str(i))}</li>' for i in range(1,4))
 out=D/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('readhead')}</h2><p>{e('read')}</p><div class="legend"><span>{icon(library)} {e('library')}</span><span>{icon(play)} {e('play')}</span><span><i aria-hidden="true"></i> {e('scale')} · {e('units')}</span></div><div class="models">{maps}</div></section><section><h2>{e('tryhead')}</h2><ol class="qs">{lis('q')}</ol></section><section class="key"><h2>{e('answerhead')}</h2><ol>{lis('a')}</ol></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
