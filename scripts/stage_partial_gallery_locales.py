"""Project reviewed legacy pilot PDFs into normal gallery shards without duplicating PDFs."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import tempfile

PARTIAL = {
    "zu": ("isiZulu", "Uhlu olulula", "Zama ukulayisha iqoqo futhi", "A4 · Usayizi wangempela · Ikhasi elilodwa"),
    "so": ("Af-Soomaali", "Liis fudud", "Mar kale isku day soo raridda kaydka", "A4 · Cabbirka dhabta ah · Hal bog"),
    "om": ("Afaan Oromoo", "Tarree salphaa", "Kuusaa irra deebi'ii fe'i", "A4 · Guddina dhugaa · Fuula tokko"),
    "ceb": ("Sinugbuanong Binisaya", "Yano nga talaan", "Sulayi pag-usab ang pag-abli sa koleksiyon", "A4 · Aktuwal nga gidak-on · Usa ka panid"),
    "id": ("Bahasa Indonesia", "Katalog sederhana", "Coba muat koleksi lagi", "A4 · Ukuran sebenarnya · Satu halaman"),
    "fil": ("Filipino", "Payak na talaan", "Subukang buksan muli ang koleksiyon", "A4 · Aktuwal na laki · Isang pahina"),
    "sn": ("chiShona", "Runyorwa rwakareruka", "Vhura dura zvakare", "A4 · Hukuru chaihwo · Peji rimwe"),
    "mg": ("Malagasy", "Lisitra tsotra", "Sokafy indray ny tahiry", "A4 · Tena habeny · Pejy iray"),
    "ml": ("മലയാളം", "ലളിത പട്ടിക", "ശേഖരം വീണ്ടും തുറക്കുക", "A4 · യഥാർഥ വലുപ്പം · ഒരു താൾ"),
    "or": ("ଓଡ଼ିଆ", "ସରଳ ତାଲିକା", "ସଂଗ୍ରହ ପୁଣି ଖୋଲନ୍ତୁ", "A4 · ପ୍ରକୃତ ଆକାର · ଗୋଟିଏ ପୃଷ୍ଠା"),
    "uk": ("Українська", "Текстовий каталог", "Завантажити добірку ще раз", "A4 · Фактичний розмір · Одна сторінка"),
    "vi": ("Tiếng Việt", "Danh mục ít tốn dữ liệu", "Tải lại bộ sưu tập", "A4 · Kích thước thật · Một trang"),
    "si": ("සිංහල", "අඩු දත්ත ලැයිස්තුව", "එකතුව නැවත පූරණය කරන්න", "A4 · සැබෑ ප්‍රමාණය · එක් පිටුවක්"),
    "km": ("ភាសាខ្មែរ", "បញ្ជីសន្សំទិន្នន័យ", "បើកបណ្ដុំឯកសារឡើងវិញ", "A4 · ទំហំពិត · មួយទំព័រ"),
    "th": ("ภาษาไทย", "รายการแบบประหยัดข้อมูล", "โหลดคลังสื่ออีกครั้ง", "A4 · ขนาดจริง · หน้าเดียว"),
 "ne": ("नेपाली", "सादा सूची", "सङ्ग्रह फेरि लोड गर्नुहोस्", "A4 · वास्तविक आकार · एक पाटो"),
 "ha": ("Hausa", "Jerin sauƙaƙe", "Sake loda kundin", "A4 · ainihin girma · gefe ɗaya"),
 "am": ("አማርኛ", "ቀላል ዝርዝር", "ስብስቡን ዳግም ጫን", "A4 · በእውነተኛው መጠን · አንድ ገጽ"),
 "bn": ("বাংলা", "সহজ তালিকা", "সংগ্রহটি আবার লোড করুন", "A4 · আসল মাপ · এক পিঠ"),
 "ur": ("اردو", "سادہ فہرست", "مجموعہ دوبارہ لوڈ کریں", "A4 · اصل سائز · ایک رخ"),
    "ta": ("தமிழ்", "எளிய பட்டியல்", "தொகுப்பை மீண்டும் ஏற்று", "A4 · உண்மை அளவு · ஒரு பக்கம்"),
    "te": ("తెలుగు", "సరళమైన జాబితా", "సేకరణను మళ్లీ లోడ్ చేయి", "A4 · అసలు పరిమాణం · ఒక వైపు"),
    "jv": ("Basa Jawa (Latin)", "Dhaptar prasaja", "Coba muat koleksi manèh", "A4 · ukuran asli · sisih siji"),
    "mr": ("मराठी", "साधी यादी", "संग्रह पुन्हा उघडा", "A4 · मूळ आकार · एक बाजू"),
    "gu": ("ગુજરાતી", "સરળ યાદી", "સંગ્રહ ફરી ખોલો", "A4 · મૂળ કદ · એક બાજુ"),
    "kn": ("ಕನ್ನಡ", "ಸರಳ ಪಟ್ಟಿ", "ಸಂಗ್ರಹ ಮತ್ತೆ ತೆರೆಯಿರಿ", "A4 · ಮೂಲ ಗಾತ್ರ · ಒಂದು ಬದಿ"),
    "as": ("অসমীয়া", "সৰল তালিকা", "তালিকাখন পুনৰ খোলক", "A4 · আচল জোখ · এপিঠি"),
    "mai": ("मैथिली", "सरल सूची", "संग्रह फेर खोलू", "A4 · असली आकार · एक दिस"),
    "hi": ("हिंदी", "साधारण सूची", "संग्रह फिर से लोड करें", "A4 · मूल आकार · एक तरफ़"),
}
SAFE_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
PDF_HREF = re.compile(r"assets/([a-z0-9-]+)\.pdf\Z")


class PilotIndex(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.current = None
        self.field = None
        self.rows = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        if tag == "article":
            if self.current is not None:
                raise ValueError("Nested pilot item")
            self.current = {"h2": "", "p": "", "id": None}
        if self.current is None:
            return
        if tag in ("h2", "p") and not self.current[tag]:
            self.field = tag
        if tag == "a":
            a = dict(attrs)
            m = PDF_HREF.fullmatch(a.get("href") or "")
            if "download" in a:
                if not m or self.current["id"]:
                    raise ValueError("Unexpected pilot PDF download link")
                self.current["id"] = m[1]

    def handle_data(self, text):
        if self.current is not None and self.field is not None:
            self.current[self.field] += text

    def handle_endtag(self, tag):
        if self.current is None:
            return
        if tag == self.field:
            self.field = None
        if tag == "article":
            a, self.current = self.current, None
            self.field = None
            if not a["id"]:
                raise ValueError("Pilot item lacks an actual download")
            for k in ("h2", "p"):
                a[k] = " ".join(a[k].split())
                if not a[k]:
                    raise ValueError("Pilot item lacks localized metadata")
            self.rows.append(a)


def pilot_items(site, locale):
    p = site / "language-pilots" / locale / "index.html"
    raw = p.read_text(encoding="utf-8")
    # Keep the requested script attached to the language. A Hindi fallback or
    # an unlabelled Tirhuta version must not count as this Devanagari edition.
    language_tag = {"mai": "mai-Deva", "or": "or-Orya", "ml": "ml-Mlym"}.get(locale, re.escape(locale) + r"(?:-Latn)?")
    if not re.search(rf'<html\b[^>]*\blang=["\']{language_tag}["\']', raw, re.I):
        raise ValueError(f"Wrong pilot landing language: {locale}")
    rows = PilotIndex(raw).rows
    ids = [a["id"] for a in rows]
    if not ids or len(set(ids)) != len(ids) or any(not SAFE_ID.fullmatch(i) for i in ids):
        raise ValueError(f"Invalid pilot identifiers: {locale}")
    return rows


def images(task):
    from PIL import Image
    from build_preview_pages import write_page
    pdf, out, pages = task
    out.mkdir(exist_ok=False, parents=True)
    with tempfile.TemporaryDirectory(prefix="a4-partial-gallery-") as temp:
        pre = Path(temp) / "p"
        subprocess.run(["pdftoppm", "-png", "-r", "150", str(pdf), str(pre)],
                       check=True, capture_output=True, timeout=35)
        files = sorted(Path(temp).glob("p-*.png"), key=lambda f: int(f.stem.rsplit("-", 1)[1]))
        if len(files) != pages:
            raise ValueError(f"PDF preview page mismatch: {pdf}")
        for n, f in enumerate(files, 1):
            write_page(f, out / f"page-{n:02}.webp")
        with Image.open(files[0]) as im:
            im.thumbnail((360, 440))
            rgb = im.convert("RGB")
            rgb.save(out / "thumb.webp", "WEBP", quality=82, method=4)


def project_partial(site, catalog, ui, locale):
    workmap = {x["id"]: x for x in catalog["items"]}
    tasks, rows, used_categories = [], [], set()
    for a in pilot_items(site, locale):
        slug = a["id"]; original = workmap.get(slug)
        if not original:
            raise ValueError(f"Pilot edition has no matching catalogue work: {slug}")
        pages = original["pages"]
        if not isinstance(pages, int) or not 1 <= pages <= 12:
            raise ValueError(f"Unsupported page count: {slug}")
        cat = original["category"]; used_categories.add(cat)
        pdf = f"language-pilots/{locale}/assets/{slug}.pdf"
        image_dir = f"language-gallery/{locale}/{slug}/"
        path = (site / pdf).resolve()
        if not path.is_relative_to(site) or not path.is_file() or path.stat().st_size <= 10:
            raise ValueError(f"Missing staged PDF: {pdf}")
        with path.open("rb") as b:
            if b.read(5) != b"%PDF-":
                raise ValueError(f"Not a real PDF: {pdf}")
        info = subprocess.check_output(["pdfinfo", str(path)], text=True, timeout=12)
        if not re.search(rf"^Pages:\s+{pages}\s*$", info, re.M):
            raise ValueError(f"Catalogue/page count mismatch: {pdf}")
        row = dict(id=slug, category=cat, pages=pages, orientation=original.get("orientation","portrait"),
                   lang=locale, title=a["h2"], summary=a["p"],
                   instructions=PARTIAL[locale][3] if pages==1 else "A4",
                   pdf=pdf, preview=image_dir+"thumb.webp",
                   preview_pages=[image_dir+f"page-{i:02}.webp" for i in range(1,pages+1)],
                   pdf_kb=round(path.stat().st_size/1024, 2))
        for k in ("created_at", "contributor_credit"):
            if k in original: row[k]=original[k]
        rows.append(row)
        tasks.append((path, site / image_dir, pages))
    cats = ui.get("categories", {}).get(locale, {})
    if not used_categories <= set(cats):
        raise ValueError(f"Untranslated category in {locale}: {used_categories-set(cats)}")
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(images,tasks))
    return dict(schema=1, locale=locale, universal=False,
                categories=[[c["id"], cats[c["id"]]] for c in catalog["categories"] if c["id"] in used_categories],
                items=rows)
