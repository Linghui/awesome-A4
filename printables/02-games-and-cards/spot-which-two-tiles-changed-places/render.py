from html import escape
from itertools import combinations
from pathlib import Path
import json
p=Path(__file__).parent
tiles=['<path d="M12 2l3 6 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1z"/>','<circle cx="12" cy="12" r="8"/>','<path d="M12 3 22 20H2z"/>','<rect x="4" y="4" width="16" height="16"/>','<path d="M12 2 22 12 12 22 2 12z"/>','<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>']
for a,b in combinations(range(6),2):
 q=tiles.copy();q[a],q[b]=q[b],q[a]
 assert [i for i in range(6) if tiles[i]!=q[i]]==[a,b]
css='''@page{size:A4;margin:15mm}body{margin:0;font:12pt/1.36 "Noto Sans",sans-serif;color:#222}h1{font-size:22pt;margin:0}.lead{font-size:11pt}table{border-collapse:collapse;margin:3mm auto;direction:ltr}td{border:.3mm solid #444;height:27mm;width:35mm;text-align:center}.tiles td{width:22mm;height:22mm;border:.3mm dashed #555}.tiles svg{width:12mm;height:12mm;vertical-align:middle}.labels{text-align:center;font-size:10pt;margin:3mm 0 0}p{margin:3mm 0}html[lang=ar] body{font-family:"Noto Sans Arabic",sans-serif}html[lang=zh-Hans] body{font-family:"Noto Sans CJK SC",sans-serif}html[lang=zh-Hans] :is(h1,strong){font-weight:400}'''
board='<table aria-hidden="true">'+2*('<tr>'+3*'<td></td>'+'</tr>')+'</table>'
cards='<table class="tiles" aria-hidden="true"><tr>'+''.join(f'<td><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="#222">{s}</svg></td>' for s in tiles)+'</tr></table>'
for f in sorted((p/'translations').glob('*.json')):
 lc=f.stem;lang={'zh':'zh-Hans','pt':'pt-BR'}.get(lc,lc);direction='rtl' if lc=='ar' else 'ltr'
 title,lead,setup,action,label1,label2,ex,replay=map(escape,json.loads(f.read_text()))
 out=p/'editions'/lc;out.mkdir(parents=True,exist_ok=True)
 (out/'source.html').write_text(f'''<!doctype html><html lang="{lang}" dir="{direction}"><meta charset="utf-8"><title>{title}</title><style>{css}</style><h1>{title}</h1><p class="lead">{lead}</p><p>{setup}</p><p>{action}</p><p class="labels">{label1}</p>{board}<p class="labels">{label2}</p>{cards}<p>{ex}</p><p>{replay}</p></html>''')
