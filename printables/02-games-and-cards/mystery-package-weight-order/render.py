import itertools,json,re
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
def solve(clues):
    return [''.join(p) for p in itertools.permutations('ABCD') if all(p.index(a)<p.index(b) for a,b in clues)]
answer1=solve([('C','A'),('B','D'),('A','B')])
answer2=solve([('A','B'),('C','A'),('C','D'),('D','A')])
assert answer1==['CABD'] and answer2==['CDAB']

css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;font-family:'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif;background:white;color:#161616}html[lang=ar]{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}main{width:210mm;height:297mm;padding:13mm 14mm 11mm;position:relative;overflow:hidden;font-size:11pt;line-height:1.44}h1,h2,p{margin:0}h1{font-size:27pt;line-height:1.15;margin:1.2mm 0 1.8mm}h2{font-size:14pt;line-height:1.25;margin:0 0 1.5mm}.eyebrow,.print{font-size:9pt;color:#3d3d3d}.intro{margin:3mm 0 2.8mm}.pictures{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-bottom:3.5mm}.icon{display:grid;place-items:center;border:0.35mm solid #666;border-radius:1.4mm;padding:2mm;min-height:26mm;font-weight:700}.icon svg{height:14mm;width:21mm;display:block}.card{border:.3mm solid #555;padding:3mm 4mm;margin:2.8mm 0;border-radius:1.4mm}.card ul{margin:0 0 1.5mm;padding-inline-start:5mm}.rank{display:grid;grid-template-columns:repeat(4,1fr);gap:2mm}.rank div{height:11mm;border:0.3mm solid #555;padding:1mm 2mm;font-size:9pt}.ends{display:flex;justify-content:space-between;font-weight:700;font-size:9.5pt;margin:.2mm 0 1mm}.ask{margin:3mm 0}.line{height:6mm;border-bottom:.25mm solid #666}.answers{border-top:.3mm dashed #555;padding-top:2mm;font-size:9.5pt}.answers p{margin-bottom:1mm}.letters{font-weight:700}.footer{position:absolute;inset-inline:14mm;bottom:11mm;font-size:8.5pt;color:#444;border-top:.2mm solid #555;padding-top:1mm}"""
icons=[
'<path d="M17 5h10v14H17z"/>',
'<path d="M15 7h14M15 12h14M15 17h14"/>',
'<ellipse cx="22" cy="12" rx="7" ry="5"/>',
'<path d="M22 5l9 7-9 7-9-7z"/>'
]
def protected(s):
    return re.sub(r'\b[A-D]\b',lambda m:'<bdi dir="ltr">'+m[0]+'</bdi>',escape(s))
def make(lang,raw):
 t={k:protected(v) for k,v in raw.items()}
 direction='rtl' if lang=='ar' else 'ltr'
 pics=''.join(f'<div class="icon"><svg viewBox="0 0 44 25" aria-hidden="true"><g fill="none" stroke="#191919" stroke-width="1.1" stroke-linejoin="round"><path d="M7 3h30v19H7z M7 7h30"/>{icon}</g></svg><bdi dir="ltr">{s}</bdi></div>' for s,icon in zip('ABCD',icons))
 rank=f'<div class="ends"><span>{t["light"]}</span><span>{t["heavy"]}</span></div><div class="rank">'+''.join(f'<div>{i}</div>' for i in range(1,5))+'</div>'
 def problem(title,keys,tip):
    return f'<section class="card"><h2>{t[title]}</h2><p>{t[tip]}</p><ul>'+''.join('<li>'+t[k]+'</li>' for k in keys)+f'</ul>{rank}</section>'
 def order(s):return ' · '.join('<bdi dir="ltr">'+c+'</bdi>' for c in s)
 return f"""<!doctype html>
<html lang="{lang}" dir="{direction}"><meta charset="utf-8"><title>{escape(raw['title'])}</title><style>{css}</style>
<main><p class="eyebrow">{t['eyebrow']}</p><h1>{t['title']}</h1><p>{t['summary']}</p><p class="print">{t['instructions']}</p>
<p class="intro">{t['intro']}</p><div class="pictures">{pics}</div>
{problem('first',['c11','c12','c13'],'tip')}
{problem('second',['c21','c22','c23'],'reset')}
<section class="ask"><h2>{t['reasoning']}</h2><p>{t['question']}</p><div class="line"></div></section>
<section class="answers"><h2>{t['solutions']}</h2><p class="letters">1: {order(answer1[0])}</p><p>{t['a1']}</p><p class="letters">2: {order(answer2[0])}</p><p>{t['a2']}</p></section>
<footer class="footer"><bdi>AwesomeA4 · CC0 1.0</bdi></footer>
</main></html>
"""
for f in sorted((root/'translations').glob('*.json')):
 locale=f.stem
 out=root/'editions'/locale/'source.html'
 out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(make(locale,json.loads(f.read_text(encoding='utf-8'))),encoding='utf-8')
