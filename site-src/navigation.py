"""Navigation labels follow the same routes in Persian, English and Arabic."""
from html import escape

# Each section keeps a direct link as well as a separate disclosure button.
SECTIONS = (
    ("services", ("خدمات و همکاری", "Services & partnerships", "الخدمات والتعاون"), (
        ("parts-manufacturing", ("ساخت و مونتاژ طبق نقشه", "Build-to-print assembly", "التصنيع حسب المخططات")),
        ("mechanical-subcontracting", ("پیمانکاری فرعی مکانیک", "Mechanical subcontracting", "المقاولات الميكانيكية")),
        ("custom-machines", ("ماشین‌آلات و ربات‌های سفارشی", "Custom machines and robots", "الآلات والروبوتات حسب الطلب")),
        ("automation", ("اتوماسیون خط تولید", "Production line automation", "أتمتة خطوط الإنتاج")),
        ("guide#cooperation", ("شیوه‌های همکاری", "Ways to work together", "طرق التعاون")),
    )),
    ("products", ("محصولات", "Products", "المنتجات"), (
        ("projects/knee-prosthesis-test-rig", ("دستگاه آزمون پروتز زانو", "Knee prosthesis test rig", "جهاز اختبار مفصل الركبة")),
        ("projects/dmd-powder-feeder", ("دستگاه تغذیه‌ی پودر DMD", "DMD powder feeder", "جهاز تغذية المسحوق DMD")),
        ("projects/dual-purpose-cnc", ("دستگاه CNC دوکاره", "Dual-purpose CNC", "آلة CNC مزدوجة الاستخدام")),
        ("projects/cable-drawing-robot", ("ربات نقاش فرشچیان", "Farshchian drawing robot", "روبوت الرسم فرشچیان")),
        ("products#mobile", ("ربات‌های متحرک", "Mobile robots", "الروبوتات المتحركة")),
    )),
    ("projects", ("پروژه‌ها", "Projects", "المشاريع"), (
        ("projects/stainless-seal", ("مجموعه‌ی آب‌بند استیل ۳۰۴", "304 stainless sealing assembly", "مجموعة إحكام من الفولاذ 304")),
        ("projects/mechanism-frame-st37", ("فریم مکانیزم فولادی St37", "St37 mechanism frame", "هيكل الآلية من فولاذ St37")),
        ("projects/rail-guided-test-platform", ("پلتفرم متحرک ریلی", "Rail-guided platform", "منصة متحركة على سكك")),
        ("projects#more", ("پروژه‌های بیشتر", "More projects", "المزيد من المشاريع")),
    )),
    ("guide", ("راهنما", "Guide", "الدليل"), (
        ("guide#cooperation", ("شیوه‌های همکاری", "Partnership options", "خيارات التعاون")),
    )),
    ("media", ("رسانه", "Media", "الإعلام"), ()),
    ("about", ("درباره‌ی ما", "About & team", "عن الفريق"), (
        ("about#team", ("اعضای تیم", "Our team", "فريقنا")),
        ("about#honors", ("افتخارات", "Honors", "الجوائز")),
        ("about#experience", ("سوابق", "Experience", "الخبرات")),
    )),
)


def menu(L, active):
    i = ("fa", "en", "ar").index(L)
    prefix = ("/fa", "", "/ar")[i]
    contact = ("تماس", "Contact", "تواصل معنا")[i]
    label = ("منو", "Menu", "القائمة")[i]
    submenu = ("زیرمنوی", "Submenu for", "القائمة الفرعية لقسم")[i]

    def href(item):
        page, mark, fragment = item.partition("#")
        return f"{prefix}/{page}.html{mark}{fragment}"

    groups = []
    for section, labels, items in SECTIONS:
        title = escape(labels[i])
        state = ' class="active"' if section == active else ""
        link = f'<a href="{href(section)}"{state}>{title}</a>'
        if not items or (section == "about" and L == "ar"):
            # The Arabic about page currently has no named sections.
            groups.append(link)
            continue
        overview = {
            "services": ("همه‌ی خدمات", "All services", "كل الخدمات"),
            "products": ("همه‌ی محصولات", "All products", "كل المنتجات"),
            "projects": ("همه‌ی پروژه‌ها", "All projects", "كل المشاريع"),
            "guide": ("مراحل اجرای پروژه", "Project workflow", "مراحل تنفيذ المشروع"),
            "about": ("درباره‌ی انتها", "About Enteha", "عن انتها"),
        }[section]
        sublinks = ""
        for key, text in ((section, overview), *items):
            entry = f'<a href="{href(key)}">{escape(text[i])}</a>'
            if section == "products" and key.startswith("projects/"):
                resources = []
                documented = key.endswith(("dmd-powder-feeder", "knee-prosthesis-test-rig"))
                if documented:
                    resources.append(("catalogue", ("کاتالوگ PDF", "PDF catalogue", "كتالوج PDF")))
                if not key.endswith("dmd-powder-feeder"):
                    resources.append(("specs", ("مشخصات فنی" if documented else "مشخصات", "Specifications" if documented else "Details", "التفاصيل")))
                resources.append(("photos", ("تصاویر", "Photos", "الصور")))
                if documented:
                    resources.append(("videos", ("ویدیوها", "Videos", "الفيديوهات")))
                shortcuts = "".join(f'<a href="{href(key)}#{anchor}">{name[i]}</a>' for anchor, name in resources)
                panel = "resources-" + key.split("/")[-1]
                entry = f"""<div class="nav-product">{entry}
                  <button type="button" class="product-toggle" aria-label="{submenu} {escape(text[i])}" aria-expanded="false" aria-controls="{panel}"></button>
                  <div class="nav-resources" id="{panel}" hidden>{shortcuts}</div></div>"""
            sublinks += entry
        groups.append(f"""<div class="nav-group">
          {link}
          <button type="button" class="nav-expand" aria-label="{submenu} {title}" aria-expanded="false" aria-controls="sub-{section}"></button>
          <div class="nav-sub" id="sub-{section}" hidden>{sublinks}</div>
        </div>""")
    return f"""<button type="button" class="nav-burger" aria-controls="main-menu" aria-expanded="false" aria-label="{label}">
        <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      </button>
      <div class="menu" id="main-menu">{"".join(groups)}<a href="#contact" class="nav-cta">{contact}</a></div>"""
