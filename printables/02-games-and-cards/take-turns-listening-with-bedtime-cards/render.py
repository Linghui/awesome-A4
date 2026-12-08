from pathlib import Path
from html import escape
import json
D=Path(__file__).resolve().parent
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#151515;background:white;font:12pt/1.39 'Noto Sans',sans-serif}article{width:210mm;height:297mm;padding:12mm 13mm 11mm;break-after:page;display:flex;flex-direction:column}article:last-child{break-after:auto}header,p,h1,h2{margin:0}header{height:55mm;flex:none}.meta{display:flex;align-items:center;justify-content:space-between;font-size:9pt;letter-spacing:.06em;border-bottom:.3mm solid #525252;padding-bottom:2mm}h1{font-size:24pt;line-height:1.14;margin:2.9mm 0 1mm}h2{font-size:14pt;line-height:1.21;margin:1mm 0 2mm}header p{font-size:10pt}section{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);height:207mm;position:relative}.card{min-width:0;padding:6mm 6.8mm;position:relative;display:flex;align-items:center;justify-content:center;text-align:center;font-size:14pt;line-height:1.35}.guide{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}.num{position:absolute;inset-inline-start:5mm;top:4mm;font-size:8pt;color:#333}.card p{max-width:100%;overflow-wrap:break-word}footer{margin-top:3mm;font-size:8.5pt;display:flex;justify-content:space-between;gap:5mm}html[lang=zh] body{font-family:'Noto Sans CJK SC',sans-serif}html[lang=zh] h1,html[lang=zh] h2{font-weight:400}html[lang=ar] body{font-family:'Noto Sans Arabic','DejaVu Sans',sans-serif}html[lang=ar] .card{line-height:1.55}"""
for f in sorted((D/'translations').glob('*.json')):
 l=f.stem;v=json.loads(f.read_text()); gs=v['groups'];assert len(gs)==6 and all(len(g[1])==8 for g in gs)
 assert len({p for _,items in gs for p in items})==48
 assert all(isinstance(x,str) and x.strip() for x in [v['title'],v['summary'],v['rules'],v['print'],*(x for g,items in gs for x in [g,*items])])
 def section(i,t,items):
  cards=''.join(f'<div class="card"><span class="num"><bdi dir="ltr">{i*8+j:02d}</bdi></span><p>{escape(x)}</p></div>' for j,x in enumerate(items,1))
  return f'<article><header><div class="meta"><bdi dir="ltr">AwesomeA4</bdi><bdi dir="ltr">{i+1} / 6</bdi></div><h1>{escape(v["title"])}</h1><h2>{escape(t)}</h2><p>{escape(v["rules"])}</p></header><section><svg class="guide" viewBox="0 0 184 207" preserveAspectRatio="none" aria-hidden="true"><path d="M.24 .24H183.76V206.76H.24ZM92 .24V206.76M.24 51.75H183.76M.24 103.5H183.76M.24 155.25H183.76" fill="none" stroke="#777" stroke-width=".41" stroke-dasharray="1.35 1.35"/></svg>{cards}</section><footer><span>{escape(v["print"])}</span><bdi dir="ltr">CC0 1.0</bdi></footer></article>'
 o=D/'editions'/l;o.mkdir(parents=True,exist_ok=True)
 html=''.join(section(i,*g) for i,g in enumerate(gs))
 (o/'source.html').write_text(f'<!doctype html><html lang="{l}" dir="{"rtl" if l=="ar" else "ltr"}"><meta charset="utf-8"><title>{escape(v["title"])}</title><style>{css}</style>{html}</html>\n')
