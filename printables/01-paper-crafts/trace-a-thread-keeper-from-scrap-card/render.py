from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
def bobbin(w,h,wire=False,template=False):
    q=round(w*.15); low=h-9; slit=w-13
    assert w>45 and 0<q<slit<w and low>17
    d=f'M2 0 H{w-2} Q{w} 0 {w} 2 V9 L{w-q} 14 V{low-5} L{w} {low} V{h-2} Q{w} {h} {w-2} {h} H2 Q0 {h} 0 {h-2} V{low} L{q} {low-5} V14 L0 9 V2 Q0 0 2 0 Z'
    body=f'<path d="{d}" fill="#fff" stroke="#222" stroke-width=".55"/><path d="M{slit} 0 V8" fill="none" stroke="#222" stroke-dasharray="1.2 1.15" stroke-width=".65"/>'
    if wire:
        a=q-1;b=w-q+1
        body+=''.join(f'<path d="M{a} {y} Q{w/2} {y-1} {b} {y}" fill="none" stroke="#333" stroke-width=".95"/>' for y in (20,23,26,29,32))
        body+=f'<path d="M{b} 20 Q{w-1} 17 {slit} 7" fill="none" stroke="#222" stroke-width=".9"/>'
    dim=f'width:{w+4}mm;height:{h+4}mm' if template else 'width:57mm;height:38mm'
    return f'<svg style="{dim}" viewBox="-2 -2 {w+4} {h+4}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{body}</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.4pt/1.38 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.14}h2{font-size:12pt;margin-bottom:1.4mm}header{border-bottom:.4mm solid #444;padding-bottom:3mm;margin-bottom:3.5mm}header p{margin-top:2mm}.small,footer{font-size:9.3pt}.instructions{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.instructions section{border:.33mm solid #555;border-radius:2mm;padding:3mm}.diagram{display:flex;justify-content:center;align-items:center;gap:4mm;margin-top:3mm;text-align:center}.diagram svg,.patterns svg{display:block;margin:auto}.legend{margin-top:1mm}.patterns{border-top:.35mm dashed #555;display:flex;justify-content:space-around;align-items:start;gap:3mm;padding-top:3mm;margin-top:3.5mm;text-align:center}.patterns h2{margin:0 0 2mm}.use{margin-top:4mm}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.45}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text())
    assert len(v)==13
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i])
        return s.replace('A4','<bdi dir="ltr">A4</bdi>').replace('100%','<bdi dir="ltr">100%</bdi>') if l=='ar' else s
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><div class="instructions"><section><h2>{e(3)}</h2><p>{e(4)}</p></section><section><h2>{e(5)}</h2><p>{e(6)}</p></section></div><div class="diagram"><div><p class="small">{e(11)}</p>{bobbin(67,45)}</div><div><p class="small">{e(12)}</p>{bobbin(67,45,True)}</div></div><div class="patterns"><section><h2>{e(9)}</h2>{bobbin(55,42,template=True)}</section><section><h2>{e(10)}</h2>{bobbin(76,53,template=True)}</section></div><p class="use"><b>{e(7)}:</b> {e(8)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='01-paper-crafts',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=['scrap card','pencil','scissors'],ink_friendly=True,tags=['craft','repair','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,t in v.items():meta[k+'_'+l]=t
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
