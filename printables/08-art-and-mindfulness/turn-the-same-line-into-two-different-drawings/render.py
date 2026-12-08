from pathlib import Path
from html import escape
import json,re
P=Path(__file__).resolve().parent
TEMPLATE='<!doctype html><html lang="@@LANG@@" dir="@@DIR@@"><meta charset="utf-8"><title>@@P0@@</title><style>\n @page{size:A4;margin:15mm}body{margin:0;color:#171717;font:14pt/1.42 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif}\n h1{font-size:27pt;font-weight:400;margin:0 0 2mm}.small{font-size:11pt}p{margin:0 0 5mm}svg{width:100%;display:block;margin:0 0 9mm}\n .example{width:82%;margin:0 auto}footer{border-top:1px dashed #777;padding-top:4mm}@@LANGCSS@@</style>\n <h1>@@P1@@</h1><p class=small>@@P2@@</p><p>@@P3@@</p><div class=example><svg viewBox="0 0 274 118" xmlns="http://www.w3.org/2000/svg" dir="ltr"><g fill="none" stroke="#171717" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(0 0)"><rect x="1" y="1" width="122" height="116" rx="9" stroke="#8a8a8a" stroke-width=".8"/><path d="M26 66 Q61 14 96 66" stroke-width="4"/><path d="M26 66 Q62 77 96 66 M49 71 L46 92 Q60 101 75 92 L73 71" stroke-width="1.9"/><circle cx="70" cy="53" r="4" stroke-width="1.7"/><circle cx="52" cy="55" r="3" stroke-width="1.7"/></g><g transform="translate(150 0)"><rect x="1" y="1" width="122" height="116" rx="9" stroke="#8a8a8a" stroke-width=".8"/><path d="M26 66 Q61 14 96 66" stroke-width="4"/><path d="M26 66 Q38 49 49 66 Q61 49 73 66 Q85 49 96 66 M61 62 V91 Q61 104 72 104 Q82 104 81 94" stroke-width="1.9"/></g></g></svg></div><p>@@P4@@</p><svg viewBox="0 0 396 118" xmlns="http://www.w3.org/2000/svg" dir="ltr"><g fill="none" stroke="#171717" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(0 0)"><rect x="1" y="1" width="122" height="116" rx="9" stroke="#8a8a8a" stroke-width=".8"/><path d="M26 66 Q61 14 96 66" stroke-width="4"/></g><g transform="translate(136 0)"><rect x="1" y="1" width="122" height="116" rx="9" stroke="#8a8a8a" stroke-width=".8"/><path d="M27 68 L45 36 64 65 87 35" stroke-width="4"/></g><g transform="translate(272 0)"><rect x="1" y="1" width="122" height="116" rx="9" stroke="#8a8a8a" stroke-width=".8"/><path d="M27 58 C28 29 71 28 72 55 C73 86 30 85 32 57" stroke-width="4"/></g></g></svg><footer>@@P5@@</footer></html>'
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
