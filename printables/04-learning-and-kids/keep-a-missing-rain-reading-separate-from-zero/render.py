from pathlib import Path
from html import escape
import json,re
from math import cos,sin,pi
D=Path(__file__).resolve().parent
RAINS=((0,2,3,0),(1,None,2,1))
def diagram():
    rows=''.join(f'<tr><th scope="row">{k}</th>'+''.join(f'<td class="{("gap" if x is None else "")}">{("?" if x is None else x)}</td>' for x in vals)+'</tr>' for k,vals in zip("AB",RAINS))
    return f'<div class="chart" dir="ltr"><table><thead><tr><th scope="col">mm</th>'+''.join(f'<th scope="col">{i}</th>' for i in range(1,5))+'</tr></thead><tbody>'+rows+'</tbody></table></div>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;background:#fff;font:11.4pt/1.43 'Noto Sans',sans-serif}main{width:210mm;padding:11.5mm}h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.16}h2{font-size:12pt;margin-bottom:1.1mm}header{border-bottom:.4mm solid #444;padding-bottom:3mm;margin-bottom:3.5mm}header p{margin-top:1.7mm}.small,footer{font-size:9.5pt}.diagrams{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin:4mm 0}.diagram{border:.3mm solid #555;border-radius:2mm;text-align:center;padding:2.5mm 1mm 1mm}.diagram svg{display:block;width:100%;height:auto}.prompts{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.prompts article{border:.28mm solid #666;border-radius:1.8mm;padding:2.5mm}.key{border-top:.35mm dashed #555;margin-top:5mm;padding-top:3mm}.again{margin-top:3mm}footer{border-top:.25mm solid #777;margin-top:4mm;padding-top:2mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.46}"""
css+=".diagrams{grid-template-columns:1fr 1fr;gap:6mm}.diagrams article{border:.28mm solid #555;border-radius:2mm;padding:3mm}.numbers{display:grid;grid-template-columns:repeat(4,1fr);gap:1.8mm}.numbers b{border:.27mm solid #444;text-align:center;font-size:17pt;padding:2.2mm 0}.key{margin-top:4mm}.chart-wrap{margin:5mm 0}.chart table{border-collapse:collapse;width:100%;table-layout:fixed;font-size:16pt;text-align:center}.chart th,.chart td{border:.3mm solid #444;padding:2.3mm}.chart thead th{border-bottom:.55mm solid #222;font-size:12pt}.chart td.gap{outline:.48mm dashed #333;outline-offset:-1.5mm}"
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==13
    rtl='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i]);return re.sub(r'(?<![A-Za-z])(?:A4|[AB]|[0-9]+(?:[–،][ ]*[0-9]+)*)',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    frames=diagram()
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{rtl}"><meta charset="utf-8"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p>{e(1)}</p><p class="small">{e(2)}</p></header><h2>{e(3)}</h2><p>{e(4)}</p><div class="chart-wrap">{frames}</div><div class="prompts"><article><h2>{e(5)}</h2><p>{e(6)}</p></article><article><h2>{e(7)}</h2><p>{e(8)}</p></article></div><section class="key"><h2>{e(9)}</h2><p>{e(10)}</p></section><p class="again"><b>{e(11)}:</b> {e(12)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['weather','data literacy','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
