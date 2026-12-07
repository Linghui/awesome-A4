#!/usr/bin/env python3
"""Build all seven A4 editions from one vector layout; no network/assets."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = {p.stem: json.loads(p.read_text(encoding='utf-8'))
        for p in sorted((ROOT / 'translations').glob('*.json'))}
# Original pictograms, distinct by outline even without captions or color.
ICONS = [
    '<path d="M8 21h9l13-9v36l-13-9H8zM39 24l14 14m0-14L39 38"/>',
    '<circle cx="18" cy="20" r="6"/><circle cx="44" cy="20" r="6"/><path d="M7 47v-7a11 11 0 0 1 22 0v7m4 0v-7a11 11 0 0 1 22 0v7M25 10h12m-10 0 4 4 4-4"/>',
    '<path d="M9 30h46l-5 22H14zM24 30l13-18 6 5-9 13m-16 0-5-13 7-3 7 15m13 1 7-14 7 3-5 11M27 42h10"/>',
    '<path d="M51 12v13a10 10 0 0 1-10 10H14m10-10L14 35l10 10"/><circle cx="14" cy="52" r="3"/>',
]
STYLE = '''
@page{size:A4; margin:0}
*{box-sizing:border-box}
body{margin:0;color:#161616;background:#fff;font-family:system-ui,sans-serif;font-size:11.5pt}
main{width:210mm;height:297mm;padding:13mm 13mm 0}
h1{font-size:25pt;line-height:1.15;margin:0 0 3mm;font-weight:750}
p{margin:0;line-height:1.42}
header{height:43mm}
header p+p{margin-top:1.3mm}
.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:5mm}
.card{height:103mm;border:.35mm dashed #535353;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:4mm;padding:8mm 6mm 5mm;text-align:center}
svg{width:24mm;height:24mm;stroke:#161616;stroke-width:2.75;stroke-linecap:round;stroke-linejoin:round;fill:none;flex:none}
h2{font-size:18pt;line-height:1.18;margin:0;font-weight:720;min-height:12mm;display:grid;align-content:center}
.hint{font-size:11pt;min-height:14mm;display:grid;align-content:start}
.custom{font-size:10pt;align-self:stretch;margin-top:auto;}
.blank{display:block;margin-top:1mm;min-height:8mm;border-bottom:.35mm solid #161616;overflow-wrap:anywhere}
.blank:focus{outline:1px solid #161616;outline-offset:1px}
footer{margin-top:3mm;font-size:8pt;text-align:center}
@media screen{body{background:#efefef}main{margin:0 auto;background:#fff}}
@media print{.blank:focus{outline:none}}
'''
def write(locale, d):
    code = 'pt-BR' if locale == 'pt' else locale
    direction = 'rtl' if locale == 'ar' else 'ltr'
    e = html.escape
    head = ('<!doctype html><html lang="' + code + '" dir="' + direction + '">'
            '<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>' + e(d['title']) + '</title><style>' + STYLE + '</style><body><main>')
    introduction = ('<header><h1>' + e(d['title']) + '</h1><p>' + e(d['print']) +
                    '</p><p>' + e(d['use']) + '</p></header>')
    cards = []
    for i, ((label, hint), pictogram) in enumerate(zip(d['cards'], ICONS), 1):
        cards.append('<section class="card" aria-labelledby="card-' + str(i) +
            '"><svg viewBox="0 0 64 64" aria-hidden="true">' + pictogram + '</svg><h2 id="card-' +
            str(i) + '">' + e(label) + '</h2><p class="hint">' + e(hint) + '</p><div class="custom">' +
            e(d['local']) + '<span class="blank" contenteditable="true" spellcheck="false" role="textbox" aria-label="' +
            e(d['local'] + ' — ' + label, quote=True) + '"></span></div></section>')
    end = '<footer><bdi>Awesome-A4 · CC0 1.0</bdi></footer></main></body></html>'
    out = ROOT / 'editions' / locale / 'source.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head + introduction + '<div class="cards">' + ''.join(cards) + '</div>' + end, encoding='utf-8')

if __name__ == '__main__':
    for locale, d in DATA.items():
        write(locale, d)
