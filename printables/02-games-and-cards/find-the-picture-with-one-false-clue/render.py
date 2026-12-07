from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
rounds=(
    (('triangle',True,True),('triangle',True,False),('circle',True,False),('square',False,False)),
    ((True,True,True),(False,False,False),(True,False,True),(False,True,False)),
)
truth=[[(shape=='triangle',dot,line) for shape,dot,line in rounds[0]],list(rounds[1])]
winners=[tuple(i for i,flags in enumerate(r) if flags.count(False)==1) for r in truth]
assert winners==[(1,),(2,)] and all(t[0]==(True,True,True) for t in truth)
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#171717}
main{width:210mm;max-width:100%;padding:12mm 16mm;font:10.5pt/1.4 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p,ol,figure{margin:0}h1{font-size:23pt;line-height:1.2}h2{font-size:12.5pt}
header{padding-bottom:2.3mm;border-bottom:.34mm solid #333}.sub{font-size:11.3pt;margin-top:1mm}.print{font-size:9.8pt;margin-top:1.7mm}
section{margin-top:3.9mm;break-inside:avoid}.board{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2mm;margin:1mm 0 1.4mm}
figure{border:.27mm solid #555;padding:.7mm;text-align:center;display:flex;align-items:center;justify-content:center;gap:1.2mm}
figure svg{width:26mm;height:23mm;display:block;max-width:78%}figcaption{font-size:9.7pt;font-weight:700;min-inline-size:3.5mm}
ol{padding-inline-start:6mm;margin-top:.6mm}.clues{font-size:10.2pt;display:flex;flex-wrap:wrap;column-gap:7mm;row-gap:.35mm}.clues li{margin-inline-start:1.9mm}
.rules p+p,.key p+p{margin-top:.8mm}.key{border-top:.31mm dashed #555;padding-top:1.7mm}
.recap{margin-top:2.8mm;padding-inline-start:2mm;border-inline-start:.4mm solid #555}footer{margin-top:2mm;font-size:8pt}
html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] figcaption{font-weight:400}
html[lang=ar] main{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
"""
def badge(options):
    shape,dot,line=options
    path={'triangle':'<path d="M34 5 8 55h52z"/>','circle':'<circle cx="34" cy="31" r="24"/>','square':'<rect x="10" y="7" width="48" height="48"/>'}[shape]
    return path+('<circle cx="34" cy="29" r="3" fill="#222"/>' if dot else '')+('<path d="M29 43h10"/>' if line else '')
def house(options):
    chimney,arch,square=options
    roof='<path d="M6 27 34 8l28 19M12 27v29h44V27"/>'
    smoke='<path d="M44 14V5h7v14"/>' if chimney else ''
    door='<path d="M24 56V43a6 6 0 0 1 12 0v13"/>' if arch else '<path d="M24 56V38h12v18"/>'
    window='<rect x="42" y="32" width="10" height="10" stroke-linejoin="miter"/>' if square else '<circle cx="47" cy="37" r="5"/>'
    return roof+smoke+door+window
def icon(r,i):
    geom=(badge,house)[r](rounds[r][i])
    value=''.join('1' if b else '0' for b in truth[r][i])
    return f'<svg data-clues="{value}" viewBox="0 0 68 62" aria-hidden="true"><g fill="none" stroke="#222" stroke-width="2.35" stroke-linejoin="round" stroke-linecap="round">{geom}</g></svg>'
def txt(s):
    return escape(s).replace('{','').replace('}','')
for f in sorted((root/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text())
    for i in (0,1):
        for k in (winners[i][0],0): assert '{'+t['labels'][k]+'}' in t[f'answer{i+1}']
    board=[''.join(f'<figure><figcaption>{escape(z)}</figcaption>{icon(r,i)}</figure>' for i,z in enumerate(t['labels'])) for r in (0,1)]
    clues=[''.join(f'<li>{txt(z)}</li>' for z in t[f'clues{r+1}']) for r in (0,1)]
    t={k:txt(v) for k,v in t.items() if isinstance(v,str)}
    lang='pt-BR' if l=='pt' else l;direction='rtl' if l=='ar' else 'ltr'
    page=f"""<!doctype html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title><style>{css}</style></head>
<body><main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="print">{t['instructions']}</p></header>
<section><h2>{t['first']}</h2><div class="board">{board[0]}</div><ol class="clues">{clues[0]}</ol></section>
<section><h2>{t['second']}</h2><div class="board">{board[1]}</div><ol class="clues">{clues[1]}</ol></section>
<section class="rules"><h2>{t['play']}</h2><p>{t['turn']}</p><p>{t['swap']}</p></section>
<section class="key"><h2>{t['key']}</h2><p>{t['answer1']}</p><p>{t['answer2']}</p></section>
<p class="recap">{t['recap']}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></body></html>"""
    out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True);(out/'source.html').write_text(page,encoding='utf-8')
