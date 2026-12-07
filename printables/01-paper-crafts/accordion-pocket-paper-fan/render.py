import json
from html import escape as h
from pathlib import Path
root=Path(__file__).resolve().parent
pos=list(range(15,210,15))
assert pos==[15*i for i in range(1,14)] and max(b-a for a,b in zip([0]+pos,pos+[210]))==15
marks=[]
for i,x in enumerate(pos,1):
 d='2.6 1.7' if i%2 else '.35 1.6'
 marks.append(f'<path d="M{x} 10V64 M{x} 164V272" stroke-dasharray="{d}"/><text x="{x}" y="70">{i}</text><text x="{x}" y="160">{i}</text>')
for file in sorted((root/'translations').glob('*.json')):
 l=file.stem;t=json.loads(file.read_text())
 html=f'''<!doctype html><html lang="{l}" dir="{'rtl' if l=='ar' else 'ltr'}"><meta charset="utf-8"><title>{h(t['title'])}</title>
<style>@page{{size:A4;margin:0}}*{{box-sizing:border-box}}html,body{{margin:0;color:#222}}main{{width:210mm;height:297mm;position:relative;font:11pt/1.4 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}}svg.guide{{width:210mm;height:297mm;position:absolute;inset:0}}.guide text{{stroke:none;fill:#222;font:3.6px sans-serif;text-anchor:middle;direction:ltr}}header{{position:absolute;inset-inline:14mm;top:74mm}}h1{{font-size:20pt;margin:0 0 1mm}}p{{margin:1mm 0}}ol{{margin:2mm 0;padding-inline-start:5mm}}li{{margin-bottom:1mm}}.key{{font-size:9.5pt;display:flex;gap:3mm;flex-wrap:wrap}}i{{display:inline-block;vertical-align:middle;width:9mm;border-top:.5mm dashed #222;margin-inline-end:1.5mm}}.dot{{border-top-style:dotted}}footer{{position:absolute;bottom:10mm;inset-inline:14mm;display:flex;justify-content:space-between;font-size:9pt}}</style>
<main><svg class="guide" viewBox="0 0 210 297" aria-hidden="true" stroke="#666" stroke-width=".32" fill="none">{''.join(marks)}<path d="M10 262h190" stroke="#222" stroke-width=".48"/></svg>
<header><h1>{h(t['title'])}</h1><p>{h(t['instructions'])}</p><ol><li>{h(t['lineup'])}</li><li>{h(t['fold'])}</li><li>{h(t['hold'])}</li></ol><div class="key"><span><i></i>{h(t['dash'])}</span><span><i class="dot"></i>{h(t['dot'])}</span></div></header>
<footer><strong>{h(t['grip'])}</strong><bdi>AwesomeA4 · CC0 1.0</bdi></footer></main></html>'''
 p=root/'editions'/l/'source.html';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(html)
