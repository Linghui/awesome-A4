from pathlib import Path
from html import escape as esc
import json
r=Path(__file__).resolve().parent
langs=('en','zh','fr','es','sw','pt','ar')
txt={l:json.loads((r/'translations'/f'{l}.json').read_text()) for l in langs}
stem='M0 32 C12 32 17 20 24 24 C28 26 29 29 32 32 C36 37 48 35 54 32 C58 30 61 32 64 32 M32 0 C32 11 27 16 28 23 S37 37 38 43 C40 53 32 56 32 64'
flower='M24 24 Q19 20 15 21 Q15 17 11 14 Q14 11 19 16 Q18 11 22 9 Q25 13 24 18 Q28 14 31 16 Q31 20 24 24Z M39 44 Q43 44 48 40 Q52 37 55 39 Q53 45 50 47 Q55 45 58 49 Q56 52 50 51 Q45 50 39 44Z M42 35 Q44 29 50 27 Q50 33 42 35Z M17 29 Q14 34 9 35 Q10 30 17 29Z'
def svg(mode):
 n=2 if mode!='single' else 1
 side=64*n
 seg=[]
 if mode!='blank':
  for y in range(n):
   for x in range(n):
    seg.append(f'<g transform="translate({x*64},{y*64})"><path d="{stem}" stroke-width="1.2"/><path d="{flower}" stroke-width=".72" fill="white"/></g>')
 if n==2:seg.append(f'<path d="M64 0V{side} M0 64H{side}" stroke-dasharray="2.2 1.6" stroke-width=".48"/>')
 if mode=='blank':
  for y in range(n):
   for x in range(n):
    for vx,vy in [(x*64,y*64+32),((x+1)*64,y*64+32),(x*64+32,y*64),(x*64+32,(y+1)*64)]:
     seg.append(f'<circle cx="{vx}" cy="{vy}" r=".8" fill="#333" stroke="none"/>')
 seg.append(f'<rect width="{side}" height="{side}" stroke-width=".55"/>')
 return f'<svg viewBox="-1 -1 {side+2} {side+2}" aria-hidden="true"><g fill="none" stroke="#292929" stroke-linecap="round" stroke-linejoin="round">{"".join(seg)}</g></svg>'
meta=dict(id=r.name,category='08-art-and-mindfulness',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['pencil'],ink_friendly=True,created_at='2026-12-07',tags=['patterns','plants','geometry','drawing'],languages=list(langs),i18n={l:{k:txt[l][k] for k in ('title','summary','instructions')} for l in langs})
for l in ('en','zh'):
 for k in ('title','summary','instructions'):meta[f'{k}_{l}']=txt[l][k]
(r/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
css='''@page{size:A4 portrait;margin:0}*{box-sizing:border-box}body{font:10.2pt/1.28 "Noto Sans",sans-serif;color:#181818;margin:0;padding:10mm 12mm}html[lang=zh] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=ar] body{font-family:"Noto Naskh Arabic","Noto Sans Arabic",sans-serif;font-size:11.1pt}h1{font-size:21pt;line-height:1.14;margin:0 0 1.6mm}h2{font-size:13pt;margin:3.3mm 0 1.2mm}p{margin:1mm 0}.bar{border-bottom:.6pt solid #555;padding-bottom:2mm}.examples{display:flex;justify-content:center;gap:13mm;margin:2mm 0}.examples figure{margin:0;text-align:center;align-self:end;width:54mm}.examples svg{height:47mm;width:47mm;max-width:100%;display:block;margin:0 auto}.examples figure:first-child svg{height:23.5mm;width:23.5mm;margin:0 auto 11.75mm}.examples figcaption{font-size:8.7pt;margin-top:.6mm}.work{width:101mm;max-width:100%;margin:2.4mm auto 2mm;position:relative;direction:ltr}.work svg{width:100%;display:block}.start{position:absolute;top:4%;left:5%;font-size:8pt;color:#555}.steps p{margin:1mm 0}.answer{border-top:.6pt dashed #555;padding-top:1.5mm;font-size:9pt}footer{margin-top:2mm;font-size:8.5pt}'''
for l in langs:
 t={k:esc(v) for k,v in txt[l].items()};dr='rtl' if l=='ar' else 'ltr'
 out=f'''<!doctype html><html lang="{l}" dir="{dr}"><meta charset="utf-8"><title>{t['title']}</title><style>{css}</style><main><header class="bar"><h1>{t['title']}</h1><p>{t['summary']}</p><p>{t['instructions']}</p></header><h2>{t['example']}</h2><p>{t['observe']}</p><section class="examples"><figure>{svg('single')}<figcaption>{t['single']}</figcaption></figure><figure>{svg('repeat')}<figcaption>{t['repeat']}</figcaption></figure></section><h2>{t['practice']}</h2><div class="steps"><p>{t['step1']}</p><p>{t['step2']}</p><p>{t['step3']}</p></div><div class="work">{svg('blank')}<bdi class="start">{t['start']}</bdi></div><p class="answer">{t['answer']}</p><footer>{t['credit']} · <bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 dest=r/'editions'/l/'source.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(out,encoding='utf-8')
