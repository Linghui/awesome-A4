from pathlib import Path
from html import escape as e
import json
R=Path(__file__).resolve().parent
ART={
'A':'<path d="M13 44q17-12 27-4M18 53q24-17 39-6M46 34q17-18 34-11M56 40q14-12 27-8M70 47q18-14 28-8"/>',
'B':'<path d="M5 31q15-4 25-1t25 0t25 0t25 0M5 38q12-2 22 0t25 0t25 0t27-1M6 44q11 2 22 1t25 0t25 0t24 0M6 50q11-1 25 1t24-1t25 1t23-1"/>',
'C':'<path d="M32 52Q19 48 22 42Q22 36 33 36Q30 27 41 26Q40 17 50 17Q59 17 62 27Q73 23 75 34Q91 31 91 42Q95 52 82 52Z"/>',
'D':'<path d="M29 49Q21 44 31 37Q29 32 40 29Q38 24 47 20L22 12Q20 7 27 8H84Q90 8 85 13L68 21Q76 23 71 30Q82 32 78 39Q90 44 82 49ZM43 57l-3 6M54 57l-3 6M66 57l-3 6"/>',
'E':''.join(f'<path d="M{x} {y}q1-5 6-5q5 0 7 5q1 3-4 3h-6q-4 0-3-3Z"/>' for x,y in [(17,24),(33,22),(50,24),(67,23),(82,25),(22,36),(39,35),(56,37),(72,37),(30,48),(47,47),(64,48),(81,49)]),
'F':'<ellipse cx="55" cy="34" rx="49" ry="23" stroke-width=".8"/><path d="M13 28q25-9 47-4t37 0M9 37q27-7 46-2t45 0M16 44q18-4 37 0t40-1" stroke-width=".75"/>'}
# Number-to-letter order deliberately unlike the picture order.
KEY='DFAEBC'
CSS='''@page{size:A4;margin:10mm}*{box-sizing:border-box}html{font:10pt/1.32 'Noto Sans',sans-serif;color:#161616}:lang(zh){font-family:'Noto Sans CJK SC',sans-serif}:lang(zh) h1,:lang(zh) strong{font-weight:400}:lang(ar){font-family:'Noto Sans Arabic',sans-serif}body,h1,p,h2{margin:0}main{max-width:190mm;margin:auto}header{border-block:2px solid #222;padding:1.8mm 0;margin:0 0 2.5mm}h1{font-size:22pt;line-height:1.18}header p{margin-top:.9mm}.rules p+p{margin-top:1.3mm}h2{text-align:center;font-size:10pt;margin:2.3mm 0 .8mm}.deck{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px dashed #555;border-inline-start:1px dashed #555;direction:ltr}.card{border-bottom:1px dashed #555;border-inline-end:1px dashed #555;text-align:center;min-height:26mm;padding:1.15mm 1.4mm;break-inside:avoid}.image{min-height:29mm;padding:.7mm}.image svg{display:block;margin:0 auto;width:94%;height:21mm}bdi.tag{display:inline-block;border:.7px solid #444;border-radius:50%;width:5mm;height:5mm;line-height:4.65mm;font-size:8.8pt}.clue p{margin-top:1mm}.key{padding-top:1.2mm;margin-top:2.2mm;border-top:1px solid #666;font-size:9.1pt}.key bdi{white-space:nowrap}footer{margin-top:1.2mm;font-size:8pt}@media screen and (max-width:530px){main{padding:2mm}.image svg{height:17mm}h1{font-size:18pt}.card{padding-inline:.7mm}}'''
def page(t,l):
 loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l); direct='rtl' if l=='ar' else 'ltr'
 imgs=''.join(f'<div class="card image" data-image="{a}"><bdi class="tag">{a}</bdi><svg viewBox="0 0 110 66" role="img" aria-label="{e(t["alt"][i])}"><g fill="none" stroke="#222" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">{ART[a]}</g></svg></div>' for i,a in enumerate(ART))
 clues=''.join(f'<div class="card clue" dir="{direct}" data-clue="{i}"><bdi class="tag">{i}</bdi><p>{e(c)}</p></div>' for i,c in enumerate(t['clues'],1))
 answers=' · '.join(f'<bdi dir="ltr">{i}={a}</bdi> {e(t["names"][ord(a)-65])}' for i,a in enumerate(KEY,1))
 return f'''<!doctype html><html lang="{loc}" dir="{direct}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t['title'])}</title><style>{CSS}</style><main><header><h1>{e(t['title'])}</h1><p>{e(t['summary'])}</p></header><section class="rules"><p>{e(t['instructions'])}</p><p>{e(t['how'])}</p><p>{e(t['example'])}</p></section><h2>{e(t['clue_heading'])}</h2><div class="deck">{clues}</div><h2>{e(t['image_heading'])}</h2><div class="deck">{imgs}</div><div class="key"><strong>{e(t['key'])}</strong> {answers}</div><footer><bdi>CC0 1.0</bdi></footer></main></html>'''
if __name__=='__main__':
 for f in (R/'translations').glob('*.json'):
  out=R/'editions'/f.stem;out.mkdir(parents=True,exist_ok=True)
  (out/'source.html').write_text(page(json.loads(f.read_text()),f.stem),encoding='utf-8')
