from pathlib import Path
from html import escape
import json
root=Path(__file__).resolve().parent
spans={'S':76,'A':64,'B':76,'C':94}
assert all(58<=n<=102 for n in spans.values())
def model(label,width,row):
 y=6+row*18;x=30
 return f'<g data-opening="{label}" data-width="{width}"><text x="11" y="{y+5}" font-size="4.4" fill="#171717">{label}</text><path d="M{x} {y}v12m{width} 0v-12" stroke="#222" stroke-width="1.2"/><path d="M{x} {y+12}h{width}" stroke="#777" stroke-width=".44" stroke-dasharray="1.7 1.3"/></g>'
gauge=''.join(model(k,w,i) for i,(k,w) in enumerate(spans.items()))
def strip(x,right):
 return f'<g data-cut-strip="true" data-length="58"><rect x="{x}" y="5" width="58" height="15" fill="none" stroke="#555" stroke-width=".6" stroke-dasharray="2 1.5"/><path d="M{x+2 if not right else x+56} 7v11" stroke="#222" stroke-width="1.25"/><path d="M{x+44 if not right else x+14} 8v9" stroke="#777" stroke-width=".55"/></g>'
tool=strip(14,False)+strip(103,True)
demo='''<rect x="19" y="6" width="58" height="8" rx=".5" fill="#fff" stroke="#555" stroke-width=".6"/><rect x="37" y="9" width="58" height="8" rx=".5" fill="#fff" stroke="#222" stroke-width=".6"/><path d="M21 7v5m72-2v5" stroke="#222" stroke-width="1"/><circle cx="57" cy="11.5" r="2" fill="#fff" stroke="#222" stroke-width=".55"/>'''
def svg(shape,height,style):return f'<svg class="{style}" viewBox="0 0 184 {height}" aria-hidden="true" direction="ltr" font-family="sans-serif">{shape}</svg>'
css='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#161616;background:white;font:10pt/1.36 "Noto Sans","Noto Sans CJK SC",sans-serif}main{width:210mm;padding:12mm 13mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.2}h2{font-size:11pt}header{border-bottom:.35mm solid #222;padding-bottom:2mm;margin-bottom:2.4mm}.print,footer{font-size:8.5pt}section{margin:1.55mm 0}.art{width:184mm;height:auto;display:block}.cut{border-top:.3mm solid #777;padding-top:1.2mm}.key{margin-top:2mm;font-size:9.2pt}footer{margin-top:1mm}html[lang=ar] body{font-family:"Noto Sans Arabic","DejaVu Sans",sans-serif;line-height:1.45}'''
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t=json.loads(f.read_text());e=lambda k:escape(t[k])
 rules=''.join(f'<section><h2>{e(k+"head")}</h2><p>{e(k)}</p></section>' for k in ('setup','turn','example','end'))
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main><header><h1>{e('title')}</h1><p>{e('summary')}</p><p class="print">{e('instructions')}</p></header>{rules}{svg(demo,21,"art")}{svg(gauge,74,"art")}<p class="cut">{e('cut')}</p>{svg(tool,24,"art")}<p class="key">{e('bonus')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''',encoding='utf-8')
