from collections import Counter
from pathlib import Path
from html import escape
import json,re
D=Path(__file__).resolve().parent
r1='AAAABBBCC'; stories=('AAAABBBBB','AAAABBBAB')
assert Counter(r1)=={'A':4,'B':3,'C':2}
assert all(len(v)==9 and set(v)=={'A','B'} and v[:7]==r1[:7] for v in stories)
assert [Counter(v) for v in stories]==[{'A':4,'B':5},{'A':5,'B':4}]
CSS="""@page{size:A4;margin:10mm}*{box-sizing:border-box}body{margin:0;color:#191919;font:11pt/1.45 'Noto Sans','Noto Sans CJK SC',sans-serif}html[dir=rtl] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif;line-height:1.5}p,h1,h2{margin:0}h1{font-size:22pt;line-height:1.27}h2{font-size:12.5pt;line-height:1.4}.summary{font-size:12pt}.spec,footer{font-size:9pt}header{border-bottom:.36mm solid #333;margin-bottom:2.6mm;padding-bottom:2.3mm}.rules p+p{margin-top:2mm}.legend{border:.27mm solid #555;margin:3mm 0;padding:1.0mm 2mm;font-size:10.5pt}.section{margin-top:3.3mm}.story{font-size:10.5pt;margin:2mm 0 .8mm}.votes{display:grid;grid-template-columns:repeat(9,1fr);gap:1.2mm;margin:1.3mm 0 2.2mm}.cell{display:flex;flex-direction:column;justify-content:center;align-items:center;border:.28mm solid #555;height:16mm}.number{font-size:8pt;line-height:1.03}.mark{font-size:14pt;font-weight:600;line-height:1.32} .question{margin-top:2mm}.fold{margin:5mm 0 2.5mm;padding-top:1.5mm;border-top:.3mm dashed #444;text-align:center;font-size:9pt}footer{margin-top:3mm}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}"""
for p in sorted((D/'translations').glob('*.json')):
 l=p.stem;t={k:escape(v) for k,v in json.loads(p.read_text()).items()}
 if l=='ar':
  t={k:re.sub(r'(?<![0-9A-Za-z])([ABC]|A4)(?![0-9A-Za-z])',r'<bdi dir="ltr">\1</bdi>',v) for k,v in t.items()}
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 def row(v):
  n=lambda i:str(i).translate(str.maketrans('123456789','١٢٣٤٥٦٧٨٩')) if l=='ar' else str(i)
  return '<div class="votes">'+''.join(f'<div class="cell"><span class="number">{n(i)}</span><bdi dir="ltr" class="mark">{x}</bdi></div>' for i,x in enumerate(v,1))+'</div>'
 title=escape(json.loads(p.read_text())['title'])
 (o/'source.html').write_text(f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style><main>
<header><h1>{t['title']}</h1><p class="summary">{t['summary']}</p><p class="spec">{t['instructions']}</p></header>
<div class="rules"><p>{t['rules']}</p><p>{t['consent']}</p></div><p class="legend">{t['labels']}</p>
<section class="section"><h2>{t['top']}</h2>{row(r1)}<p>{t['first']}</p></section>
<section class="section"><h2>{t['next']}</h2><p>{t['keep']}</p><p class="story">{t['one']}</p>{row(stories[0])}<p class="story">{t['two']}</p>{row(stories[1])}<p class="question">{t['question']}</p></section>
<p class="fold">{t['answers']}</p><section><h2>{t['waves']}</h2><p>{t['key']}</p></section>
<footer><bdi dir="ltr">AwesomeA4 · CC0 1.0</bdi></footer></main></html>\n""",encoding='utf-8')
