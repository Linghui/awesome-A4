"""Build shareable, crawlable GitHub Pages routes from verified catalog entries."""
import json
import re
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET

ORIGIN = "https://linghui.github.io/awesome-A4/"
REPO = "https://github.com/Linghui/awesome-A4/"
LICENSES = {"CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/",
            "Public Domain / CC0-1.0": "https://creativecommons.org/publicdomain/zero/1.0/"}
# The existing high-stakes health handout remains in the gallery. Do not promote it
# via landing pages until its multilingual health instructions have been reviewed.
HOLD = {"clean-water-and-hygiene-guide"}
WORDS = {
    "en": ["Work details","Plain catalogue","Share","Link copied","Copy this link","Print settings","Source","Licence","Free A4 printables","Browse the gallery","Universal PDF","PDF preview","Portrait","Landscape","Single-sided","Double-sided"],
    "zh": ["作品详情","简明目录","分享","链接已复制","复制此链接","打印设置","原始文件","许可协议","免费 A4 打印作品","浏览画廊","通用 PDF","PDF 预览","竖版","横版","单面","双面"],
    "fr": ["Voir la fiche","Catalogue simple","Partager","Lien copié","Copier ce lien","Réglages d’impression","Source","Licence","Documents A4 gratuits à imprimer","Voir la galerie","PDF universel","Aperçu du PDF","Portrait","Paysage","Recto","Recto verso"],
    "es": ["Ver ficha","Catálogo sencillo","Compartir","Enlace copiado","Copia este enlace","Ajustes de impresión","Fuente","Licencia","Imprimibles A4 gratuitos","Ver la galería","PDF universal","Vista previa del PDF","Vertical","Horizontal","Una cara","Doble cara"],
    "sw": ["Maelezo ya kazi","Orodha rahisi","Shiriki","Kiungo kimenakiliwa","Nakili kiungo hiki","Mipangilio ya kuchapisha","Chanzo","Leseni","Vifaa vya bure vya kuchapisha vya A4","Tazama maktaba","PDF ya matumizi kwa wote","Muhtasari wa PDF","Wima","Mlalo","Upande mmoja","Pande mbili"],
    "pt": ["Ver detalhes","Catálogo simples","Compartilhar","Link copiado","Copie este link","Configurações de impressão","Fonte","Licença","Materiais A4 gratuitos para imprimir","Ver a galeria","PDF universal","Prévia do PDF","Retrato","Paisagem","Um lado","Frente e verso"],
    "ar": ["تفاصيل العمل","الفهرس المبسّط","مشاركة","تم نسخ الرابط","انسخ هذا الرابط","إعدادات الطباعة","المصدر","الترخيص","مواد مجانية للطباعة بحجم A4","تصفّح المعرض","ملف PDF عام","معاينة ملف PDF","عمودي","أفقي","وجه واحد","الوجهان"],
}
NAMES = {"en":"English","zh":"中文","fr":"Français","es":"Español","sw":"Kiswahili",
         "pt":"Português","ar":"العربية"}
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]{0,95}$", re.I)
RTL = {"ar", "fa", "he", "ur"}

def h(value):
    return escape(str(value), quote=True)

def asset(root, raw, suffix):
    if not isinstance(raw, str) or not raw.startswith("printables/") or not raw.endswith(suffix):
        return None
    path = Path(raw)
    if path.is_absolute() or ".." in path.parts or not (root/path).is_file():
        return None
    return quote(path.as_posix(), safe="/-._")

def translated(item, lang, locales):
    values = item.get("i18n", {}).get(lang) or item.get("localized", {}).get(lang) or {}
    legacy = locales["items"].get(lang, {}).get(item["id"], ())
    return tuple(values.get(key) or item.get(key+"_"+lang) or
                 (legacy[i] if i < len(legacy) else "")
                 for i, key in enumerate(("title","summary","instructions")))

def alt_links(links):
    return "".join(f'<link rel="alternate" hreflang="{h(lang)}" href="{h(ORIGIN+path)}">\n'
                   for lang,path in links.items())

def switcher(links, lang, up):
    switches = "".join(f'<a href="{up}{h(path)}" lang="{h(other)}" hreflang="{h(other)}">{h(NAMES[other])}</a>'
                       for other,path in links.items() if other != lang)
    return f'<nav class="discovery-switch">{switches}</nav>' if switches else ""

def document(lang, path, title, desc, body, links, up, image=None, structured=None):
    exact = ORIGIN + path
    direction = "rtl" if lang in RTL else "ltr"
    image_meta = f'<meta property="og:image" content="{h(ORIGIN+image)}">\n' if image else ""
    ld = ('<script type="application/ld+json">'+
          json.dumps(structured,ensure_ascii=False).replace("<",r"\u003c")+"</script>") if structured else ""
    script = f'<script src="{up}discovery-share.js" defer></script>' if structured else ""
    if structured:
        script += f'\n<script src="{up}a4-analytics.js?v=1" defer></script>'
    return f"""<!doctype html>
<html lang="{h(lang)}" dir="{direction}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)} · awesome-A4</title>
<meta name="description" content="{h(desc)}">
<link rel="canonical" href="{h(exact)}">
{alt_links(links)}<meta property="og:type" content="website">
<meta property="og:site_name" content="awesome-A4">
<meta property="og:title" content="{h(title)}">
<meta property="og:description" content="{h(desc)}">
<meta property="og:url" content="{h(exact)}">
{image_meta}{ld}
<link rel="stylesheet" href="{up}gallery.css">
<link rel="stylesheet" href="{up}discovery.css">
{script}
</head><body><main class="shell discovery-shell">
{body}
</main></body></html>
"""

def write_page(docs, lang, path, title, desc, body, links, up, **extra):
    file = docs/path/"index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(document(lang,path,title,desc,body,links,up,**extra),encoding="utf-8")

def build_discovery(root, catalog):
    docs = root/"docs"
    locale_source = (docs/"gallery-locales.js").read_text(encoding="utf-8")
    match = re.search(r"window\.A4_LOCALES\s*=\s*(\{.*\})\s*;",locale_source,re.S)
    if not match:
        raise ValueError("Gallery locale catalogue is not available")
    locales=json.loads(match[1])
    records={lang:[] for lang in WORDS}
    works={}
    urls=[ORIGIN]
    for item in catalog["items"]:
        slug=item["id"]
        if slug in HOLD or not SLUG.fullmatch(slug) or item.get("license") not in LICENSES:
            continue
        book={}
        for lang,words in WORDS.items():
            editions=item.get("editions",{})
            ed=editions.get(lang) or editions.get("universal")
            if not ed:
                continue
            universal=ed is editions.get("universal")
            title,summary,instructions=translated(item,lang,locales)
            pdf=asset(root,ed.get("pdf"),".pdf")
            if not all((title,summary,pdf)):
                continue
            image=asset(root,ed.get("preview"),".png")
            source=asset(root,item["path"]+"/sources.md",".md")
            book[lang]=dict(path=f"works/{slug}/{lang}/",title=title,desc=summary,
                            instructions=instructions,pdf=pdf,image=image,universal=universal,
                            size=f"{max(1, round((root / pdf).stat().st_size / 1024))} KiB",
                            source=REPO+"blob/main/"+source if source else REPO+"tree/main/"+quote(item["path"],safe="/-._"))
        paths={lang:v["path"] for lang,v in book.items()}
        for lang,v in book.items():
            records[lang].append(v)
        if paths:
            works[slug]=paths
            # Clear the generated slug (only paths owned by this generator).
            work_dir=docs/"works"/slug
            if work_dir.exists():
                shutil.rmtree(work_dir)
        for lang,v in book.items():
            w=WORDS[lang]; ui=locales["chrome"][lang]
            exact=ORIGIN+v["path"]; up="../../../"
            fact = ["A4 · 210 × 297 mm", f'{item["pages"]} {ui["page"] if item["pages"]==1 else ui["pages"]}']
            if item.get("orientation") in ("portrait","landscape"):
                fact.append(w[12] if item["orientation"]=="portrait" else w[13])
            if item.get("print_mode") in ("single-sided","double-sided"):
                fact.append(w[14] if item["print_mode"]=="single-sided" else w[15])
            if v["universal"]:
                fact.append(w[10])
            facts="".join(f"<li>{h(term)}</li>" for term in fact)
            text=(f'<section><h2>{h(w[5])}</h2><p>{h(v["instructions"])}</p></section>' if v["instructions"] else "")
            preview=(f'<figure class="discovery-preview"><img src="{up}{h(v["image"])}" alt="{h(w[11])}" loading="lazy" decoding="async"></figure>' if v["image"] else "")
            body=f"""<header class="discovery-bar"><a class="brand" href="{up}?lang={lang}">awesome-A4</a><a class="quiet" href="{up}browse/{lang}/">{h(w[1])}</a></header>
<article><h1>{h(v['title'])}</h1><p class="discovery-lead">{h(v['desc'])}</p><ul class="discovery-facts">{facts}</ul>
<div class="discovery-actions"><a class="primary" href="{up}{h(v['pdf'])}" download>{h(ui['download'])} · <bdi>{h(v['size'])}</bdi></a>
<button class="discovery-share" data-confirm="{h(w[3])}" type="button" hidden>{h(w[2])}</button></div>
<output id="share-status" role="status"></output>
<details class="discovery-copy"><summary>{h(w[4])}</summary><input readonly aria-label="{h(w[4])}" value="{h(exact)}"></details>
{preview}{text}
<p class="discovery-credits"><a href="{h(v['source'])}">{h(w[6])}</a> · <a rel="license" href="{h(LICENSES[item['license']])}">{h(w[7])}: <bdi>{h(item['license'])}</bdi></a></p>
</article>{switcher(paths,lang,up)}"""
            structured={"@context":"https://schema.org","@type":"CreativeWork","name":v["title"],
                        "description":v["desc"],"url":exact,"inLanguage":lang,
                        "isAccessibleForFree":True,"license":LICENSES[item["license"]],
                        "encoding":{"@type":"MediaObject","contentUrl":ORIGIN+v["pdf"],"encodingFormat":"application/pdf"}}
            write_page(docs,lang,v["path"],v["title"],v["desc"],body,paths,up,image=v["image"],structured=structured)
            urls.append(exact)
    dirs={lang:f"browse/{lang}/" for lang in WORDS if records[lang]}
    for lang,path in dirs.items():
        w=WORDS[lang]; ui=locales["chrome"][lang]; up="../../"; entries="".join(
            f'<li><a href="{up}{h(v["path"])}">{h(v["title"])}</a> · <a href="{up}{h(v["pdf"])}" download>{h(ui["download"])} · <bdi>{h(v["size"])}</bdi></a><p>{h(v["desc"])}</p></li>'
            for v in records[lang])
        body=f"""<header class="discovery-bar"><a class="brand" href="{up}?lang={lang}">awesome-A4</a><a class="quiet" href="{up}?lang={lang}">{h(w[9])}</a></header>
<h1>{h(w[8])}</h1><ul class="discovery-list">{entries}</ul>{switcher(dirs,lang,up)}"""
        write_page(docs,lang,path,w[8],locales["chrome"][lang]["intro"],body,dirs,up)
        urls.append(ORIGIN+path)
    manifest={"works":works,"directories":dirs,"strings":{lang:w[:2] for lang,w in WORDS.items()}}
    (docs/"discovery-data.js").write_text("window.A4_DISCOVERY = "+json.dumps(manifest,ensure_ascii=False)+";\n",encoding="utf-8")
    for lang in WORDS:
        pilot_path = f"community-print/{lang}/"
        if (docs / pilot_path / "index.html").is_file():
            urls.append(ORIGIN + pilot_path)
    ns="http://www.sitemaps.org/schemas/sitemap/0.9"; ET.register_namespace("",ns)
    tag=lambda s:"{"+ns+"}"+s
    xml=ET.Element(tag("urlset"))
    for url in sorted(set(urls)):
        ET.SubElement(ET.SubElement(xml,tag("url")),tag("loc")).text=url
    ET.ElementTree(xml).write(docs/"sitemap.xml",encoding="utf-8",xml_declaration=True)
    print(f"Discovery: {sum(map(len,works.values()))} work pages, {len(dirs)} directory pages.")
    return manifest


if __name__=="__main__":
    root=Path(__file__).resolve().parent.parent
    build_discovery(root,json.loads((root/"docs/catalog.json").read_text(encoding="utf-8")))
