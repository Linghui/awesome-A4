#!/usr/bin/env python3
"""Render the two-sheet museum activity offline from translations and original SVG."""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATH = ('M 72 11 Q 66 12 66 16 Q 67 20 70 22 L 70 31 '
        'C 70 40 66 44 60 48 C 45 55 24 64 16 83 C 9 100 12 123 17 142 '
        'C 24 167 37 192 43 217 C 47 235 47 251 45 264 Q 44 268 49 270 '
        'L 111 270 Q 116 268 115 264 C 113 251 113 235 117 217 '
        'C 123 192 136 167 143 142 C 148 123 151 100 144 83 '
        'C 136 64 115 55 100 48 C 94 44 90 40 90 31 L 90 22 '
        'Q 93 20 94 16 Q 94 12 88 11 Z')

def vase(kind, nums):
    parts = [f'<path d="{PATH}" fill="#fff" stroke="#151515" stroke-width="2.35"/>',
             '<path d="M70 21 Q80 23 90 21 M46 261 Q80 264 114 261" fill="none" stroke="#343434" stroke-width="1.2"/>']
    if kind == 'observe':
        parts.append('<path d="M80 5V276" stroke="#858585" stroke-width=".9" stroke-dasharray="3 3"/>')
        for number, (x1, y, x2) in enumerate([(94, 17, 130), (142, 81, 165), (142, 146, 170), (114, 264, 143)], 1):
            parts.append(f'<path d="M{x1} {y}H{x2}" stroke="#242424" stroke-width="1.1"/>'
                         f'<circle cx="{x2+7}" cy="{y}" r="7" fill="white" stroke="#242424" stroke-width="1"/>'
                         f'<text x="{x2+7}" y="{y+3}" font-family="sans-serif" font-size="9" text-anchor="middle" direction="ltr">{nums[number]}</text>')
    else:
        parts.append('<path d="M12 101 Q80 108 148 101 M14 126 Q80 135 146 126" fill="none" stroke="#595959" stroke-width="1.3" stroke-dasharray="5 3"/>')
    return '<svg role="presentation" aria-hidden="true" viewBox="0 0 186 278" xmlns="http://www.w3.org/2000/svg">' + ''.join(parts) + '</svg>'

def main():
    src = (HERE / "template.html").read_text(encoding="utf-8")
    for path in sorted((HERE / "translations").glob("*.json")):
        data = {key: html.escape(value) for key, value in json.loads(path.read_text(encoding="utf-8")).items()}
        nums = "٠١٢٣٤٥٦" if path.stem == "ar" else "0123456"
        data.update(lang=path.stem, dir="rtl" if path.stem == "ar" else "ltr", vase1=vase("observe", nums), vase2=vase("draw", nums))
        data.update({f"n{i}": nums[i] for i in range(1, 7)})
        edition = HERE / "editions" / path.stem
        edition.mkdir(parents=True, exist_ok=True)
        (edition / "source.html").write_text(re.sub(r"@(\w+)@", lambda match: data[match[1]], src), encoding="utf-8")

if __name__ == "__main__":
    main()
