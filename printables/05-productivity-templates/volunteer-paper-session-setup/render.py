from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;color:#151515;background:#fff}
main{width:210mm;padding:12mm 13mm;font:11pt/1.36 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0} h1{font-size:22pt;line-height:1.12}h2{font-size:12pt}.sub{font-size:12pt;margin-block:1.3mm}.note{font-size:9.5pt}
header{border-block-end:.32mm solid #444;padding-block-end:2.5mm}section{margin-block-start:3.5mm}.line{display:block;height:8mm;border-block-end:.2mm solid #888}
.example{margin-block-start:4mm;border:.22mm solid #666;padding:2mm;font-size:9.5pt}.example h2{font-size:10.5pt}footer{margin-block-start:2mm;font-size:8pt}
[lang=zh] b,[lang=zh] h1,[lang=zh] h2{font-weight:500}
"""
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t={k:escape(v) for k,v in json.loads(f.read_text()).items()}
 t['worked']=t['worked'].replace('8 × 2 + 3 = 19','<bdi dir="ltr">8 × 2 + 3 = 19</bdi>')
 def field(k,p,n):
  return f'<section><h2>{t[k]}</h2>'+ (f'<p>{t[p]}</p>' if p else '')+('<span class="line" aria-hidden="true"></span>'*n)+'</section>'
 s=f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title><style>{css}</style>
<main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="note">{t['instructions']}</p></header>
{field('activity',None,1)}{field('copies','prompts',2)}{field('supplies','stock',3)}{field('access','check',2)}
{field('ways','consent',2)}
<section class="example"><h2>{t['example']}</h2><p>{t['worked']}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""
 d=root/'editions'/l;d.mkdir(parents=True,exist_ok=True);(d/'source.html').write_text(s,encoding='utf-8')
