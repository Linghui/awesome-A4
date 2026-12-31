"""Build shareable, crawlable GitHub Pages routes from verified catalog entries."""
import json
import re
import shutil
from html import escape
from html.parser import HTMLParser
from page_tools import page_tools
from contributor_credits import load_public_credits
from contributor_recognition import WORDS as RECOGNITION
from build_contribute import write_ranking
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
READING_CIRCLE_LABEL = {
    "en": "Print a reading circle",
    "zh": "儿童共读：从一张纸开始",
    "fr": "Imprimer une activité de lecture en groupe",
    "es": "Imprimir una actividad de lectura en grupo",
    "sw": "Chapisha shughuli ya kusoma pamoja",
    "pt": "Imprima uma atividade de leitura em grupo",
    "ar": "اطبع نشاطًا للقراءة الجماعية",
}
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

def document(lang, path, title, desc, body, links, up, image=None, structured=None, recognition=False, directory_analytics=False):
    exact = ORIGIN + path
    direction = "rtl" if lang in RTL else "ltr"
    image_meta = f'<meta property="og:image" content="{h(ORIGIN+image)}">\n' if image else ""
    ld = ('<script type="application/ld+json">'+
          json.dumps(structured,ensure_ascii=False).replace("<",r"\u003c")+"</script>") if structured else ""
    script = f'<script src="{up}page-share.js" defer></script>'
    credit_styles = f'<link rel="stylesheet" href="{up}contributor-recognition.css">' if (structured or recognition) else ""
    index_policy = '<meta name="robots" content="noindex">' if recognition else ""
    if structured or directory_analytics:
        script += f'\n<script src="{up}a4-analytics.js?v=11" defer></script>'
    return f"""<!doctype html>
<html lang="{h(lang)}" dir="{direction}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{h(title)} · awesome-A4</title>
<meta name="description" content="{h(desc)}">
{index_policy}
<link rel="canonical" href="{h(exact)}">
{alt_links(links)}<meta property="og:type" content="website">
<meta property="og:site_name" content="awesome-A4">
<meta property="og:title" content="{h(title)}">
<meta property="og:description" content="{h(desc)}">
<meta property="og:url" content="{h(exact)}">
{image_meta}{ld}
<link rel="stylesheet" href="{up}gallery.css">
<link rel="stylesheet" href="{up}discovery.css">
<link rel="stylesheet" href="{up}page-tools.css">
{credit_styles}
{script}
</head><body><main class="shell discovery-shell">
{body}
</main></body></html>
"""

def write_page(docs, lang, path, title, desc, body, links, up, **extra):
    file = docs/path/"index.html"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(document(lang,path,title,desc,body,links,up,**extra),encoding="utf-8")

class _PilotLinks(HTMLParser):
    """Read only explicit public links and indexability signals."""
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.lang = ""
        self.canonicals = []
        self.links = []
        self.noindex = False
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "html":
            self.lang = attrs.get("lang") or ""
        elif tag == "a":
            self.links.append(attrs.get("href") or "")
        elif tag == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
            self.canonicals.append(attrs.get("href") or "")
        elif tag == "meta" and (attrs.get("name") or "").lower() in ("robots", "googlebot"):
            directives = re.split(r"[\s,]+", (attrs.get("content") or "").lower())
            self.noindex |= "noindex" in directives or "none" in directives


def pilot_sitemap_urls(docs):
    # The homepage link is the publication signal, not the presence of a folder.
    # Partial language catalogues are not full translated browse/ pages.
    candidates = _PilotLinks((docs / "index.html").read_text(encoding="utf-8")).links
    result = []
    for route in sorted(set(candidates)):
        match = re.fullmatch(r"language-pilots/([a-z]{2,3})/", route)
        if not match:
            continue
        path = docs / route
        index = path / "index.html"
        if not index.is_file():
            continue
        page = _PilotLinks(index.read_text(encoding="utf-8"))
        if (page.noindex or page.lang.split("-")[0] != match[1] or
                page.canonicals != [ORIGIN + route]):
            continue
        pdfs = [href for href in page.links if href.lower().endswith(".pdf")]
        if not pdfs or any(not re.fullmatch(r"assets/[a-z0-9][a-z0-9-]{0,95}\.pdf", href)
                           for href in pdfs):
            continue
        valid = True
        for href in set(pdfs):
            asset = path / href
            if not asset.is_file():
                valid = False
                break
            with asset.open("rb") as stream:
                if stream.read(5) != b"%PDF-":
                    valid = False
                    break
        if valid:
            result.append(ORIGIN + route)
    return result


def build_discovery(root, catalog):
    docs = root/"docs"
    locale_source = (docs/"gallery-locales.js").read_text(encoding="utf-8")
    match = re.search(r"window\.A4_LOCALES\s*=\s*(\{.*\})\s*;",locale_source,re.S)
    if not match:
        raise ValueError("Gallery locale catalogue is not available")
    locales=json.loads(match[1])
    public_credits=load_public_credits(root)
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
            tools = page_tools(paths,lang,up,exact,v["title"])
            display_name=public_credits.get(slug)
            credit=(f'<p class="work-contributor"><span>{h(RECOGNITION[lang][0])}</span> '
                    f'<bdi dir="auto">{h(display_name)}</bdi></p>') if display_name else ""
            body=f"""<header class="discovery-bar"><a class="brand" href="{up}?lang={lang}">awesome-A4</a><a class="quiet" href="{up}browse/{lang}/">{h(w[1])}</a>{tools}</header>
<article><h1>{h(v['title'])}</h1>{credit}<p class="discovery-lead">{h(v['desc'])}</p><ul class="discovery-facts">{facts}</ul>
<div class="discovery-actions"><a class="primary" href="{up}{h(v['pdf'])}" download>{h(ui['download'])} · <bdi>{h(v['size'])}</bdi></a>
</div>
<details class="discovery-copy"><summary>{h(w[4])}</summary><input readonly aria-label="{h(w[4])}" value="{h(exact)}"></details>
{preview}{text}
<p class="discovery-credits"><a href="{h(v['source'])}">{h(w[6])}</a> · <a rel="license" href="{h(LICENSES[item['license']])}">{h(w[7])}: <bdi>{h(item['license'])}</bdi></a></p>
</article>"""
            structured={"@context":"https://schema.org","@type":"CreativeWork","name":v["title"],
                        "description":v["desc"],"url":exact,"inLanguage":lang,
                        "isAccessibleForFree":True,"license":LICENSES[item["license"]],
                        "encoding":{"@type":"MediaObject","contentUrl":ORIGIN+v["pdf"],"encodingFormat":"application/pdf"}}
            write_page(docs,lang,v["path"],v["title"],v["desc"],body,paths,up,image=v["image"],structured=structured)
            urls.append(exact)
    reading_circle = {
        lang: f"reading-circle/{lang}/"
        for lang in WORDS
        if (docs / "reading-circle" / lang / "index.html").is_file()
    }
    urls.extend(ORIGIN + path for path in reading_circle.values())
    dirs={lang:f"browse/{lang}/" for lang in WORDS if records[lang]}
    for lang,path in dirs.items():
        w=WORDS[lang]; ui=locales["chrome"][lang]; up="../../"; entries="".join(
            f'<li><a href="{up}{h(v["path"])}">{h(v["title"])}</a> · <a href="{up}{h(v["pdf"])}" download>{h(ui["download"])} · <bdi>{h(v["size"])}</bdi></a><p>{h(v["desc"])}</p></li>'
            for v in records[lang])
        tools = page_tools(dirs,lang,up,ORIGIN+path,w[8])
        reading_link = (
            f'<p><a href="{up}{h(reading_circle[lang])}">{h(READING_CIRCLE_LABEL[lang])}</a></p>'
            if lang in reading_circle else ""
        )
        body=f"""<header class="discovery-bar"><a class="brand" href="{up}?lang={lang}">awesome-A4</a><a class="quiet" href="{up}?lang={lang}">{h(w[9])}</a>{tools}</header>
<h1>{h(w[8])}</h1>{reading_link}<ul class="discovery-list">{entries}</ul>"""
        write_page(docs,lang,path,w[8],locales["chrome"][lang]["intro"],body,dirs,up, directory_analytics=True)
        urls.append(ORIGIN+path)
    rankings={lang:f"recognition/{lang}/" for lang in RECOGNITION}
    for lang in rankings:
        write_ranking(docs, lang)
    manifest={"works":works,"directories":dirs,"strings":{lang:w[:2] for lang,w in WORDS.items()},
              "recognition":{lang:{"path":path,"label":RECOGNITION[lang][1],"byline":RECOGNITION[lang][0]}
                             for lang,path in rankings.items()}}
    (docs/"discovery-data.js").write_text("window.A4_DISCOVERY = "+json.dumps(manifest,ensure_ascii=False)+";\n",encoding="utf-8")
    for lang in WORDS:
        pilot_path = f"community-print/{lang}/"
        if (docs / pilot_path / "index.html").is_file():
            urls.append(ORIGIN + pilot_path)
    for lang in WORDS:
        path = f"contribute/{lang}/"
        if (docs / path / "index.html").is_file():
            urls.append(ORIGIN + path)
    urls.extend(pilot_sitemap_urls(docs))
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
