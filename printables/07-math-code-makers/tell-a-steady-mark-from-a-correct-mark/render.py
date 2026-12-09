from pathlib import Path
from html import escape
from collections import Counter
import json,re
root=Path(__file__).parent
rows={'A':[13,13,13],'B':[9,10,11],'C':[6,10,14],'D':[7,8,11]}
assert [k for k,v in rows.items() if max(v)==min(v)]==['A']
assert [k for k,v in rows.items() if max(abs(x-10) for x in v)<=1]==['B']
assert [k for k,v in rows.items() if max(abs(x-13) for x in v)<=1]==['A']
assert rows['B'][1]==rows['C'][1]==10
X=lambda n:55+73*(n-6)
p=[f'<path d="M{X(10)} 6 V267" stroke="#666" stroke-dasharray="4 5"/>']
for i,(name,values) in enumerate(rows.items()):
    y=57+i*68
    p += [f'<text x="5" y="{y+4}" font-weight="700">{name}</text>',
          f'<path d="M{X(6)} {y} H{X(14)}" stroke="#252420"/>']
    for n in range(6,15):
        x=X(n)
        p.extend([f'<path d="M{x} {y-3} V{y+3}" stroke="#252420"/>',
                  f'<text x="{x}" y="{y+18}" text-anchor="middle">{n}</text>'])
    for n,count in Counter(values).items():
        for stack in range(count):
            p.append(f'<circle cx="{X(n)}" cy="{y-10-12*stack}" r="4.7" fill="#161510"/>')
assert sum(s.startswith('<circle') for s in p)==12
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 674 283" dir="ltr" style="display:block;width:100%;direction:ltr" aria-hidden="true"><g font-family="sans-serif" font-size="13">'+''.join(p)+'</g></svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#161510;font:12.6pt/1.43 'Noto Sans',sans-serif}main{padding:14mm 15mm;width:210mm}h1,p,h2,ol{margin:0}h1{font-size:27pt;line-height:1.09;margin-bottom:3mm}header{border-bottom:1px solid;padding-bottom:4mm;margin-bottom:4mm}.kicker{font-weight:700;font-size:10pt;margin-bottom:2mm}.graph{margin:3mm 0 4mm}.task{margin:0;padding-inline-start:6mm}.task li{padding-inline-start:2mm;margin-bottom:3.4mm}aside{margin-top:5mm;border:1px dashed;padding:3mm 4mm;font-size:11pt}aside h2{font-size:12pt;margin-bottom:1mm}footer{margin-top:3mm;font-size:9pt}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.57} @media screen and (max-width:794px){main{width:auto;padding:16px}h1{font-size:30px}}"""
meta={'id':root.name,'category':'07-math-code-makers','license':'CC0-1.0','pages':1,'orientation':'portrait','print_mode':'single-sided','tools_needed':[],'ink_friendly':True,'tags':['data literacy','family','reusable'],'created_at':'2026-12-09','languages':['en','zh','fr','es','pt','sw','ar'],'i18n':{}}
for l in meta['languages']:
    v=json.loads((root/'translations'/f'{l}.json').read_text())
    assert len(v)==8
    side='rtl' if l=='ar' else 'ltr'
    def e(i):
        s=escape(v[i])
        return re.sub(r'(?<!\w)([0-9]+|[A-D])(?!\w)',r'<bdi dir="ltr">\1</bdi>',s) if side=='rtl' else s
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
    items=''.join('<li>'+e(i)+'</li>' for i in (3,4,5))
    (out/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{side}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(v[0])}</title><style>{css}</style><main><header><h1>{e(0)}</h1><p class="kicker">{e(1)}</p><p>{e(2)}</p></header><div class="graph">{svg}</div><ol class="task">{items}</ol><aside><h2>{e(6)}</h2><p>{e(7)}</p></aside><footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n')
    meta['i18n'][l]={'title':v[0],'summary':v[2],'instructions':v[1]}
    for k in ('title','summary','instructions'):
        meta[k+'_'+l]=meta['i18n'][l][k]
(root/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
