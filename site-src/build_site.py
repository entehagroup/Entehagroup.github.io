# -*- coding: utf-8 -*-
"""سازنده‌ی سایت انتها: همه‌ی صفحه‌ها (انگلیسی در ریشه، فارسی در /fa/) را از content_site.py می‌سازد.
اجرا از ریشه‌ی ریپازیتوری:  python3 site-src/build_site.py
خروجی‌ها در ریشه‌ی ریپازیتوری نوشته می‌شوند؛ HTMLهای خروجی را دستی ویرایش نکنید.
"""
from urllib.parse import quote
import datetime, html, json, os, re, shutil, sys

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
from navigation import menu
# Initialise the menu before the hero can paint, even if the main bundle is delayed.
with open(os.path.join(SRC, "navigation.js"), encoding="utf-8") as nav_file:
    NAV_SCRIPT = nav_file.read()
from catalog import PRIMARY, VISIBLE, EQUIPMENT, ROBOTS, LABELS
DESKTOP_MACHINES = ("dual-purpose-cnc", "cable-drawing-robot")
from arabic import FEATURES_AR, WORK_AR, PROJECTS_AR, SERVICES_AR, FILMS
from content_site import *  # noqa

TODAY = datetime.date.today()
LANGS = ("en", "fa")
OTHER = {"en": "fa", "fa": "en"}
PROJ = {p["slug"]: p for p in PROJECTS}
SVC = {s["slug"]: s for s in SERVICES}
ARROW = {"fa": "←", "en": "→"}
ORG_ID = BASE + "/#org"
SITE_ID = BASE + "/#website"


def esc(s): return html.escape(str(s), quote=True)

def project_aparat(v, lang, nodes=None):
    title, caption = v[lang]
    embed = "https://www.aparat.com/video/video/embed/videohash/" + v["aparat"] + "/vt/frame"
    link = "https://www.aparat.com/v/" + v["aparat"]
    label = {"fa":"تماشا در آپارات", "en":"Watch on Aparat", "ar":"المشاهدة على آپارات"}[lang]
    if nodes is not None:
        nodes.append({"@type":"VideoObject", "name":title, "description":caption,
                      "thumbnailUrl":absu("/"+v["poster"]), "embedUrl":embed,
                      "url":link, "uploadDate":v["date"], "duration":v["duration"]})
    return f"""<section id="videos" class="block" style="scroll-margin-top:90px">
      <div class="wrap" style="max-width:880px"><h2>{esc(title)}</h2>
      <iframe title="{esc(title)}" src="{embed}" srcdoc="{video_cover(v,embed,lang)}"
        style="display:block;width:100%;aspect-ratio:16/9;border:0;border-radius:16px;margin:20px 0"
        loading="lazy" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>
      <p>{esc(caption)}</p><a class="more-link" href="{link}" target="_blank" rel="noopener">{label} ↗</a>
      </div></section>"""


def video_cover(m, embed, lang):
    label = {"fa":"پخش ویدیو", "en":"Play video", "ar":"تشغيل الفيديو"}[lang]
    doc = (f'<!doctype html><html lang="{lang}"><style>body{{margin:0}}'
           'img{width:100%;height:100%;object-fit:contain;background:#111}'
           'a{position:absolute;inset:0}a:focus-visible{outline:3px solid orange;outline-offset:-4px}'
           'span{position:absolute;bottom:6%;left:4%;color:white;background:#111c;'
           'border-radius:50%;width:clamp(36px,9vw,68px);aspect-ratio:1;display:grid;'
           'place-items:center;font-size:clamp(18px,4vw,32px)}a:hover span{background:#ad511c}</style>'
           f'<a href="{esc(embed)}?autoplay=true" aria-label="{label}">'
           f'<img src="/{esc(m["poster"])}" alt=""><span>▶</span></a></html>')
    return esc(doc)

def plain(s): return html.unescape(re.sub(r"<[^>]+>", "", str(s)))
def fa_num(s): return str(s).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
def jalali_year(d): return d.year - 621 if (d.month, d.day) >= (3, 21) else d.year - 622


# ---------------------------------------------------------------- آدرس‌ها
def url(page, L, slug=None):
    pre = "" if L == "en" else "/" + L
    if page == "index": return pre + "/"
    if page == "project": return f"{pre}/projects/{slug}.html"
    return f"{pre}/{page}.html"   # services, projects, about، و slug صفحه‌های خدمات


def absu(path): return BASE + path


def out_path(path):
    p = path.lstrip("/")
    if p == "" or p.endswith("/"): p += "index.html"
    return os.path.join(ROOT, p)


def thumb(src): return re.sub(r"\.(\w+)$", r"-t.\1", src)


# ---------------------------------------------------------------- آیکون‌ها
def svg(paths, w=24):
    return (f'<svg viewBox="0 0 24 24" width="{w}" height="{w}" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


ICON = {
 "medal": '<circle cx="12" cy="8" r="6"/><path d="M8.2 13.5L7 22l5-3 5 3-1.2-8.5"/>',
 "trophy": '<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4z"/><path d="M17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/>',
 "star": '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 17.3 6.4 20.2l1.1-6.2L3 9.6l6.2-.9z"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "email": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M2 7l10 6 10-6"/>',
 "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5v.01"/>',
 "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
}


# ---------------------------------------------------------------- داده‌ی ساخت‌یافته (JSON-LD)
def person_node(k, L):
    p = PEOPLE[k]
    return {"@type": "Person", "@id": BASE + "/#" + {"h": "hassan", "a": "alireza", "m": "mostafa"}[k],
            "name": p["name"]["en"], "alternateName": p["name"]["fa"], "jobTitle": plain(p["role"][L]),
            "description": plain(p["bio"][L]), "image": BASE + "/" + p["por"], "sameAs": [p["linkedin"]],
            "award": [plain(h[L][0]) for h in HONORS if k in h["who"]],
            "worksFor": {"@id": ORG_ID}}


def org_full(L):
    return {
        "@type": "Organization", "@id": ORG_ID, "name": NAME["en"], "alternateName": ALT_NAMES,
        "description": HOME[L]["desc"], "disambiguatingDescription": DISAMBIG[L],
        "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/logo.png", "width": 512, "height": 512},
        "image": BASE + "/og-image.jpg", "email": "mailto:" + EMAIL, "telephone": PHONE,
        "address": [{"@type": "PostalAddress", "addressLocality": "Tehran", "addressCountry": "IR"},
                    {"@type": "PostalAddress", "addressLocality": "Isfahan", "addressCountry": "IR"}],
        "areaServed": {"@type": "Country", "name": "Iran"},
        "contactPoint": {"@type": "ContactPoint", "telephone": PHONE, "email": EMAIL, "contactType": "sales",
                         "areaServed": "IR", "availableLanguage": ["fa", "en"]},
        "sameAs": [INSTAGRAM],
        "knowsAbout": ["Build-to-print fabrication", "Mechanical assembly", "ساخت و مونتاژ مکانیکی طبق نقشه",
                       "Special-purpose machine design", "Industrial robots", "Test rigs", "Mechanism design", "Finite element analysis",
                       "PLC programming", "HMI design", "Motion control", "Production line automation", "CNC machining", "Laser cutting",
                       "Welded structures", "Plastic injection moulds", "Reverse engineering", "3D printing", "Medical robotics",
                       "طراحی و ساخت دستگاه خاص‌منظوره", "ربات صنعتی", "اتوماسیون خط تولید", "ساخت قطعات صنعتی"],
        "member": [person_node(k, L) for k in ("h", "a", "m")],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": UI[L]["nav"][0][1], "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": absu(url(s["slug"], L)) + "#service",
                                               "name": plain(s[L]["h1"]), "url": absu(url(s["slug"], L))}} for s in SERVICES]},
    }


def org_ref(): return {"@type": "Organization", "@id": ORG_ID, "name": NAME["en"], "url": BASE + "/"}


def website_node():
    return {"@type": "WebSite", "@id": SITE_ID, "url": BASE + "/", "name": NAME["en"], "alternateName": NAME["fa"],
            "inLanguage": ["en", "fa", "ar"], "publisher": {"@id": ORG_ID}}


def webpage(L, path, name, desc, kind="WebPage", **kw):
    n = {"@type": kind, "@id": absu(path) + "#page", "url": absu(path), "name": name, "description": desc, "inLanguage": L,
         "isPartOf": {"@id": SITE_ID}, "breadcrumb": {"@id": absu(path) + "#bc"}}
    n.update(kw)
    return n


def breadcrumbs(path, items):
    return {"@type": "BreadcrumbList", "@id": absu(path) + "#bc", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": plain(n), "item": absu(p)} for i, (n, p) in enumerate(items)]}


def clip_ld(c, L):
    return {"@type": "VideoObject", "@id": BASE + "/#clip-" + c["slug"], "name": c[L]["title"], "description": c[L]["desc"],
            "thumbnailUrl": BASE + "/" + c["poster"], "contentUrl": BASE + "/" + c["video"], "uploadDate": c["date"],
            "duration": c.get("duration", ""), "inLanguage": "fa", "publisher": {"@id": ORG_ID}}


def ld_script(nodes):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False) + "</script>"


# ---------------------------------------------------------------- اسکلت صفحه
def ga():
    if not GA_ID: return ""
    return f"""
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA_ID}', {{allow_google_signals: false, allow_ad_personalization_signals: false}});
</script>"""


def head(L, title, desc, path, alt_path, nodes, og_img="/og-image.jpg", og_type="website", extra="", robots="index, follow, max-image-preview:large"):
    en_p = re.sub(r"^/(fa|ar)/", "/", path)
    fa_p = "/fa" + en_p
    ar_link = '' if path == "/404.html" else f'<link rel="alternate" hreflang="ar" href="{BASE}/ar{en_p}">'
    locales = {"ar":"ar_IQ", "fa":"fa_IR", "en":"en_US"}
    alternates = "\n".join(f'<meta property="og:locale:alternate" content="{code}">' for lang,code in locales.items() if lang != L)
    v = TODAY.strftime("%Y%m%d")
    return f"""<!DOCTYPE html>
<html lang="{L}" dir="{'ltr' if L == 'en' else 'rtl'}">
<head>
<meta charset="UTF-8">{ga()}
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="{esc(NAME[L])}">
<meta name="robots" content="{robots}">{extra}
<link rel="canonical" href="{absu(path)}">
<link rel="alternate" hreflang="en" href="{absu(en_p)}">
<link rel="alternate" hreflang="fa" href="{absu(fa_p)}">
{ar_link}
<link rel="alternate" hreflang="x-default" href="{absu(en_p)}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#16191D">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{esc(NAME[L])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{absu(path)}">
<meta property="og:locale" content="{locales[L]}">
{alternates}
<meta property="og:image" content="{BASE}{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}{og_img}">
{ld_script(nodes)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={v}-nav2">
</head>
<body>
"""


def mobile_dock(L, active):
    items = [
        ("services", ("خدمات", "Services", "الخدمات"),
         '<path d="M21 6.5 17 10l-3-3 3.5-4A6 6 0 0 0 10 10.5l-7 7a2.5 2.5 0 0 0 3.5 3.5l7-7A6 6 0 0 0 21 6.5Z"/>'),
        ("projects", ("پروژه‌ها", "Projects", "المشاريع"),
         '<rect x="2" y="7" width="20" height="14" rx="3"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M2 12q10 4 20 0M12 13v3"/>'),
        ("products", ("محصولات", "Products", "المنتجات"),
         '<path d="m12 2 9 5v10l-9 5-9-5V7zM3 7l9 5 9-5M12 12v10M7.5 4.5l9 5"/>'),
        ("media", ("رسانه", "Media", "الإعلام"),
         '<rect x="2" y="6" width="20" height="14" rx="3"/><path d="m8 2 4 4 4-4M7 20v2m10-2v2"/><path fill="currentColor" stroke="none" d="M10 9.5v7l6-3.5Z"/>'),
        ("guide", ("راهنما", "Guide", "الدليل"),
         '<path d="M12 6Q8 3 2 4v15q6-1 10 2 4-3 10-2V4q-6-1-10 2v15M6 9l2 .5M16 9.5l2-.5"/>'),
    ]
    i = ("fa", "en", "ar").index(L)
    label = ("دسترسی سریع", "Quick links", "روابط سريعة")[i]
    links = []
    for key, names, icon in items:
        state = ' aria-current="location"' if key == active else ""
        links.append(f'<a href="{url(key,L)}"{state}><span>{svg(icon,22)}</span>{names[i]}</a>')
    return f'<div role="navigation" aria-label="{label}" class="mobile-dock">{"".join(links)}</div>'


def nav(L, active, alt_path):
    u = UI[L]
    en_path = re.sub(r"^/(ar|fa)/", "/", alt_path)
    langs = "".join(f'<a class="lang" href="{prefix}{en_path}" hreflang="{lang}" lang="{lang}">{label}</a>'
                    for lang, prefix, label in [("ar","/ar","العربية"),("fa","/fa","فارسی"),("en","","EN")] if lang != L)
    return f"""<nav><div class="wrap">
  <a href="{url("index", L)}" class="brand"><img class="mk" src="/logo-96.webp" width="34" height="34" alt="{esc(u["logo_alt"])}">{NAME[L]}</a>
  {menu(L,active)}
  <div class="tools">
    {langs}
    <a href="tel:{PHONE}" class="nav-phone" aria-label="{u["call"]}">{svg(ICON["phone"], 17)}</a>
  </div>
</div></nav>
<script>{NAV_SCRIPT}</script>
{mobile_dock(L, active)}
<main>
"""


def quote_email(L, source):
    if L == "fa":
        subject = "درخواست برآورد قیمت پروژه"
        fields = ["شرح کار", "تعداد", "جنس و مشخصات فنی", "محل و موعد تحویل", "معیار پذیرش", "نام و تلفن"]
        label = "ارسال نقشه و مشخصات با ایمیل"
    else:
        subject = "Project quotation request"
        fields = ["Scope", "Quantity", "Materials and specifications", "Delivery location and date", "Acceptance criteria", "Name and phone"]
        label = "Email drawings and specifications"
    if source in (url(SUBCONTRACT, L), url("parts-manufacturing", L)):
        fields = (["نام شرکت و تلفن", "محدوده‌ی کار و اقلام تأمینی کارفرما", "وضعیت نقشه‌ها", "تعداد نمونه و تیراژ هر سری", "آزمون و معیار پذیرش", "شهر و موعد تحویل"] if L == "fa" else
                  ["Company and phone", "Scope and customer-supplied items", "Drawing status", "Prototype and batch quantities", "Tests and acceptance criteria", "Delivery city and deadline"])
    if L == "ar":
        subject = "طلب عرض سعر"
        fields = ["الشركة ورقم الهاتف", "وصف المشروع", "المادة والكمية", "مدينة التسليم والموعد", "شروط الاستلام"]
        label = "إرسال المخططات بالبريد الإلكتروني"
    body = "\r\n".join(field + ": " for field in fields) + "\r\n\r\n" + absu(source)
    return f'<a class="btn btn-gold" href="mailto:{EMAIL}?subject={quote(subject)}&amp;body={quote(body)}">{label}</a>'


def package_form(L):
    labels = (["نام شرکت", "تلفن تماس", "تعداد نمونه و تیراژ هر سری", "شهر و موعد تحویل"] if L == "fa" else
              ["Company", "Phone", "Prototype and batch quantities", "Delivery city and deadline"])
    if L == "ar":
        labels = ["اسم الشركة", "رقم الهاتف", "الكمية المطلوبة", "مدينة التسليم والموعد"]
    fields = [f'<input type="{kind}" name="{key}" aria-label="{label}" placeholder="{label}">'
              for (key, kind), label in zip([("company", "text"), ("phone", "tel"), ("quantity", "text"), ("delivery", "text")], labels)]
    assembly, drawings = {
        "fa": ("نوع قطعه یا مجموعه", "وضعیت نقشه (آماده، اولیه یا بدون نقشه)"),
        "ar": ("نوع القطعة أو المجموعة", "حالة المخططات (جاهزة، أولية أو غير متوفرة)"),
        "en": ("Part or assembly type", "Drawings (ready, draft or none)"),
    }[L]
    fields += [f'<input type="text" name="{key}" aria-label="{label}" placeholder="{label}">'
               for key, label in (("assembly",assembly), ("drawings",drawings))]
    return "".join('<div class="cf-row">' + "".join(fields[i:i+2]) + '</div>' for i in range(0,len(fields),2))


def work_samples(L):
    d = {"work":"نماذج من أعمال التصنيع والتجميع","caption":"أعمال الفريق والورش المتعاونة"} if L == "ar" else PACKAGE[L]
    cards = []
    for stem, fa, en in WORK_SAMPLES:
        if stem in ("work-frame-welding","flange-pt"):
            continue
        title, text = WORK_AR[stem] if L == "ar" else fa if L == "fa" else en
        cards.append(f"""<article class="sv-pj">
          <button type="button" style="border:0;padding:0;cursor:zoom-in" data-full="/{stem}.webp" data-alt="{title}">
            <img src="/{stem}.webp" loading="lazy" alt="{title}"></button>
          <div><h3>{title}</h3><p>{text}</p></div></article>""")
    return f"""<section class="block alt svp" id="workshop"><div class="wrap">
      <h2 class="sv-h">{d["work"]}</h2><p style="margin-bottom:20px">{d["caption"]}</p>
      <div class="sv-what" data-lb>{"".join(cards)}</div></div></section>"""


def rfq_guide(source):
    if source == SUBCONTRACT:
        heading = "کدام بخش پروژه را به پیمانکار فرعی بسپاریم؟"
        text = "مثلاً اگر تیم برق شما موتور و حسگر را تأمین می‌کند، مدل و ابعاد نصب آن‌ها را بفرستید. در استعلام بنویسید ساخت شاسی، نصب موتور و آزمون حرکت بر عهده‌ی چه کسی است. اگر آزمون به کنترلر شما نیاز دارد، محل آزمون و زمان دسترسی به آن را هم مشخص کنید."
    else:
        heading = "برای برآورد قیمت ساخت طبق نقشه چه بفرستیم؟"
        text = "برای هر قطعه، شماره و ویرایش نقشه، جنس و تعداد را بنویسید. مثلاً اگر هر دستگاه دو فلنج دارد و پنج دستگاه می‌خواهید، تعداد را در فهرست قطعات دو و تعداد مجموعه‌ها را پنج وارد کنید. اگر آزمون نشتی لازم است، سیال، فشار، مدت آزمون و حد مجاز نشتی را در برگه‌ی کنترل و تحویل بیاورید."
    return f"""<section id="rfq" class="block alt svp" style="scroll-margin-top:90px"><div class="wrap">
      <h2 class="sv-h">{heading}</h2><p>{text}</p>
      <p>برای سفارش چندقطعه‌ای می‌توانید فایل اکسل را تکمیل کنید و همراه نقشه‌ها به <a dir="ltr" href="mailto:{EMAIL}">{EMAIL}</a> بفرستید. اگر فهرست قطعات خودتان را دارید، همان کافی است.</p>
      <div class="btns"><a class="btn btn-gold" download href="/downloads/Enteha-RFQ-fa.xlsx">دانلود فرم استعلام ساخت (Excel)</a>
      <a class="more-link" href="#contact">درخواست برآورد آنلاین ←</a></div>
    </div></section>"""


def build_package(L):
    d = PACKAGE[L]
    path, alt = url(SUBCONTRACT, L), url(SUBCONTRACT, OTHER[L])
    crumbs = [(UI[L]["home"], url("index", L)), (SERVICES_PAGE[L]["kk"], url("services", L)), (d["nav"], path)]
    service = {"@type": "Service", "@id": absu(path) + "#service", "name": d["h1"],
               "url": absu(path), "provider": {"@id": ORG_ID}, "description": d["lead"],
               "areaServed": {"@type": "Country", "name": "Iran"},
               "image": [BASE + "/" + row[0] + ".webp" for row in WORK_SAMPLES]}
    nodes = [org_ref(), breadcrumbs(path, crumbs), service,
             webpage(L, path, d["title"], d["desc"], mainEntity={"@id": service["@id"]})]
    actions = f'<div class="btns">{quote_email(L, path)}<a class="btn btn-ghost" href="#contact">{UI[L]["start"]}</a></div>'
    if L == "fa":
        actions = actions.replace("</div>", '<a class="btn btn-ghost" href="#rfq">راهنمای واگذاری و فرم اکسل</a></div>')
    body = page_hero(L, SERVICES_PAGE[L]["kk"], d["h1"], [d["lead"]], crumbs=crumbs[:2]+[(d["nav"], None)], btns=actions, visual=SUBCONTRACT)
    def items(rows):
        return "".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t, p in rows)
    body += f"""
<div class="svp">
<section class="block"><div class="wrap"><h2 class="sv-h">{d["who"]}</h2>
  <ul class="sv-what">{items(d["cases"])}</ul></div></section>
<section class="block alt"><div class="wrap"><h2 class="sv-h">{d["example"]}</h2>
  <p>{d["story"]}</p>
  </div></section>
{rfq_guide(SUBCONTRACT) if L == "fa" else ""}
<section class="block"><div class="wrap"><h2 class="sv-h">{d["steps_h"]}</h2>
  <ol class="sv-steps">{items(d["steps"])}</ol>
  {more(L, url("parts-manufacturing", L), SVC["parts-manufacturing"][L]["h1"])}</div></section>
</div><div class="wrap case-wrap">{card_grid(L,PRIMARY,"subcontracting")}</div>{work_samples(L)}"""
    write(path, head(L, d["title"], d["desc"], path, alt, nodes) + nav(L, "services", alt)
          + body + contact_section(L, path, d["brief"]) + footer(L))


def contact_section(L, source, brief=""):
    c = CONTACT[L]
    ext = ' target="_blank" rel="noopener"'
    brief_html = f"\n  <p>{esc(brief)}</p>" if brief else ""
    fields = package_form(L) if L == "ar" or source in (url(SUBCONTRACT, L), url("parts-manufacturing", L), url("custom-machines", L)) else ""
    return f"""<section class="block contact" id="contact"><div class="wrap">
  <h2 class="reveal">{c["h"]}</h2>
  <p class="reveal">{c["p"]}</p>{brief_html}
  <p>{quote_email(L, source)}<br><span dir="ltr">{EMAIL}</span><br>
    {"أرفق الملفات برسالة البريد الإلكتروني. النموذج أدناه للنص فقط." if L == "ar" else "فایل‌ها را در برنامه‌ی ایمیل پیوست کنید. فرم زیر برای پیام متنی است." if L == "fa" else "Attach files in your email app. Use the form below for text only."}</p>
  <form class="cform reveal" id="contactForm" action="{FORMSPREE}" method="POST">
    <input type="hidden" name="_subject" value="Enteha Group website — new message">
    <input type="hidden" name="source" value="{absu(source)}">
    <div class="cf-row">
      <input type="text" name="name" placeholder="{c["name"]}" aria-label="{c["name"]}" required>
      <input type="email" name="email" placeholder="{c["email"]}" aria-label="{c["email"]}" required>
    </div>
    {fields}<textarea name="message" rows="4" placeholder="{c["msg"]}" aria-label="{c["msg"]}" required></textarea>
    <button type="submit" class="cf-btn">{c["send"]}</button>
    <div class="cf-status" id="cfStatus" role="status" aria-live="polite"></div>
  </form>
  <p class="c-other reveal">{c["other"]}</p>
  <div class="c-links reveal">
    <a href="mailto:{EMAIL}">{svg(ICON["email"], 18)}<span>{EMAIL}</span></a>
    <a href="tel:{PHONE}">{svg(ICON["phone"], 18)}<span>{PHONE_TXT[L]}</span></a>
    <a href="{INSTAGRAM}"{ext} data-contact="instagram">{svg(ICON["instagram"], 18)}<span>{INSTAGRAM_HANDLE}</span></a>
  </div>
</div></section>
"""


def footer(L):
    u = UI[L]
    yr = fa_num(jalali_year(TODAY)) if L == "fa" else str(TODAY.year)
    links = "".join(f'<a href="{url(p, L)}">{t}</a>' for p, t in u["nav"])
    links += "".join(f'<a href="{url(k,L)}">{LABELS[L][k]}</a>' for k in ("products","guide"))
    links += "".join(f'<a href="{url(s["slug"], L)}" data-service="{s["slug"]}" data-place="footer">{s[L]["nav"]}</a>' for s in SERVICES)
    return f"""</main>
<footer>
  <div class="f-links">{links}</div>
  © {yr} {NAME[L]} — {u["rights"]}
</footer>
<a href="tel:{PHONE}" class="fab-phone" aria-label="{u["call"]}">{svg(ICON["phone"], 23)}</a>
<script src="/assets/site.js?v={TODAY.strftime('%Y%m%d')}-nav2" defer></script>
</body>
</html>
"""


def hero_art(key):
    if key == "about":
        portraits = "".join(f'<img src="/{PEOPLE[k]["por"]}" width="420" height="420" alt="">' for k in ("h","a","m"))
        return f'<div class="trio">{portraits}</div>'
    if key in ("projects","products"):
        return ('<div class="hero-scenes">' + "".join(f'<img src="/{pic}.webp" alt="">' for pic in
                (("p-seal-3", "p-frame-st37", "p-platform-m") if key=="projects" else ("knee-motion","dmd-motion","sorter-clean"))) + '</div>')
    src = f"assets/{key}.webp" if key in SVC else {
        SUBCONTRACT: "work-frame-welding.webp", "guide": "assets/parts-manufacturing.webp", "services": "cover.webp", "index": "cover.webp"
    }[key]
    return f'<img class="hero-art" src="/{src}" fetchpriority="high" alt="">'


def page_hero(L, kk, h1, leads=(), crumbs=None, meta=None, btns="", visual="", gallery=""):
    c = ""
    if crumbs:
        c = '<div class="crumbs">' + '<span class="sep">/</span>'.join(
            f'<a href="{p}">{n}</a>' if p else f'<span aria-current="page">{n}</span>' for n, p in crumbs) + "</div>"
    m = ('<div class="ph-meta">' + "".join(meta) + "</div>") if meta else ""
    ls = "".join(f'<p class="lead">{x}</p>' for x in leads)
    art = gallery or (hero_art(visual) if visual else "")
    if art:
        return f"""<header class="page-hero illustrated"><div class="wrap">
          <div class="hero-heading">{c}<div class="kk">{kk}</div><h1>{h1}</h1></div>
          <div class="hero-visual">{art}</div>
          <div class="hero-details">{ls}{m}{btns}</div>
        </div></header>"""
    return f'<header class="page-hero"><div class="wrap">{c}<div class="kk">{kk}</div><h1>{h1}</h1>{ls}{m}{btns}</div></header>'


def head_block(kk, h, p=""):
    return f'<div class="head reveal"><div class="kk">{kk}</div><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'


def more(L, href, text, attrs=""):
    return f'<div class="center"><a class="more-link" href="{href}"{attrs}>{text}</a></div>'


# ---------------------------------------------------------------- بخش‌های مشترک
def avs(who, L, size=56):
    return "".join(f'<img class="av" src="/{PEOPLE[k]["av"]}" alt="{esc(PEOPLE[k]["name"][L])}" title="{esc(PEOPLE[k]["name"][L])}" width="{size}" height="{size}" loading="lazy">' for k in who)


def cover(slug):
    if slug == "cnc-kettle-spinning":
        return "kettle-machine.webp"
    src = PROJ[slug]["imgs"][0][0]
    medium = src.replace(".webp", "-m.webp")
    return medium if os.path.isfile(os.path.join(ROOT,medium)) else src


def card_grid(L, slugs, place, columns=3):
    cards = []
    for slug in slugs:
        p = PROJ[slug]
        title, summary = PROJECTS_AR[slug][:2] if L == "ar" else (p[L]["title"],p[L]["short"])
        if place == "products" and slug == "cable-drawing-robot":
            title = {"fa":"ربات نقاش فرشچیان", "en":"Farshchian drawing robot", "ar":"روبوت الرسم فرشچیان"}[L]
        action = LABELS[L]["view"]
        if place == "products" and slug in EQUIPMENT + DESKTOP_MACHINES:
            action = {"fa":"معرفی محصول ←", "en":"Product details →", "ar":"تفاصيل المنتج ←"}[L]
        cards.append(f"""<a class="case-card" href="{url('project',L,slug)}" data-project="{slug}" data-place="{place}">
          <img width="640" height="450" loading="lazy" src="/{cover(slug)}" alt="">
          <h3>{title}</h3><p>{summary}</p><span>{action}</span></a>""")
    return f'<div class="case-grid cols-{columns}">'+"".join(cards)+'</div>'


def showcase(L):
    d = LABELS[L]
    return f"""<section class="block" id="projects"><div class="wrap case-wrap">
      <h2 class="case-title">{d["selected"]}</h2>
      {card_grid(L,PRIMARY,"home")}
      <div class="center"><a class="btn btn-gold" href="{url("projects",L)}">{d["all"]}</a></div>
    </div></section>"""


def gallery_index(L):
    rest = [slug for slug in PROJ if slug not in VISIBLE]
    return f"""<section class="block"><div class="wrap case-wrap">
      {card_grid(L,VISIBLE,"projects")}
      <details class="case-more" id="more"><summary>{LABELS[L]["more"]}</summary>
        {card_grid(L,rest,"archive")}
      </details>
    </div></section>{work_samples(L)}"""


def build_media(L):
    with open(os.path.join(SRC,"media.json"), encoding="utf-8") as f:
        items = sorted(json.load(f), key=lambda m:m["d"], reverse=True)
    def tr(fa,en,ar):
        return {"fa":fa,"en":en,"ar":ar}[L]
    label = tr("رسانه","Media","الإعلام")
    intro = tr("گفت‌وگوها، گزارش‌ها و نوشته‌های مرتبط با حسن نصیری خونساری، عضو تیم انتها، و پروژه‌های او.",
               "Interviews, reporting and publications featuring Enteha team member Hassan Nasiri Khonsari and his engineering projects.",
               "لقاءات وتقارير ومنشورات عن حسن نصيري خوانساري، عضو فريق انتها، ومشاريعه الهندسية.")
    home = (UI[L].get("home","الرئيسية"),url("index",L))
    index = url("media",L)
    def publish(key,title,desc,body,crumbs,poster):
        path = url(key,L)
        alt = url(key,OTHER.get(L,"en"))
        seo = title+" | "+NAME[L]
        nodes = [org_ref(), website_node(), webpage(L,path,seo,desc), breadcrumbs(path,crumbs)]
        write(path, head(L,seo,desc,path,alt,nodes,og_img=poster)+nav(L,"media",alt)+body+contact_section(L,path)+footer(L))

    details = tr("صفحه‌ی کامل","Full story","التفاصيل")
    cards = []
    for m in items:
        def field(name):
            return esc(m.get(name+"_"+L,""))
        key = "media/"+m["id"]
        path = url(key,L)
        title,desc = field("title"),field("desc")
        meta = field("source")+" · "+field("date")
        poster = "/"+m["poster"]
        image = f'<img src="{poster}" alt="" loading="lazy">'
        links = []
        def external(href,text):
            links.append(f'<a href="{esc(href)}" target="_blank" rel="noopener">{text}</a>')
        embed = ""
        if m.get("aparat"):
            embed = "https://www.aparat.com/video/video/embed/videohash/"+m["aparat"]+"/vt/frame"
            external("https://www.aparat.com/v/"+m["aparat"],tr("تماشا در آپارات","Watch on Aparat","المشاهدة على آپارات"))
        if m.get("tw"):
            tw = "https://telewebion.net/episode/"+m["tw"]
            external(tw,tr("تماشا در تلوبیون","Watch on Telewebion","المشاهدة على تلوبيون"))
        if m.get("url"):
            external(m["url"],field("cta") or tr("متن اصلی","Original article","النص الأصلي"))
        if m.get("more_url"):
            ref = m["more_url"]
            external(ref if ref.startswith("https://") else "/"+ref,field("more"))
        quick = f' data-preview="{embed}"' if embed else ""
        play = '<b aria-hidden="true">▶</b>' if embed or m.get("tw") else ""
        cards.append(f"""<article class="case-card press-card">
          <a class="press-photo" href="{path}"{quick} aria-label="{title}">{image}{play}</a>
          <p>{meta}</p><h3><a href="{path}">{title}</a></h3>
          <a class="press-link" href="{path}">{details}</a></article>""")
        if embed:
            player = f'<iframe src="{embed}" srcdoc="{video_cover(m,embed,L)}" title="{title}" allow="autoplay; fullscreen; picture-in-picture" allowfullscreen></iframe>'
        else:
            player = f'<a href="{esc(m.get("url") or tw)}" target="_blank" rel="noopener" aria-label="{title}" class="press-photo">{image}{play}</a>'
        gallery = ""
        if m.get("gallery"):
            photos = "".join(f'<button data-full="/{g}" data-alt="{title}"><img src="/{g[:-5]}-t.webp" alt="{title} {i}"></button>' for i,g in enumerate(m["gallery"],1))
            gallery = f'<div data-lb class="press-gallery">{photos}</div>'
        for slug in m["projects"]:
            name = PROJECTS_AR[slug][0] if L=="ar" else PROJ[slug][L]["title"]
            links.append(f'<a href="{url("project",L,slug)}">{name}</a>')
        body = page_hero(L,label,title,[meta],crumbs=[home,(label,index),(title,None)])
        body += f"""<section class="block"><div class="wrap press-story">{player}
          <p>{desc}</p>{gallery}<div class="press-links">{"".join(links)}</div>
          {m.get("body_"+L,"")}{more(L,index,tr("همه‌ی رسانه‌ها","All media","كل المواد الإعلامية"))}</div></section>"""
        publish(key,m["title_"+L],m["desc_"+L],body,[home,(label,index),(m["title_"+L],path)],poster)
    body = page_hero(L,NAME[L],label,[intro],crumbs=[home,(label,None)])
    close = tr("بستن","Close","إغلاق")
    body += f"""<section class="block"><div class="wrap case-grid">{"".join(cards)}</div></section>
      <dialog class="press-preview"><button aria-label="{close}">×</button><div></div><a>{details}</a></dialog>"""
    publish("media",label,intro,body,[home,(label,index)],"/"+items[0]["poster"])


def build_catalog(L, key):
    d = LABELS[L]
    path = url(key,L)
    alt = url(key,OTHER.get(L,"en"))
    title = d[key]
    products = key == "products"
    lead = d["intro" if products else "guide_intro"]
    seo = title + " | " + NAME[L]
    crumbs = [(UI[L].get("home","الرئيسية"),url("index",L)), (title,path)]
    nodes = [org_ref(), website_node(), webpage(L,path,seo,lead),breadcrumbs(path,crumbs)]
    buttons = f'<div class="btns"><a class="btn btn-gold" href="#contact">{d["start"]}</a></div>'
    body = page_hero(L,NAME[L],title,[lead],crumbs=crumbs[:1]+[(title,None)],btns=buttons,visual=key)
    if products:
        mobile_file = PROJECT_DOCUMENTS["postal-sorting-robots"]["files"]["fa"]
        mobile_label = {"fa":"دانلود کاتالوگ ربات‌های حمل بار و رستورانی (PDF)", "en":"Cargo and restaurant robots (Persian PDF)", "ar":"كتالوج روبوتات نقل البضائع وخدمة المطاعم بالفارسية (PDF)"}[L]
        machining = {"fa":"ماشین‌کاری و ترسیم", "en":"Machining and drawing", "ar":"التشغيل والرسم"}[L]
        body += f"""<section class="block" id="equipment"><div class="wrap">
          <h2 class="case-title">{d["equipment"]}</h2>{card_grid(L,EQUIPMENT,"products",2)}</div></section>
          <section class="block" id="machining"><div class="wrap"><h2 class="case-title">{machining}</h2>
          {card_grid(L,DESKTOP_MACHINES,"products",2)}</div></section>
          <section class="block alt" id="mobile"><div class="wrap"><h2 class="case-title">{d["mobile"]}</h2>
          <p class="case-intro">{d["robot"]}</p>
          <div class="case-intro"><a class="btn btn-gold" href="/downloads/{mobile_file}" download hreflang="fa">{mobile_label}</a></div>
          {card_grid(L,ROBOTS,"products",2)}</div></section>"""
    else:
        steps = "".join(f'<li><h3>{name}</h3><p>{desc}</p></li>' for name,desc in d["steps"])
        body += f"""<section class="block svp" id="process"><div class="wrap">
          <ol class="sv-steps">{steps}</ol>{more(L,url(SUBCONTRACT,L),PACKAGE[L]["nav"] if L!="ar" else "تعهيد التصنيع والتجميع")}</div></section>
          <section class="block alt" id="cooperation"><div class="wrap">
          <h2 class="case-title">{d["cooperation"]}</h2><p class="case-intro">{d["terms"]}</p>
          {more(L,url("services",L),UI[L]["nav"][0][1])}</div></section>"""
    write(path,head(L,seo,lead,path,alt,nodes)+nav(L,key,alt)+body+contact_section(L,path)+footer(L))


def service_card(s, L, place):
    slug = s["slug"]
    title, summary = {
        "parts-manufacturing": {"fa": ("ساخت و مونتاژ طبق نقشه","از تأمین قطعه تا تحویل مجموعه‌ی مونتاژشده و آزموده."), "en": ("Build-to-print assembly","From sourcing parts to delivering a tested assembly.")},
        "custom-machines": {"fa": ("ماشین‌آلات و ربات‌های سفارشی","طراحی و ساخت دستگاه متناسب با فرایند تولید شما."), "en": ("Custom machines and robots","Machines designed and built for your production process.")},
        "automation": {"fa": ("اتوماسیون خط تولید","کنترل حرکت و خودکارسازی خط با سنسور، PLC و HMI."), "en": ("Production line automation","Motion control, sensors, PLC programming and operator panels.")}
    }[slug].get(L, SERVICES_AR[slug][:2])
    action = {"fa":"جزئیات و نمونه‌کارها ←","en":"Explore projects →","ar":"التفاصيل والمشاريع ←"}[L]
    return f"""<a class="visual-service" href="{url(slug,L)}" data-service="{slug}" data-place="{place}">
      <img src="/assets/{slug}.webp" width="960" height="540" alt="" loading="lazy">
      <h3>{title}</h3><p>{summary}</p><span>{action}</span></a>"""


def project_strip(L, cards):
    title, back, forward = {"fa":("پروژه‌های مرتبط","قبلی","بعدی"), "ar":("مشاريع ذات صلة","السابق","التالي"),
                            "en":("Related projects","Previous","Next")}[L]
    arrow = "→" if L == "en" else "←"
    return f"""<section class="block alt svp"><div class="wrap">
      <div class="strip-head"><h2 class="sv-h">{title}</h2>
      <button type="button" aria-label="{back}" data-step="-1">{"←" if L == "en" else "→"}</button>
      <button type="button" aria-label="{forward}" data-step="1">{arrow}</button></div>
      <div class="project-strip" role="region" aria-label="{title}" tabindex="0">{cards}</div>
      {more(L, url("projects", L), "كل المشاريع" if L=="ar" else UI[L]["all_projects"])}</div></section>"""


def member_card(k, L):
    p = PEOPLE[k]
    return f"""<div class="member reveal" id="member-{k}">
  <img class="ph" src="/{p["por"]}" alt="{esc(p["name"][L])}" loading="lazy" width="124" height="124">
  <h3>{p["name"][L]}</h3>
  <span class="role">{p["role"][L]}</span>
  <p class="edu">{p["edu"][L]}</p>
  <p class="bio">{p["bio"][L]}</p>
  <a class="li" href="{p["linkedin"]}" target="_blank" rel="noopener" data-contact="linkedin">{svg(ICON["linkedin"], 16)}{UI[L]["linkedin"]}</a>
</div>"""


def honor_card(h, L):
    t, p = h[L]
    return (f'<div class="card reveal{" top" if h["top"] else ""}"><span class="who">{avs(h["who"], L)}</span>'
            f'<div class="ico">{svg(ICON[h["icon"]], 23)}</div><h3>{t}</h3><p>{p}</p></div>')


def honor_photo(L):
    d = HONOR_PHOTO[L]
    img = "/assets/hassan-nasiri-khonsari-awards"
    project = (f'<a href="{url("project", L, "knee-prosthesis-test-rig")}" '
               f'data-project="knee-prosthesis-test-rig" data-place="honors">{esc(d["project"])}</a>')
    return f"""<figure class="honor-photo">
  <img src="{img}-960.webp" srcset="{img}-480.webp 480w, {img}-960.webp 960w, {img}-1920.webp 1920w"
       sizes="(max-width: 720px) calc(100vw - 74px), (max-width: 1080px) calc(60vw - 64px), 584px"
       width="960" height="540" loading="lazy" decoding="async" alt="{esc(d["alt"])}">
  <figcaption>
    <h3>{esc(d["title"])}</h3>
    <p>{esc(d["caption"]).format(project=project)}</p>
    <a class="honor-photo-view" href="{img}-1920.webp">{esc(d["view"])}</a>
  </figcaption>
</figure>"""


def clip_card(c, L):
    d = c[L]
    return (f'<article class="m-card"><div class="m-vid v"><video controls playsinline preload="none" poster="/{c["poster"]}" data-id="{c["slug"]}" '
            f'aria-label="{esc(d["title"])}"><source src="/{c["video"]}" type="video/mp4"></video></div>'
            f'<div class="m-bd"><h3>{d["title"]}</h3><div class="m-meta">{d["year"]}</div><p class="m-desc">{d["desc"]}</p></div></article>')


def about_block(L, numbers=True):
    paras = [x[L] for x in ABOUT_PARAS]
    if numbers: paras.insert(1, HOME[L]["numbers"])
    facts = "".join(f'<div class="fact"><span class="k">{f[L][0]}</span><span class="v">{f[L][1]}</span></div>' for f in ABOUT_FACTS)
    return (f'<div class="about"><div class="reveal">{"".join(f"<p>{x}</p>" for x in paras)}</div>'
            f'<div class="facts reveal">{facts}</div></div>')


# ---------------------------------------------------------------- نوشتن صفحه
PAGES = []


def write(path, content, sitemap=True):
    fp = out_path(path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)
    if sitemap: PAGES.append(path)


# ---------------------------------------------------------------- صفحه‌ی اصلی
def featured_project(item, L):
    slug, clip = item["slug"], item["clip"]
    title, summary = (PROJECTS_AR[slug][0], FEATURES_AR[slug]) if L == "ar" else item[L]
    return f"""
  <article class="feature-card">
    <video muted loop playsinline controls preload="none" poster="/{clip}.webp" src="/{clip}.mp4" aria-label="{esc(title)}"></video>
    <div class="feature-copy">
      <span>{"مشروع مختار" if L=="ar" else "پروژه‌ی منتخب" if L == "fa" else "Featured project"}</span>
      <h2>{title}</h2>
      <p>{summary}</p>
      <a class="btn btn-gold" data-project="{slug}" data-place="banner" href="{url('project', L, slug)}">
        {"تفاصيل المشروع" if L=="ar" else "مشاهده‌ی جزئیات پروژه" if L == "fa" else "View project details"}
        <span aria-hidden="true">{"→" if L == "en" else "←"}</span>
      </a>
    </div>
  </article>"""


def build_home(L):
    h, u = HOME[L], UI[L]
    path, alt = url("index", L), url("index", OTHER[L])
    nodes = [org_full(L), website_node(),
             webpage(L, path, h["title"], h["desc"], about={"@id": ORG_ID}, mainEntity={"@id": ORG_ID},
                     primaryImageOfPage=BASE + "/og-image.jpg"),
             breadcrumbs(path, [(u["home"], path)])] + [clip_ld(c, L) for c in CLIPS]
    extra = ""
    if L == "en":
        extra = ('\n<meta name="google-site-verification" content="fU2lqYzDNWrzfksv2M-7JnUH_YPVxpO9Hlq-vi2N9NU">'
                 "\n<script>if(/[?&]lang=fa\\b/.test(location.search))location.replace('/fa/');</script>")
    trio = "".join(f'<img src="/{PEOPLE[k]["por"]}" width="420" height="420" alt="{esc(PEOPLE[k]["name"][L])}">' for k in ("h", "a", "m"))
    svcs = "".join(service_card(s, L, "home") for s in SERVICES)
    clips = "".join(clip_card(c, L) for c in CLIPS)
    team = "".join(member_card(k, L) for k in ("h", "a", "m"))
    hons = "".join(honor_card(x, L) for x in HONORS if x["top"])
    body = f"""<header class="hero" id="top">
  <div class="cover"><picture><source srcset="/cover.webp" type="image/webp">
    <img src="/cover.jpg" width="2172" height="724" alt="{esc(u["cover_alt"])}" fetchpriority="high"></picture></div>
  <div class="wrap profile">
    <div class="intro">
      <img class="hero-logo" src="/logo-256.webp" srcset="/logo-256.webp 1x, /logo-512.webp 2x" width="128" height="128" alt="{esc(u["logo_alt"])}">
      <span class="eyebrow">{HERO["eyebrow"][L]}</span>
      <h1>{NAME[L]} <span class="headline">{HERO["headline"][L]}</span></h1>
      <p class="lead">{HERO["lead"][L]}</p>
      <div class="btns">
        <a class="btn btn-gold" href="{url(SERVICES[0]["slug"], L)}" data-service="{SERVICES[0]["slug"]}" data-place="hero">{h["cta1"]}</a>
        <a class="btn btn-ghost" href="{url(SUBCONTRACT, L)}" data-service="{SUBCONTRACT}" data-place="hero">{PACKAGE[L]["nav"]}</a>
        <a class="btn-link" href="{url("projects", L)}">{h["cta2"]}</a>
        <a class="btn-link" href="/{RESUME["en"]}" download>{u["resume_en"]}</a>
        <a class="btn-link" href="/{RESUME["fa"]}" download>{u["resume_fa"]}</a>
      </div>
    </div>
    <div class="trio">{trio}</div>
  </div>
</header>
{showcase(L)}
<section class="block" id="services"><div class="wrap">
  {head_block(h["svc_kk"], h["svc_h"], h["svc_p"])}
  <div class="svc-grid">{svcs}</div>
  {more(L, url(SUBCONTRACT, L), PACKAGE[L]["h1"])}
  {more(L, url("services", L), u["all_services"])}
</div></section>
<section class="block alt" id="about"><div class="wrap">
  {head_block(h["about_kk"], h["about_h"])}
  {about_block(L)}
  {more(L, url("about", L), u["more_about"])}
</div></section>
<div class="wrap feature-pair">
{"".join(featured_project(item, L) for item in HOME_FEATURES)}
</div>
<section class="block clips" id="clips"><div class="wrap">
  {head_block(h["clip_kk"], h["clip_h"])}
  <div class="m-grid">{clips}</div>
</div></section>
<section class="block alt" id="team"><div class="wrap">
  {head_block(h["team_kk"], h["team_h"], h["team_p"])}
  <div class="t-grid">{team}</div>
</div></section>
<section class="block" id="honors"><div class="wrap">
  {head_block(h["hon_kk"], h["hon_h"], h["hon_p"])}
  {honor_photo(L)}
  <div class="h-grid">{hons}</div>
  {more(L, url("about", L) + "#honors", u["all_honors"])}
</div></section>
"""
    write(path, head(L, h["title"], h["desc"], path, alt, nodes, extra=extra) + nav(L, None, alt) + body + contact_section(L, path) + footer(L))


# ---------------------------------------------------------------- صفحه‌ی خدمات (نمای کلی)
def build_services(L):
    s, u = SERVICES_PAGE[L], UI[L]
    path, alt = url("services", L), url("services", OTHER[L])
    nodes = [org_ref(), webpage(L, path, s["title"], s["desc"], about={"@id": ORG_ID}),
             breadcrumbs(path, [(u["home"], url("index", L)), (s["kk"], path)]),
             {"@type": "ItemList", "name": s["svc_h"], "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "url": absu(url(x["slug"], L)), "name": plain(x[L]["h1"])} for i, x in enumerate(SERVICES)]},
             {"@type": "FAQPage", "@id": absu(path) + "#faq", "inLanguage": L, "mainEntity": [
                 {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in FAQ[L]]}]
    svcs = "".join(service_card(x, L, "services") for x in SERVICES)
    steps = "".join(f'<div class="step reveal"><h3>{a}</h3><p>{b}</p></div>' for a, b in STEPS[L])
    why = "".join(f"<li>{w}</li>" for w in WHY[L]["why_list"])
    inds = "".join(f"<li>{x}</li>" for x in WHY[L]["industry_list"])
    faq = "".join(f'<details class="reveal"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ[L])
    btns = f'<div class="btns"><a class="btn btn-gold" href="#contact">{u["start"]}</a></div>'
    body = page_hero(L, s["kk"], s["h1"], [s["lead"]], crumbs=[(u["home"], url("index", L)), (s["kk"], None)], btns=btns, visual="services") + f"""
<section class="block alt" id="lines"><div class="wrap">
  {head_block(s["kk"], s["svc_h"])}
  <div class="svc-grid">{svcs}</div>
  {more(L, url(SUBCONTRACT, L), PACKAGE[L]["h1"])}
  {more(L, url("guide",L)+"#cooperation", LABELS[L]["cooperation"])}
</div></section>
<section class="block" id="process"><div class="wrap">
  {head_block(s["kk"], s["steps_h"])}
  <div class="steps">{steps}</div>
</div></section>
<section class="block alt" id="why"><div class="wrap">
  {head_block(s["kk"], u["why"])}
  <ul class="why-list reveal">{why}</ul>
  <div class="head reveal" style="margin:40px auto 18px"><h2 style="font-size:22px">{u["industries"]}</h2></div>
  <ul class="inds reveal">{inds}</ul>
</div></section>
<section class="block" id="faq"><div class="wrap">
  {head_block(s["kk"], s["faq_h"])}
  <div class="faq">{faq}</div>
</div></section>
"""
    write(path, head(L, s["title"], s["desc"], path, alt, nodes) + nav(L, "services", alt) + body + contact_section(L, path) + footer(L))


# ---------------------------------------------------------------- صفحه‌ی هر خدمت
def build_service(s, L):
    d, u = s[L], UI[L]
    slug = s["slug"]
    path, alt = url(slug, L), url(slug, OTHER[L])
    if L == "fa" and slug in ("parts-manufacturing", "custom-machines"):
        question = {
            "parts-manufacturing": ("برای تحویل یک مجموعه‌ی مونتاژشده چه چیزهایی را روی نقشه مشخص کنیم؟",
                "در یک فریم فلزی، فاصله‌ی سوراخ‌های نصب و تختی سطح اتصال را با تلرانس مشخص کنید. اگر کنترل ابعادی پس از جوشکاری یا گزارش اندازه‌گیری می‌خواهید، آن را در استعلام بنویسید تا زمان و هزینه‌ی بازرسی در برآورد لحاظ شود."),
            "custom-machines": ("قبل از طراحی دستگاه، آزمون تحویل را چطور تعریف کنیم؟",
                "برای مثال، در دستگاه تغذیه‌ی پودر، نوع پودر، دبی هدف و نوسان مجاز را مشخص کنید. سپس درباره‌ی مدت نمونه‌گیری، روش وزن‌کشی و تعداد دفعات آزمون توافق می‌کنیم تا نتیجه‌ی تحویل قابل اندازه‌گیری باشد."),
        }[slug]
        d = dict(d, faq=[question, *d["faq"]])
    sp = SERVICES_PAGE[L]
    crumbs = [(u["home"], url("index", L)), (sp["kk"], url("services", L)), (d["nav"], path)]
    svc_node = {"@type": "Service", "@id": absu(path) + "#service", "name": plain(d["h1"]), "serviceType": plain(d["nav"]),
                "description": " ".join(plain(x) for x in d["lead"]), "url": absu(path), "provider": {"@id": ORG_ID},
                "areaServed": {"@type": "Country", "name": "Iran"}, "image": BASE + "/" + s["img"],
                "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": PHONE}, "serviceUrl": absu(path) + "#contact"},
                "hasOfferCatalog": {"@type": "OfferCatalog", "name": plain(d["what_h"]), "itemListElement": [
                    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": plain(n), "description": plain(x)}} for n, x in d["what"]]},
                "subjectOf": [{"@id": absu(url("project", L, sl)) + "#work"} for sl in dict.fromkeys(pp[0] for pp in d["projects"])]}
    for offer in svc_node["hasOfferCatalog"]["itemListElement"]:
        offer["itemOffered"]["provider"] = {"@id": ORG_ID}
    nodes = [org_ref(), webpage(L, path, d["title"], d["desc"], mainEntity={"@id": svc_node["@id"]}, about={"@id": absu(path) + "#service"}, primaryImageOfPage=BASE + "/" + s["img"]),
             breadcrumbs(path, crumbs), svc_node,
             {"@type": "FAQPage", "@id": absu(path) + "#faq", "inLanguage": L, "mainEntity": [
                 {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in d["faq"]]}]
    facts = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in d["facts"])
    what = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in d["what"])
    steps = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in d["steps"])
    pjs = "".join(f'<a class="sv-pj" href="{url("project", L, sl)}" data-project="{sl}" data-place="service-page">'
                  f'<img src="/{img}" alt="{esc(plain(t))}" loading="lazy" width="640" height="480"><div><h3>{t}</h3><p>{x}</p></div></a>'
                  for sl, img, t, x in d["projects"])
    why = "".join(f"<li>{w}</li>" for w in WHY[L]["why_list"])
    inds = "".join(f"<li>{x}</li>" for x in WHY[L]["industry_list"])
    team = "".join(f'<li><img src="/{PEOPLE[k]["av"]}" alt="{esc(PEOPLE[k]["name"][L])}" width="48" height="48" loading="lazy"><div>'
                   f'<a href="{url("about", L)}#member-{k}">{PEOPLE[k]["name"][L]}</a><span>{PEOPLE[k]["role"][L]}</span><small>{PEOPLE[k]["edu"][L]}</small></div></li>'
                   for k in ("h", "a", "m"))
    faq = "".join(f'<div class="qa"><h3>{q}</h3><p>{a}</p></div>' for q, a in d["faq"])
    related = "".join(f'<a href="{url(o["slug"], L)}" data-service="{o["slug"]}" data-place="related">{o[L]["nav"]} {ARROW[L]}</a>' for o in SERVICES if o is not s)
    upd = fa_num(TODAY.isoformat()) if L == "fa" else TODAY.isoformat()
    btns = (f'<div class="btns"><a class="btn btn-gold" href="#contact">{u["start"]}</a>'
            f'<a class="btn btn-ghost" href="tel:{PHONE}">{svg(ICON["phone"], 17)}<span class="ltr">{PHONE_TXT[L]}</span></a></div>')
    if slug == "parts-manufacturing":
        btns = btns.replace("</div>", quote_email(L, path) + "</div>")
        if L == "fa":
            btns = btns.replace("</div>", '<a class="btn btn-ghost" href="#rfq">فهرست قطعات و فرم اکسل</a></div>')
    body = page_hero(L, sp["kk"], d["h1"], [d["card_p"]], visual=slug, crumbs=[(n, p if i < 2 else None) for i, (n, p) in enumerate(crumbs)], btns=btns) + f"""
<div class="svp">
<section class="block"><div class="wrap">
  <h2 class="sv-h">{u["glance"]}</h2>
  <dl class="sv-facts">{facts}</dl>
{more(L, url(SUBCONTRACT, L), PACKAGE[L]["h1"]) if slug == "parts-manufacturing" else ""}
</div></section>
<section class="block alt"><div class="wrap">
  <h2 class="sv-h">{d["what_h"]}</h2>
  <div class="service-context">{"".join(f"<p>{line}</p>" for line in d["lead"])}</div>
  <ul class="sv-what">{what}</ul>
</div></section>
<section class="block"><div class="wrap">
  <h2 class="sv-h">{u["process"]}</h2>
  <ol class="sv-steps">{steps}</ol>
</div></section>
{rfq_guide(slug) if L == "fa" and slug == "parts-manufacturing" else ""}
{project_strip(L, pjs)}
{more(L, url("projects", L) + "#workshop", PACKAGE[L]["work"]) if slug == "parts-manufacturing" else ""}
<section class="block"><div class="wrap sv-two">
  <div><h2 class="sv-h">{u["why"]}</h2><ul class="why-list">{why}</ul></div>
  <div><h2 class="sv-h">{u["industries"]}</h2><ul class="inds">{inds}</ul>
  <h2 class="sv-h mt">{u["team_h"]}</h2><ul class="sv-team">{team}</ul></div>
</div></section>
<section class="block alt" id="faq"><div class="wrap">
  <h2 class="sv-h">{u["faq"]}</h2>
  <div class="sv-faq">{faq}</div>
</div></section>
<section class="block"><div class="wrap">
  <h2 class="sv-h">{u["related"]}</h2>
  <div class="related">{related}</div>
  <p class="upd">{u["updated"]} <time datetime="{TODAY.isoformat()}">{upd}</time></p>
</div></section>
</div>
"""
    brief = QUOTE_BRIEF.get(slug, {}).get(L, "")
    write(path, head(L, d["title"], d["desc"], path, alt, nodes, og_img=f"/og/service-{slug}.jpg") + nav(L, "services", alt) + body + contact_section(L, path, brief) + footer(L))


# ---------------------------------------------------------------- نمونه‌کارها
def build_projects_index(L):
    s, u = PROJECTS_PAGE[L], UI[L]
    path, alt = url("projects", L), url("projects", OTHER[L])
    nodes = [org_ref(),
             webpage(L, path, s["title"], s["desc"], kind="CollectionPage", about={"@id": ORG_ID}, mainEntity={"@type": "ItemList", "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "url": absu(url("project", L, p["slug"])), "name": plain(p[L]["title"])} for i, p in enumerate(PROJECTS)]}),
             breadcrumbs(path, [(u["home"], url("index", L)), (s["h1"], path)])]
    body = page_hero(L, s["kk"], s["h1"], [s["lead"]], crumbs=[(u["home"], url("index", L)), (s["h1"], None)], visual="projects") + f"""
{gallery_index(L)}
<div class="wrap">{more(L, url(SUBCONTRACT, L), PACKAGE[L]["h1"])}</div>
"""
    write(path, head(L, s["title"], s["desc"], path, alt, nodes) + nav(L, "projects", alt) + body + contact_section(L, path) + footer(L))


def motion_gallery(p, L):
    panels, choices = [], []
    items = [(True, clip) for clip in p["loops"]]
    photos = [(False, photo) for photo in p["imgs"]]
    items = photos + items if p.get("photo_first") else items + photos
    for is_video, item in items:
        active = not panels
        if is_video:
            label = esc(item[L])
            attrs = 'autoplay' if active else 'hidden preload="none"'
            panels.append(f'<video {attrs} muted loop controls playsinline poster="/{item["poster"]}" src="/{item["file"]}" aria-label="{label}"></video>')
            preview = f'<img src="/{item["poster"]}" alt=""><span aria-hidden="true">▶</span>'
        else:
            src, w, h, fa, en = item
            label = esc(fa if L == "fa" else en)
            hidden = "" if active else " hidden"
            loading = "eager" if active else "lazy"
            panels.append(f'<button{hidden} type="button" class="main" data-full="/{src}" data-alt="{label}" aria-label="{label}">'
                          f'<img loading="{loading}" src="/{src}" width="{w}" height="{h}" alt="{label}"></button>')
            preview = f'<img src="/{thumb(src)}" alt="">'
        if active:
            caption = label
        choices.append(f'<button type="button" aria-pressed="{str(active).lower()}" aria-label="{label}">{preview}</button>')
    return (f'<div class="pp-gal motion-gallery" id="photos" data-project-gallery="{p['slug']}" data-lb><div class="motion-stage">{"".join(panels)}</div>'
            f'<div class="thumbs" role="group" aria-label="{esc(p[L]["title"])}">{"".join(choices)}</div>'
            f'<div class="cap" aria-live="polite">{caption}</div></div>')


def project_documents(slug, lang):
    doc = PROJECT_DOCUMENTS.get(slug)
    if not doc:
        return ""
    fa = lang == "fa"
    heading = "کاتالوگ و اطلاعات فنی" if fa else "Catalogue & technical data"
    labels = {"fa": "دانلود فارسی", "en": "دانلود انگلیسی"} if fa else {"en": "English PDF", "fa": "Persian PDF"}
    links = []
    for code, label in labels.items():
        if code not in doc["files"]:
            continue
        file = doc["files"][code]
        size = os.path.getsize(os.path.join(ROOT, "downloads", file)) / 1048576
        amount = f"{size:.1f}".translate(str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")) if fa else f"{size:.1f}"
        unit = "مگابایت" if fa else "MB"
        links.append(f'<a href="/downloads/{html.escape(file)}" download type="application/pdf" hreflang="{code}">'
                     f'<span><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/></svg>{label}</span>'
                     f'<small>{amount} {unit}</small></a>')
    return f"""
      <section id="catalogue" class="product-docs" aria-labelledby="docs-title">
        <img src="/downloads/{html.escape(doc["covers"][lang])}" alt="" width="90" height="127" loading="lazy">
        <div><h2 id="docs-title">{heading}</h2><bdi>{html.escape(doc["labels"][lang] if "labels" in doc else doc["models"])}</bdi>
          <div class="doc-links">{''.join(links)}</div>
        </div>
      </section>"""


def build_project(p, i, L):
    d, u = p[L], UI[L]
    path, alt = url("project", L, p["slug"]), url("project", OTHER[L], p["slug"])
    title = d.get("seo_title") or f'{plain(d["title"])} | {NAME[L]}'
    desc = d.get("seo_desc") or plain(d["short"]) + " " + plain(d["desc"][0])
    desc = desc if len(desc) < 300 else desc[:297].rsplit(" ", 1)[0] + "…"
    svc = SVC[p["service"]]
    work = {"@type": "CreativeWork", "@id": absu(path) + "#work", "name": plain(d["title"]), "headline": plain(d["title"]),
            "abstract": plain(d["short"]), "description": plain(" ".join(d["desc"])), "url": absu(path), "inLanguage": L,
            "keywords": ", ".join(plain(t) for t in d["tags"]), "image": [BASE + "/" + im[0] for im in p["imgs"]],
            "creator": [{"@id": person_node(k, L)["@id"], "@type": "Person", "name": PEOPLE[k]["name"]["en"]} for k in p["who"]],
            "producer": {"@id": ORG_ID}, "about": {"@id": absu(url(svc["slug"], L)) + "#service"}}
    if not p["who"]:
        work.pop("creator")
    if p.get("network"):
        work.pop("producer")
    elif p.get("producer"):
        work["producer"] = {"@type":"Organization","name":p["producer"]}
    if p["date"]: work["dateCreated"] = p["date"]
    nodes = [org_ref(), work,
             webpage(L, path, title, desc, mainEntity={"@id": absu(path) + "#work"}, primaryImageOfPage=BASE + "/" + p["imgs"][0][0]),
             breadcrumbs(path, [(u["home"], url("index", L)), (PROJECTS_PAGE[L]["h1"], url("projects", L)), (d["title"], path)])]
    if p.get("loops"):
        gallery = motion_gallery(p, L)
    else:
        cap = lambda im: im[3] if L == "fa" else im[4]
        alt_of = lambda im: plain(d["title"]) + ((" — " + cap(im)) if cap(im) else "")
        im0 = p["imgs"][0]
        main = (f'<button type="button" class="main" data-full="/{im0[0]}" data-alt="{esc(alt_of(im0))}" aria-label="{esc(alt_of(im0))}">'
                f'<img src="/{im0[0]}" alt="{esc(alt_of(im0))}" width="{im0[1]}" height="{im0[2]}" fetchpriority="high"></button>')
        thumbs = ""
        if len(p["imgs"]) > 1:
            thumbs = '<div class="thumbs">' + "".join(
                f'<button type="button" data-full="/{im[0]}" data-alt="{esc(alt_of(im))}" aria-label="{esc(alt_of(im))}">'
                f'<img src="/{thumb(im[0])}" alt="{esc(alt_of(im))}" loading="lazy"></button>' for im in p["imgs"]) + "</div>"
        capline = f'<div class="cap">{cap(im0)}</div>' if cap(im0) else ""
        gallery = f'<div class="pp-gal" id="photos" data-lb>{main}{capline}{thumbs}</div>'
    who = "".join(f'<a href="{url("about", L)}#member-{k}"><img src="/{PEOPLE[k]["av"]}" alt="" width="30" height="30">{PEOPLE[k]["name"][L]}</a>' for k in p["who"])
    rows = []
    if p["year"][L]: rows.append((u["year"], p["year"][L]))
    if who: rows.append((u["team_role"], f'<div class="pp-who">{who}</div>'))
    rows.append((u["field"], "، ".join(d["tags"]) if L == "fa" else ", ".join(d["tags"])))
    rows.append((u["service"], f'<a href="{url(svc["slug"], L)}" data-service="{svc["slug"]}" data-place="project">{svc[L]["nav"]}</a>'))
    facts = "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows)
    vids = project_aparat(p["aparat_video"], L, nodes) if p.get("aparat_video") else ""
    if p.get("process_videos"):
        heading = "لایه‌نشانی با لیزر چگونه انجام می‌شود؟" if L == "fa" else "How does laser deposition work?"
        cards = []
        for clip in p["process_videos"]:
            title = esc(clip[L])
            player = (f'<video controls playsinline preload="none" aria-label="{title}" poster="/{clip["poster"]}">'
                      f'<source src="/{clip["file"]}" type="video/mp4"></video>')
            cards.append(f'<article class="m-card"><div class="m-vid">{player}</div><div class="m-bd"><h3>{title}</h3></div></article>')
        vids = (f'<section id="videos" class="block alt"><div class="wrap"><h2 class="pv-h">{heading}</h2><div class="pv-grid">'
                + "".join(cards) + "</div></div></section>")
    if p.get("videos"):
        cards = ""
        # Lead with the local-language presentation, preserving the order of the other clips.
        videos = sorted(p["videos"], key=lambda v: v.get("language") != L)
        for v in videos:
            vd = v[L]
            cls = " v" if v["h"] > v["w"] else ""
            external = ""
            if v.get("aparat"):
                label = "تماشا در آپارات" if L == "fa" else "Watch on Aparat"
                external = f'<a class="more-link" href="{esc(v["aparat"])}" target="_blank" rel="noopener noreferrer">{label} ↗</a>'
            if v.get("paper"):
                paper = PUB_MAIN
                label = "مطالعه‌ی مقاله در" if L == "fa" else "Read the paper in"
                external = (f'<p class="m-desc">{esc(vd["result"])}</p>'
                            f'<a class="more-link" href="{paper["doi"]}" target="_blank" rel="noopener">'
                            f'{label} <bdi>{paper["journal"]} ({paper["year"]})</bdi> ↗</a>')
                work["citation"] = {"@type": "ScholarlyArticle", "name": paper["title"], "url": paper["doi"]}
            cards += (f'<article id="video-{v["id"]}" class="m-card{cls}"><div class="m-vid{cls}"><video controls playsinline preload="none" poster="/{v["poster"]}" data-id="{v["id"]}" '
                      f'aria-label="{esc(vd["title"])}"><source src="/{v["file"]}" type="video/mp4"></video></div>'
                      f'<div class="m-bd"><h3>{vd["title"]}</h3><p class="m-desc">{vd["desc"]}</p>{external}</div></article>')
            video_id = absu(path) + "#video-" + v["id"]
            work.setdefault("video", []).append({"@id": video_id})
            nodes.append({"@type": "VideoObject", "@id": video_id,
                          **({"citation": work["citation"]} if v.get("paper") else {}),
                          **({"sameAs": v["aparat"]} if v.get("aparat") else {}),
                          **({"inLanguage": v["language"]} if v.get("language") else {}),
                          "name": vd["title"], "description": vd["desc"],
                          "thumbnailUrl": BASE + "/" + v["poster"], "contentUrl": BASE + "/" + v["file"], "uploadDate": v["date"],
                          "duration": v["duration"], "width": v["w"], "height": v["h"], "publisher": {"@id": ORG_ID},
                          "about": {"@id": absu(path) + "#work"}})
        vids = ('\n<section id="videos" class="block alt" style="padding-top:44px"><div class="wrap">'
                f'\n  <h2 class="pv-h">{u["videos"]}</h2>\n  <div class="pv-grid">{cards}</div>\n</div></section>')
    sequence = VISIBLE if p["slug"] in VISIBLE else tuple(sl for sl in PROJ if sl not in VISIBLE)
    pos = sequence.index(p["slug"])
    prev_p, next_p = PROJ[sequence[pos - 1]], PROJ[sequence[(pos + 1) % len(sequence)]]
    meta = ([f'<span class="yr">{p["year"][L]}</span>'] if p["year"][L] else []) + [f"<span>{t}</span>" for t in d["tags"]]
    watch = "تماشای ویدیوهای پروژه" if L == "fa" else "Watch project videos"
    jump = f'<div class="btns"><a class="btn btn-gold" href="#videos">▶ {watch}</a></div>' if vids else ""
    body = page_hero(L, PROJECTS_PAGE[L]["kk"], d["title"], [d["short"]], btns=jump, gallery=gallery,
                     crumbs=[(u["home"], url("index", L)), (PROJECTS_PAGE[L]["h1"], url("projects", L)), (d["title"], None)], meta=meta) + f"""
<section class="block"><div class="wrap">
  <div class="pp">
    <div class="pp-txt reveal">
      {"".join(f"<p>{x}</p>" for x in d["desc"])}
{project_documents(p["slug"], L)}
{more(L, url(SUBCONTRACT,L)+"#rfq", "راهنمای واگذاری ساخت و مونتاژ به پیمانکار فرعی و دانلود فرم استعلام") if L=="fa" and p["slug"] in PRIMARY else ""}
    </div>
    <div class="pp-box reveal" id="specs"><h2>{u["key_facts"]}</h2><table class="pp-facts">{facts}</table></div>
  </div>
</div></section>{vids}
<section class="block" style="padding-top:{"44px" if vids else "10px"}"><div class="wrap">
  <div class="pp-cta reveal"><div><h2>{u["similar"]}</h2><p>{u["similar_p"]}</p></div>
    <div class="btns"><a class="btn btn-gold" href="#contact">{u["start"]}</a><a class="btn btn-ghost" href="{url(svc["slug"], L)}" data-service="{svc["slug"]}" data-place="project-cta">{svc[L]["nav"]}</a></div></div>
  <div class="pp-nav">
    <a href="{url("project", L, prev_p["slug"])}" data-project="{prev_p["slug"]}" data-place="prev"><small>{u["prev"]}</small>{prev_p[L]["title"]}</a>
    <a href="{url("project", L, next_p["slug"])}" data-project="{next_p["slug"]}" data-place="next"><small>{u["next"]}</small>{next_p[L]["title"]}</a>
  </div>
</div></section>
"""
    write(path, head(L, title, desc, path, alt, nodes, og_img=f"/og/{p['slug']}.jpg", og_type="article", extra='<link rel="stylesheet" href="/assets/product-docs-v1.0.css">' if p["slug"] in PROJECT_DOCUMENTS else "") + nav(L, "projects", alt) + body + contact_section(L, path) + footer(L))


# ---------------------------------------------------------------- درباره
def build_about(L):
    a, u = ABOUT_PAGE[L], UI[L]
    path, alt = url("about", L), url("about", OTHER[L])
    pm = PUB_MAIN
    paper = {"@type": "ScholarlyArticle", "@id": pm["doi"], "name": pm["title"], "headline": pm["title"], "url": pm["doi"], "sameAs": pm["doi"],
             "datePublished": pm["year"], "isPartOf": {"@type": "Periodical", "name": pm["journal"], "publisher": {"@type": "Organization", "name": pm["publisher"]}},
             "author": [{"@type": "Person", "name": n.strip()} for n in re.split(r",|&amp;|&", plain(pm["authors"])) if n.strip()]}
    nodes = [org_full(L), paper,
             webpage(L, path, a["title"], a["desc"], kind="AboutPage", about={"@id": ORG_ID}, mainEntity={"@id": ORG_ID}),
             breadcrumbs(path, [(u["home"], url("index", L)), (a["kk"], path)])]
    team = "".join(member_card(k, L) for k in ("h", "a", "m"))
    hons = "".join(honor_card(x, L) for x in HONORS)
    plist = "".join(f'<li><span class="who lg">{avs(x["who"], L)}</span><div class="body"><div class="pt">{x["title"]}</div><div class="pv">{x["venue"]}</div></div></li>' for x in PUBS)
    skills = "".join(f'<div class="skill-cat reveal"><h3>{s[L][0]}</h3><div class="chips">{"".join(f"<span class=chip>{c}</span>" for c in s[L][1])}</div></div>' for s in SKILLS)
    tl = "".join(f'<div class="tl reveal{" team" if e["team"] else ""}"><div class="row"><span class="when">{e[L][0]}</span><span class="who">{avs(e["who"], L)}</span></div>'
                 f'<h3>{e[L][1]}</h3><div class="org">{e[L][2]}</div><p class="d">{e[L][3]}</p></div>' for e in EXPERIENCE)
    yr = fa_num(pm["year"]) if L == "fa" else pm["year"]
    body = page_hero(L, a["kk"], a["h1"], crumbs=[(u["home"], url("index", L)), (a["kk"], None)], visual="about") + f"""
<section class="block" id="about"><div class="wrap">
  {about_block(L)}
</div></section>
<section class="block alt" id="team"><div class="wrap">
  {head_block(HOME[L]["team_kk"], a["team_h"], HOME[L]["team_p"])}
  <div class="t-grid">{team}</div>
</div></section>
<section class="block" id="honors"><div class="wrap">
  {head_block(HOME[L]["hon_kk"], a["hon_h"], HOME[L]["hon_p"])}
  {honor_photo(L)}
  <div class="h-grid">{hons}</div>
</div></section>
<section class="block alt" id="publications"><div class="wrap">
  {head_block(a["kk"], a["pub_h"], a["pub_p"])}
  <div class="pub reveal">
    <div class="top"><span class="jbadge">{pm["badge"]}</span><span class="who lg">{avs(pm["who"], L)}</span></div>
    <div class="ptitle">{pm["title"]}</div>
    <p class="psum">{pm[L]["summary"]}</p>
    <div class="authors">{pm["authors"]}</div>
    <div class="prole">{pm[L]["role"]}</div>
    <div class="pmeta"><span>{u["published"]}: <b>{yr}</b></span><span class="ltr">DOI: {pm["doi"].replace("https://doi.org/", "")}</span></div>
    <a class="plink" href="{pm["doi"]}" target="_blank" rel="noopener">{u["view_paper"]}</a>
  </div>
  <ul class="plist reveal">{plist}</ul>
</div></section>
<section class="block" id="skills"><div class="wrap">
  {head_block(a["kk"], a["skills_h"])}
  {skills}
</div></section>
<section class="block alt" id="experience"><div class="wrap">
  {head_block(a["kk"], a["exp_h"])}
  <div class="timeline">{tl}</div>
</div></section>
"""
    write(path, head(L, a["title"], a["desc"], path, alt, nodes) + nav(L, "about", alt) + body + contact_section(L, path) + footer(L))


# ---------------------------------------------------------------- فایل‌های جانبی
def redirect_stub(old, new):
    """صفحه‌ی کوچک برای آدرس‌های قدیمی؛ GitHub Pages ریدایرکت سروری ندارد."""
    fp = out_path(old)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(
        f'<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>{NAME["en"]}</title>'
        f'<link rel="canonical" href="{absu(new)}"><meta name="robots" content="noindex, follow">'
        f'<meta http-equiv="refresh" content="0; url={new}"></head><body><a href="{new}">{absu(new)}</a></body></html>\n')


def build_extras():
    # آدرس‌های قدیمی انگلیسی (/en/…) به صفحه‌های انگلیسی جدید در ریشه
    for s in SERVICES:
        redirect_stub(f"/en/{s['slug']}.html", url(s["slug"], "en"))
    # 404
    u = UI["en"]
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(
        head("en", "Page not found | " + NAME["en"], "This page does not exist.", "/404.html", "/404.html", [org_ref()], robots="noindex")
        + nav("en", None, "/fa/") + page_hero("en", "404", "Page not found", ["The page you are looking for does not exist. / این صفحه پیدا نشد."])
        + '<section class="block"><div class="wrap"><div class="btns" style="justify-content:center">'
        + "".join(f'<a class="btn btn-gold" href="{h}">{t}</a>' for h, t in [
            ("/", "Home"), ("/services.html", "Services"), ("/projects.html", "Projects"), ("/fa/", "صفحه‌ی اصلی فارسی")])
        + "</div></div></section>" + footer("en"))
    # sitemap
    rows = []
    for pth in PAGES:
        en_p = re.sub(r"^/(fa|ar)/", "/", pth)
        fa_p = "/fa" + en_p
        rows.append(f'  <url><loc>{absu(pth)}</loc>\n'
                    f'    <xhtml:link rel="alternate" hreflang="en" href="{absu(en_p)}"/><xhtml:link rel="alternate" hreflang="fa" href="{absu(fa_p)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="ar" href="{BASE}/ar{en_p}"/>'
                    f'<xhtml:link rel="alternate" hreflang="x-default" href="{absu(en_p)}"/></url>')
    for f in RESUME.values():
        rows.append(f"  <url><loc>{BASE}/{f}</loc></url>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows) + "\n</urlset>\n")
    # robots
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot",
            "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\n# AI search and assistant crawlers are welcome\n" + "".join(f"User-agent: {b}\n" for b in bots)
        + f"Allow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    # llms.txt
    E = "en"
    L_ = [f"# {NAME['en']} ({NAME['fa']})", "",
          f"> {DISAMBIG['en']} Its main service is build-to-print fabrication and mechanical assembly for clients across Iran. It also designs and builds custom machines, test rigs and industrial robots and automates production lines. One-off orders are accepted and quotes are free (usually within 1–2 weeks).", "",
          f"> {DISAMBIG['fa']} {HOME['fa']['desc']}", "",
          "## Key facts", "",
          "- Based in Tehran and Isfahan, Iran; serves clients across Iran. Website: " + BASE + "/",
          "- Core team: Hassan Nasiri Khonsari (Technical & Design Director), Alireza Pirhaji (Manufacturing & Quality Lead), Seyed Mostafa Banihashemi (Project & R&D Lead); degrees from Sharif University of Technology, IUST, K. N. Toosi University and Tarbiat Modares University; plus a network of partner workshops and specialists.",
          "- Scope: Enteha can source materials and standard components, select workshops, manage machining, heat treatment and coatings, and deliver an inspected, functionally tested mechanical assembly under one contract. Past work includes bolted assemblies of laser-cut, bent and welded parts, a pressure chamber and a rail-guided platform installed on site. On-site installation, electrical cabinets and controls are optional. Design, engineering analysis (FEA) and commissioning are also available.",
          "- Track record: 80 postal sorting robots built for Iran Post (50 for Tehran, 30 for Kermanshah, 2020–2025), with a third-generation design produced as a 200-unit series; a 6-DOF knee prosthesis test rig to ASTM F1223, the first of its kind in Iran (2021); five industrial FDM 3D printers up to 500 × 500 × 400 mm (2020–2023); a fleet of seven waiter robots (2021); a dual-purpose CNC with a ~100 × 100 cm bed (2023).",
          "- Past work ranges from machines of 10–250 kg to structures of about 1–2 tonnes.",
          "- Typical timelines: 1–2 weeks to about a year; a simple special-purpose machine takes 1–2 months of design and 1–2 months of fabrication. Quotes are free and take 1–2 weeks.",
          "- Automation: Delta and Siemens PLC, HMI, servo and stepper motion control, weighing and measurement, control cabinets, integration with existing equipment.",
          "- Parts: CNC machining, laser cutting, bending and rolling, welded structures in steel and 316 stainless, pressure vessels and enclosures, plastic injection moulds, dimensional and weld inspection (GD&T), reverse engineering.",
          "- Drawings: signed final customer drawings are preferred for production. Preparing 2D manufacturing drawings from a SolidWorks assembly is a separate paid service.",
          f"- Support: {SUPPORT['en']}",
          "- Industries: medical and dental devices, postal and logistics, additive manufacturing, universities and research centres, service robotics.",
          "- Member awards: Hassan Nasiri Khonsari received the 64th Alborz Elite Prize (2026) and took 2nd place at the 24th Khwarizmi Youth Festival (Iranian year 1401) for the knee prosthesis test rig. The postal sorting robots team earned 2nd place at the 26th Khwarizmi Youth Festival, best design at the 4th Iran Industrial Design Festival, and top startup at Sharif Science & Technology Park, all in 2024.",
          f"- Publication: “{PUB_MAIN['title']}”, Scientific Reports, 2025 ({PUB_MAIN['doi']}).", "",
          "## Pages (English)", "",
          f"- [Home]({absu(url('index', E))}): overview", f"- [Services]({absu(url('services', E))}): service lines, process and FAQ"]
    L_ += [f"- [{PACKAGE['en']['h1']}]({absu(url(SUBCONTRACT, 'en'))}): {PACKAGE['en']['desc']}"]
    L_ += [f"- [{plain(s['en']['h1'])}]({absu(url(s['slug'], E))}): {plain(s['en']['card_p'])}" for s in SERVICES]
    L_ += [f"- [Projects]({absu(url('projects', E))}): all projects", f"- [About]({absu(url('about', E))}): team, honors, publications, skills, experience", "",
           "## Projects", ""]
    L_ += [f"- [{plain(p['en']['title'])}]({absu(url('project', E, p['slug']))}): {plain(p['en']['short'])}" for p in PROJECTS]
    L_ += ["", "## صفحه‌ها (فارسی)", "", f"- [صفحه‌ی اصلی]({absu(url('index', 'fa'))})", f"- [خدمات]({absu(url('services', 'fa'))})"]
    L_ += [f"- [{PACKAGE['fa']['h1']}]({absu(url(SUBCONTRACT, 'fa'))}): {PACKAGE['fa']['desc']}"]
    L_ += [f"- [{plain(s['fa']['h1'])}]({absu(url(s['slug'], 'fa'))})" for s in SERVICES]
    L_ += [f"- [نمونه‌کارها]({absu(url('projects', 'fa'))})", f"- [درباره‌ی ما]({absu(url('about', 'fa'))})", "",
           "## Contact", "", f"- Phone: {PHONE_TXT['en']}", f"- Email: {EMAIL}", f"- Instagram: {INSTAGRAM}",
           f"- Contact form: {absu(url('index', E))}#contact", "", "## Optional", "",
           f"- [Company resume (English, PDF)]({BASE}/{RESUME['en']})", f"- [رزومه‌ی گروه (فارسی، PDF)]({BASE}/{RESUME['fa']})", ""]
    L_ += ["## العربية", ""] + [f"- [{label}]({absu(url(slug,'ar'))})" for slug,label in [("index",NAME["ar"]),*UI["ar"]["nav"],(SUBCONTRACT,"المقاولات الميكانيكية")]+[(s["slug"],s["ar"]["nav"]) for s in SERVICES]]
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(L_))


def build_og_images():
    try:
        from PIL import Image
    except ImportError:
        print("Pillow not installed: skipping preview images (pip install pillow)"); return
    def fit(src, dst, cover=False):
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src): return
        im = Image.open(src).convert("RGB")
        W, H = 1200, 630
        if cover:
            r = max(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
            x, y = (im.width - W) // 2, (im.height - H) // 2; out = im.crop((x, y, x + W, y + H))
        else:
            r = min(W / im.width, H / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
            out = Image.new("RGB", (W, H), (255, 255, 255)); out.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        out.save(dst, quality=82, optimize=True, progressive=True)
    fit(os.path.join(ROOT, "cover.jpg"), os.path.join(ROOT, "og-image.jpg"), cover=True)
    for p in PROJECTS:
        fit(os.path.join(ROOT, "kettle-machine.webp" if p["slug"] == "cnc-kettle-spinning" else p["imgs"][0][0]), os.path.join(ROOT, "og", p["slug"] + ".jpg"))
    for s in SERVICES:
        fit(os.path.join(ROOT, s["img"]), os.path.join(ROOT, "og", "service-" + s["slug"] + ".jpg"))


def check():
    bad = {"ٔ": "همزه‌ی روی ه", "ۀ": "ۀ", "ي": "ي عربی", "ك": "ك عربی"}
    problems = []
    for pth in PAGES + ["/404.html"]:
        s = open(out_path(pth), encoding="utf-8").read()
        for ch, n in bad.items():
            if not pth.startswith("/ar/") and ch in s.replace(">العربية</a>", "</a>"): problems.append(f"{pth}: forbidden character {n}")
        for ref in re.findall(r'(?:src|href|data-full|poster|srcset)="(/[^"#?\s]*)', s):
            if ref.endswith("/") or ref.startswith("//"): continue
            if not os.path.exists(os.path.join(ROOT, ref.lstrip("/"))): problems.append(f"{pth}: missing file {ref}")
        for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            json.loads(m)
        if "https://entehagroup.ir" in s:
            problems.append(f"{pth}: old .ir address")
    for f in ("sitemap.xml", "robots.txt", "llms.txt"):
        if "https://entehagroup.ir" in open(os.path.join(ROOT, f), encoding="utf-8").read(): problems.append(f"{f}: old .ir address")
    if problems:
        print("\n".join(problems)); sys.exit(1)


def ar_project_card(slug):
    title, summary, _ = PROJECTS_AR[slug]
    img = cover(slug)
    return (f'<a class="sv-pj" href="{url("project","ar",slug)}" data-project="{slug}">'
            f'<img src="/{img}" loading="lazy" alt=""><div><h3>{title}</h3><p>{summary}</p></div></a>')


def ar_page(key, title, lead, body, parent=None, image="/og-image.jpg", gallery=""):
    path = url("project","ar",key) if key in PROJ else url(key,"ar")
    en = path[3:]
    crumbs = [("الرئيسية","/ar/")]
    if parent:
        crumbs.append(("المشاريع" if parent == "projects" else "الخدمات",url(parent,"ar")))
    if key != "index":
        crumbs.append((title,path))
    seo = title + " | " + NAME["ar"]
    org = org_ref()
    if key == "index":
        org.update(alternateName=NAME["ar"], description=lead, email=EMAIL, telephone=PHONE,
                   logo=BASE+"/logo.png", sameAs=[INSTAGRAM])
    nodes = [org, website_node(), breadcrumbs(path,crumbs)]
    page = webpage("ar",path,seo,lead,about={"@id":ORG_ID})
    if key in SVC or key == SUBCONTRACT:
        service_id = absu(path)+"#service"
        nodes.append({"@type":"Service","@id":service_id,"name":title,"description":lead,
                      "provider":{"@id":ORG_ID},"url":absu(path),"areaServed":{"@type":"Country","name":"Iran"}})
        page["mainEntity"] = {"@id":service_id}
    if key in PROJ:
        page["mainEntity"] = {"@type":"CreativeWork","name":title,"description":lead,
                              "image":BASE+"/"+PROJ[key]["imgs"][0][0],"inLanguage":"ar"}
    nodes.append(page)
    btns = '<div class="btns"><a class="btn btn-gold" href="#contact">اطلب عرض سعر</a>'
    if key == "index":
        btns += '<a class="btn btn-ghost" href="/ar/mechanical-subcontracting.html">تعهيد الأعمال الميكانيكية</a>'
    intro = page_hero("ar", NAME["ar"], title, [lead], crumbs=crumbs[:-1], btns=btns+"</div>", visual=key, gallery=gallery)
    write(path, head("ar",seo,lead,path,en,nodes,og_img=image) + nav("ar",parent or key,en)
          + intro + body + contact_section("ar",path) + footer("ar"))


def ar_section(title, rows):
    items = "".join(f'<li><h3>{t}</h3><p>{p}</p></li>' for t,p in rows)
    return f'<section class="block svp"><div class="wrap"><h2 class="sv-h">{title}</h2><ul class="sv-what">{items}</ul></div></section>'


def build_arabic():
    cards = "".join(service_card(s,"ar","services") for s in SERVICES)
    grid = f'<section class="block"><div class="wrap">{head_block("خدماتنا","ما الذي تحتاج إلى تصنيعه؟")}<div class="svc-grid">{cards}</div></div></section>'
    package = more("ar",url(SUBCONTRACT,"ar"),"تعهيد التصنيع والتجميع لمقاول فرعي")
    featured = "".join(ar_project_card(k) for k in PRIMARY + EQUIPMENT)
    iraq = ar_section("كيف تطلب عرض سعر من العراق؟", [
        ("أرسل المخططات والكمية","أرسل ملفات PDF أو STEP بالبريد الإلكتروني. إذا لم تتوفر الرسومات، أرسل صورة مع الأبعاد الأساسية ووظيفة القطعة."),
        ("حدّد مكان التسليم","اذكر المدينة في العراق وموعد الحاجة إلى القطع. نراجع معك طريقة التسليم والتغليف وتكلفة النقل قبل الاتفاق."),
        ("اتفق على الفحص قبل التصنيع","أشر في الرسم إلى الأبعاد الحرجة وحدود التفاوت. نحدّد معك طريقة الفحص وما إذا كنت تحتاج إلى تقرير قياسات أو فيديو لاختبار التجميع قبل التسليم."),
        ("راجع نطاق العرض","نحدد ما يشمله السعر من مواد وتصنيع وتجميع. نتفق على أي أعمال تصميم أو تركيب بشكل منفصل.")])
    demos = '<div class="wrap feature-pair">' + "".join(featured_project(item, "ar") for item in HOME_FEATURES) + "</div>"
    ar_page("index","تصنيع وتجميع المعدات الصناعية حسب الطلب",
            "ننفذ مشاريع التصنيع الميكانيكي في طهران وأصفهان ونستقبل طلبات الشركات في العراق. نتولى شراء المواد وإدارة الورش وتجميع المعدات واختبارها وفق مخططاتك.",
            showcase("ar")+grid+demos+iraq)
    ar_page("services","خدمات التصنيع والهندسة","اختر التصنيع وفق رسومات جاهزة أو تصميم آلة جديدة أو أتمتة خط قائم.",grid+package+more("ar","/ar/guide.html#cooperation","التعاون الهندسي")+iraq)
    for s in SERVICES:
        slug = s["slug"]
        title, lead, rows, brief = SERVICES_AR[slug]
        related = "".join(ar_project_card(r[0]) for r in s["en"]["projects"])
        ar_page(slug,title,lead,ar_section("نطاق العمل",rows)+package+project_strip("ar",related)
                +f'<section class="block"><div class="wrap"><h2>ما المعلومات المطلوبة للتسعير؟</h2><p>{brief}</p></div></section>',
                "services",f"/og/service-{slug}.jpg")
    ar_page(SUBCONTRACT,"مقاول فرعي للتصنيع والتجميع الميكانيكي","سلّمنا جزءاً محدداً من المشروع بعقد واحد. ننسق الخراطة والقص واللحام والفحص حتى تستلم مجموعة جاهزة للدمج في نظامك.",
            ar_section("لمن تناسب هذه الخدمة؟",[
            ("المقاولون الرئيسيون","حددوا نطاق المجموعة الفرعية على الرسومات وأرسلوا قائمة المواد ومواصفات الاستلام. نتابع التوريد والتصنيع بين الورش."),
            ("شركات الكهرباء والتحكم","نصنع الهياكل وقواعد التثبيت والأغلفة وفق أبعاد الأجهزة ومسارات الكابلات والمساحة المطلوبة للصيانة."),
            ("أقسام المشتريات","يمكن جمع التوريد والتجميع والاختبار في عرض واحد يبيّن حدود مسؤولية كل طرف."),
            ("المصانع","للطلبات المتكررة نتفق على اعتماد أول قطعة ثم طريقة الفحص ومواعيد تسليم كل دفعة.")])+project_strip("ar",featured)+iraq,"services")
    team = "".join(f'<article class="member"><img class="ph" src="/{PEOPLE[k]["por"]}" alt="" width="124" height="124"><h3>{name}</h3><p>{role}</p></article>'
                   for k,name,role in [("h","حسن نصيري خونساري","الإدارة الفنية والتصميم"),("a","علي رضا بيرحاجي","التصنيع وضبط الجودة"),("m","سيد مصطفى بني هاشمي","إدارة المشاريع والبحث والتطوير")])
    ar_page("about","فريق انتها الهندسي","يقود الفريق ثلاثة مهندسين ميكانيكيين يعملون مع شبكة من الورش المتخصصة في طهران وأصفهان. نختار الورشة حسب متطلبات كل عملية ونتابع الجودة حتى التجميع النهائي.",
            f'<section class="block"><div class="wrap t-grid">{team}</div></section>'+project_strip("ar",featured))
    ar_page("projects","مشاريع الفريق","تعرّف على أمثلة من الروبوتات الصناعية ومعدات الاختبار والتصنيع حسب المخططات.",
            gallery_index("ar")+package)
    for slug,(title,summary,detail) in PROJECTS_AR.items():
        p = PROJ[slug]
        gallery_data = dict(p, ar={"title":title}, loops=[dict(v,ar=title+" · "+str(i+1)) for i,v in enumerate(p.get("loops",[]))],
                            imgs=[(*im[:4],title+" · "+str(i+1)) for i,im in enumerate(p["imgs"])])
        gallery = motion_gallery(gallery_data,"ar")
        body = f'<section class="block" id="specs"><div class="wrap"><div><h2>تفاصيل المشروع</h2><p>{detail}</p>'
        body += more("ar",url(p["service"],"ar"),SERVICES_AR[p["service"]][0])+"</div></div></section>"
        if slug in PROJECT_DOCUMENTS:
            files = PROJECT_DOCUMENTS[slug]["files"]
            file, label = (files["en"], "كتالوج الجهاز بالإنجليزية (PDF)") if "en" in files else (files["fa"], "كتالوج الجهاز بالفارسية (PDF)")
            if slug == "dual-purpose-cnc":
                label = "كتالوج بالفارسية مع مواصفات الإصدار السابق (PDF)"
            elif slug == "postal-sorting-robots":
                label = "كتالوج روبوتات نقل البضائع وخدمة المطاعم بالفارسية (PDF)"
            body += '<div id="catalogue">'  + more("ar","/downloads/"+file,label) + "</div>"
        if p.get("aparat_video"):
            body += project_aparat(p["aparat_video"], "ar")
        videos = p.get("videos",[]) + p.get("process_videos",[])
        if videos:
            body += '<section class="block alt" id="videos"><div class="wrap"><h2>فيديوهات توضيحية</h2><div class="pv-grid">'
            for v in videos:
                body += f'<div><video style="width:100%;max-height:440px" controls playsinline preload="none" data-id="{slug}" poster="/{v["poster"]}" src="/{v["file"]}"></video><h3>{FILMS[v["file"]]}</h3></div>'
            body += '</div></div></section>'
        ar_page(slug,title,summary,body,"projects",f"/og/{slug}.jpg",gallery=gallery)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    for extension in ("css","js"):
        with open(os.path.join(ROOT,"assets","site."+extension),"w",encoding="utf-8") as bundled:
            for source in (("site","navigation") if extension == "css" else ("site",)):
                with open(os.path.join(SRC,source+"."+extension),encoding="utf-8") as code:
                    bundled.write(code.read().rstrip()+"\n")
    build_og_images()
    for L in LANGS:
        build_home(L); build_services(L); build_projects_index(L); build_about(L)
        build_package(L)
        for s in SERVICES: build_service(s, L)
        for i, p in enumerate(PROJECTS): build_project(p, i, L)
    build_arabic()
    for L in (*LANGS,"ar"):
        build_media(L)
        for key in ("products","guide"): build_catalog(L,key)
    build_extras()
    check()
    print(f"built {len(PAGES)} pages")
