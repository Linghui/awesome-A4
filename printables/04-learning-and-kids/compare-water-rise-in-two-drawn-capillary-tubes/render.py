from pathlib import Path
from html import escape
import json

D=Path(__file__).resolve().parent
BASE=99
THIN=13
WIDE=26
RISES={THIN:52,WIDE:26}
assert RISES[THIN]*THIN == RISES[WIDE]*WIDE
def tube(x,w,show):
    a=x-w/2;b=x+w/2
    h=BASE-RISES[w]
    if show:
        water=f'<path d="M{a} {h} Q{x} {h+6} {b} {h} V{BASE} H{a} Z" fill="#ddd"/><path d="M{a} {h} Q{x} {h+6} {b} {h}" stroke="#222" stroke-width="1.4" fill="none"/>'
    else: water=''
    return water+f'<path d="M{a} 14 V114 M{b} 14 V114" stroke="#202020" stroke-width="1.5" fill="none"/>'

def board(widths,show):
    return (
        '<svg viewBox="0 0 200 130" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M15 99 H185 V122 H15 Z" fill="#e9e9e9"/>'
        '<path d="M15 83 V122 H185 V83" fill="none" stroke="#333" stroke-width="1.2"/>'
        +''.join(tube(x,w,show) for x,w in zip((56,144),widths))+
        '<path d="M10 99 H190" stroke="#555" stroke-width="1" stroke-dasharray="3 2" fill="none"/></svg>'
    )
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#202020;background:#fff;font:12pt/1.43 'Noto Sans',sans-serif}main{width:210mm;padding:12mm}h1,h2,p{margin:0}h1{font-size:24pt;line-height:1.2}h2{font-size:13pt;margin-bottom:2mm}header{border-bottom:.4mm solid #333;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:2mm}.small,footer{font-size:9.5pt}.reference{margin:3mm 0}.sample{border-top:.35mm solid #555;padding-top:3.5mm;padding-bottom:4mm}.sample-inner{display:grid;grid-template-columns:1fr 1fr;gap:5mm;align-items:center}.diagram{width:100%;max-width:88mm;margin-inline:auto;text-align:center}.diagram svg{display:block;width:100%;height:44mm}.labels{display:grid;grid-template-columns:1fr 1fr;font-size:10pt;font-weight:700}.line-key{margin-top:1.2mm;font-size:9.5pt}.dash{display:inline-block;border-top:.3mm dashed #555;width:10mm;margin-inline-end:2mm;vertical-align:middle}.answer{border-top:.4mm dashed #555;margin-top:3mm;padding-top:4mm}.answer p+p{margin-top:2mm}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}"""
locale=['en','zh','es','fr','sw','pt','ar']
i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text())
    assert len(v)==15
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i])
        return s.replace('A4','<bdi dir="ltr">A4</bdi>') if l=='ar' else s
    def panel(i,w,shown):
        drawn=board(w,shown)
        labels=''.join(f'<span dir="{rtl}">{e(12 if x==THIN else 13)}</span>' for x in w)
        return f'<section class="sample"><div class="sample-inner"><div><h2>{e(i)}</h2><p>{e(i+1)}</p></div><div class="diagram">{drawn}<div class="labels" dir="ltr">{labels}</div><p class="line-key"><span class="dash"></span>{e(11)}</p></div></div></section>'
    p=D/'editions'/l
    p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(14)}</p></header><p class="reference">{e(2)}</p>{panel(3,(THIN,WIDE),True)}{panel(5,(WIDE,THIN),False)}<section class="answer"><h2>{e(7)}</h2><p>{e(8)}</p><p><b>{e(9)}:</b> {e(10)}</p></section><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[14])
meta=dict(id=D.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['science','water','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,t in v.items():meta[k+'_'+l]=t
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
