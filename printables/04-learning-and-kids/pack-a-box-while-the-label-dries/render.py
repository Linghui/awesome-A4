from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
seq=((0,2,5,9),(0,2,2,6),(0,2,0,5))
mins=(2,3,4,1)
def graph(starts):
    grid=''.join(f'<path d="M{24+k*10} 12V64" stroke="#b5b5b5" stroke-width=".4"/><text x="{24+k*10}" y="8">{k}</text>' for k in range(11))
    bars=''
    for i,(a,b) in enumerate(zip(starts,mins)):
        y=16+12*i;x=24+10*a;w=10*b
        style=' stroke-dasharray="1.7 1.1" fill="#fff"' if i==1 else ' fill="#dedede"'
        bars+=f'<text x="10" y="{y+5.9}">{i+1}</text><rect x="{x}" y="{y}" width="{w}" height="7.8" stroke="#171717" stroke-width=".8"{style}/>'
    return f'<svg viewBox="0 0 133 67" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g font-size="5.8" text-anchor="middle" font-family="sans-serif" fill="#161616">{grid}{bars}</g></svg>'
cards=''.join(f'<article class="chart"><b>{k}</b>{graph(s)}</article>' for k,s in zip('ABC',seq))
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:11.2pt/1.39 'Noto Sans',sans-serif;color:#161616}main{padding:12mm 13mm;width:210mm}h1,h2,p{margin:0}h1{font-size:22pt;line-height:1.16}h2{font-size:12.6pt;margin-bottom:1mm}header{border-bottom:.35mm solid #444;padding-bottom:3mm;margin-bottom:3mm}header p{margin-top:1.4mm}.cards{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0}article{border:.27mm solid #777;border-radius:2mm;padding:2mm}.chart svg{width:100%;display:block}.ask{padding:3mm}.legend{display:grid;grid-template-columns:repeat(4,1fr);gap:1.5mm;margin-top:2.5mm}.legend span{border-bottom:.23mm solid #aaa;padding-bottom:.6mm}.small,footer{font-size:9.35pt}.key{border-top:.3mm dashed #555;margin-top:4mm;padding-top:2.7mm}.key p+p{margin-top:1.6mm}.again{margin-top:3mm}footer{border-top:.23mm solid #555;margin-top:3mm;padding-top:1.8mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.45}html[lang=ar] main{padding-top:18mm}"""
locale=['en','zh','es','fr','sw','pt','ar'];i18n={}
for l in locale:
    v=json.loads((D/'translations'/f'{l}.json').read_text());assert len(v)==13
    di='rtl' if l=='ar' else 'ltr'
    def e(t):
        s=escape(t)
        return re.sub(r'(?<![a-zA-Z])(?:A4|[ABC]|[0-9]+)(?![A-Za-z0-9])',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
    def w(i):return e(v[i])
    labs=[x.strip() for x in v[5].split('/')];assert len(labs)==4
    legend=''.join(f'<span><bdi dir="ltr">{i+1}.</bdi> {e(s)}</span>' for i,s in enumerate(labs))
    p=D/'editions'/l;p.mkdir(parents=True,exist_ok=True)
    (p/'source.html').write_text(f'''<!doctype html><html lang="{l}" dir="{di}"><meta charset=utf-8><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{w(0)}</h1><p>{w(1)}</p><p class="small">{w(2)}</p></header><section><h2>{w(3)}</h2><p>{w(4)}</p></section><p class="legend">{legend}</p><p class="small">{w(6)}</p><div class="cards" dir="ltr">{cards}<article class="ask" dir="{di}"><h2>{w(7)}</h2><p>{w(8)}</p></article></div><section class="key"><h2>{w(9)}</h2><p>{w(10)}</p><p>{w(11)}</p></section><p class="again">{w(12)}</p><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n''')
    i18n[l]=dict(title=v[0],summary=v[1],instructions=v[2])
meta=dict(id=D.name,category='04-learning-and-kids',license='CC0-1.0',pages=1,orientation='portrait',print_mode='single-sided',tools_needed=[],ink_friendly=True,tags=['time planning','take turns','reusable'],created_at='2026-12-09',languages=locale,i18n=i18n)
for l,v in i18n.items():
    for k,s in v.items():meta[k+'_'+l]=s
(D/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,separators=(',',':'))+'\n')
