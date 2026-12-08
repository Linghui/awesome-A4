from pathlib import Path
from html import escape
import json,re
P=Path(__file__).resolve().parent
TEMPLATE='<!doctype html><html lang="@@LANG@@" dir="@@DIR@@"><meta charset="utf-8"><title>@@P0@@</title><style>\n @page{size:A4;margin:14mm}body{margin:0;font:13pt/1.42 "Noto Sans","Noto Sans CJK SC","Noto Sans Arabic",sans-serif;color:#171717}\n h1{font-size:27pt;margin:0 0 3mm;font-weight:400}h2{font-size:15pt;font-weight:400;margin:0 0 2mm}\n p{margin:0 0 6mm}.sub{font-size:11pt}svg{display:block;width:100%;margin:0 0 10mm;font-family:sans-serif}\n footer{margin-top:8mm;border-top:1px dashed #777;padding-top:5mm}@@LANGCSS@@</style><h1>@@P1@@</h1><p class="sub">@@P2@@</p><p>@@P3@@</p><svg dir="ltr" viewBox="0 0 500 240" xmlns="http://www.w3.org/2000/svg"><g stroke="#151515" stroke-width="2" stroke-linecap="round"><g transform="translate(0 0)"><text x="125" y="34" font-size="18" text-anchor="middle" fill="#111" stroke="none">P</text><path d="M28 56 V219 H222 V56" fill="none"/><rect x="74" y="115" width="102" height="72" fill="white" rx="2"/><path d="M76 133 H174" stroke-width="1" stroke-dasharray="4 4"/><path d="M76 151 H174" stroke-width="1" stroke-dasharray="4 4"/><path d="M76 169 H174" stroke-width="1" stroke-dasharray="4 4"/><path d="M28 133 q7.66 -4 15.33 0 t15.33 0 t15.34 0 H176 q7.66 -4 15.33 0 t15.33 0 t15.34 0" stroke-width="2.7" fill="none"/></g><g transform="translate(250 0)"><text x="125" y="34" font-size="18" text-anchor="middle" fill="#111" stroke="none">Q</text><path d="M28 56 V219 H222 V56" fill="none"/><rect x="74" y="97" width="102" height="72" fill="white" rx="2"/><path d="M76 115 H174" stroke-width="1" stroke-dasharray="4 4"/><path d="M76 133 H174" stroke-width="1" stroke-dasharray="4 4"/><path d="M76 151 H174" stroke-width="1" stroke-dasharray="4 4"/><path d="M28 133 q7.66 -4 15.33 0 t15.33 0 t15.34 0 H176 q7.66 -4 15.33 0 t15.33 0 t15.34 0" stroke-width="2.7" fill="none"/></g></g></svg><p>@@P4@@</p><footer><h2>@@P5@@</h2><p>@@P6@@</p></footer></html>'
for f in sorted((P/'translations').glob('*.json')):
    l=f.stem;t=json.loads(f.read_text(encoding='utf8'))
    loc={'zh':'zh-Hans','pt':'pt-BR'}.get(l,l)
    dr='rtl' if l=='ar' else 'ltr'
    css='h1,h2,h3,b{font-weight:400}' if l=='zh' else ''
    doc=TEMPLATE.replace('@@LANG@@',loc).replace('@@DIR@@',dr).replace('@@LANGCSS@@',css)
    def inject(m):
        out=escape(t['p'+m[1]])
        if l=='ar':
            out=re.sub(r'(?:[½¾]\s×\s\d+\s=\s\d+|(?<![A-Za-z])[ABPQ](?![A-Za-z]))',lambda m:'<bdi dir="ltr">'+m[0]+'</bdi>',out)
        return out
    doc=re.sub(r'@@P(\d+)@@',inject,doc)
    out=P/'editions'/l/'source.html'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(doc,encoding='utf8')
