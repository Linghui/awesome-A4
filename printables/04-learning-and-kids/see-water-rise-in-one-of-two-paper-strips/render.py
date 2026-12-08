from pathlib import Path
from html import escape
import json
p=Path(__file__).parent
diagram='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 145 67" dir="ltr" role="presentation"><g fill="none" stroke="#222" stroke-width=".75"><path d="M13 19l4 40h110l4-40"/><path d="M15 47h114" stroke-dasharray="2.1 1.2"/><rect x="44" y="12" width="10" height="40" fill="white"/><rect x="91" y="2" width="10" height="40" fill="white"/><path d="M44 47h10" stroke-dasharray="1.6 1"/></g><g fill="#222" font-size="5" text-anchor="middle" style="direction:ltr"><text x="37" y="24">A</text><text x="108" y="24">B</text></g></svg>'''
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.34 "Noto Sans",sans-serif;color:#171717}h1{font-size:23pt;line-height:1.08;margin:0 0 3mm}p{margin:3mm 0}.board svg{width:145mm;display:block;margin:auto}.answer{border-top:1px dashed #777;padding-top:3mm}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] h1{font-weight:400}'''
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);dr='rtl' if lc=='ar' else 'ltr'
 title,prep,setup,watch,answer,replay=map(escape,json.loads(f.read_text()))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{dr}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p>{prep}</p><p>{setup}</p><div class="board">{diagram}</div><p>{watch}</p><p class="answer">{answer}</p><p>{replay}</p></html>''')
