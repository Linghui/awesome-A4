from pathlib import Path
from html import escape
import json,re
P=Path(__file__).resolve().parent
TEMPLATE='\n<!doctype html><html lang="@@LANG@@" dir="@@DIR@@"><meta charset="utf-8"><title>@@P0@@</title><style>@page{size:A4;margin:15mm}body{font:14pt/1.45 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif;color:#171717;margin:0}h1{font-size:28pt;margin:0 0 3mm}p{margin:0 0 6mm}svg{width:100%;font-family:sans-serif}footer{margin-top:9mm;padding-top:4mm;border-top:1px dashed #777}.small{font-size:11pt}@@LANGCSS@@</style>\n<h1>@@P1@@</h1>\n<p class="small">@@P2@@</p>\n<p>@@P3@@</p>\n<svg viewBox="0 0 500 127" xmlns="http://www.w3.org/2000/svg" dir="ltr"><g stroke="#171717" stroke-width="2" fill="white"><rect x="1" y="8" width="498" height="49" rx="8"/><text x="27" y="37" font-size="13" fill="#171717" stroke="none">A</text><circle cx="94" cy="33" r="3" fill="#171717"/><path d="M160,20 A16 16 0 1 0 160,46 A13 13 0 0 1 160,20 Z"/><path d="M284,18 l4 10 11 0 -8 7 3 11 -10 -6 -10 6 3 -11 -8 -7 11 0 z"/><circle cx="423" cy="33" r="13"/><circle cx="423" cy="33" r="6"/><path d="M208 33 h20 m-6 -5 l6 5 -6 5" fill="none"/><path d="M340 33 h20 m-6 -5 l6 5 -6 5" fill="none"/><rect x="1" y="66" width="498" height="49" rx="8"/><text x="27" y="95" font-size="13" fill="#171717" stroke="none">B</text><circle cx="94" cy="91" r="3" fill="#171717"/><rect x="139" y="79" width="24" height="24"/><path d="M284,76 l4 10 11 0 -8 7 3 11 -10 -6 -10 6 3 -11 -8 -7 11 0 z"/><path d="M423,77 l13 24 h-26 z"/><path d="M208 91 h20 m-6 -5 l6 5 -6 5" fill="none"/><path d="M340 91 h20 m-6 -5 l6 5 -6 5" fill="none"/></g></svg>\n<p>@@P4@@</p>\n<p>@@P5@@</p>\n<footer><p>@@P6@@</p><p>@@P7@@</p></footer></html>'
for f in sorted((P/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text(encoding='utf8'))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    dr='rtl' if l=='ar' else 'ltr'
    css='h1,h2,h3,b{font-weight:400}' if l=='zh' else ''
    doc=TEMPLATE.replace('@@LANG@@',loc).replace('@@DIR@@',dr).replace('@@LANGCSS@@',css)
    doc=re.sub(r'@@P(\d+)@@',lambda m:escape(t['p'+m[1]]),doc)
    out=P/'editions'/l/'source.html'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(doc,encoding='utf8')
