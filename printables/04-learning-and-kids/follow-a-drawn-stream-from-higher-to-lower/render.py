from pathlib import Path
from html import escape
import re,json
D=Path(__file__).resolve().parent
maps={'A':('P','Q',(30,20,10),6),'B':('R','S',(10,20,30),-6)}
intersections=(18,35,52); stream_x=38
assert list(reversed(maps['B'][2]))==list(maps['A'][2])==[30,20,10]
assert all(b-a>2*abs(maps['A'][3]) for a,b in zip(intersections,intersections[1:]))
def figure(ends,values,bow):
 contours=[]
 for y,v in zip(intersections,values):
  a=y+bow
  contours.append(f'<path class="contour" data-height="{v}" data-cross-y="{y}" d="M38 {y}L24 {a}H6M38 {y}L52 {a}H62" stroke="#454545" fill="none" stroke-width=".69" stroke-dasharray="2.4 1.35"/><text x="64" y="{a+1.75}" font-size="5.1">{v}</text>')
 stream=f'<path class="stream" d="M{stream_x} 8V63" stroke="#191919" stroke-width="1.6"/><circle cx="{stream_x}" cy="8" r="1.6"/><circle cx="{stream_x}" cy="63" r="1.6"/>'
 label=f'<text x="{stream_x}" y="5.3" text-anchor="middle" font-size="5.3">{ends[0]}</text><text x="{stream_x}" y="70" text-anchor="middle" font-size="5.3">{ends[1]}</text>'
 return f'<svg viewBox="0 0 76 72" aria-hidden="true" direction="ltr" font-family="sans-serif">{"".join(contours)}{stream}{label}</svg>'
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:white;color:#181818;font:11.3pt/1.43 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm}p,h1,h2,h3{margin:0}h1{font-size:22.5pt;line-height:1.28}h2{font-size:13.3pt;margin:0 0 .7mm}header{border-block-end:.4mm solid #333;padding-bottom:2.4mm;margin-bottom:3mm}.print{font-size:9pt;margin-top:.7mm}.legend{display:flex;align-items:center;gap:6mm;margin:1.6mm 0 2.4mm;font-size:9.5pt}.legend span{display:inline-flex;align-items:center;gap:1.4mm}.legend i{width:10mm;border-top:.7mm solid #222}.legend i.dashed{border-top:.36mm dashed #454545}.maps{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:3mm;margin-bottom:3.35mm}.map{border:.26mm solid #666;padding:1.65mm 2.2mm}.map h3{font-size:10.5pt;margin-bottom:.6mm}.map svg{display:block;width:100%;height:64mm}.questions{padding-inline-start:6mm;margin:1.1mm 0 3.4mm}.questions li+li{margin-top:1.1mm}.key{border-block-start:.42mm dashed #555;padding-top:1.8mm;font-size:10.15pt}.key h2{font-size:11.15pt}.key p+p{margin-top:1.2mm}footer{font-size:8.5pt;margin-top:2.2mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh] *{font-weight:400}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.48}'''
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;d=json.loads(f.read_text())
 def e(k):
  s=escape(d[k])
  return re.sub(r'(?<![A-Za-z])[ABPQRS](?![A-Za-z])|[0-9]+',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 charts=''.join(f'<section class="map" data-map="{name}"><h3>{e("map")} <bdi dir="ltr">{name}</bdi></h3>{figure((a,b),v,bow)}</section>' for name,(a,b,v,bow) in maps.items())
 q=''.join(f'<li>{e(k)}</li>' for k in ('q1','q2','q3'))
 p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
 (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(d['title'])}</title><style>{CSS}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print"><bdi>{escape(d['instructions'])}</bdi></p></header><section><h2>{e('readhead')}</h2><p>{e('read')}</p><div class="legend"><span><i aria-hidden="true"></i>{e('stream')}</span><span><i class="dashed" aria-hidden="true"></i>{e('contour')}</span></div><div class="maps">{charts}</div></section><section><h2>{e('tryhead')}</h2><ol class="questions">{q}</ol></section><section class="key"><h2>{e('answerhead')}</h2><p>{e('a1')}</p><p>{e('a2')}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
