from pathlib import Path
from html import escape
import json, re
D = Path(__file__).resolve().parent
def art(pins, show_marks=False):
    # The U is three unit squares across, with two extra squares up each arm.
    # SVG coordinates transform x -> 19+18x and y -> 66-18y.
    shape='<path d="M19 12H37V48H55V12H73V66H19Z" fill="#efefef" stroke="#171717" stroke-width="1.15"/>'
    tracks=[
        '<path d="M28 12L54.1 54.88" fill="none" stroke="#171717" stroke-width="1.0" stroke-dasharray="3 1.7"/>',
        '<path d="M64 12L37.9 54.88" fill="none" stroke="#171717" stroke-width="1.0" stroke-dasharray="1.6 1.7"/>',
    ]
    pin_marks=[
        '<circle cx="28" cy="12" r="1.45" fill="white" stroke="#171717" stroke-width="1.1"/><text x="28" y="8">1</text>',
        '<circle cx="64" cy="12" r="1.45" fill="white" stroke="#171717" stroke-width="1.1"/><text x="64" y="8">2</text>',
    ]
    marks=''
    if show_marks:
        for label,y,a,b in [('A',57,49,58.4),('B',41.57142857,50,42.4),('C',25.5,50,27)]:
            marks+=f'<circle cx="46" cy="{y}" r="1" fill="#171717"/><text x="{a}" y="{b}" text-anchor="start">{label}</text>'
    body=shape+''.join(tracks[k]+pin_marks[k] for k in pins)+marks
    return f'<svg viewBox="14 0 64 70" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g style="font: 5px Noto Sans, sans-serif; text-anchor: middle;fill:#171717">{body}</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.3pt/1.4 'Noto Sans',sans-serif}main{width:210mm;padding:16mm 12mm 12mm}h1,h2,p{margin:0}h1{font-size:21pt;line-height:1.16}h2{font-size:13pt;margin-bottom:1mm}header{border-bottom:.4mm solid #444;padding-bottom:3mm;margin-bottom:4mm}header p{margin-top:1.7mm}.small,footer{font-size:9.3pt}.art{display:grid;grid-template-columns:1fr 1fr 1.46fr;gap:3.2mm;margin:3.5mm 0;align-items:end}.art div{padding:1.6mm 2.2mm;border:.28mm solid #555;border-radius:2mm}.art svg{display:block;width:100%;height:auto}.ask{padding:3mm;border:.28mm solid #666;border-radius:1.8mm}.key{border-top:.3mm dashed #555;margin-top:4mm;padding-top:3mm}.again{margin-top:3.4mm}footer{border-top:.24mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.44}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==11
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i])
        return re.sub(r'(?<![A-Za-z])(?:A4|[ABCU12])(?![A-Za-z0-9])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    frames=''.join(f'<div>{art(k,len(k)==2)}</div>' for k in ((0,),(1,),(0,1)))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><section><h2>{e(3)}</h2><p>{e(4)}</p></section><div class="art" dir="ltr">{frames}</div><section class="ask"><h2>{e(5)}</h2><p>{e(6)}</p></section><section class="key"><h2>{e(7)}</h2><p>{e(8)}</p></section><p class="again"><b>{e(9)}:</b> {e(10)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['physics','two readers','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
