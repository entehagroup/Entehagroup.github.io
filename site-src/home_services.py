"""Service scope, project evidence and quote routes on the home page."""

SERVICES_BY_NEED = [
    ("parts-manufacturing", "stainless-seal", {
        "fa": ("ساخت و مونتاژ طبق نقشه", "تأمین مواد، ماشین‌کاری و مونتاژ قطعات بر اساس نقشه‌های کارفرما و کنترل ابعاد نهایی.", "آب‌بند استیل ۳۰۴"),
        "en": ("Build-to-print assembly", "We source materials, machine and assemble parts, then check dimensions against the supplied drawings.", "Stainless steel seal"),
        "ar": ("التصنيع حسب المخططات", "نورّد المواد ونشغّل القطع ونجمعها، ثم نراجع الأبعاد النهائية وفق مخططات العميل.", "مجموعة إحكام من الصلب 304"),
    }),
    ("mechanical-subcontracting", "rail-guided-test-platform", {
        "fa": ("پیمانکاری فرعی مکانیک", "اجرای بخش مکانیکی پروژه‌های صنعتی، از هماهنگی کارگاه‌ها تا نصب و آزمون طبق قرارداد.", "سکوی متحرک ریلی"),
        "en": ("Mechanical subcontracting", "We coordinate workshops, fabrication and assembly for a defined part of a larger project, including installation and testing as agreed.", "Rail-guided platform"),
        "ar": ("المقاولات الميكانيكية من الباطن", "نتولى تنفيذ الجزء الميكانيكي من المشروع، من تنسيق الورش إلى التركيب والاختبار حسب العقد.", "منصة متحركة على سكك"),
    }),
    ("custom-machines", "knee-prosthesis-test-rig", {
        "fa": ("طراحی و ساخت دستگاه سفارشی", "طراحی مکانیزم، ساخت و راه‌اندازی ماشین‌آلات و تجهیزات آزمون متناسب با فرآیند کارفرما.", "دستگاه آزمون پروتز زانو"),
        "en": ("Custom machinery", "We design mechanisms, build machines and commission test equipment to suit the client’s process.", "Knee implant test rig"),
        "ar": ("تصميم آلات حسب الطلب", "نصمم الآليات ونصنع الآلات وأجهزة الاختبار ونشغّلها وفق متطلبات العملية الصناعية.", "جهاز اختبار مفصل الركبة"),
    }),
    ("automation", "mechanism-frame-st37", {
        "fa": ("مکانیک سامانه‌های اتوماسیون", "طراحی و ساخت شاسی، مکانیزم حرکت و پایه‌های نصب موتور و حسگر در همکاری با تیم برق و کنترل.", "فریم مکانیزم فولادی"),
        "en": ("Mechanics for automation", "We work with electrical and controls teams to build frames, motion systems and mounts for motors and sensors.", "Steel mechanism frame"),
        "ar": ("ميكانيكا أنظمة الأتمتة", "نتعاون مع فرق الكهرباء والتحكم لتصميم وتصنيع الهياكل وآليات الحركة وحوامل المحركات والحساسات.", "هيكل آلية فولاذي"),
    }),
]


def home_services(lang, url):
    heading, sample, quote, all_services = {
        "fa": ("خدمات مهندسی و ساخت انتها", "نمونه‌کار", "درخواست برآورد", "همه‌ی خدمات و شیوه‌های همکاری"),
        "en": ("Engineering and fabrication services", "Project", "Request a quote", "All services and partnerships"),
        "ar": ("خدمات الهندسة والتصنيع", "مشروع", "طلب عرض سعر", "جميع الخدمات وطرق التعاون"),
    }[lang]
    cards = []
    for slug, project, translations in SERVICES_BY_NEED:
        title, scope, example = translations[lang]
        path = url(slug, lang)
        details = path + ("#mechanical" if slug == "automation" else "")
        cards.append(f"""<article class="visual-service scope-card">
          <a href="{details}" data-service="{slug}" data-place="home">
            <img src="/assets/scope-{slug}.webp" width="768" height="432" alt="" loading="lazy">
            <h3>{title}</h3><p>{scope}</p>
          </a>
          <div class="scope-links">
            <a href="{url('project', lang, project)}" data-project="{project}" data-place="home-scope">{sample} · {example}</a>
            <a href="{path}#contact" data-service="{slug}" data-place="home-quote" aria-label="{quote} · {title}">{quote} {'→' if lang=='en' else '←'}</a>
          </div>
        </article>""")
    return f"""<section class="block alt" id="services"><div class="wrap case-wrap">
      <h2 class="case-title">{heading}</h2>
      <div class="scope-grid">{''.join(cards)}</div>
      <div class="center"><a class="more-link" href="{url('services',lang)}">{all_services}</a></div>
    </div></section>"""


def automation_scope(lang, slug):
    if slug != "automation":
        return ""
    title, text, action = {
        "fa": ("همکاری مکانیکی با تیم‌های برق و کنترل", "وقتی طراحی برق و برنامه‌نویسی در اختیار تیم کارفرماست، انتها می‌تواند طراحی و ساخت بخش مکانیکی را بر عهده بگیرد. برای نمونه، در یک محور خطی، محل نصب موتور، کورس حرکت، بار و موقعیت حسگرها مبنای طراحی شاسی و اتصالات است. برای برآورد، نقشه‌ی جانمایی و مشخصات قطعات انتخاب‌شده را ارسال کنید.", "استعلام ساخت بخش مکانیکی"),
        "en": ("Mechanical support for controls teams", "Your team can retain electrical design and programming while we design and build the mechanical assembly. For a linear axis, send the motor mounting dimensions, travel, load and sensor locations with the equipment layout.", "Request a mechanical quote"),
        "ar": ("التعاون مع فرق الكهرباء والتحكم", "يمكن لفريقكم تولي التصميم الكهربائي والبرمجة بينما نتولى التصميم والتصنيع الميكانيكي. لتقدير تكلفة محور حركة خطي، أرسلوا مخطط توزيع المعدات وأبعاد تثبيت المحرك وطول الشوط والحمل ومواقع الحساسات.", "طلب عرض سعر للجزء الميكانيكي"),
    }[lang]
    return f'<section class="block alt svp" id="mechanical"><div class="wrap"><h2 class="sv-h">{title}</h2><p>{text}</p><a class="more-link" href="#contact">{action}</a></div></section>'
