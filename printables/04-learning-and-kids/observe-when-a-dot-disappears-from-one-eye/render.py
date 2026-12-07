import json,re
from html import escape
from pathlib import Path
root=Path(__file__).resolve().parent
def svg(w,h,parts):
 return f'<svg viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm" xmlns="http://www.w3.org/2000/svg" direction="ltr" aria-hidden="true">{parts}</svg>'
def row(is_left_cross):
 x,y=(36,114) if is_left_cross else (114,36)
 return svg(150,24,f'<path d="M{x-3.7} 12h7.4M{x} 8.3v7.4" fill="none" stroke="#111" stroke-width=".74"/><circle cx="{y}" cy="12" r="1.8" fill="#111"/>')
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#181818;font:11.1pt/1.3 Arial,'Noto Sans','Noto Sans CJK SC',sans-serif} main{width:210mm;padding:12mm 13mm}
h1,h2,p,figure{margin:0}h1{font-size:20.5pt}h2{font-size:12pt;margin-bottom:.7mm}header,footer{border-bottom:.25mm solid #666;margin-bottom:2mm;padding-bottom:2mm}.summary{margin:1mm 0}.small,footer{font-size:9pt}
.layout{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:3mm 0}.rules section+section{margin-top:2.2mm}.example{border:.3mm solid #888;padding:2.5mm;margin:2mm 0}.cut{margin:2mm 0 1mm} svg{display:block;margin:auto;max-width:100%}
footer{margin-top:2mm;border-bottom:none;border-top:.25mm solid #aaa;padding-top:1.4mm}.rtl{font:11pt/1.37 'Noto Sans Arabic','Noto Sans',sans-serif}bdi{unicode-bidi:isolate}.figure{border:.25mm solid #aaa;padding:2mm 3mm;margin:2mm 0 3mm}.figure p{text-align:center}.temper{margin:2mm 0 3mm}.answer{border:.3mm dashed #555;padding:2.5mm;margin:2mm 0}.pane{display:grid;grid-template-columns:1fr 1fr;gap:3mm}.panel{border:.25mm solid #aaa;padding:2mm;text-align:center}.labels{display:flex;justify-content:space-around}.labels span{min-width:26mm}
html[lang="zh-Hans"] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang="zh-Hans"] h1,html[lang="zh-Hans"] h2{font-weight:400}"""
for f in (root/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());d='rtl' if l=='ar' else 'ltr';loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
 out=root/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 def val(k):
  s=escape(t[k]);return re.sub(r'[A-D][1-4]–[A-D][1-4]',lambda m:f'<bdi dir="ltr">{m[0]}</bdi>',s) if l=='ar' else s
 def block(h,b,cl=''):return f'<section class="{cl}"><h2>{val(h)}</h2><p>{val(b)}</p></section>'
 body=f'''<!doctype html><html lang="{loc}" dir="{d}"><meta charset="utf-8"><title>{val('title')}</title><style>{css}</style><main class="{d}"><header><h1>{val('title')}</h1><p class="summary">{val('summary')}</p><p class="small">{val('instructions')}</p></header>
{block('setuphead','setup')}<figure class="figure"><p class="small">{val('firstcap')}</p>{row(True)}</figure>
{block('secondhead','second')}<figure class="figure"><p class="small">{val('secondcap')}</p>{row(False)}</figure>
{block('answerhead','answer','answer')}{block('replayhead','replay')}
<footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(body,encoding='utf-8')
