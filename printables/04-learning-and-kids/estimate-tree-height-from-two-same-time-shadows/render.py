from pathlib import Path
from html import escape
import json
R=Path(__file__).resolve().parent
def diagram(tree):
 x,y=19,56
 h=45 if tree else 30
 w=30 if tree else 20
 g=f'<path d="M6 {y}H62" stroke="#222" stroke-width=".55"/><path d="M{x} {y-h}L{x+w} {y}" stroke="#333" stroke-width=".55" stroke-dasharray="1.6 1.2"/><path d="M{x} {y-h}V{y}" stroke="#171717" stroke-width="1.1"/><path d="M{x} {y-3}H{x+3}V{y}" fill="none" stroke="#555" stroke-width=".43"/>'
 if tree:
  g+=f'<path d="M{x} {y-h}L{x-9} {y-22}H{x+9}Z" fill="none" stroke="#444" stroke-width=".48"/>'
 g+=f'<path d="M{x} {y+3}H{x+w} M{x} {y+1}V{y+5} M{x+w} {y+1}V{y+5}" stroke="#222" stroke-width=".55"/>'
 return f'<svg width="69mm" height="65mm" viewBox="0 0 69 65" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" direction="ltr">{g}</svg>'
css="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#171717;font:10.65pt/1.31 Arial,'Noto Sans',sans-serif}main{width:210mm;padding:11mm 13mm}h1,h2,figure,p{margin:0}h1{font-size:21pt;line-height:1.14}h2{font-size:11.8pt;margin-bottom:.65mm}header{border-bottom:.26mm solid #777;padding-bottom:2mm;margin-bottom:2.5mm}.sub{margin:1mm 0}.small,footer{font-size:9.4pt}.rules,.plots,.bottom{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin:2.8mm 0}.rules section,.plots figure,.bottom section{border:.24mm solid #777;padding:2.3mm}.plots figcaption{text-align:center;font-weight:bold;font-size:11pt}.plots svg{display:block;max-width:100%;margin:auto}.plot-label{text-align:center;font-size:10pt}.note{border-inline-start:.55mm solid #666;padding-inline:2mm;margin-top:1.5mm}footer{border-top:.23mm solid #777;margin-top:2mm;padding-top:.8mm}.rtl{font:10.55pt/1.38 'Noto Sans Arabic','Noto Sans',sans-serif}html[lang=zh-Hans] body{font-family:Arial,'Noto Sans CJK SC',sans-serif}html[lang=zh-Hans] h1,html[lang=zh-Hans] h2,html[lang=zh-Hans] .plots figcaption{font-weight:400}"""
for f in (R/'translations').glob('*.json'):
 l=f.stem;t=json.loads(f.read_text());locale={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l);d='rtl' if l=='ar' else 'ltr';comma=l in {'fr','es','pt'}
 def e(k):return escape(t[k])
 def n(value):return value.replace('.',',') if comma else value
 def sect(a,b):return f'<section><h2>{e(a)}</h2><p>{e(b)}</p></section>'
 def panel(tree):
  h='?' if tree else n('1.2')
  sh=n('4.8' if tree else '0.8')
  unit='米' if l=='zh' else 'م' if l=='ar' else 'm'
  height=h+' '+unit if h!='?' else h
  shadow=sh+' '+unit
  return f'<figure><figcaption>{e("tree" if tree else "stick")}</figcaption>{diagram(tree)}<p class="plot-label">{e("height")}: <bdi>{height}</bdi> · {e("shadow")}: <bdi>{shadow}</bdi></p></figure>'
 out=R/'editions'/l;out.mkdir(parents=True,exist_ok=True)
 html=f'''<!doctype html><html lang="{locale}" dir="{d}"><meta charset="utf-8"><title>{e('title')}</title><style>{css}</style><main class="{d}">
<header><h1>{e('title')}</h1><p class="sub">{e('summary')}</p><p class="small">{e('instructions')}</p></header>
<div class="rules">{sect('s1','p1')}{sect('s2','p2')}</div><div class="plots">{panel(False)}{panel(True)}</div>
<div class="bottom">{sect('second','p3')}{sect('check','answer')}</div><p class="note small">{e('note')}</p><footer><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 (out/'source.html').write_text(html,encoding='utf-8')
