from html import escape
from pathlib import Path
import json
root=Path(__file__).resolve().parent
css="""
@page{size:A4;margin:0}*{box-sizing:border-box}html,body{margin:0;background:white;color:#181818}
main{width:210mm;padding:12mm 13mm;font:11pt/1.34 'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif}
h1,h2,p{margin:0}h1{font-size:23pt;line-height:1.15}h2{font-size:13pt}.sub{font-size:12pt;margin-block:1mm}
.note{font-size:9.5pt}.counts{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-block:2mm}
.counts p{border:.25mm solid #666;padding:2mm;min-height:19mm}.line{display:block;border-bottom:.22mm solid #777;height:8mm}
header{border-bottom:.35mm solid #222;padding-bottom:2.5mm;margin-bottom:3mm}section{margin-top:2.7mm}
.example{border:.22mm solid #555;padding:2mm;margin-top:4mm;font-size:9.5pt}.example h2{font-size:11pt}
footer{font-size:8.5pt;margin-top:2mm}
"""
for f in sorted((root/'translations').glob('*.json')):
 l=f.stem;t={k:escape(v) for k,v in json.loads(f.read_text()).items()}
 def field(k,n):
  return f'<section><h2>{t[k]}</h2><p>{t[k+"_p"]}</p>'+('<span class="line"></span>'*n)+'</section>'
 html=f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{t['title']}</title><style>{css}</style>
 <main><header><h1>{t['title']}</h1><p class="sub">{t['summary']}</p><p class="note">{t['instructions']}</p></header>
 <p>{t['activity']}<span class="line"></span><span class="line"></span></p>
 <div class="counts"><p>{t['joined']}<span class="line"></span></p><p>{t['tried']}<span class="line"></span></p></div><p class="note">{t['privacy']}</p>
 {field('keep',3)}{field('change',3)}{field('try',3)}{field('check',2)}
 <section class="example"><h2>{t['example']}</h2><p>{t['example_p']}</p></section><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>"""
 d=root/'editions'/l;d.mkdir(parents=True,exist_ok=True);(d/'source.html').write_text(html,encoding='utf-8')
