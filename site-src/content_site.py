# -*- coding: utf-8 -*-
"""همه‌ی متن‌های سایت انتها (فارسی و انگلیسی کنار هم).
بعد از هر تغییر، از ریشه‌ی ریپازیتوری بسازید:  python3 site-src/build_site.py
راهنمای کامل در site-src/README.md است.
"""

# ---------------------------------------------------------------- تنظیمات
BASE = "https://entehagroup.github.io"          # آدرس سایت، بدون / در آخر
GA_ID = "G-M103RF8N9K"
FORMSPREE = "https://formspree.io/f/mrevzvga"
PHONE = "+989962233898"
PHONE_TXT = {"fa": "۰۹۹۶۲۲۳۳۸۹۸", "en": "+98 996 223 3898"}
EMAIL = "Nasiri2752@Gmail.com"
INSTAGRAM = "https://www.instagram.com/enteha.eng/"
INSTAGRAM_HANDLE = "@enteha.eng"
RESUME = {"en": "enteha-resume-en-v1.4.pdf", "fa": "enteha-resume-fa-v1.4.pdf"}

NAME = {"fa": "گروه فنی مهندسی انتها", "en": "Enteha Group"}
ALT_NAMES = ["Enteha Group", "Enteha", "Enteha Engineering Group", "گروه فنی مهندسی انتها", "گروه انتها", "انتها"]
# جمله‌ی تمایز: فقط در داده‌ی ساخت‌یافته و llms.txt می‌آید، نه در متن قابل‌دیدن
DISAMBIG = {
    "en": "Enteha Group (گروه فنی مهندسی انتها) is a mechanical engineering design-and-build group based in Tehran and Isfahan, Iran; it is not related to other businesses that use the word “Enteha” (انتها, “end”) in their names.",
    "fa": "گروه فنی مهندسی انتها یک گروه طراحی و ساخت مهندسی مکانیک در تهران و اصفهان است و با کسب‌وکارهای دیگری که واژه‌ی «انتها» در نامشان است ارتباطی ندارد.",
}

# ---------------------------------------------------------------- متن‌های کوتاه رابط
UI = {
 "fa": {
  "nav": [("services", "خدمات و همکاری"), ("projects", "پروژه‌ها"), ("about", "درباره‌ی ما")],
  "contact": "تماس", "lang_label": "English", "call": "تماس تلفنی", "home": "خانه",
  "year": "سال", "view": "مشاهده ›", "photos": "تصویر", "who": "انجام‌دهنده",
  "examples": "نمونه‌ها:", "details": "جزئیات و پرسش‌های متداول ←", "quote": "درخواست برآورد قیمت ←",
  "all_projects": "همه‌ی پروژه‌ها ←", "all_services": "همه‌ی خدمات ←", "more_about": "درباره‌ی گروه و تیم ←",
  "all_honors": "همه‌ی افتخارات ←",
  "key_facts": "در یک نگاه", "team_role": "انجام‌دهنده", "field": "حوزه", "service": "خدمت مرتبط",
  "awards": "افتخارات این پروژه", "similar": "پروژه‌ی مشابهی دارید؟",
  "similar_p": "شرح کار، نقشه یا عکس را بفرستید؛ برآورد قیمت رایگان است و معمولاً ظرف یک تا دو هفته آماده می‌شود.",
  "start": "درخواست برآورد قیمت", "prev": "پروژه‌ی قبلی", "next": "پروژه‌ی بعدی",
  "resume_en": "رزومه‌ی انگلیسی (<bdi>PDF</bdi>)", "resume_fa": "رزومه‌ی فارسی (<bdi>PDF</bdi>)",
  "rights": "همه‌ی حقوق محفوظ است.", "play": "پخش: ", "updated": "آخرین به‌روزرسانی:",
  "why": "چرا انتها؟", "industries": "صنایعی که برایشان کار کرده‌ایم", "team_h": "چه کسانی کار را انجام می‌دهند؟",
  "related": "خدمات دیگر انتها", "process": "مراحل کار", "work": "نمونه‌کارهای مرتبط", "faq": "پرسش‌های متداول",
  "glance": "در یک نگاه", "logo_alt": "لوگوی گروه فنی مهندسی انتها", "cover_alt": "نمونه‌ای از ماشین‌ها و ربات‌هایی که گروه انتها طراحی و ساخته است",
  "photo": "تصویر ", "close": "بستن", "prev_img": "قبلی", "next_img": "بعدی", "linkedin": "لینکدین",
  "view_paper": "مشاهده‌ی مقاله ↗", "videos": "ویدیوهای پروژه", "published": "سال انتشار", "our_role": "نقش ما",
 },
 "en": {
  "nav": [("services", "Services"), ("projects", "Projects"), ("about", "About & team")],
  "contact": "Contact", "lang_label": "فارسی", "call": "Call", "home": "Home",
  "year": "Year", "view": "View ›", "photos": "photos", "who": "Done by",
  "examples": "Examples:", "details": "Details & FAQ →", "quote": "Request a quote →",
  "all_projects": "All projects →", "all_services": "All services →", "more_about": "About the group and team →",
  "all_honors": "All honors →",
  "key_facts": "At a glance", "team_role": "Done by", "field": "Field", "service": "Related service",
  "awards": "Recognition", "similar": "Have a similar project?",
  "similar_p": "Send a description, drawings or photos. Quotes are free and usually ready within one to two weeks.",
  "start": "Request a quote", "prev": "Previous project", "next": "Next project",
  "resume_en": "Resume · English (PDF)", "resume_fa": "Resume · Persian (PDF)",
  "rights": "All rights reserved.", "play": "Play: ", "updated": "Last updated:",
  "why": "Why Enteha?", "industries": "Industries we have worked for", "team_h": "Who does the work?",
  "related": "Other Enteha services", "process": "How we work", "work": "Related projects", "faq": "Frequently asked questions",
  "glance": "At a glance", "logo_alt": "Enteha Group logo", "cover_alt": "Machines and robots designed and built by Enteha Group",
  "photo": "Photo ", "close": "Close", "prev_img": "Previous", "next_img": "Next", "linkedin": "LinkedIn",
  "view_paper": "View paper ↗", "videos": "Project videos", "published": "Published", "our_role": "Our role",
 },
}

CONTACT = {
 "fa": {"h": "تماس", "p": "برای ساخت و مونتاژ طبق نقشه، طراحی دستگاه یا اتوماسیون، فرم زیر را پر کنید یا مستقیم با ما تماس بگیرید. برآورد قیمت رایگان است و معمولاً ظرف یک تا دو هفته آماده می‌شود.",
        "name": "نام شما", "email": "ایمیل شما", "msg": "شرح پروژه…", "send": "ارسال پیام", "other": "راه‌های ارتباطی دیگر:",
        "sending": "در حال ارسال…", "ok": "پیام شما ارسال شد. به‌زودی پاسخ می‌دهیم.",
        "err": "ارسال انجام نشد. لطفاً دوباره تلاش کنید یا از ایمیل استفاده کنید.", "net": "ارسال انجام نشد. اتصال اینترنت را بررسی کنید."},
 "en": {"h": "Contact", "p": "For mechanical assembly, fabrication, machine design or automation, use the form below or reach us directly. Quotes are free and usually ready within one to two weeks.",
        "name": "Your name", "email": "Your email", "msg": "Describe your project…", "send": "Send message", "other": "Other ways to reach us:",
        "sending": "Sending…", "ok": "Your message has been sent. We'll get back to you soon.",
        "err": "Sending failed. Please try again or use email.", "net": "Sending failed. Please check your connection."},
}

QUOTE_BRIEF = {
 "custom-machines": {
  "fa": "برای برآورد طراحی و ساخت دستگاه، بگویید دستگاه چه کاری باید انجام دهد، قطعه یا محصول چه ابعادی دارد، ظرفیت هدف چقدر است و چه محدودیت‌هایی در نصب یا اتصال به تجهیزات فعلی دارید. اگر پروژه از نمونه‌سازی شروع می‌شود، معیار قبولی نمونه و تعداد دستگاه در مرحله‌های بعد را هم بنویسید.",
  "en": "For a machine design and build quote, tell us what the machine should do, the size of the part or product, the target throughput, and any constraints on installation or connection to existing equipment. If the project starts with a prototype, include the acceptance criteria and expected quantities for later stages.",
 },
 "automation": {
  "fa": "برای برآورد اتوماسیون، مرحله‌ای را که کندی یا خطا در آن رخ می‌دهد مشخص کنید. ظرفیت فعلی، ظرفیت هدف، تجهیزات و کنترلر موجود و مدت توقف مجاز خط را بنویسید. اگر هدف کاهش ضایعات یا کار دستی است، مقدار فعلی را هم در صورت دسترسی اعلام کنید.",
  "en": "For an automation quote, describe the stage where delays or errors occur. Include current and target throughput, existing equipment and controllers, and allowable downtime. If the goal is to reduce scrap or manual work, share the current figures when available.",
 },
 "parts-manufacturing": {
  "fa": "نقشه‌های ساخت و مونتاژ و فهرست قطعات را به ایمیل گروه بفرستید. اگر فقط مدل سه‌بعدی دارید، هزینه‌ی تهیه‌ی نقشه را جداگانه اعلام می‌کنیم. تعداد، زمان تحویل، معیارهای پذیرش و آزمون عملکرد را بنویسید. اگر قطعه‌ای را خودتان تأمین می‌کنید یا نصب، برق و کنترل هم می‌خواهید، در پیام ذکر کنید.",
  "en": "Email the part drawings, assembly drawings and bill of materials to our team. If you only have a 3D model, we can quote separately for drawings. Include the quantity, delivery date, acceptance criteria and functional tests. List any parts you will supply and any installation, electrical or control work you need.",
 },
}

# ---------------------------------------------------------------- صفحه‌ی اصلی
HOME = {
 "fa": {
  "title": "گروه فنی مهندسی انتها | پیمانکار ساخت و مونتاژ ماشین‌آلات صنعتی",
  "desc": "پیمانکاری ساخت و مونتاژ مکانیکی طبق نقشه در تهران و اصفهان. انتها خرید مواد اولیه و قطعات استاندارد، ساخت، کنترل کیفیت و آزمون عملکرد مجموعه را بر عهده می‌گیرد.",
  "cta1": "ساخت و مونتاژ طبق نقشه", "cta2": "پروژه‌ها",
  "about_kk": "معرفی", "about_h": "درباره‌ی گروه",
  "numbers": "در کارنامه‌ی اعضای گروه: ساخت ۸۰ ربات سورتر برای شرکت ملی پست و طراحی نسل سومی که در تیراژ ۲۰۰ دستگاه به تولید رسید، نخستین دستگاه تست پروتز زانو از این نوع در ایران، پنج پرینتر سه‌بعدی صنعتی، و جوایزی از جمله جایزه‌ی البرز نخبگانی و دو بار مقام دوم جشنواره‌ی جوان خوارزمی.",
  "svc_kk": "حوزه‌های کاری", "svc_h": "خدمات ما", "svc_p": "سه حوزه‌ی کاری؛ هر کدام با نمونه‌کار واقعی و صفحه‌ای با جزئیات و پرسش‌های متداول.",
  "proj_kk": "نمونه‌کارها", "proj_h": "پروژه‌های منتخب", "proj_p": "روی هر پروژه کلیک کنید تا تصویرها و جزئیات آن را ببینید. عکس‌های کوچک، انجام‌دهنده‌ی کار را نشان می‌دهند.",
  "clip_kk": "کلیپ‌ها", "clip_h": "ویدیوها",
  "team_kk": "اعضای تیم", "team_h": "هسته‌ی اصلی تیم", "team_p": "هر پروژه را عضوی از هسته‌ی اصلی هدایت می‌کند که در حوزه‌ی تخصص اوست و کارگاه‌ها و مهندسان متخصص همکار در ساخت، تحلیل و کنترل کیفی به کار می‌پیوندند.",
  "hon_kk": "دستاوردها", "hon_h": "افتخارات و جوایز", "hon_p": "جوایز ملی برای دستگاه‌ها، ربات‌ها و پژوهش‌های اعضای گروه.",
 },
 "en": {
  "title": "Enteha Group | Industrial Contract Manufacturing in Iran",
  "desc": "Mechanical contract manufacturing in Tehran and Isfahan. We source materials and components, build to your drawings and test the assembly before delivery.",
  "cta1": "Mechanical assembly", "cta2": "Projects",
  "about_kk": "Who we are", "about_h": "About the group",
  "numbers": "Our members' track record includes 80 postal sorting robots built for Iran Post and a third-generation design produced as a 200-unit series, the first knee-prosthesis test rig of its kind in Iran, five industrial 3D printers, and awards including the Alborz Elite Prize and two second places at the Khwarizmi Youth Festival.",
  "svc_kk": "Services", "svc_h": "What we do", "svc_p": "Three service lines, each with real projects and a page of details and FAQs.",
  "proj_kk": "Portfolio", "proj_h": "Selected projects", "proj_p": "Click a project to see its photos and details. The small portraits show who did it.",
  "clip_kk": "Clips", "clip_h": "Videos",
  "team_kk": "Team", "team_h": "The core team", "team_p": "Each project is led by the core member whose field it falls in; partner workshops and specialist engineers join for fabrication, analysis and quality control.",
  "hon_kk": "Achievements", "hon_h": "Honors & awards", "hon_p": "National awards for the machines, robots and research of our team.",
 },
}

# ---------------------------------------------------------------- صفحه‌ی خدمات (نمای کلی)
SERVICES_PAGE = {
 "fa": {"title": "خدمات انتها | ساخت و مونتاژ مکانیکی، طراحی دستگاه و اتوماسیون",
        "desc": "برون‌سپاری ساخت و مونتاژ مکانیکی طبق نقشه، ساخت قطعات صنعتی، طراحی دستگاه و ربات سفارشی و اتوماسیون خط تولید در تهران و اصفهان.",
        "kk": "خدمات", "h1": "خدمات گروه فنی مهندسی انتها",
        "lead": "ساخت یک زیرمجموعه، شاسی یا کل بخش مکانیکی دستگاه را با یک قرارداد به انتها بسپارید. از خرید مواد و انتخاب کارگاه تا مونتاژ و آزمون عملکرد با ماست. طراحی دستگاه‌های سفارشی و اتوماسیون خط تولید را هم می‌توانید جداگانه سفارش دهید.",
        "svc_h": "سه حوزه‌ی کاری", "steps_h": "روند همکاری", "faq_h": "پرسش‌های متداول"},
 "en": {"title": "Mechanical Assembly, Machine Design & Automation | Enteha",
        "desc": "Outsource build-to-print fabrication and mechanical assembly in Tehran and Isfahan. We also design custom machines and robots and automate production lines.",
        "kk": "Services", "h1": "What Enteha Group does",
        "lead": "Outsource a frame, a subassembly or the entire mechanical system under one contract. We handle purchasing, workshop selection, fabrication, assembly and functional testing. Custom machine design and production line automation are also available separately.",
        "svc_h": "Three service lines", "steps_h": "How we work together", "faq_h": "Frequently asked questions"},
}

STEPS = {
 "fa": [("نیازسنجی", "شرح کار، نقشه در هر فرمتی، عکس یا نمونه را می‌فرستید و ظرفیت، دقت و محدودیت‌ها را با هم مشخص می‌کنیم."),
        ("برآورد قیمت رایگان", "پس از بررسی فنی و مشورت با مشاوران گروه، معمولاً ظرف یک تا دو هفته قیمت و زمان‌بندی را اعلام می‌کنیم."),
        ("بررسی نقشه یا طراحی", "برای ساخت طبق نقشه، نسخه‌ی نهایی و امضاشده‌ی شما را ترجیح می‌دهیم. اگر نقشه‌ی ساخت لازم دارید، هزینه‌ی تهیه‌ی آن را جداگانه اعلام می‌کنیم."),
        ("تأمین، ساخت و آزمون", "مواد اولیه و قطعات استاندارد را می‌خریم، ساخت را با کارگاه‌های همکار هماهنگ می‌کنیم و پس از بازرسی قطعات، مجموعه را مونتاژ و عملکرد آن را آزمایش می‌کنیم."),
        ("تحویل و پشتیبانی", "قطعات یا مجموعه‌ی مونتاژشده را تحویل می‌دهیم. نصب، راه‌اندازی و پشتیبانی طبق قرارداد انجام می‌شود.")],
 "en": [("Requirements", "You send a description, drawings in any format, photos or a sample, and together we pin down capacity, accuracy and constraints."),
        ("Free quote", "After a technical review and consultation with our advisers, we usually send the price and schedule within one to two weeks."),
        ("Drawing review or design", "For build-to-print orders, we prefer your signed final drawings. If you need manufacturing drawings, we quote for them separately."),
        ("Procurement, fabrication and testing", "We buy materials and standard components, coordinate fabrication with partner workshops, inspect the parts, assemble the unit and test its operation."),
        ("Delivery and support", "We deliver parts or assembled units. Installation, commissioning and support depend on the agreed scope.")],
}

# شرایط مشترک سفارش ساخت طبق نقشه و پشتیبانی دستگاه‌های طراحی‌شده در انتها
ASSEMBLY_SUPPORT = {
 "fa": "اگر هنگام بررسی مجموعه ایرادی دیدید، به ما اطلاع دهید. ایراد ناشی از ساخت یا مونتاژ خودمان را رفع می‌کنیم. اگر مشکل از نقشه‌ی کارفرما باشد، پیش از هر اصلاحی درباره‌ی کار لازم و هزینه‌ی آن با شما توافق می‌کنیم. این هزینه به مبلغ قرارداد اضافه می‌شود.",
 "en": "If you find a problem during inspection, let us know. We correct defects in our fabrication or assembly. If the issue comes from your drawings, we agree with you on the changes and the additional cost before doing the extra work.",
}
SUPPORT = {
 "fa": ASSEMBLY_SUPPORT["fa"] + " برای دستگاه‌هایی که خودمان طراحی و ساخته‌ایم، ایرادها را تا دو ماه پس از تحویل رفع می‌کنیم. ضمانت طولانی‌تر، تعمیر و ارتقا طبق قرارداد است.",
 "en": ASSEMBLY_SUPPORT["en"] + " For machines we design and build ourselves, we fix faults for two months after delivery. Extended warranties, repairs and upgrades depend on the contract.",
}

FAQ = {
 "fa": [
  ("گروه فنی مهندسی انتها چیست؟", "گروهی از مهندسان مکانیک در تهران و اصفهان که ساخت و مونتاژ دستگاه‌ها را طبق نقشه‌ی کارفرما انجام می‌دهند. هسته‌ی گروه را سه مهندس از دانشگاه‌های صنعتی شریف، علم و صنعت، خواجه نصیر و تربیت مدرس تشکیل می‌دهند که با شبکه‌ای از کارگاه‌ها و متخصصان همکار کار می‌کنند."),
  ("چه کارهایی انجام می‌دهید؟", "کار اصلی ما ساخت قطعات و مونتاژ مجموعه‌های مکانیکی طبق نقشه‌ی شماست. طراحی و ساخت دستگاه‌های خاص‌منظوره، تجهیزات آزمون و ربات صنعتی و اتوماسیون خط تولید را هم انجام می‌دهیم."),
  ("چه کسانی پشت انتها هستند؟", "حسن نصیری خونساری (مدیر فنی و طراحی)، علیرضا پیرحاجی (سرپرست ساخت و کنترل کیفیت) و سید مصطفی بنی‌هاشمی (سرپرست پروژه و تحقیق و توسعه)."),
  ("کجا هستید و برای کدام شهرها کار می‌کنید؟", "دفتر و کارگاه‌های همکار ما در تهران و اصفهان است، ولی برای کارفرمایان سراسر ایران کار می‌کنیم."),
  ("هزینه و زمان کار چقدر است؟", "قیمت به پیچیدگی، ابعاد، دقت و تعداد بستگی دارد. برآورد قیمت رایگان است و معمولاً یک تا دو هفته طول می‌کشد. زمان اجرا از یک تا دو هفته تا حدود یک سال است؛ برای یک دستگاه خاص‌منظوره‌ی ساده، طراحی ۱ تا ۲ ماه و ساخت هم ۱ تا ۲ ماه."),
  ("سفارش تکی هم می‌پذیرید؟", "بله. از یک دستگاه یا یک قطعه تا تولید سری را می‌پذیریم؛ تعداد مناسب برای تولید سری به حجم کار بستگی دارد."),
  ("چطور شروع کنیم؟", "برای برآورد اولیه، نقشه، مدل سه‌بعدی، عکس یا شرح کار را بفرستید. برای ساخت، نقشه‌ی نهایی و امضاشده‌ی شما را ترجیح می‌دهیم. تهیه‌ی نقشه از روی مدل یا نمونه هزینه‌ی جداگانه دارد."),
  ("بعد از تحویل چه پشتیبانی‌ای دارید؟", SUPPORT["fa"]),
 ],
 "en": [
  ("What is Enteha Group?", "A team of mechanical engineers in Tehran and Isfahan specialising in fabrication and mechanical assembly to customer drawings. Our core engineers come from Sharif, IUST, K. N. Toosi and Tarbiat Modares universities and work with a network of specialist workshops."),
  ("What do you do?", "Our main service is making parts and assembling mechanical systems to your drawings. We also design and build custom machines, test rigs and industrial robots, and automate production lines."),
  ("Who is behind Enteha?", "Hassan Nasiri Khonsari (Technical & Design Director), Alireza Pirhaji (Manufacturing & Quality Lead) and Seyed Mostafa Banihashemi (Project & R&D Lead)."),
  ("Where are you, and which cities do you work in?", "Our office and partner workshops are in Tehran and Isfahan, but we work for clients across Iran."),
  ("How much does it cost and how long does it take?", "The price depends on complexity, size, accuracy and quantity. Quotes are free and usually take one to two weeks. Projects take anything from one or two weeks to about a year; for a simple special-purpose machine, design takes 1–2 months and fabrication another 1–2 months."),
  ("Do you take one-off orders?", "Yes. We take everything from a single machine or part to series production; the right quantity for a series depends on the job."),
  ("How do we get started?", "For an initial quote, send drawings, a 3D model, photos or a description. For production we prefer your signed final drawings. We quote separately for drawings prepared from a model or sample."),
  ("What support do you give after delivery?", SUPPORT["en"]),
 ],
}

# ---------------------------------------------------------------- صفحه‌ی نمونه‌کارها و درباره
PROJECTS_PAGE = {
 "fa": {"title": "پروژه‌های ساخت و مونتاژ صنعتی | گروه فنی مهندسی انتها",
        "desc": "پروژه‌های صنعتی تیم و کارگاه‌های همکار، از ساخت مجموعه‌ی آب‌بند استیل و فریم مکانیزم تا نصب پلتفرم ریلی، تجهیزات آزمون و ربات‌های متحرک.",
        "kk": "پروژه‌ها", "h1": "پروژه‌های ساخت و مونتاژ صنعتی",
        "lead": "در هر پروژه، تصاویر اجرا، جزئیات فنی و مراحل ساخت را ببینید."},
 "en": {"title": "Industrial fabrication and assembly projects | Enteha Group",
        "desc": "Explore steel assemblies, machine frames, a rail-guided platform, testing equipment and mobile robots from our team and workshop network.",
        "kk": "Projects", "h1": "Industrial fabrication and assembly projects",
        "lead": "See how the team and its workshop partners turn drawings into working assemblies."},
}

ABOUT_PAGE = {
 "fa": {"title": "درباره‌ی گروه فنی مهندسی انتها: تیم، افتخارات، پژوهش و سوابق",
        "desc": "گروه فنی مهندسی انتها: سه مهندس مکانیک از دانشگاه‌های شریف، علم و صنعت، خواجه نصیر و تربیت مدرس با شبکه‌ای از کارگاه‌ها و متخصصان همکار در تهران و اصفهان. تیم، جوایز، مقالات، مهارت‌ها و سوابق.",
        "kk": "درباره", "h1": "درباره‌ی گروه فنی مهندسی انتها",
        "team_h": "هسته‌ی اصلی تیم", "hon_h": "افتخارات و جوایز", "pub_h": "مقالات علمی", "pub_p": "مقالات مجله و کنفرانسی اعضای گروه.",
        "skills_h": "مهارت‌ها و نرم‌افزارها", "exp_h": "تجربه‌ی حرفه‌ای"},
 "en": {"title": "About Enteha Group: team, honors, research and experience",
        "desc": "Enteha Group: three mechanical engineers from Sharif, IUST, K. N. Toosi and Tarbiat Modares universities, with partner workshops and specialists in Tehran and Isfahan. Team, awards, papers, skills and experience.",
        "kk": "About", "h1": "About Enteha Group",
        "team_h": "The core team", "hon_h": "Honors & awards", "pub_h": "Publications", "pub_p": "Journal and conference papers by the team.",
        "skills_h": "Skills & software", "exp_h": "Professional experience"},
}

# ---------------------------------------------------------------- کلیپ‌ها (ویدیو روی خود سایت)
CLIPS = [
 {"slug": "outsourcing", "video": "v-outsourcing.mp4", "poster": "v-outsourcing.jpg", "date": "2026-10-31", "duration": "PT1M",
  "fa": {"title": "برون‌سپاری بی‌دردسر", "year": "۱۴۰۵",
         "desc": "قطعه‌ها را تک‌تک تحویل گرفته‌اید و همه درست به نظر می‌رسند، ولی روز مونتاژ با هم جفت نمی‌شوند؛ چون طراحی، ساخت و مونتاژ دست چند نفر مختلف بوده و کسی کل دستگاه را نمی‌دیده. در انتها کسی که طراحی می‌کند تا آخر کار بالای سر ساخت و مونتاژ می‌ماند؛ از دستگاه خاص‌منظوره و اتوماسیون خط تولید تا قطعه‌ی تیراژی."},
  "en": {"title": "Hassle-free outsourcing", "year": "2026",
         "desc": "Every part arrives and each one looks right, yet on assembly day they don't fit together — because design, fabrication and assembly were in different hands and nobody saw the whole machine. At Enteha, the person who designs it stays with fabrication and assembly to the end: from special-purpose machines and production line automation to parts in series."}},
]

# بالای صفحه‌ی اصلی
HERO = {
 "headline": {
  "fa": "<b>پیمانکار ساخت و مونتاژ مکانیکی</b> طبق نقشه‌ی شما",
  "en": "<b>Mechanical fabrication and assembly</b> to your drawings",
 },
 "lead": {
  "fa": "برای یک پروژه لازم نیست تیم مکانیک دائمی تشکیل دهید. نقشه‌ها را به ما بسپارید تا خرید، ماشین‌کاری، برش لیزر و جوشکاری را هماهنگ کنیم و مجموعه را پس از مونتاژ و آزمون تحویل دهیم.",
  "en": "Need a mechanical team for one project? Send your drawings. We coordinate sourcing, machining, laser cutting and welding, then assemble and test the unit before delivery.",
 },
 "eyebrow": {"fa": "تهران و اصفهان · پذیرش سفارش از سراسر ایران", "en": "Tehran & Isfahan · Serving all of Iran"},
}

# معرفی گروه (صفحه‌ی اصلی و صفحه‌ی درباره)
ABOUT_PARAS = [
 {
  "fa": "تخصص اصلی گروه فنی مهندسی انتها ساخت و مونتاژ مجموعه‌های مکانیکی طبق نقشه‌ی کارفرماست. سه مهندس مکانیک هسته‌ی اصلی گروه را تشکیل می‌دهند. با همکاری کارگاه‌های تهران و اصفهان، ساخت قطعات، مونتاژ و کنترل کیفیت را بر عهده می‌گیریم. طراحی و ساخت دستگاه‌های سفارشی و ربات‌های صنعتی و اتوماسیون خط تولید هم از خدمات ماست.",
  "en": "Enteha Group specialises in build-to-print fabrication and mechanical assembly. Our core team of three mechanical engineers works with partner workshops in Tehran and Isfahan to make, assemble and inspect parts to your drawings. We also design and build custom machines and industrial robots and automate production lines.",
 },
 {
  "fa": "تخصص‌های ما مکمل یکدیگرند: طراحی ماشین و ربات، مکاترونیک و اتوماسیون؛ ساخت و تولید، کامپوزیت و کنترل کیفیت؛ و طراحی مکانیزم، کنترل و رباتیک پزشکی. مدرک‌های ما از چهار دانشگاه صنعتی برتر کشور است.",
  "en": "Our backgrounds complement each other: machine and robot design, mechatronics and automation; manufacturing, composites and quality control; and mechanism design, control and medical robotics. Between us we hold degrees from four of Iran's leading technical universities.",
 },
 {
  "fa": "کارهای ما در جایزه‌ی البرز نخبگانی، جشنواره‌ی جوان خوارزمی، جشنواره‌ی طراحی صنعتی ایران و پارک علم و فناوری شریف برگزیده شده و در مجله‌های <bdi>Scientific Reports</bdi> و <bdi>International Journal of Mechanical Sciences</bdi> منتشر شده است.",
  "en": "Our work has been recognised by the Alborz Elite Prize, the Khwarizmi Youth Festival, the Iran Industrial Design Festival and Sharif Science and Technology Park, and published in Scientific Reports and the International Journal of Mechanical Sciences.",
 },
]

# جدول کنار معرفی: [عنوان، مقدار]
ABOUT_FACTS = [
 {"fa": ["مستقر در", "تهران و اصفهان"], "en": ["Based in", "Tehran & Isfahan, Iran"]},
 {"fa": ["تیم", "هسته‌ی مهندسی و شبکه‌ی همکاران"], "en": ["Team", "Core engineers + partner network"]},
 {
  "fa": ["دانشگاه‌ها", "شریف · علم و صنعت · خواجه نصیر · تربیت مدرس"],
  "en": ["Universities", "Sharif · IUST · KNTU · TMU"],
 },
 {"fa": ["دامنه‌ی کار", "ساخت، مونتاژ و کنترل کیفیت"], "en": ["Scope", "Fabrication, assembly and inspection"]},
 {"fa": ["وضعیت", "آماده‌ی پذیرش پروژه"], "en": ["Status", "Open to new projects"]},
]

# اعضای هسته‌ی تیم؛ کلیدها (h، a، m) در فیلد who پروژه‌ها، افتخارات و سوابق به کار می‌روند
PEOPLE = {
 "h": {
  "name": {"fa": "حسن نصیری خونساری", "en": "Hassan Nasiri Khonsari"},
  "role": {"fa": "مدیر فنی و طراحی", "en": "Technical & Design Director"},
  "edu": {
   "fa": "کارشناسی ارشد طراحی کاربردی، دانشگاه صنعتی شریف · کارشناسی مکانیک، دانشگاه علم و صنعت ایران",
   "en": "MSc Applied Design, Sharif University of Technology · BSc Mechanical Engineering, IUST",
  },
  "bio": {
   "fa": "طراحی مکانیکی ماشین‌ها و ربات‌های صنعتی و پیگیری ساخت، مونتاژ و راه‌اندازی آن‌ها. برگزیده‌ی شصت‌وچهارمین جایزه‌ی البرز و دو بار دارنده‌ی مقام دوم جشنواره‌ی جوان خوارزمی.",
   "en": "Mechanical design of industrial machines and robots, carried through fabrication, assembly and commissioning. Laureate of the 64th Alborz Elite Prize and twice second-place winner at the Khwarizmi Youth Festival.",
  },
  "linkedin": "https://www.linkedin.com/in/hassan-nasiri-khonsari-44bb49198/",
  "por": "por-hassan.webp",
  "av": "av-hassan.webp",
 },
 "a": {
  "name": {"fa": "علیرضا پیرحاجی", "en": "Alireza Pirhaji"},
  "role": {"fa": "سرپرست ساخت و کنترل کیفیت", "en": "Manufacturing & Quality Lead"},
  "edu": {
   "fa": "کارشناسی ارشد ساخت و تولید، دانشگاه تربیت مدرس · کارشناسی مکانیک، دانشگاه صنعتی شریف",
   "en": "MSc Manufacturing Engineering, Tarbiat Modares University · BSc Mechanical Engineering, Sharif University of Technology",
  },
  "bio": {
   "fa": "ساخت قطعات و سازه‌های صنعتی، کامپوزیت و چاپ سه‌بعدی. سرپرستی تولید ربات‌های سورتر پستی را بر عهده داشته و اکنون پیمانکاری ساخت، کنترل کیفی و مونتاژ مجموعه‌های صنعتی را انجام می‌دهد.",
   "en": "Fabrication of industrial parts and structures, composites and 3D printing. Led production of the postal sorting robots and now runs contract fabrication, quality control and assembly of industrial part sets.",
  },
  "linkedin": "https://www.linkedin.com/in/alireza-pirhaji-9a0787139/",
  "por": "por-alireza.webp",
  "av": "av-alireza.webp",
 },
 "m": {
  "name": {"fa": "سید مصطفی بنی‌هاشمی", "en": "Seyed Mostafa Banihashemi"},
  "role": {"fa": "سرپرست پروژه و تحقیق و توسعه", "en": "Project & R&D Lead"},
  "edu": {
   "fa": "کارشناسی ارشد طراحی کاربردی (دینامیک، کنترل و رباتیک)، دانشگاه صنعتی شریف · کارشناسی مکانیک، دانشگاه خواجه نصیر",
   "en": "MSc Applied Design (Dynamics, Control & Robotics), Sharif University of Technology · BSc Mechanical Engineering, K. N. Toosi University",
  },
  "bio": {
   "fa": "طراحی مکانیزم، کنترل و رباتیک پزشکی. برآورد و قیمت‌گذاری، تأمین متریال و پیگیری ساخت پروژه‌های گروه با اوست. پژوهشگر برتر دانشکده‌ی مهندسی مکانیک شریف در سال ۱۴۰۴.",
   "en": "Mechanism design, control and medical robotics. Handles estimating, procurement and fabrication follow-up for the group's projects. Named top researcher of Sharif's mechanical engineering faculty in 2025.",
  },
  "linkedin": "https://www.linkedin.com/in/mostafa-banihashemi/",
  "por": "por-mostafa.webp",
  "av": "av-mostafa.webp",
 },
}

# سه خدمت: کارت صفحه‌ی اصلی (card_h، card_p، card_list)، نمونه‌ها (examples: slug پروژه‌ها)
# و صفحه‌ی اختصاصی هر خدمت (title، desc، h1، lead، facts، what، steps، projects، faq).
# projects: [slug پروژه، عکس، عنوان، توضیح مخصوص همین خدمت]
# ترتیب نمایش در صفحه‌ها و داده‌های ساخت‌یافته
SERVICE_ORDER = ("parts-manufacturing", "custom-machines", "automation")
SERVICES = [
 {
  "slug": "custom-machines",
  "img": "p-sorter-3-m.webp",
  "examples": ["postal-sorting-robots", "knee-prosthesis-test-rig", "dual-purpose-cnc", "industrial-3d-printers"],
  "fa": {
   "card_h": "طراحی و ساخت دستگاه‌ها و ربات‌های صنعتی سفارشی",
   "card_p": "دستگاهی که برای فرآیند شما ساخته می‌شود؛ از نیازسنجی و طراحی مفهومی تا ساخت، مونتاژ و راه‌اندازی.",
   "card_list": [
    "دستگاه‌های خاص‌منظوره و تجهیزات آزمون",
    "ربات‌های صنعتی، خدماتی و متحرک",
    "طراحی مکانیزم و تحلیل مهندسی (<bdi>FEA</bdi>)",
    "دستگاه <bdi>CNC</bdi> و پرینتر سه‌بعدی صنعتی",
   ],
   "title": "طراحی و ساخت دستگاه خاص‌منظوره و ربات صنعتی سفارشی | گروه فنی مهندسی انتها",
   "desc": "طراحی و ساخت دستگاه خاص‌منظوره، تجهیزات آزمون و ربات صنعتی سفارشی، از نیازسنجی تا راه‌اندازی. تهران و اصفهان، برای کارفرمایان سراسر ایران. سفارش تک‌دستگاه و برآورد قیمت رایگان.",
   "nav": "دستگاه و ربات سفارشی",
   "h1": "طراحی و ساخت دستگاه خاص‌منظوره و ربات صنعتی سفارشی",
   "lead": [
    "گروه فنی مهندسی انتها دستگاه‌ها، ربات‌ها و تجهیزات آزمون صنعتی را برای فرآیند مشخص هر کارفرما از صفر طراحی می‌کند و می‌سازد؛ از نیازسنجی و طراحی مفهومی تا طراحی تفصیلی، تحلیل مهندسی، ساخت، مونتاژ، کنترل کیفیت و راه‌اندازی. هر جا دستگاه آماده‌ای در بازار نیست، یا دستگاه موجود با خط تولید شما جور نیست، ماشینی می‌سازیم که دقیقاً همان کار را انجام دهد.",
    "دفتر و کارگاه‌های همکار ما در تهران و اصفهان است و برای کارفرمایان سراسر ایران کار می‌کنیم. سفارش تک‌دستگاه هم می‌پذیریم و برآورد قیمت رایگان است.",
   ],
   "facts": [
    [
     "چه می‌سازیم",
     "دستگاه خاص‌منظوره، تجهیزات آزمون، ربات صنعتی و خدماتی و متحرک، دستگاه CNC و پرینتر سه‌بعدی صنعتی",
    ],
    ["دامنه‌ی کار", "نیازسنجی، طراحی، تحلیل مهندسی، ساخت، مونتاژ، کنترل کیفیت، راه‌اندازی"],
    ["ابعاد کارهای قبلی", "دستگاه‌هایی از ۱۰ تا ۲۵۰ کیلوگرم و سازه‌هایی تا حدود ۱ تا ۲ تن"],
    ["زمان معمول", "دستگاه خاص‌منظوره‌ی ساده: ۱ تا ۲ ماه طراحی و ۱ تا ۲ ماه ساخت"],
    ["تعداد سفارش", "از یک دستگاه تا تولید سری"],
    ["برآورد قیمت", "رایگان، معمولاً ظرف ۱ تا ۲ هفته"],
    ["پشتیبانی", "رفع ایراد تا ۲ ماه پس از تحویل؛ ضمانت و ارتقا طبق قرارداد"],
    ["محل", "تهران و اصفهان؛ برای سراسر ایران"],
   ],
   "what_h": "چه دستگاه‌هایی طراحی و ساخت می‌کنیم؟",
   "what": [
    [
     "دستگاه‌های خاص‌منظوره (SPM)",
     "ماشینی که فقط برای یک مرحله از فرآیند شما ساخته می‌شود، مثل دستگاه‌های تغذیه، جابه‌جایی، تفکیک، برش یا مونتاژ، وقتی دستگاه آماده‌ای برای آن در بازار نیست.",
    ],
    [
     "تجهیزات آزمون و تست",
     "دستگاه‌های آزمون مکانیکی برای آزمایشگاه‌ها و کنترل کیفیت، مطابق استانداردهایی مثل ASTM؛ از جمله دستگاه تست پروتز زانو در شش درجه‌ی آزادی.",
    ],
    [
     "ربات‌های صنعتی، خدماتی و متحرک",
     "ربات‌های سورتر و تفکیک بار، ربات‌های حمل و سرو، و ربات‌های کابلی؛ از طراحی مکانیزم و شاسی تا سیستم حرکت و کنترل.",
    ],
    [
     "رباتیک پزشکی و توانبخشی",
     "طراحی، ساخت و کنترل سیستم‌های رباتیک برای پژوهش و توانبخشی، همراه با دانشگاه‌ها و مراکز تحقیقاتی.",
    ],
    [
     "دستگاه CNC و پرینتر سه‌بعدی صنعتی",
     "طراحی سازه، انتخاب درایو و موتور، الکترونیک، فرم‌ور و راه‌اندازی کنترل؛ از پرینتر FDM با حجم کاری ۵۰۰×۵۰۰×۴۰۰ میلی‌متر تا CNC با میز حدود ۱۰۰×۱۰۰ سانتی‌متر.",
    ],
    [
     "طراحی مکانیزم و تحلیل مهندسی (FEA)",
     "بررسی استحکام، تغییرشکل و رفتار سازه و مکانیزم با تحلیل اجزای محدود، پیش از آنکه هزینه‌ی ساخت پرداخت شود.",
    ],
    [
     "مهندسی معکوس و بازطراحی",
     "تهیه‌ی نقشه از روی نمونه‌ی موجود و بازطراحی دستگاه یا قطعه‌ای که نقشه ندارد یا باید بهتر شود.",
    ],
   ],
   "steps": [
    [
     "گفت‌وگو و نیازسنجی",
     "شرح کار، نقشه، عکس یا نمونه را می‌فرستید و ظرفیت، دقت و محدودیت‌های فرآیند را با هم مشخص می‌کنیم.",
    ],
    [
     "برآورد قیمت رایگان",
     "پس از بررسی فنی و مشورت با مشاوران، معمولاً ظرف ۱ تا ۲ هفته قیمت و زمان‌بندی را اعلام می‌کنیم.",
    ],
    ["طراحی و تحلیل", "طراحی مفهومی و تفصیلی، تحلیل مهندسی و انتخاب قطعات، با تأیید شما در هر مرحله."],
    ["ساخت و مونتاژ", "ساخت در کارگاه‌های همکار و مونتاژ زیر نظر همان مهندسی که طراحی کرده است."],
    ["کنترل کیفیت و آزمون", "بازرسی ابعادی و تست عملکرد دستگاه پیش از تحویل."],
    ["تحویل، راه‌اندازی و پشتیبانی", "تحویل و راه‌اندازی دستگاه، و رفع ایراد تا ۲ ماه پس از تحویل."],
   ],
   "projects": [
    [
     "postal-sorting-robots",
     "p-sorter-3-m.webp",
     "ربات‌های سورتر پستی (۱۳۹۹ تا ۱۴۰۴)",
     "ربات‌های خودگردان تفکیک مرسولات برای شرکت ملی پست. ساخت و مونتاژ نسل‌های اول و دوم: ۵۰ دستگاه برای تهران و ۳۰ دستگاه برای کرمانشاه. طراحی نسل سوم (مکانیزم تخلیه‌ی بار، توزین، استراکچر و سیستم حرکت) در تیراژ ۲۰۰ دستگاه به تولید رسید. مقام دوم بیست‌وششمین جشنواره‌ی جوان خوارزمی.",
    ],
    [
     "knee-prosthesis-test-rig",
     "p-knee-m.webp",
     "دستگاه تست تقید و پایداری پروتز زانو (۱۴۰۰)",
     "آزمون پروتز کامل زانو در شش درجه‌ی آزادی مطابق استاندارد ASTM F1223؛ نخستین نمونه از این نوع در ایران، در حالی که معادل‌های تجاری را شرکت‌هایی مثل EndoLab و AMTI می‌سازند. طراحی مکانیکی، اتوماسیون، PLC و HMI. برگزیده‌ی جایزه‌ی البرز و جشنواره‌ی جوان خوارزمی.",
    ],
    [
     "industrial-3d-printers",
     "p-printer-3-m.webp",
     "پرینترهای سه‌بعدی FDM صنعتی (۱۳۹۹ تا ۱۴۰۲)",
     "پنج دستگاه که از صفر طراحی و ساخته شدند، تا ماشینی با حجم کاری ۵۰۰×۵۰۰×۴۰۰ میلی‌متر با بال‌اسکرو و ریل خطی صنعتی روی همه‌ی محورها؛ سازه، الکترونیک و فرم‌ور مستقل.",
    ],
    [
     "dual-purpose-cnc",
     "p-cnc-m.webp",
     "CNC صنعتی دوکاره (۱۴۰۲)",
     "CNC برای برش چوب و فلزات سبک با میز حدود ۱۰۰×۱۰۰ سانتی‌متر که با تعویض هد به پرینتر سه‌بعدی تبدیل می‌شود؛ برای کارگاه‌های کوچک و متوسط.",
    ],
    [
     "waiter-robots",
     "p-waiter-m.webp",
     "ربات‌های گارسون (۱۴۰۰)",
     "ناوگانی هفت‌تایی از ربات‌های حمل و سرو غذا؛ شاسی و سیستم حرکت برای کار پایدار روی کف ناهموار رستوران.",
    ],
    [
     "dmd-powder-feeder",
     "p-dmd-m.webp",
     "سامانه‌ی تغذیه‌ی پودر DMD (۱۳۹۸)",
     "تغذیه‌کننده‌ی پودر برای لایه‌نشانی مستقیم فلز با لیزر، با کنترل نرخ تغذیه در بازه‌ی ۱ تا ۱۰۰ گرم بر دقیقه.",
    ],
   ],
   "faq": [
    [
     "هزینه‌ی طراحی و ساخت دستگاه خاص‌منظوره چقدر است؟",
     "به پیچیدگی، ابعاد، دقت و تعداد دستگاه بستگی دارد، پس قیمت ثابتی ندارد. شرح کار را بفرستید تا برآورد قیمت رایگان را معمولاً ظرف یک تا دو هفته دریافت کنید.",
    ],
    [
     "ساخت یک دستگاه چقدر طول می‌کشد؟",
     "بسته به پروژه، از یک تا دو هفته تا حدود یک سال. برای یک دستگاه خاص‌منظوره‌ی ساده، طراحی معمولاً ۱ تا ۲ ماه و ساخت هم ۱ تا ۲ ماه طول می‌کشد.",
    ],
    [
     "سفارش تک‌دستگاه هم می‌پذیرید؟",
     "بله. از یک دستگاه تا تولید سری را می‌پذیریم؛ تعداد مناسب برای تولید سری به حجم پروژه بستگی دارد.",
    ],
    [
     "دستگاه‌هایی با چه ابعاد و وزنی ساخته‌اید؟",
     "دستگاه‌هایی از حدود ۱۰ تا ۲۵۰ کیلوگرم و سازه‌هایی تا حدود ۱ تا ۲ تن. جنس هر بخش را بر اساس کاربرد همان بخش انتخاب می‌کنیم، از فولاد و استیل ۳۱۶ تا آلومینیوم، پلاستیک‌های مهندسی و کامپوزیت.",
    ],
    [
     "مهندسی معکوس هم انجام می‌دهید؟",
     "بله. از روی دستگاه یا قطعه‌ی موجود نقشه تهیه می‌کنیم و در صورت نیاز آن را بازطراحی و بهینه می‌کنیم.",
    ],
    [
     "برآورد قیمت رایگان است؟ چقدر طول می‌کشد؟",
     "بله، برآورد قیمت رایگان است. معمولاً یک تا دو هفته طول می‌کشد، چون کارشناسان ما پیش از اعلام قیمت، کار را از نظر فنی بررسی می‌کنند و با مشاوران گروه مشورت می‌کنند تا قیمت و زمان اعلام‌شده واقعی باشد.",
    ],
    [
     "برای شروع چه اطلاعاتی لازم است؟ چه فرمت‌هایی از نقشه را می‌پذیرید؟",
     "برای برآورد اولیه، نقشه یا مدل (STEP، DWG، DXF، SolidWorks یا PDF)، عکس، طرح دستی یا شرح کار را بفرستید. اگر نمونه‌ی فیزیکی دارید، امکان مهندسی معکوس هم هست. هزینه‌ی تهیه‌ی نقشه‌ی ساخت را جداگانه اعلام می‌کنیم.",
    ],
    [
     "بعد از تحویل چه پشتیبانی‌ای دارید؟",
     SUPPORT["fa"],
    ],
    [
     "فقط در تهران و اصفهان کار می‌کنید؟",
     "خیر. دفتر و کارگاه‌های همکار ما در تهران و اصفهان است، ولی برای کارفرمایان سراسر ایران کار می‌کنیم.",
    ],
   ],
  },
  "en": {
   "card_h": "Custom industrial machines & robots",
   "card_p": "A machine built for your process — from requirements and concept design to fabrication, assembly and commissioning.",
   "card_list": [
    "Special-purpose machines and test rigs",
    "Industrial, service and mobile robots",
    "Mechanism design and engineering analysis (FEA)",
    "CNC machines and industrial 3D printers",
   ],
   "title": "Custom Special-Purpose Machines & Industrial Robots — Design and Build | Enteha Group",
   "desc": "Design and fabrication of special-purpose machines, test rigs and custom industrial robots, from requirements to commissioning. Based in Tehran and Isfahan, serving clients across Iran. One-off machines welcome; free quotes.",
   "nav": "Custom machines & robots",
   "h1": "Custom special-purpose machines and industrial robots",
   "lead": [
    "Enteha Group designs and builds industrial machines, robots and test equipment from scratch for each client's specific process — from requirements and concept design through detailed design, engineering analysis, fabrication, assembly, quality control and commissioning. Where no off-the-shelf machine exists, or the available ones do not fit your line, we build one that does exactly that job.",
    "Our office and partner workshops are in Tehran and Isfahan, and we work for clients across Iran. We take one-off orders, and quotes are free.",
   ],
   "facts": [
    [
     "What we build",
     "Special-purpose machines, test rigs, industrial, service and mobile robots, CNC machines and industrial 3D printers",
    ],
    ["Scope", "Requirements, design, engineering analysis, fabrication, assembly, quality control, commissioning"],
    ["Size of past work", "Machines from 10 to 250 kg and structures of about 1–2 tonnes"],
    ["Typical timeline", "Simple special-purpose machine: 1–2 months design and 1–2 months fabrication"],
    ["Order size", "From a single machine to series production"],
    ["Quote", "Free, usually within 1–2 weeks"],
    ["Support", "Faults fixed for 2 months after delivery; warranty and upgrades by contract"],
    ["Location", "Tehran and Isfahan; serving all of Iran"],
   ],
   "what_h": "What machines do we design and build?",
   "what": [
    [
     "Special-purpose machines (SPM)",
     "A machine built for one step of your process — feeding, handling, sorting, cutting or assembly — when there is no ready-made machine for it on the market.",
    ],
    [
     "Test rigs and test equipment",
     "Mechanical test machines for laboratories and quality control, built to standards such as ASTM — including a six-degree-of-freedom knee prosthesis test rig.",
    ],
    [
     "Industrial, service and mobile robots",
     "Sorting robots, delivery and serving robots, and cable-driven robots — from mechanism and chassis design to drive and control systems.",
    ],
    [
     "Medical and rehabilitation robotics",
     "Design, fabrication and control of robotic systems for research and rehabilitation, together with universities and research centres.",
    ],
    [
     "CNC machines and industrial 3D printers",
     "Structure design, drive and motor selection, electronics, firmware and control set-up — from an FDM printer with a 500 × 500 × 400 mm build volume to a CNC with a table of about 100 × 100 cm.",
    ],
    [
     "Mechanism design and engineering analysis (FEA)",
     "Checking the strength, deflection and behaviour of structures and mechanisms with finite element analysis before money is spent on fabrication.",
    ],
    [
     "Reverse engineering and redesign",
     "Drawings made from an existing sample, and redesign of a machine or part that has no drawings or needs to be improved.",
    ],
   ],
   "steps": [
    [
     "Discussion and requirements",
     "You send a description, drawings, photos or a sample, and together we pin down capacity, accuracy and process constraints.",
    ],
    [
     "Free quote",
     "After a technical review and consultation with our advisers, we usually send the price and schedule within 1–2 weeks.",
    ],
    [
     "Design and analysis",
     "Concept and detailed design, engineering analysis and component selection, with your approval at each stage.",
    ],
    [
     "Fabrication and assembly",
     "Fabrication in our partner workshops and assembly supervised by the same engineer who designed it.",
    ],
    ["Quality control and testing", "Dimensional inspection and functional testing before delivery."],
    [
     "Delivery, commissioning and support",
     "Delivery and commissioning, and faults fixed for 2 months after delivery.",
    ],
   ],
   "projects": [
    [
     "postal-sorting-robots",
     "p-sorter-3-m.webp",
     "Postal sorting robots (2020–2025)",
     "Autonomous parcel-sorting robots for Iran Post. We built and assembled generations 1 and 2: 50 units for Tehran and 30 for Kermanshah. Our generation 3 design (unloading mechanism, weighing, structure and drive system) went into production in a run of 200 units. Second place at the 26th Khwarizmi Youth Festival.",
    ],
    [
     "knee-prosthesis-test-rig",
     "p-knee-m.webp",
     "Knee prosthesis constraint & stability test rig (2021)",
     "Tests total knee prostheses in six degrees of freedom to ASTM F1223 — the first rig of its kind made in Iran, where commercial equivalents come from companies such as EndoLab and AMTI. Mechanical design, automation, PLC and HMI. Recognised by the Alborz Elite Prize and the Khwarizmi Youth Festival.",
    ],
    [
     "industrial-3d-printers",
     "p-printer-3-m.webp",
     "Industrial FDM 3D printers (2020–2023)",
     "Five machines designed and built from scratch, up to a 500 × 500 × 400 mm build volume with industrial ball screws and linear rails on every axis; our own structure, electronics and firmware.",
    ],
    [
     "dual-purpose-cnc",
     "p-cnc-m.webp",
     "Dual-purpose industrial CNC (2023)",
     "A CNC for cutting wood and light metals with a table of about 100 × 100 cm that becomes a 3D printer by swapping the head; built for small and medium workshops.",
    ],
    [
     "waiter-robots",
     "p-waiter-m.webp",
     "Waiter robots (2021)",
     "A fleet of seven food delivery and serving robots, with a chassis and drive system designed to stay stable on uneven restaurant floors.",
    ],
    [
     "dmd-powder-feeder",
     "p-dmd-m.webp",
     "DMD powder feeder (2019)",
     "A powder feeder for laser direct metal deposition, controlling the feed rate between 1 and 100 g/min.",
    ],
   ],
   "faq": [
    [
     "How much does a special-purpose machine cost?",
     "It depends on complexity, size, accuracy and quantity, so there is no fixed price. Send us a description and you will usually receive a free quote within one to two weeks.",
    ],
    [
     "How long does it take to build a machine?",
     "Depending on the project, anything from one or two weeks to about a year. For a simple special-purpose machine, design usually takes 1–2 months and fabrication another 1–2 months.",
    ],
    [
     "Do you take orders for a single machine?",
     "Yes. We take everything from a single machine to series production; the right quantity for a series depends on the project.",
    ],
    [
     "What sizes and weights have you built?",
     "Machines from about 10 to 250 kg and structures of about 1–2 tonnes. We choose the material of each part for its application — from steel and 316 stainless to aluminium, engineering plastics and composites.",
    ],
    [
     "Do you do reverse engineering?",
     "Yes. We produce drawings from an existing machine or part and, where needed, redesign and improve it.",
    ],
    [
     "Is the quote free? How long does it take?",
     "Yes, quotes are free. A quote usually takes one to two weeks, because our engineers review the job technically and consult the group's advisers before giving a price, so that the price and schedule we quote are realistic.",
    ],
    [
     "What do you need to get started? Which drawing formats do you accept?",
     "For an initial quote, send drawings or models (STEP, DWG, DXF, SolidWorks or PDF), photos, sketches or a description. We can also reverse-engineer a physical sample. We quote separately for preparing manufacturing drawings.",
    ],
    [
     "What support do you give after delivery?",
     SUPPORT["en"],
    ],
    [
     "Do you only work in Tehran and Isfahan?",
     "No. Our office and partner workshops are in Tehran and Isfahan, but we work for clients across Iran.",
    ],
   ],
  },
 },
 {
  "slug": "automation",
  "img": "p-cnc-panel-open-m.webp",
  "examples": ["knee-prosthesis-test-rig", "postal-sorting-robots", "dual-purpose-cnc"],
  "fa": {
   "card_h": "اتوماسیون خط تولید",
   "card_p": "خودکارسازی مراحل دستی و نیمه‌خودکار خط تولید: طراحی کنترل، برنامه‌نویسی <bdi>PLC</bdi>، طراحی <bdi>HMI</bdi> و یکپارچه‌سازی با تجهیزات موجود.",
   "card_list": [
    "برنامه‌نویسی <bdi>PLC</bdi> (دلتا، زیمنس) و <bdi>HMI</bdi>",
    "کنترل حرکت با درایوهای سروو و استپر",
    "سنسور، سامانه‌ی توزین و اندازه‌گیری",
    "تابلوهای برق و کنترل",
    "طراحی خط تولید و ایستگاه‌های مونتاژ",
   ],
   "title": "اتوماسیون خط تولید، برنامه‌نویسی PLC و ساخت تابلو کنترل | گروه فنی مهندسی انتها",
   "desc": "خودکارسازی مراحل دستی و نیمه‌خودکار خط تولید: طراحی کنترل، برنامه‌نویسی PLC دلتا و زیمنس، HMI، کنترل حرکت با سروو و استپر، توزین و تابلو برق. تهران و اصفهان، برای سراسر ایران.",
   "nav": "اتوماسیون خط تولید",
   "h1": "اتوماسیون خط تولید و طراحی سیستم کنترل",
   "lead": [
    "گروه فنی مهندسی انتها مراحل دستی و نیمه‌خودکار خط تولید را خودکار می‌کند: طراحی سیستم کنترل، برنامه‌نویسی PLC (دلتا و زیمنس)، طراحی HMI، کنترل حرکت با درایوهای سروو و استپر، سنسور و سامانه‌ی توزین و اندازه‌گیری، ساخت تابلو برق و کنترل، و یکپارچه‌سازی با تجهیزات موجود شما. چون طراحی مکانیکی و ساخت را هم خودمان انجام می‌دهیم، بخش مکانیکی و کنترلی اتوماسیون را یک تیم و به‌صورت هماهنگ طراحی می‌کند.",
    "دفتر و کارگاه‌های همکار ما در تهران و اصفهان است و برای کارفرمایان سراسر ایران کار می‌کنیم. برآورد قیمت رایگان است.",
   ],
   "facts": [
    [
     "چه انجام می‌دهیم",
     "طراحی کنترل، PLC و HMI، کنترل حرکت، توزین و اندازه‌گیری، تابلو برق، طراحی خط و ایستگاه مونتاژ",
    ],
    ["برندهای PLC", "دلتا (Delta) و زیمنس (Siemens)"],
    ["کنترل حرکت", "درایوهای سروو و استپر"],
    ["تجهیزات موجود", "یکپارچه‌سازی با دستگاه‌ها و خط فعلی شما"],
    ["زمان معمول", "از ۱ تا ۲ هفته تا چند ماه، بسته به پروژه"],
    ["برآورد قیمت", "رایگان، معمولاً ظرف ۱ تا ۲ هفته"],
    ["پشتیبانی", "رفع ایراد تا ۲ ماه پس از تحویل؛ ضمانت و ارتقا طبق قرارداد"],
    ["محل", "تهران و اصفهان؛ برای سراسر ایران"],
   ],
   "what_h": "در اتوماسیون چه کارهایی انجام می‌دهیم؟",
   "what": [
    [
     "طراحی سیستم کنترل و معماری اتوماسیون",
     "تعیین ترتیب کار، سنسورها، عملگرها و منطق کنترل برای اینکه یک مرحله یا کل خط بدون دخالت دستی کار کند.",
    ],
    [
     "برنامه‌نویسی PLC (دلتا و زیمنس) و طراحی HMI",
     "نوشتن برنامه‌ی PLC و طراحی صفحه‌ی اپراتور (HMI) برای فرمان، تنظیم و نمایش وضعیت دستگاه.",
    ],
    [
     "کنترل حرکت با سروو و استپر",
     "انتخاب و راه‌اندازی موتور و درایو برای حرکت‌های دقیق و تکرارپذیر در دستگاه‌ها و خطوط.",
    ],
    [
     "سنسور، سامانه‌ی توزین و اندازه‌گیری",
     "افزودن اندازه‌گیری و توزین به فرآیند برای کنترل کیفیت و تفکیک خودکار؛ مثل سامانه‌ی توزین ربات‌های سورتر پستی.",
    ],
    ["تابلوهای برق و کنترل", "طراحی و ساخت تابلو برق و فرمان دستگاه‌ها."],
    ["طراحی خط تولید و ایستگاه‌های مونتاژ", "طراحی جانمایی و ایستگاه‌های کاری برای افزایش ظرفیت و کاهش کار دستی."],
    ["یکپارچه‌سازی با تجهیزات موجود", "اتصال دستگاه‌های جدید به خط و تجهیزات فعلی، به‌جای تعویض کل خط."],
   ],
   "steps": [
    ["بررسی و نیازسنجی", "بررسی مرحله‌ای که باید خودکار شود، ظرفیت، دقت و تجهیزات موجود."],
    ["برآورد قیمت رایگان", "پس از بررسی فنی و مشورت با مشاوران، معمولاً ظرف ۱ تا ۲ هفته."],
    ["طراحی کنترل و مکانیک", "معماری کنترل، انتخاب PLC، درایو و سنسورها، و طراحی بخش‌های مکانیکی لازم."],
    ["ساخت تابلو و برنامه‌نویسی", "ساخت تابلو برق و کنترل، برنامه‌نویسی PLC و طراحی HMI."],
    ["نصب و راه‌اندازی", "نصب روی خط، یکپارچه‌سازی با تجهیزات موجود و تست."],
    ["پشتیبانی", "رفع ایراد تا ۲ ماه پس از تحویل؛ ضمانت و ارتقا طبق قرارداد."],
   ],
   "projects": [
    [
     "knee-prosthesis-test-rig",
     "p-knee-m.webp",
     "دستگاه تست تقید و پایداری پروتز زانو (۱۴۰۰)",
     "ساخت تابلو برق، معماری اتوماسیون، برنامه‌نویسی PLC و توسعه‌ی HMI برای دستگاهی که پروتز زانو را در شش درجه‌ی آزادی مطابق ASTM F1223 آزمون می‌کند.",
    ],
    [
     "postal-sorting-robots",
     "p-sorter-3-m.webp",
     "ربات‌های سورتر پستی (۱۳۹۹ تا ۱۴۰۴)",
     "سامانه‌ی توزین، مکانیزم تخلیه و سیستم حرکت ربات‌های تفکیک مرسولات شرکت ملی پست؛ نسل سوم در تیراژ ۲۰۰ دستگاه تولید شد.",
    ],
    [
     "dual-purpose-cnc",
     "p-cnc-panel-open-m.webp",
     "تابلو برق CNC صنعتی دوکاره (۱۴۰۲)",
     "انتخاب درایوها و موتورها، ساخت تابلو برق و راه‌اندازی کنترل با G-Code برای CNC با میز حدود ۱۰۰×۱۰۰ سانتی‌متر.",
    ],
    [
     "dmd-powder-feeder",
     "p-dmd-m.webp",
     "سامانه‌ی تغذیه‌ی پودر DMD (۱۳۹۸)",
     "پیاده‌سازی کامل الکترونیک، کنترل و منطق دستگاه، با کنترل نرخ تغذیه‌ی پودر در بازه‌ی ۱ تا ۱۰۰ گرم بر دقیقه.",
    ],
   ],
   "faq": [
    [
     "با چه برندهایی از PLC کار می‌کنید؟",
     "با PLCهای دلتا (Delta) و زیمنس (Siemens). برنامه‌نویسی PLC و طراحی HMI را خودمان انجام می‌دهیم.",
    ],
    [
     "می‌توانید دستگاه‌های فعلی ما را هم خودکار کنید؟",
     "بله. یکپارچه‌سازی با تجهیزات موجود بخشی از کار ماست؛ لازم نیست کل خط عوض شود.",
    ],
    ["تابلو برق و کنترل هم می‌سازید؟", "بله. طراحی و ساخت تابلوهای برق و کنترل دستگاه‌ها را انجام می‌دهیم."],
    [
     "اتوماسیون یک مرحله از خط چقدر طول می‌کشد؟",
     "به اندازه و پیچیدگی کار بستگی دارد؛ از یک تا دو هفته برای کارهای کوچک تا چند ماه برای پروژه‌های بزرگ‌تر. زمان دقیق را همراه برآورد قیمت اعلام می‌کنیم.",
    ],
    [
     "بخش مکانیکی اتوماسیون را هم انجام می‌دهید؟",
     "بله. طراحی مکانیکی، ساخت و مونتاژ را هم خودمان انجام می‌دهیم، پس مکانیک و کنترل را یک تیم هماهنگ طراحی می‌کند.",
    ],
    [
     "برآورد قیمت رایگان است؟ چقدر طول می‌کشد؟",
     "بله، برآورد قیمت رایگان است. معمولاً یک تا دو هفته طول می‌کشد، چون کارشناسان ما پیش از اعلام قیمت، کار را از نظر فنی بررسی می‌کنند و با مشاوران گروه مشورت می‌کنند تا قیمت و زمان اعلام‌شده واقعی باشد.",
    ],
    [
     "برای شروع چه اطلاعاتی لازم است؟ چه فرمت‌هایی از نقشه را می‌پذیرید؟",
     "برای برآورد اولیه، نقشه یا مدل (STEP، DWG، DXF، SolidWorks یا PDF)، عکس، طرح دستی یا شرح کار را بفرستید. اگر نمونه‌ی فیزیکی دارید، امکان مهندسی معکوس هم هست. هزینه‌ی تهیه‌ی نقشه‌ی ساخت را جداگانه اعلام می‌کنیم.",
    ],
    [
     "بعد از تحویل چه پشتیبانی‌ای دارید؟",
     SUPPORT["fa"],
    ],
    [
     "فقط در تهران و اصفهان کار می‌کنید؟",
     "خیر. دفتر و کارگاه‌های همکار ما در تهران و اصفهان است، ولی برای کارفرمایان سراسر ایران کار می‌کنیم.",
    ],
   ],
  },
  "en": {
   "card_h": "Production line automation",
   "card_p": "Automating the manual and semi-automatic steps of your line: control design, PLC programming, HMI and integration with existing equipment.",
   "card_list": [
    "PLC programming (Delta, Siemens) and HMI",
    "Motion control with servo and stepper drives",
    "Sensors, weighing and measurement systems",
    "Electrical and control cabinets",
    "Production line and assembly station design",
   ],
   "title": "Production Line Automation, PLC Programming & Control Cabinets | Enteha Group",
   "desc": "Automating manual and semi-automatic production steps: control design, Delta and Siemens PLC programming, HMI, servo and stepper motion control, weighing and control cabinets. Tehran and Isfahan, serving all of Iran.",
   "nav": "Production line automation",
   "h1": "Production line automation and control system design",
   "lead": [
    "Enteha Group automates the manual and semi-automatic steps of production lines: control system design, PLC programming (Delta and Siemens), HMI design, servo and stepper motion control, sensors and weighing and measurement systems, electrical and control cabinets, and integration with your existing equipment. Because we also do the mechanical design and fabrication, one team designs the mechanical and control sides of the automation together.",
    "Our office and partner workshops are in Tehran and Isfahan, and we work for clients across Iran. Quotes are free.",
   ],
   "facts": [
    [
     "What we do",
     "Control design, PLC and HMI, motion control, weighing and measurement, control cabinets, line and assembly station design",
    ],
    ["PLC brands", "Delta and Siemens"],
    ["Motion control", "Servo and stepper drives"],
    ["Existing equipment", "Integration with your current machines and line"],
    ["Typical timeline", "From 1–2 weeks to several months, depending on the project"],
    ["Quote", "Free, usually within 1–2 weeks"],
    ["Support", "Faults fixed for 2 months after delivery; warranty and upgrades by contract"],
    ["Location", "Tehran and Isfahan; serving all of Iran"],
   ],
   "what_h": "What do we do in automation?",
   "what": [
    [
     "Control system design and automation architecture",
     "Defining the sequence, sensors, actuators and control logic so that one step or a whole line runs without manual work.",
    ],
    [
     "PLC programming (Delta, Siemens) and HMI design",
     "Writing the PLC program and designing the operator screen (HMI) to command, adjust and monitor the machine.",
    ],
    [
     "Motion control with servo and stepper drives",
     "Selecting and commissioning motors and drives for precise, repeatable motion in machines and lines.",
    ],
    [
     "Sensors, weighing and measurement systems",
     "Adding measurement and weighing to the process for quality control and automatic sorting — such as the weighing system of the postal sorting robots.",
    ],
    ["Electrical and control cabinets", "Design and build of machine power and control cabinets."],
    [
     "Production line and assembly station design",
     "Layout and workstation design to raise capacity and reduce manual work.",
    ],
    [
     "Integration with existing equipment",
     "Connecting new machines to your current line and equipment instead of replacing the whole line.",
    ],
   ],
   "steps": [
    ["Review and requirements", "Reviewing the step to automate, capacity, accuracy and existing equipment."],
    ["Free quote", "After a technical review and consultation with our advisers, usually within 1–2 weeks."],
    [
     "Control and mechanical design",
     "Control architecture, choice of PLC, drives and sensors, and design of the mechanical parts needed.",
    ],
    ["Cabinet build and programming", "Building the control cabinet, PLC programming and HMI design."],
    [
     "Installation and commissioning",
     "Installation on the line, integration with existing equipment and testing.",
    ],
    ["Support", "Faults fixed for 2 months after delivery; warranty and upgrades by contract."],
   ],
   "projects": [
    [
     "knee-prosthesis-test-rig",
     "p-knee-m.webp",
     "Knee prosthesis constraint & stability test rig (2021)",
     "Electrical cabinet fabrication, automation architecture, PLC programming and HMI development for a rig that tests knee prostheses in six degrees of freedom to ASTM F1223.",
    ],
    [
     "postal-sorting-robots",
     "p-sorter-3-m.webp",
     "Postal sorting robots (2020–2025)",
     "Weighing system, unloading mechanism and drive system of Iran Post's parcel-sorting robots; generation 3 went into production in a run of 200 units.",
    ],
    [
     "dual-purpose-cnc",
     "p-cnc-panel-open-m.webp",
     "Control cabinet of a dual-purpose industrial CNC (2023)",
     "Drive and motor selection, control cabinet build and G-code control set-up for a CNC with a table of about 100 × 100 cm.",
    ],
    [
     "dmd-powder-feeder",
     "p-dmd-m.webp",
     "DMD powder feeder (2019)",
     "Complete electronics, control and machine logic, controlling the powder feed rate between 1 and 100 g/min.",
    ],
   ],
   "faq": [
    [
     "Which PLC brands do you work with?",
     "Delta and Siemens PLCs. We do the PLC programming and HMI design ourselves.",
    ],
    [
     "Can you automate the machines we already have?",
     "Yes. Integration with existing equipment is part of what we do; there is no need to replace the whole line.",
    ],
    [
     "Do you build electrical and control cabinets?",
     "Yes. We design and build machine power and control cabinets.",
    ],
    [
     "How long does it take to automate one step of a line?",
     "It depends on the size and complexity of the job — from one or two weeks for small jobs to several months for larger projects. We give the exact schedule with the quote.",
    ],
    [
     "Do you also handle the mechanical side?",
     "Yes. We also do the mechanical design, fabrication and assembly, so one team designs the mechanics and the controls together.",
    ],
    [
     "Is the quote free? How long does it take?",
     "Yes, quotes are free. A quote usually takes one to two weeks, because our engineers review the job technically and consult the group's advisers before giving a price, so that the price and schedule we quote are realistic.",
    ],
    [
     "What do you need to get started? Which drawing formats do you accept?",
     "For an initial quote, send drawings or models (STEP, DWG, DXF, SolidWorks or PDF), photos, sketches or a description. We can also reverse-engineer a physical sample. We quote separately for preparing manufacturing drawings.",
    ],
    [
     "What support do you give after delivery?",
     SUPPORT["en"],
    ],
    [
     "Do you only work in Tehran and Isfahan?",
     "No. Our office and partner workshops are in Tehran and Isfahan, but we work for clients across Iran.",
    ],
   ],
  },
 },
 {
  "slug": "parts-manufacturing",
  "img": "p-platform-m.webp",
  "examples": ["rail-guided-test-platform", "injection-mould"],
  "fa": {
   "card_h": "ساخت و مونتاژ مکانیکی طبق نقشه",
   "card_p": "برای استعلام ساخت قطعات صنعتی یا یک دستگاه کامل، نقشه و تعداد را بفرستید. اگر قطعات باید مونتاژشده تحویل شوند، نقشه‌ی مونتاژ و ابعاد حساس محل اتصال را هم ضمیمه کنید.",
   "card_list": [
    "ساخت شاسی و مونتاژ زیرمجموعه‌های دستگاه",
    "ماشین‌کاری <bdi>CNC</bdi>، برش لیزر، خم‌کاری و نورد",
    "سازه‌های جوشی فولادی و استیل ۳۱۶",
    "محفظه و مخزن تحت فشار",
    "قالب تزریق پلاستیک",
    "بازرسی ابعادی و جوش و آزمون عملکرد",
   ],
   "title": "سفارش ساخت قطعات صنعتی و مونتاژ طبق نقشه در تهران و اصفهان | انتها",
   "desc": "برای استعلام قیمت ساخت قطعه، شاسی یا مجموعه‌ی مکانیکی، نقشه و تعداد را بفرستید. انتها تأمین مواد، ماشین‌کاری CNC، جوشکاری، مونتاژ و آزمون را هماهنگ می‌کند.",
   "nav": "ساخت قطعات و مونتاژ مکانیکی",
   "h1": "برون‌سپاری ساخت و مونتاژ دستگاه طبق نقشه",
   "lead": [
    "اگر طراحی دستگاه را انجام داده‌اید، می‌توانید ساخت یک زیرمجموعه یا تمام بخش مکانیکی را با یک قرارداد به انتها بسپارید. ما مواد اولیه و قطعات استاندارد را می‌خریم، کارگاه‌ها را انتخاب می‌کنیم و مجموعه را پس از مونتاژ، بازرسی و آزمون عملکرد تحویل می‌دهیم.",
    "برای نمونه، مجموعه‌های ورقی با شکل‌های متفاوت ساخته‌ایم. ابتدا ورق‌ها را با لیزر برش دادیم و خم کردیم. بعد از جوشکاری، قطعات را طبق نقشه با پیچ و مهره به هم بستیم و مجموعه‌ها را مونتاژشده تحویل دادیم.",
   ],
   "facts": [
    ["خروجی سفارش", "مجموعه‌ی مکانیکی مونتاژشده یا قطعات جداگانه طبق سفارش"],
    ["فرآیندها", "ماشین‌کاری CNC، برش لیزر، خم‌کاری، نورد، جوشکاری، قالب‌سازی، چاپ سه‌بعدی"],
    ["مواد", "فولاد St37، استیل ۳۰۴ و ۳۱۶ و سایر مواد پس از بررسی مشخصات فنی"],
    ["ابعاد کارهای قبلی", "از قطعه‌های کوچک تا سازه‌هایی حدود ۱ تا ۲ تن"],
    ["تعداد سفارش", "تک‌نمونه تا تیراژی"],
    ["نقشه", "برای ساخت، ترجیحاً نقشه‌ی نهایی و امضاشده‌ی کارفرما"],
    ["کنترل کیفیت", "بازرسی ابعادی و جوش، کنترل تلرانس‌ها و آزمون عملکرد مجموعه"],
    ["برآورد قیمت", "رایگان، معمولاً ظرف ۱ تا ۲ هفته"],
    ["محل", "تهران و اصفهان؛ برای سراسر ایران"],
   ],
   "what_h": "پیمانکاری ساخت و مونتاژ شامل چه کارهایی است؟",
   "what": [
    ["مونتاژ مکانیکی طبق نقشه‌ی کارفرما", "شاسی و قطعات را طبق نقشه‌های ساخت آماده می‌کنیم و هنگام مونتاژ، نحوه‌ی قرارگیری و جفت‌شدن قطعات را بررسی می‌کنیم."],
    ["خرید مواد اولیه و قطعات استاندارد", "طبق مشخصات سفارش، مواد اولیه، بلبرینگ، موتور، گیربکس، ریل و واگن، پیچ و مهره و تجهیزات پنوماتیک را تأمین می‌کنیم."],
    ["عملیات حرارتی و پوشش سطحی", "در صورت نیاز قطعه، کارگاه مناسب را انتخاب می‌کنیم و عملیات حرارتی و پوشش سطحی را طبق مشخصات نقشه پیگیری می‌کنیم."],
    ["ماشین‌کاری CNC", "تراش و فرز CNC طبق نقشه و تلرانس‌های شما، با امکان ماشین‌کاری چهارمحور."],
    ["برش لیزر، خم‌کاری و نورد ورق", "ساخت قطعه‌های ورقی، بدنه و پوشش دستگاه‌ها."],
    [
     "سازه‌های جوشی فولادی و استیل ۳۱۶",
     "شاسی، استراکچر، سکو و سازه‌های بزرگ، تا حدود ۱ تا ۲ تن؛ همراه با نصب در محل در صورت نیاز.",
    ],
    ["محفظه و مخزن تحت فشار", "برای یکی از کارفرمایان، محفظه‌ی تحت فشار را طبق نقشه ساختیم."],
    ["قالب تزریق پلاستیک", "طراحی و ماشین‌کاری قالب تزریق پلاستیک."],
    ["چاپ سه‌بعدی قطعه و نمونه", "برای نمونه‌سازی چهار چاپگر FDM در اختیار داریم که یکی از آن‌ها چندرنگ است. چاپ رزینی (DLP) هم امکان‌پذیر است."],
    ["بازرسی ابعادی و جوش (GD&amp;T)", "کنترل ابعاد، تلرانس‌های هندسی و کیفیت جوش پیش از تحویل."],
    ["مهندسی معکوس", "تهیه‌ی نقشه از روی قطعه‌ی موجود، وقتی نقشه در دست نیست."],
   ],
   "steps": [
    ["ارسال نقشه یا نمونه", "نقشه‌های قطعات و مونتاژ، تعداد مورد نیاز و محدوده‌ی کار را بفرستید. برای ساخت قطعه از روی نمونه، عکس یا نمونه‌ی فیزیکی هم می‌پذیریم."],
    ["برآورد قیمت رایگان", "بررسی نقشه، فرآیند ساخت و جنس مناسب؛ معمولاً ظرف ۱ تا ۲ هفته."],
    [
     "بازبینی نقشه برای ساخت و مونتاژ",
     "ترجیح می‌دهیم طبق نقشه‌ی نهایی و امضاشده‌ی شما بسازیم. قابلیت ساخت و جفت‌شدن قطعات را بررسی می‌کنیم و اگر تغییری لازم باشد، پیش از اجرا تأیید شما را می‌گیریم.",
    ],
    ["تأمین، ساخت و مونتاژ", "مواد و قطعات استاندارد را می‌خریم. ماشین‌کاری، عملیات حرارتی و پوشش سطحی مورد نیاز را با کارگاه‌های تهران و اصفهان هماهنگ می‌کنیم و قطعات را طبق نقشه مونتاژ می‌کنیم."],
    ["کنترل کیفیت و آزمون عملکرد", "ابعاد، تلرانس‌ها و کیفیت جوش را کنترل می‌کنیم و عملکرد مجموعه‌ی مونتاژشده را پیش از تحویل می‌آزماییم."],
    ["تحویل", "پس از بازرسی، مجموعه را مونتاژشده تحویل می‌دهیم. اگر نصب در محل هم می‌خواهید، هنگام استعلام اعلام کنید."],
   ],
   "projects": [
    ["stainless-seal", "p-seal-3.webp", "مجموعه‌ی آب‌بند استیل ۳۰۴", "پس از جوش آرگون، سطح جوش با مایع نافذ (PT) بررسی شد و ابعاد نهایی را با نقشه تطبیق دادیم."],
    ["mechanism-frame-st37", "p-frame-st37.webp", "فریم مکانیزم از فولاد St37", "ورق نازک برای رزوه‌کاری ضخامت کافی نداشت. با نصب مهره‌پرچ، اتصال بازشدنی را بدون افزایش ضخامت ورق ساختیم."],
    [
     "rail-guided-test-platform",
     "p-platform-m.webp",
     "پلتفرم متحرک ریلی روی استخر (۱۴۰۳)",
     "سازه‌ی سکو و اتاقک را طراحی کردیم و ساختیم. در این پروژه نصب هم با ما بود و مجموعه را در محل کارفرما روی استخر آزمون تصفیه‌ی آب نصب کردیم.",
    ],
    ["injection-mould", "p-mold-m.webp", "قالب تزریق پلاستیک (۱۳۹۹)", "طراحی و ماشین‌کاری قالب تزریق پلاستیک."],
    [
     "postal-sorting-robots",
     "p-sorter-1-m.webp",
     "تولید سری ربات‌های سورتر پستی",
     "ساخت و مونتاژ ۸۰ ربات برای شرکت ملی پست (۵۰ دستگاه برای تهران و ۳۰ دستگاه برای کرمانشاه).",
    ],
   ],
   "faq": [
    ["آیا می‌توانیم فقط بخش مکانیکی دستگاه را برون‌سپاری کنیم؟", "بله. از خرید مواد و قطعات استاندارد تا ساخت و تحویل مجموعه‌ی مونتاژشده را بر عهده می‌گیریم. برق، کنترل و یکپارچه‌سازی نهایی می‌تواند با تیم شما باشد."],
    ["برق و کنترل دستگاه را هم می‌توانیم به شما بسپاریم؟", "بله، در صورت درخواست شما ساخت تابلو برق و اجرای سیستم کنترل را هم در برآورد می‌آوریم. در پروژه‌های دستگاه تست تقید پروتز زانو و دستگاه <bdi>CNC</bdi> صنعتی دوکاره، ساخت تابلو برق و اجرای کنترل دستگاه هم با ما بود."],
    [
     "سفارش تکی هم می‌پذیرید؟",
     "بله. تک‌نمونه و تیراژی هر دو را می‌پذیریم؛ تعداد مناسب برای تولید تیراژی به حجم کار بستگی دارد.",
    ],
    [
     "با چه موادی کار می‌کنید؟",
     "جنس هر قطعه را بر اساس کاربرد همان قطعه انتخاب می‌کنیم: از فولاد و استیل ضدزنگ ۳۱۶ تا آلومینیوم، پلاستیک‌های مهندسی و کامپوزیت. اگر جنس در نقشه مشخص است، طبق نقشه می‌سازیم.",
    ],
    [
     "قطعه‌ها و سازه‌های بزرگ هم می‌سازید؟",
     "بله. سازه‌هایی تا حدود ۱ تا ۲ تن ساخته‌ایم و در صورت نیاز نصب در محل را هم انجام می‌دهیم.",
    ],
    [
     "کیفیت قطعه‌ها را چطور کنترل می‌کنید؟",
     "ابعاد، تلرانس‌های هندسی (GD&amp;T) و کیفیت جوش را بررسی می‌کنیم و عملکرد مجموعه را پیش از تحویل آزمایش می‌کنیم. شما هم می‌توانید آن را جداگانه بررسی کنید.",
    ],
    [
     "فقط فایل اسمبلی <bdi>SolidWorks</bdi> داریم. نقشه‌ی دوبعدی ساخت هم تهیه می‌کنید؟",
     "بله. برای ساخت، نقشه‌های نهایی و امضاشده‌ی شما را ترجیح می‌دهیم تا مبنای کار روشن باشد. اگر فقط مدل سه‌بعدی دارید، به درخواست شما نقشه‌های دوبعدی ساخت را با هزینه‌ی جداگانه تهیه می‌کنیم و پیش از ساخت به تأییدتان می‌رسانیم.",
    ],
    [
     "برآورد قیمت رایگان است؟ چقدر طول می‌کشد؟",
     "بله، برآورد قیمت رایگان است. معمولاً یک تا دو هفته طول می‌کشد، چون کارشناسان ما پیش از اعلام قیمت، کار را از نظر فنی بررسی می‌کنند و با مشاوران گروه مشورت می‌کنند تا قیمت و زمان اعلام‌شده واقعی باشد.",
    ],
    [
     "قیمت ساخت قطعه با CNC از روی نقشه چطور برآورد می‌شود؟",
     "علاوه بر جنس و تعداد، ابعاد خام، تلرانس سطوح حساس، زبری سطح و عملیات حرارتی روی هزینه اثر دارند. برای مقایسه‌ی ساخت نمونه با تولید سری، تعداد نمونه و تیراژ هر سفارش را جدا بنویسید. در کنار فایل STEP، نقشه‌ی PDF با ابعاد کنترلی را هم بفرستید.",
    ],
    [
     "برای سفارش ساخت شاسی دستگاه و مونتاژ چه مدارکی لازم است؟",
     "نقشه‌ی شاسی، جنس و ضخامت ورق یا مشخصات پروفیل، محل جوش‌ها و نوع پوشش را مشخص کنید. اگر موتور یا ریل روی شاسی نصب می‌شود، نقشه‌ی سطوح نصب و تلرانس هم‌راستایی را هم بفرستید. در فهرست قطعات مشخص کنید خرید هر قلم با چه کسی است.",
    ],
    [
     "برای برآورد اولیه چه اطلاعاتی بفرستیم؟",
     "تعداد، موعد تحویل، فهرست قطعات و نقشه یا مدل موجود را بفرستید. فایل‌های STEP، DWG، DXF، SolidWorks و PDF را می‌پذیریم. اگر فقط نمونه دارید، برای بررسی اولیه عکس و ابعاد آن را بفرستید تا هزینه‌ی تهیه‌ی نقشه را هم برآورد کنیم.",
    ],
    [
     "اگر پس از تحویل ایرادی پیدا شود، مسئولیت رفع آن با کیست؟",
     ASSEMBLY_SUPPORT["fa"],
    ],
    [
     "فقط در تهران و اصفهان کار می‌کنید؟",
     "خیر. دفتر و کارگاه‌های همکار ما در تهران و اصفهان است، ولی برای کارفرمایان سراسر ایران کار می‌کنیم.",
    ],
   ],
  },
  "en": {
   "card_h": "Build-to-print fabrication and mechanical assembly",
   "card_p": "We can handle purchasing, workshop selection, fabrication, assembly and functional testing under one contract.",
   "card_list": [
    "Machine frames and mechanical subassemblies",
    "CNC machining, laser cutting, bending and rolling",
    "Welded structures in steel and 316 stainless",
    "Pressure vessels and enclosures",
    "Plastic injection moulds",
    "Dimensional inspection, weld checks and functional testing",
   ],
   "title": "Build-to-Print Fabrication & Assembly in Tehran and Isfahan | Enteha",
   "desc": "Build-to-print contract manufacturing in Tehran and Isfahan. We source parts, manage machining, heat treatment and coating, then assemble and test your unit.",
   "nav": "Fabrication and mechanical assembly",
   "h1": "Build-to-print fabrication and mechanical assembly",
   "lead": [
    "Already have a machine design? We can build one subassembly or the entire mechanical system under one contract. We source materials and standard parts, select workshops and deliver the assembled unit after inspection and functional testing.",
    "For example, we have built sheet metal assemblies in several different shapes. We cut the sheet metal by laser, bent and welded the parts, then bolted them together to deliver fully assembled units.",
   ],
   "facts": [
    ["Deliverables", "An assembled mechanical unit or individual parts as ordered"],
    ["Processes", "CNC machining, laser cutting, bending, rolling, welding, mould making, 3D printing"],
    ["Materials", "Steel, 316 stainless and whatever material the part's application calls for"],
    ["Size of past work", "From small parts to structures of about 1–2 tonnes"],
    ["Order size", "One-off to series"],
    ["Drawings", "Signed final customer drawings preferred for production"],
    ["Quality control", "Dimension, tolerance and weld checks, plus functional testing of the assembly"],
    ["Quote", "Free, usually within 1–2 weeks"],
    ["Location", "Tehran and Isfahan; serving all of Iran"],
   ],
   "what_h": "What can we include in your manufacturing contract?",
   "what": [
    ["Build-to-print mechanical assembly", "We fabricate frames and parts to your drawings and check how the components align and fit together during assembly."],
    ["Materials and standard components", "We source raw materials, bearings, motors, gearboxes, linear rails and carriages, fasteners and pneumatic components to your specifications."],
    ["Heat treatment and surface coatings", "Where specified, we select the workshops and manage heat treatment and coating to the requirements on your drawings."],
    ["CNC machining", "CNC turning and milling to your drawings and tolerances, including four-axis machining."],
    ["Laser cutting, bending and rolling", "Sheet-metal parts, machine frames, housings and covers."],
    [
     "Welded structures in steel and 316 stainless",
     "Chassis, frames, platforms and large structures of up to about 1–2 tonnes, with on-site installation where needed.",
    ],
    ["Pressure vessels and enclosures", "Our past work includes a pressure chamber built to a customer’s drawings."],
    ["Plastic injection moulds", "Design and machining of plastic injection moulds."],
    ["3D-printed parts and prototypes", "Four FDM printers are available for prototyping, including one multicolour printer. We also offer resin printing (DLP)."],
    [
     "Dimensional and weld inspection (GD&amp;T)",
     "Checking dimensions, geometric tolerances and weld quality before delivery.",
    ],
    ["Reverse engineering", "Drawings made from an existing part when no drawings are available."],
   ],
   "steps": [
    [
     "Send drawings or a sample",
     "Send the part and assembly drawings, quantity and scope of work. For a replacement part, we can also work from photos or a physical sample.",
    ],
    ["Free quote", "Review of the drawings, fabrication process and suitable material; usually within 1–2 weeks."],
    [
     "Drawing review for fabrication and assembly",
     "We prefer to work from your signed final drawings. We check manufacturability and fit and obtain your approval before making any changes to the design.",
    ],
    [
     "Procurement, fabrication and assembly",
     "We purchase materials and standard parts, coordinate machining, heat treatment and coatings as required with workshops in Tehran and Isfahan, and assemble to your drawings.",
    ],
    ["Inspection and functional testing", "We check dimensions, tolerances and weld quality and test the assembled unit before delivery."],
    ["Delivery", "We deliver the assembled unit after inspection. If you also need on-site installation, mention it when requesting a quote."],
   ],
   "projects": [
    ["stainless-seal", "p-seal-3.webp", "304 stainless steel sealing assembly", "CNC turning and drilling, TIG welding, liquid penetrant testing and dimensional inspection."],
    ["mechanism-frame-st37", "p-frame-st37.webp", "St37 mechanism frame", "Laser cutting, bending, TIG welding and rivet nut installation."],
    [
     "rail-guided-test-platform",
     "p-platform-m.webp",
     "Rail-guided platform over a test pool (2024)",
     "We designed and built the platform and cabin. This order also included installation over the water treatment test pool at the client’s site.",
    ],
    [
     "injection-mould",
     "p-mold-m.webp",
     "Plastic injection mould (2020)",
     "Design and machining of a plastic injection mould.",
    ],
    [
     "postal-sorting-robots",
     "p-sorter-1-m.webp",
     "Series production of postal sorting robots",
     "Fabrication and assembly of 80 robots for Iran Post (50 units for Tehran and 30 for Kermanshah).",
    ],
   ],
   "faq": [
    ["Can we outsource just the mechanical work?", "Yes. We can handle everything from buying materials and standard components to delivering the assembled unit. Your team can retain electrical work, controls and final integration."],
    ["Can you also handle electrical work and controls?", "Yes. On request, we can include the electrical cabinet and control system in the quote. We built the cabinets and implemented the controls for both the knee prosthesis test rig and the dual-purpose industrial CNC machine."],
    [
     "Do you take one-off orders?",
     "Yes. We take both one-off and series orders; the right quantity for series production depends on the job.",
    ],
    [
     "Which materials do you work with?",
     "We choose the material of each part for its application — from steel and 316 stainless to aluminium, engineering plastics and composites. If the drawing specifies the material, we follow the drawing.",
    ],
    [
     "Do you make large parts and structures?",
     "Yes. We have built structures of about 1–2 tonnes and can install them on site where needed.",
    ],
    [
     "How do you control quality?",
     "We check dimensions, geometric tolerances (GD&amp;T) and welds and test the assembly before delivery. You can also inspect it independently.",
    ],
    [
     "We only have a SolidWorks assembly. Can you prepare 2D manufacturing drawings?",
     "Yes. We prefer your signed final drawings so the manufacturing requirements are clear. If you only have a 3D model, we can prepare 2D manufacturing drawings for a separate fee and submit them for your approval before fabrication.",
    ],
    [
     "Is the quote free? How long does it take?",
     "Yes, quotes are free. A quote usually takes one to two weeks, because our engineers review the job technically and consult the group's advisers before giving a price, so that the price and schedule we quote are realistic.",
    ],
    [
     "What affects the price of CNC machining from drawings?",
     "Material, quantity, stock dimensions, critical tolerances, surface finish and heat treatment all affect cost. To compare a prototype with production runs, specify both quantities. Include a dimensioned PDF with your STEP file so we can identify the inspection requirements.",
    ],
    [
     "What do you need to quote a welded machine frame and assembly?",
     "Send the frame drawing, material, sheet thickness or section sizes, weld locations and coating requirements. For motors or rails, include mounting faces and alignment tolerances. Mark customer-supplied items on the bill of materials.",
    ],
    [
     "What should we send for an initial quote?",
     "Send the quantity, delivery date, bill of materials and available drawings or models. We accept STEP, DWG, DXF, SolidWorks and PDF files. If you only have a sample, send photos and dimensions so we can also quote for drawing preparation.",
    ],
    [
     "Who corrects a problem found after delivery?",
     ASSEMBLY_SUPPORT["en"],
    ],
    [
     "Do you only work in Tehran and Isfahan?",
     "No. Our office and partner workshops are in Tehran and Isfahan, but we work for clients across Iran.",
    ],
   ],
  },
 },
]
SERVICES.sort(key=lambda service: SERVICE_ORDER.index(service["slug"]))

# «چرا انتها؟»، صنایع و فهرست تیم در صفحه‌های خدمات
WHY = {
 "fa": {
  "home": "خانه",
  "services": "خدمات",
  "contact": "تماس",
  "switch": "English",
  "glance": "در یک نگاه",
  "process": "مراحل کار",
  "work": "نمونه‌کارهای ما",
  "industries": "صنایعی که برایشان کار کرده‌ایم",
  "why": "چرا انتها؟",
  "team": "چه کسانی کار را انجام می‌دهند؟",
  "faq": "پرسش‌های متداول",
  "related": "خدمات دیگر انتها",
  "updated": "آخرین به‌روزرسانی:",
  "quote_btn": "درخواست برآورد قیمت رایگان",
  "call_btn": "تماس تلفنی",
  "cta_h": "برآورد قیمت رایگان بگیرید",
  "cta_p": "شرح کار، نقشه یا حتی عکس نمونه را بفرستید. کارشناسان ما پس از بررسی فنی و مشورت با مشاوران، معمولاً ظرف یک تا دو هفته برآورد قیمت را اعلام می‌کنند.",
  "name": "نام شما",
  "email": "ایمیل شما",
  "msg": "شرح پروژه…",
  "send": "ارسال درخواست",
  "sending": "در حال ارسال…",
  "ok": "درخواست شما رسید؛ به‌زودی با شما تماس می‌گیریم.",
  "err": "ارسال نشد. لطفاً دوباره امتحان کنید یا تماس بگیرید.",
  "net": "خطای شبکه. لطفاً تماس بگیرید.",
  "other": "راه‌های ارتباطی دیگر:",
  "rights": "همه‌ی حقوق محفوظ است.",
  "why_list": [
   "<strong>یک مسئول برای ساخت و مونتاژ.</strong> حتی وقتی طراحی با تیم شماست، هماهنگی بین کارگاه‌ها، بررسی جفت‌شدن قطعات و مونتاژ مجموعه را ما بر عهده می‌گیریم.",
   "<strong>هسته‌ی مهندسی و شبکه‌ی همکاران.</strong> سه مهندس مکانیک دانش‌آموخته‌ی دانشگاه‌های صنعتی شریف، علم و صنعت، خواجه نصیر و تربیت مدرس، همراه با کارگاه‌های صنعتی و مهندسان متخصص تحلیل، کنترل کیفی و مشاوره.",
   "<strong>کارنامه‌ی قابل‌بررسی.</strong> ساخت ۸۰ ربات سورتر برای شرکت ملی پست، نخستین دستگاه تست پروتز زانو از این نوع در ایران، برگزیده‌ی جایزه‌ی البرز و دو بار جشنواره‌ی جوان خوارزمی، و مقاله در مجله‌های Scientific Reports و International Journal of Mechanical Sciences.",
   "<strong>کنترل کیفیت پیش از تحویل.</strong> بازرسی ابعادی و جوش و تست عملکرد را خودمان پیش از تحویل انجام می‌دهیم.",
  ],
  "industry_list": [
   "تجهیزات پزشکی و دندان‌پزشکی",
   "پست و لجستیک",
   "ساخت افزایشی (پرینت سه‌بعدی)",
   "دانشگاه‌ها و مراکز تحقیقاتی",
   "رباتیک خدماتی",
  ],
  "team_list": [
   [
    "حسن نصیری خونساری",
    "مدیر فنی و طراحی",
    "کارشناسی ارشد طراحی کاربردی، دانشگاه صنعتی شریف؛ کارشناسی مکانیک، دانشگاه علم و صنعت ایران",
    "https://www.linkedin.com/in/hassan-nasiri-khonsari-44bb49198/",
    "av-hassan.webp",
   ],
   [
    "علیرضا پیرحاجی",
    "سرپرست ساخت و کنترل کیفیت",
    "کارشناسی ارشد ساخت و تولید، دانشگاه تربیت مدرس؛ کارشناسی مکانیک، دانشگاه صنعتی شریف",
    "https://www.linkedin.com/in/alireza-pirhaji-9a0787139/",
    "av-alireza.webp",
   ],
   [
    "سید مصطفی بنی‌هاشمی",
    "سرپرست پروژه و تحقیق و توسعه",
    "کارشناسی ارشد طراحی کاربردی (دینامیک، کنترل و رباتیک)، دانشگاه صنعتی شریف؛ کارشناسی مکانیک، دانشگاه خواجه نصیر",
    "https://www.linkedin.com/in/mostafa-banihashemi/",
    "av-mostafa.webp",
   ],
  ],
 },
 "en": {
  "home": "Home",
  "services": "Services",
  "contact": "Contact",
  "switch": "فارسی",
  "glance": "At a glance",
  "process": "How we work",
  "work": "Our work",
  "industries": "Industries we have worked for",
  "why": "Why Enteha?",
  "team": "Who does the work?",
  "faq": "Frequently asked questions",
  "related": "Other Enteha services",
  "updated": "Last updated:",
  "quote_btn": "Request a free quote",
  "call_btn": "Call us",
  "cta_h": "Get a free quote",
  "cta_p": "Send us a description, a drawing or even a photo of a sample. After a technical review and consultation with our advisers, we usually send the quote within one to two weeks.",
  "name": "Your name",
  "email": "Your email",
  "msg": "Describe your project…",
  "send": "Send request",
  "sending": "Sending…",
  "ok": "Thank you — we have your request and will be in touch soon.",
  "err": "Could not send. Please try again or call us.",
  "net": "Network error. Please call us.",
  "other": "Other ways to reach us:",
  "rights": "All rights reserved.",
  "why_list": [
   "<strong>One point of contact for fabrication and assembly.</strong> When you supply the design, we coordinate the workshops, check the fit of the parts and assemble the unit.",
   "<strong>A core engineering team plus a partner network.</strong> Three mechanical engineers from Sharif University of Technology, IUST, K. N. Toosi and Tarbiat Modares University, working with industrial workshops and specialist engineers in analysis, quality control and consulting.",
   "<strong>A track record you can check.</strong> 80 postal sorting robots built for Iran Post, the first knee-prosthesis test rig of its kind in Iran, the Alborz Elite Prize and two Khwarizmi Youth Festival awards, and papers in Scientific Reports and the International Journal of Mechanical Sciences.",
   "<strong>Quality control before delivery.</strong> We carry out dimensional and weld inspection and functional testing ourselves before anything ships.",
  ],
  "industry_list": [
   "Medical and dental devices",
   "Postal and logistics",
   "Additive manufacturing (3D printing)",
   "Universities and research centres",
   "Service robotics",
  ],
  "team_list": [
   [
    "Hassan Nasiri Khonsari",
    "Technical & Design Director",
    "MSc Applied Design, Sharif University of Technology; BSc Mechanical Engineering, IUST",
    "https://www.linkedin.com/in/hassan-nasiri-khonsari-44bb49198/",
    "av-hassan.webp",
   ],
   [
    "Alireza Pirhaji",
    "Manufacturing & Quality Lead",
    "MSc Manufacturing Engineering, Tarbiat Modares University; BSc Mechanical Engineering, Sharif University of Technology",
    "https://www.linkedin.com/in/alireza-pirhaji-9a0787139/",
    "av-alireza.webp",
   ],
   [
    "Seyed Mostafa Banihashemi",
    "Project & R&D Lead",
    "MSc Applied Design (Dynamics, Control & Robotics), Sharif University of Technology; BSc Mechanical Engineering, K. N. Toosi University",
    "https://www.linkedin.com/in/mostafa-banihashemi/",
    "av-mostafa.webp",
   ],
  ],
 },
}

# نمونه‌کارها، به همان ترتیبی که نمایش داده می‌شوند. هر پروژه یک صفحه دارد: /projects/<slug>.html
# slug را بعد از انتشار عوض نکنید (آدرس صفحه و شناسه‌ی آمار است).
# imgs: [فایل، عرض، ارتفاع، زیرنویس فارسی، زیرنویس انگلیسی]؛ هر عکس یک نسخه‌ی کوچک -t.webp هم لازم دارد.
# service: خدمت مرتبط (slug یکی از SERVICES). short: یک جمله برای کارت و پیش‌نمایش.
# videos (اختیاری): ویدیوهای روی خود سایت؛ MP4 با H.264 و -movflags +faststart، پوستر JPG، w و h ابعاد ویدیو.
PROJECTS = [
 {
  "slug": "stainless-seal", "date": "", "year": {"fa": "", "en": ""},
  "service": "parts-manufacturing", "who": [], "network": True,
  "imgs": [
   ["p-seal-3.webp", 1156, 868, "مجموعه‌ی آب‌بند و قطعات آن در کنار نقشه‌های ساخت", "Sealing assembly and components with fabrication drawings"],
   ["p-seal-2.webp", 1156, 868, "قطعات آب‌بند در کنار نقشه‌های کارگاهی", "Sealing components alongside workshop drawings"],
   ["p-seal-1.webp", 868, 1156, "کنترل قطعه هنگام ماشین‌کاری", "Checking the part during machining"],
   ["p-seal-4.webp", 868, 1156, "تراش بدنه‌ی استیل", "Turning the stainless steel body"],
   ["p-seal-8.webp", 868, 1156, "ماشین‌کاری فلنج", "Machining a flange"],
   ["p-seal-5.webp", 868, 1156, "جوش آرگون مجموعه", "TIG welding the assembly"],
   ["flange-pt.webp", 721, 960, "آزمون مایع نافذ روی جوش", "Liquid penetrant inspection of the weld"],
   ["p-seal-7.webp", 868, 1156, "اندازه‌گیری با کولیس", "Dimensional check with a caliper"],
  ],
  "fa": {
   "title": "مجموعه‌ی آب‌بند استیل ۳۰۴",
   "short": "ساخت مجموعه برای کار تحت فشار، از ماشین‌کاری قطعات تا جوش آرگون و بازرسی سطح جوش.",
   "tags": ["استیل ۳۰۴", "ماشین‌کاری CNC", "جوش TIG", "آزمون PT"],
   "desc": [
    "در این پروژه، بدنه و فلنج‌های مجموعه‌ی آب‌بند از استیل ۳۰۴ ساخته شدند. نقشه‌ی ساخت مبنای تراشکاری، سوراخ‌کاری و کنترل ابعاد قطعات بود.",
    "پس از آماده‌سازی قطعات و قرار دادن آن‌ها در موقعیت مونتاژ، نوبت به جوش آرگون رسید. برای بررسی عیوبی که به سطح جوش راه دارند، از آزمون مایع نافذ (PT) استفاده شد. در پایان، ابعاد مجموعه را دوباره با نقشه تطبیق دادند.",
    "برای سفارش مجموعه‌ی مشابه، نقشه‌ی قطعات و مونتاژ، نوع سیال، فشار و دمای کار و معیار پذیرش جوش را مشخص کنید. اگر آزمون فشار یا نشتی لازم است، روش و شرایط آن را هم در درخواست بیاورید.",
   ],
  },
  "en": {
   "title": "304 stainless steel sealing assembly",
   "short": "Machining, TIG welding and weld surface inspection for a sealing assembly intended for pressurised service.",
   "tags": ["304 stainless steel", "CNC machining", "TIG welding", "Penetrant testing"],
   "desc": [
    "The body and flanges were made from 304 stainless steel. The team used the fabrication drawings to turn, drill and inspect the individual components.",
    "After fit-up and TIG welding, the team used liquid penetrant testing (PT) to check for surface-breaking weld defects. Final inspection compared the dimensions of the assembled unit with the drawings.",
    "For a similar assembly, send the part and assembly drawings, working fluid, operating pressure and temperature, and weld acceptance criteria. Specify any pressure or leak test procedure separately.",
   ],
  },
 },
 {
  "slug": "mechanism-frame-st37", "date": "", "year": {"fa": "", "en": ""},
  "service": "parts-manufacturing", "who": [], "network": True,
  "imgs": [
   ["p-frame-st37.webp", 1280, 720, "فریم مکانیزم روی میز مونتاژ", "Mechanism frame on the assembly table"],
   ["work-tube-laser.webp", 540, 960, "برش لیزر پروفیل", "Tube laser cutting"],
   ["work-frame-welding.webp", 960, 540, "جوش آرگون فریم", "TIG welding the frame"],
   ["work-rivet-nut.webp", 540, 960, "نصب مهره‌پرچ", "Fitting rivet nuts"],
  ],
  "videos": [
   dict(id="tube-laser", file="work-tube-laser.mp4", poster="work-tube-laser.webp", w=540, h=960, date="2024-07-14", duration="PT51S",
        fa=dict(title="برش لیزر قوطی", desc="برش سر پروفیل و سوراخ‌ها از روی فایل طراحی."),
        en=dict(title="Laser cutting the tubing", desc="Cutting the end profiles and holes from the design file.")),
   dict(id="frame-welding", file="work-frame-welding.mp4", poster="work-frame-welding.webp", w=1280, h=720, date="2024-10-09", duration="PT8S",
        fa=dict(title="جوشکاری فریم", desc="اتصال پروفیل‌ها به ورق‌های خم‌شده با جوش آرگون."),
        en=dict(title="Frame welding", desc="TIG welding the tubes to the bent panels.")),
   dict(id="rivet-nut", file="work-rivet-nut.mp4", poster="work-rivet-nut.webp", w=540, h=960, date="2024-10-09", duration="PT13S",
        fa=dict(title="نصب مهره‌پرچ", desc="ایجاد محل اتصال پیچی روی ورق نازک."),
        en=dict(title="Setting a rivet nut", desc="Adding a threaded mounting point to thin sheet.")),
  ],
  "fa": {
   "title": "فریم مکانیزم از فولاد St37",
   "short": "طراحی و ساخت فریم سبک از قوطی و ورق خم‌شده، با محل اتصال پیچی برای اجزای مکانیزم.",
   "tags": ["برش لیزر", "خم‌کاری", "جوش آرگون", "مهره‌پرچ"],
   "desc": [
    "کارفرما به فریمی نیاز داشت که اجزای مکانیزم روی آن پیچ شوند و در عین استحکام کافی، سبک و کم‌هزینه باشد. برای اسکلت از قوطی فولادی St37 و برای صفحات نصب از ورق نازک همان جنس استفاده شد.",
    "دستگاه لیزر لوله، سر قوطی‌ها و سوراخ‌های آن‌ها را در یک مرحله برش داد. ورق‌ها هم پس از برش لیزر، خم شدند تا لبه‌های خم‌شده به صفحات سفتی بدهند. قطعات روی میز مونتاژ کنار هم قرار گرفتند و با جوش آرگون به هم متصل شدند.",
    "ضخامت کم ورق برای ایجاد رزوه‌ی مطمئن کافی نبود. با نصب مهره‌پرچ از یک سمت ورق، امکان باز و بسته کردن پیچ‌های مکانیزم فراهم شد، بدون آنکه وزن همه‌ی صفحات افزایش پیدا کند.",
   ],
  },
  "en": {
   "title": "St37 steel mechanism frame",
   "short": "A lightweight frame combining steel tubing, folded sheet and threaded mounting points for a bolted mechanism.",
   "tags": ["Laser cutting", "Sheet bending", "TIG welding", "Rivet nuts"],
   "desc": [
    "The client needed a stiff mounting frame with low weight and material cost. The design combined St37 steel tubing with thin mounting panels of the same steel grade.",
    "A tube laser cut the end profiles and holes in one operation. Bending the laser-cut panels added stiffness along the edges. The fabricator positioned the components on the assembly table and TIG-welded them together.",
    "The panels were too thin for reliable tapped threads. Rivet nuts installed from one side provided reusable threaded joints without increasing the thickness of every panel.",
   ],
  },
 },
 {
  "slug": "rail-guided-test-platform",
  "date": "2024",
  "service": "parts-manufacturing",
  "who": ["h", "a", "m"],
  "year": {"fa": "۱۴۰۳", "en": "2024"},
  "imgs": [["p-platform.webp", 586, 780, "", ""]],
  "fa": {
   "title": "پلتفرم متحرک ریلی روی استخر",
   "short": "سکو و اتاقک متحرک ریلی روی استخر آزمون تصفیه‌ی آب: طراحی سازه، ساخت و نصب در محل.",
   "desc": [
    "برای استخر آزمون کیفیت تصفیه‌ی آب، سازه‌ی یک سکو و اتاقک متحرک ریلی را طراحی کردیم و ساختیم. پس از ساخت، مجموعه را به محل کارفرما بردیم و روی استخر نصب کردیم.",
   ],
   "tags": ["سازه‌ی جوشی", "ساخت", "نصب"],
  },
  "en": {
   "title": "Rail-guided platform over a test pool",
   "short": "A rail-guided platform and cabin over a water-treatment test pool: structural design, fabrication and on-site installation.",
   "desc": [
    "We designed and built the structure for a rail-guided platform and cabin for a water treatment test pool. We then transported the assembly to the client’s site and installed it over the pool.",
   ],
   "tags": ["Welded structure", "Fabrication", "Installation"],
  },
 },
 {
  "slug": "postal-sorting-robots",
  "videos": [{
   "id": "sorter-early",
   "file": "v-sorter-early.mp4",
   "poster": "v-sorter-early.jpg",
   "w": 846,
   "h": 480,
   "date": "2026-12-26",
   "duration": "PT3M50S",
   "fa": {
      "title": "آشنایی با نسخه‌های اولیه‌ی ربات سورتر پستی",
      "desc": "در این فیلم آرشیوی، حرکت ربات‌ها در مسیرهای تفکیک مرسوله و بخشی از مراحل ساخت و آزمایش نمونه‌های اولیه را می‌بینید."
   },
   "en": {
      "title": "Early postal sorting robots",
      "desc": "This archival video shows early robots moving along the sorting lanes and includes footage of assembly and testing."
   }
}],
  "loops": [
   {"file": "sorter-rotation.mp4", "poster": "sorter-rotation.webp", "fa": "نمای چرخشی ربات", "en": "Rotating view"},
   {"file": "sorter-clean.mp4", "poster": "sorter-clean.webp", "fa": "باز و بسته شدن سینی ربات", "en": "Tilting tray in motion"}
  ],
  "date": "2020",
  "service": "custom-machines",
  "who": ["h", "a"],
  "year": {"fa": "۱۳۹۹ تا ۱۴۰۴", "en": "2020–2025"},
  "imgs": [
   ["p-sorter-1.webp", 1344, 896, "نسل اول", "Generation 1"],
   ["p-sorter-2.webp", 1288, 924, "نسل دوم", "Generation 2"],
   ["p-sorter-3.webp", 1288, 952, "نسل سوم", "Generation 3"],
  ],
  "fa": {
   "title": "ربات‌های سورتر پستی",
   "short": "ساخت ۸۰ ربات خودگردان تفکیک مرسولات برای شرکت ملی پست؛ طراحی نسل سوم در تیراژ ۲۰۰ دستگاه به تولید رسید.",
   "desc": [
    "ربات‌های سورتر خودگردان برای تفکیک مرسولات در شرکت ملی پست. ساخت و مونتاژ نسل‌های اول و دوم را انجام دادیم: ۵۰ دستگاه برای مرکز توزیع تهران و ۳۰ دستگاه برای کرمانشاه، در مجموع ۸۰ ربات.",
    "طراحی نسل سوم، شامل مکانیزم تخلیه‌ی بار، سامانه‌ی توزین، استراکچر و سیستم حرکت، کار حسن نصیری خونساری است که در تیراژ ۲۰۰ دستگاه به تولید رسید. این پروژه مقام دوم بیست‌وششمین جشنواره‌ی جوان خوارزمی را گرفت.",
   ],
   "tags": ["ساخت ربات", "تولید سری", "طراحی مکانیک"],
  },
  "en": {
   "title": "Postal sorting robots",
   "short": "80 autonomous parcel-sorting robots built for Iran Post; the third-generation design went into production as a 200-unit series.",
   "desc": [
    "Autonomous sorting robots for parcel sorting at Iran Post. We built and assembled the first and second generations: 50 robots for the Tehran distribution centre and 30 for Kermanshah, 80 in total.",
    "The third generation was designed by Hassan Nasiri Khonsari — unloading mechanism, weighing system, frame and drive — and went into production at a volume of 200 units. The project won second place at the 26th Khwarizmi Youth Festival.",
   ],
   "tags": ["Robot fabrication", "Series production", "Mechanical design"],
  },
 },
 {
  "slug": "knee-prosthesis-test-rig",
  "loops": [
   {"file": "knee-motion.mp4", "poster": "knee-motion.webp",
    "fa": "حرکت هم‌زمان در پنج درجه‌ی آزادی", "en": "Simultaneous motion in five degrees of freedom"}
  ],
  "date": "2021",
  "service": "custom-machines",
  "who": ["h"],
  "year": {"fa": "۱۴۰۰", "en": "2021"},
  "imgs": [["p-knee.webp", 952, 1288, "نمای کامل دستگاه", "Full view of the test rig"]],
  "videos": [
   {"id": "knee-test", "file": "v-knee-test.mp4", "poster": "v-knee-test.jpg", "w": 1920, "h": 1080,
    "date": "2026-12-18T13:50:20+03:30", "duration": "PT59S", "language": "fa",
    "aparat": "https://aparat.com/v/fuk0vk0",
    "fa": {"title": "آزمون تقید پروتز زانو در شش درجه‌ی آزادی",
           "desc": "برای جابه‌جایی یک میلی‌متری دو بخش پروتز زانو نسبت به هم چقدر نیرو لازم است؟ در این ویدیوی ۵۹ ثانیه‌ای، دستگاه ساخته‌ی حسن نصیری خونساری در دانشگاه صنعتی شریف را در حال کار می‌بینید. دستگاه با اعمال نیرو و گشتاور کنترل‌شده و اندازه‌گیری جابه‌جایی و چرخش، تقید پروتز را مطابق استاندارد ASTM F1223 ارزیابی می‌کند."},
    "en": {"title": "Knee prosthesis constraint testing in six degrees of freedom",
           "desc": "How much force does it take to move one component of a knee prosthesis one millimetre relative to the other? This 59-second video in Persian shows the rig Hassan Nasiri Khonsari built at Sharif University of Technology. It applies controlled forces and torques and measures displacement and rotation to assess constraint under ASTM F1223."}},
   {"id": "knee-english", "file": "v-knee-english.mp4", "poster": "v-knee-english.jpg",
    "w": 1280, "h": 720, "date": "2026-12-18T22:51:22+03:30", "duration": "PT4M13.9S",
    "language": "en", "aparat": "https://www.aparat.com/v/nmf54x2",
    "en": {"title": "Design and calibration of a knee prosthesis constraint testing machine",
           "desc": "How does implant geometry affect movement in a knee replacement? Hassan Nasiri Khonsari explains the design of a six-degree-of-freedom test rig for ASTM F1223. See how the fixtures hold the implant, how sensors track motion and how the PLC controls the test. English presentation with English captions (4 min 14 sec)."},
    "fa": {"title": "طراحی و کالیبراسیون دستگاه آزمون تقید پروتز زانو به زبان انگلیسی",
           "desc": "شکل سطوح پروتز چه اثری بر حرکت مفصل زانو دارد؟ حسن نصیری خونساری در این ارائه‌ی انگلیسی با زیرنویس انگلیسی، طراحی دستگاه شش درجه‌ی آزادی برای آزمون ASTM F1223، نحوه‌ی بستن پروتز، اندازه‌گیری حرکت با حسگرها و کنترل آزمون با PLC را توضیح می‌دهد. مدت ویدیو ۴ دقیقه و ۱۴ ثانیه است."}},
   {"id": "knee-applications", "file": "v-knee-applications.mp4", "poster": "v-knee-applications.jpg",
    "w": 854, "h": 480, "date": "2026-12-18T23:58:38+03:30", "duration": "PT4M15S",
    "language": "fa", "aparat": "https://aparat.com/v/avwkaj3",
    "fa": {"title": "دستگاه تست پروتز زانو چه کاربردی دارد؟",
           "desc": "چرا باید پایداری پروتز زانو را در آزمایشگاه ارزیابی کرد؟ در این بخش از برنامه‌ی تلویزیونی، حسن نصیری خونساری درباره‌ی کاربرد دستگاه در بررسی حرکت نسبی اجزای مفصل مصنوعی و ارزیابی تقید پروتز زانو توضیح می‌دهد."},
    "en": {"title": "What is a knee prosthesis test rig used for?",
           "desc": "Why evaluate knee implant stability in the lab? In this Persian TV excerpt, Hassan Nasiri Khonsari discusses how the rig helps researchers assess the relative motion of the joint components and the constraints imposed by the implant."}},
   {"id": "bone-friction", "file": "v-bone-friction.mp4", "poster": "v-bone-friction.jpg",
    "w": 848, "h": 480, "duration": "PT15S", "date": "2026-12-18", "paper": True,
    "fa": {"title": "آزمون اصطکاک استخوان و سطح تیتانیومی ایمپلنت",
           "desc": "در این کلیپ ۱۵ ثانیه‌ای، نمونه‌ی استخوان اسفنجی انسان و نمونه‌ی تیتانیومی نسبت به هم حرکت رفت‌وبرگشتی دارند. برای این پژوهش، حسن نصیری خونساری و فرزم فرهمند سامانه‌ی آزمایش را توسعه دادند. این آزمایش برای سنجش اصطکاک بود و با آزمون تقید پروتز زانو تفاوت داشت.",
           "result": "پژوهشگران سه رده‌ی چگالی استخوان و چهار بافت سطحی چاپ سه‌بعدی از آلیاژ Ti6Al4V را در سه سطح تنش عمودی بررسی کردند. میانگین ضریب اصطکاک در شرایط مختلف از ۰٫۳۷ تا ۰٫۹۵ متغیر بود."},
    "en": {"title": "Bone–implant friction testing on 3D-printed titanium",
           "desc": "This 15-second clip shows reciprocating motion between human cancellous bone and a titanium specimen. Hasan Nasiri Khonsari and Farzam Farahmand developed the experimental setup for this study. It measured interface friction separately from the ASTM F1223 knee constraint test.",
           "result": "The researchers tested three bone density groups against four 3D-printed Ti6Al4V surface textures at three normal stress levels. Mean friction coefficients ranged from 0.37 to 0.95 across the tested conditions."}},
  ],
  "fa": {
   "title": "دستگاه تست تقید و پایداری پروتز زانو",
   "seo_title": "دستگاه تست تقید پروتز زانو طبق ASTM F1223 | گروه انتها",
   "seo_desc": "فیلم فارسی و ارائه‌ی انگلیسی حسن نصیری خونساری درباره‌ی طراحی و ساخت دستگاه تست تقید و پایداری پروتز زانو در شش درجه‌ی آزادی مطابق استاندارد ASTM F1223.",
   "short": "دستگاه آزمون پروتز کامل زانو در شش درجه‌ی آزادی مطابق <bdi>ASTM F1223</bdi>؛ نخستین نمونه از این نوع در ایران.",
   "desc": [
    "دستگاهی برای آزمون تقید و پایداری پروتز کامل زانو در شش درجه‌ی آزادی، مطابق استاندارد <bdi>ASTM F1223</bdi>؛ پایان‌نامه‌ی کارشناسی ارشد در دانشگاه صنعتی شریف، زیر نظر دکتر محمد دورعلی و با مشاوره‌ی دکتر فرهمند. طراحی مکانیکی، ساخت تابلو برق، معماری اتوماسیون، برنامه‌نویسی <bdi>PLC</bdi> و توسعه‌ی <bdi>HMI</bdi> همه در همین پروژه انجام شد. دستگاه تحویل شده و در کارهای پژوهشی استفاده می‌شود.",
    "پیش از این، نمونه‌ی مشابهی در ایران وجود نداشت و معادل‌های تجاری آن را شرکت‌هایی مثل <bdi>EndoLab</bdi> آلمان و <bdi>AMTI</bdi> آمریکا می‌سازند. این پروژه عنوان برترین پایان‌نامه‌ی فناورانه‌ی دانشکده و مقام دوم بیست‌وچهارمین جشنواره‌ی جوان خوارزمی را به دست آورد. در سال ۱۴۰۵ نیز در شصت‌وچهارمین دوره‌ی جشنواره‌ی البرز به‌عنوان طرح فناورانه مورد تقدیر قرار گرفت. بعدها همین دستگاه برای مطالعه‌ی اصطکاک میان استخوان و ایمپلنت بازپیکربندی شد که حاصلش مقاله‌ای در <bdi>Scientific Reports</bdi> است.",
   ],
   "tags": ["تجهیزات پزشکی", "اتوماسیون", "<bdi>ASTM F1223</bdi>"],
  },
  "en": {
   "title": "Knee prosthesis constraint & stability test rig",
   "seo_title": "Knee Prosthesis Constraint Testing | ASTM F1223 | Enteha",
   "seo_desc": "Watch Hassan Nasiri Khonsari explain a 6-DOF knee prosthesis test rig for ASTM F1223, from implant fixtures and motion sensors to PLC control.",
   "short": "A six-degree-of-freedom test rig for total knee prostheses to ASTM F1223 — the first of its kind in Iran.",
   "desc": [
    "A six-degree-of-freedom rig for constraint and stability testing of total knee prostheses to ASTM F1223, built as an MSc thesis at Sharif University of Technology under Dr Mohammad Durali, advised by Dr Farzam Farahmand. Mechanical design, electrical cabinet fabrication, automation architecture, PLC programming and HMI development were all done in-house. The rig has been delivered and is in research use.",
    "No comparable machine existed in Iran; commercial equivalents come from companies such as EndoLab (Germany) and AMTI (USA). The project was named the faculty's best technological thesis and took second place at the 24th Khwarizmi Youth Festival. In 2026, the project was recognised for technological innovation at the 64th Alborz Elite Prize ceremony. The rig was later reconfigured to study bone–implant friction, leading to a paper in Scientific Reports.",
   ],
   "tags": ["Medical devices", "Automation", "ASTM F1223"],
  },
 },
 {
  "slug": "cnc-kettle-spinning",
  "loops": [{"file": "kettle-motion.mp4", "poster": "kettle-motion.webp", "fa": "شکل‌دهی چرخشی بدنه‌ی کتری با دستگاه CNC · نمایش سریع", "en": "CNC spinning of a kettle body · Sped up"}],
  "date": "2019",
  "service": "automation",
  "who": ["h"],
  "year": {"fa": "۱۳۹۸ تا ۱۳۹۹", "en": "2019–2020"},
  "imgs": [
   ["p-kettle-1.webp", 693, 520, "نمونه‌های شکل‌گرفته در کارگاه", "Kettle bodies formed in the workshop"],
   ["p-kettle-2.webp", 693, 520, "آزمون مسیرها روی قطعه‌ی واقعی", "Testing the toolpaths on a real part"],
   ["p-kettle-3.webp", 693, 520, "طراحی مسیرهای مرحله‌ای در SolidCAM", "Step-by-step toolpaths in SolidCAM"],
  ],
  "fa": {
   "title": "شکل‌دهی چرخشی CNC بدنه‌ی کتری",
   "short": "طراحی مسیرهای مرحله‌ای شکل‌دهی در <bdi>SolidCAM</bdi> و آزمون آن‌ها روی دستگاه <bdi>CNC</bdi> کارگاه، برای خودکار کردن شکل‌دهی بدنه‌ی کتری که پیش‌تر دستی انجام می‌شد.",
   "desc": [
    "بدنه‌ی کتری از ورق فلزی به ضخامت ۰٫۷ میلی‌متر، با شکل‌دهی چرخشی روی قالب ساخته می‌شود؛ کاری که در کارگاه دستی و با مهارت کارگر انجام می‌شد. در این پروژه، مسیر حرکت غلتک مرحله‌به‌مرحله در <bdi>SolidWorks</bdi> و <bdi>SolidCAM</bdi> طراحی و شبیه‌سازی شد و هر مرحله به‌صورت برنامه‌ی <bdi>G-Code</bdi> جداگانه روی دستگاه <bdi>CNC</bdi> کارگاه اجرا شد؛ تا اگر مرحله‌ای درست پیش نرفت، کار از همان مرحله ادامه پیدا کند. فرم هدف از اسکن سه‌بعدی نمونه‌ی مرجع گرفته شد.",
    "آزمون‌های کارگاهی نشان داد کیفیت قطعه بیش از همه به نیروی مرغک پشت کتری و درست نشستن قالب هفت‌تکه بستگی دارد؛ کمبود هر کدام لرزش ایجاد می‌کرد و لبه را پاره می‌کرد. برای جبران برگشت فنری ورق، ابزار کمی جلوتر از پروفیل اسکن‌شده حرکت می‌کند و پس از ترک قطعه ۵ میلی‌متر بالا می‌رود تا به لبه‌ی برگشته برخورد نکند. انحنای مسیرها هم نرم و بدون شکستگی طراحی شد.",
   ],
   "tags": ["شکل‌دهی چرخشی ورق", "<bdi>SolidCAM</bdi>", "<bdi>CNC</bdi>"],
  },
  "en": {
   "title": "CNC spinning of kettle bodies",
   "short": "Step-by-step forming toolpaths designed in SolidCAM and tested on the workshop's CNC machine, to automate kettle-body forming that used to be done by hand.",
   "desc": [
    "Kettle bodies are made by spinning 0.7 mm sheet metal over a mandrel — work that the workshop did by hand and that depended on the operator's skill. In this project the roller's path was designed and simulated step by step in SolidWorks and SolidCAM, and each step ran as a separate G-code program on the workshop's CNC machine, so that if one step went wrong the work could resume from that step. The target shape came from a 3D scan of the reference sample.",
    "Workshop tests showed that part quality depends above all on the tailstock force behind the kettle and on seating the seven-piece mandrel correctly; a shortfall in either caused vibration and tore the rim. To compensate for the sheet's springback, the tool runs slightly past the scanned profile and lifts 5 mm after leaving the part so it does not hit the rim as it springs back. The toolpath curves were kept smooth, with no sharp breaks.",
   ],
   "tags": ["Metal spinning", "SolidCAM", "CNC"],
  },
  "videos": [
   {"id": "kettle-cnc", "file": "v-kettle.mp4", "poster": "v-kettle.jpg", "w": 1280, "h": 720, "date": "2020-08-29", "duration": "PT1M30S",
    "fa": {"title": "شکل‌دهی بدنه‌ی کتری: از طراحی مسیر ابزار تا آزمون در کارگاه",
           "desc": "طراحی و شبیه‌سازی مسیرها در SolidCAM، اجرای مرحله‌به‌مرحله روی دستگاه، تنظیم مرغک و قالب، و نمونه‌های شکل‌گرفته."},
    "en": {"title": "Forming a kettle body: from toolpath design to workshop testing",
           "desc": "Toolpath design and simulation in SolidCAM, step-by-step runs on the machine, tailstock and mandrel set-up, and the finished samples."}},
   {"id": "kettle-manual", "file": "v-kettle-manual.mp4", "poster": "v-kettle-manual.jpg", "w": 352, "h": 640, "date": "2020-08-27", "duration": "PT31S",
    "fa": {"title": "روش دستی، برای مقایسه",
           "desc": "شکل‌دهی دستی بدنه با ابزار اهرمی؛ روشی وابسته به مهارت کارگر که هدف این پروژه خودکار کردنش بود."},
    "en": {"title": "The manual method, for comparison",
           "desc": "Forming the body by hand with a lever tool — the skill-dependent step this project set out to automate."}},
  ],
 },
 {
  "slug": "dmd-powder-feeder",
  "photo_first": True,
  "loops": [{"file": "dmd-motion.mp4", "poster": "dmd-motion.webp", "fa": "تنظیم سرعت و عملکرد سامانه‌ی تغذیه‌ی پودر DMD", "en": "Setting the speed and operating the DMD powder feeder"}],
  "process_videos": [
            {"file": "dmd-process.mp4", "poster": "dmd-process.webp", "fa": "پویانمایی آموزشی مراحل لایه‌نشانی مستقیم فلز با لیزر", "en": "Animation showing how direct metal deposition works"},
            {"file": "dmd-cladding-short.mp4", "poster": "dmd-cladding-short.webp", "fa": "نمونه‌ی آموزشی تعمیر قطعات با روکش‌کاری لیزری از شرکت Laser Cladding Singapore", "en": "Component repair by laser cladding — demonstration by Laser Cladding Singapore"}],
  "date": "2019",
  "service": "automation",
  "who": ["h"],
  "year": {"fa": "۱۳۹۸", "en": "2019"},
  "imgs": [["p-dmd.webp", 1288, 952, "نمای دستگاه", "Powder feeder"], ["dmd-deposition-v1.0.gif", 636, 288, "جریان پودر در فرایند رسوب‌دهی مستقیم فلز", "Powder flow during direct metal deposition"],
         ['p-dmd-assembly.webp', 1080, 1920, 'حسن نصیری خونساری در حال مونتاژ دستگاه تغذیه\u200cی پودر', 'Hassan Nasiri Khonsari assembling the powder feeder'],
         ['p-dmd-portrait.webp', 1080, 1920, 'حسن نصیری خونساری در کنار دستگاه تغذیه\u200cی پودر DMD', 'Hassan Nasiri Khonsari with the DMD powder feeder'],
         ['p-dmd-cover.webp', 1440, 1920, 'دستگاه تغذیه\u200cی پودر با کاور محافظ مخصوص', 'Powder feeder with its fitted protective cover']],
  "fa": {
   "title": "سامانه‌ی تغذیه‌ی پودر DMD",
   "short": "تغذیه‌کننده‌ی پودر برای لایه‌نشانی مستقیم فلز با لیزر، با کنترل نرخ تغذیه از ۱ تا ۱۰۰ گرم بر دقیقه.",
   "desc": [
    "تغذیه‌کننده‌ی پودر برای فرآیند لایه‌نشانی مستقیم فلز با لیزر (<bdi>DMD</bdi>). طراحی تفصیلی، ساخت و پیاده‌سازی کامل الکترونیک، کنترل و منطق دستگاه در همین پروژه انجام شد؛ نرخ تغذیه در بازه‌ی ۱ تا ۱۰۰ گرم بر دقیقه کنترل می‌شود.",
    "این پروژه پایان‌نامه‌ی کارشناسی در دانشگاه علم و صنعت ایران بود، زیر نظر دکتر سید علی نیکنام.",
   ],
   "tags": ["ساخت افزایشی فلز", "کنترل", "الکترونیک"],
  },
  "en": {
   "title": "DMD powder feeder",
   "short": "A powder feeder for laser direct metal deposition, controlling the feed rate between 1 and 100 g/min.",
   "desc": [
    "A powder feeder for laser direct metal deposition (DMD). Detailed design, fabrication, and the complete electronics, control and machine logic were developed in-house; the feed rate is controlled between 1 and 100 g/min.",
    "This was a BSc thesis at Iran University of Science and Technology, supervised by Dr Seyed Ali Niknam.",
   ],
   "tags": ["Metal additive manufacturing", "Control", "Electronics"],
  },
 },
 {
  "slug": "karnak", "date": "2021", "year": {"fa": "۱۴۰۰ تا ۱۴۰۳", "en": "2021–2024"},
  "service": "custom-machines", "who": ["h"], "producer": "LeaMech",
  "imgs": [
   ["p-karnak-1.webp", 1400, 1000, "کارناک با چرخ‌های مکانوم", "Karnak with mecanum wheels"],
   ["p-karnak-2.webp", 1400, 867, "نمای جلو و کنتاکت‌های شارژ خودکار", "Front view and automatic charging contacts"],
  ],
  "videos": [
   dict(id="karnak-mission", file="v-karnak-mission.mp4", poster="v-karnak-mission.jpg", w=1280, h=720, date="2026-11-04", duration="PT32S",
        fa=dict(title="مأموریت کارناک", desc="خروج از ایستگاه شارژ، حرکت در جهت‌های مختلف بدون چرخاندن بدنه و بازگشت خودکار به ایستگاه."),
        en=dict(title="Karnak on a test mission", desc="The robot leaves its charging station, changes direction without turning its chassis and docks automatically.")),
  ],
  "fa": {
   "title": "ربات متحرک همه‌جهته‌ی کارناک",
   "short": "توسعه‌ی بستر ربات‌های خدماتی کاچ و کارناک در لیمک و آزمون بازگشت خودکار کارناک به ایستگاه شارژ.",
   "tags": ["ربات متحرک", "چرخ مکانوم", "شارژ خودکار", "لیمک"],
   "desc": [
    "حسن نصیری خونساری در تیم بین‌المللی لیمک (LeaMech) مسئول طراحی، ساخت و راه‌اندازی مکانیک دو ربات خدماتی بود. هدف، ساخت نمونه‌ی اولیه برای جابه‌جایی بار در صنعت و بررسی امکان دنبال‌کردن کاربر در مسیرهای ناهموار، از کمپینگ تا حمل تجهیزات امدادی در مناطق دور از دسترس خودرو بود.",
    "کاچ، نمونه‌ی اول، با چهار چرخ و موتورهای استپر و نرم‌افزار مبتنی بر ROS مسیرهای مشخص را با کنترل موقعیت طی می‌کرد. در کارناک، چرخ‌های مکانوم امکان حرکت جانبی و مورب را بدون چرخش بدنه فراهم کردند. برای این نمونه چرخ‌ها از چین تأمین شدند و روی شاسی صلب نصب شدند.",
    "کنترل کارناک با Raspberry Pi و Arduino Mega انجام می‌شد. حسن نصیری برای آزمون مسیرهای دایره‌ای و مربعی یک اپلیکیشن موبایل نوشت و سامانه‌ی شارژ خودکار مفهومی را طراحی کرد و ساخت. در آزمون اولیه، ربات از ایستگاه خارج شد، مأموریتش را انجام داد و دوباره به کنتاکت‌های شارژ متصل شد.",
    "برای طراحی ربات متحرک متناسب با کار شما، وزن بار، وضعیت کف، عرض مسیر، جهت‌های حرکت و روش شارژ را بررسی می‌کنیم. مشخصات هر ربات بر اساس محیط کار و مأموریت آن تعیین می‌شود.",
   ],
  },
  "en": {
   "title": "Karnak omnidirectional mobile robot",
   "short": "Development of the Kach and Karnak service robot platforms at LeaMech, including an automatic charging dock prototype.",
   "tags": ["Mobile robotics", "Mecanum wheels", "Automatic docking", "LeaMech"],
   "desc": [
    "Hassan Nasiri Khonsari designed, built and commissioned the mechanics of two early service robots at LeaMech. The international team explored industrial load handling and person-following on uneven terrain for camping and transporting relief equipment beyond vehicle access.",
    "Kach, the first prototype, followed programmed paths with four wheels, stepper motors, position control and ROS software. Karnak combined a rigid chassis with stepper motors and mecanum wheels sourced from China, allowing lateral and diagonal motion without rotating the chassis.",
    "A Raspberry Pi and Arduino Mega controlled Karnak. Hassan developed a mobile app for testing circular and square paths and built a proof-of-concept charging dock. In the initial test, Karnak left the station, completed its mission and returned to engage the charging contacts.",
    "For custom mobile robots, we review payload, floor conditions, aisle width, required directions of motion and charging method before specifying a platform.",
   ],
  },
 },
 {
  "slug": "industrial-3d-printers",
  "date": "2020",
  "service": "custom-machines",
  "who": ["h"],
  "year": {"fa": "۱۳۹۹ تا ۱۴۰۲", "en": "2020–2023"},
  "imgs": [
   ["p-printer-1.webp", 1288, 952, "نسل اول — ۳۰×۳۰×۴۰ سانتی‌متر", "Generation 1 — 30 × 30 × 40 cm"],
   ["p-printer-2.webp", 756, 1008, "نسل دوم — ۳۰×۳۰×۴۰ سانتی‌متر", "Generation 2 — 30 × 30 × 40 cm"],
   ["p-printer-3.webp", 980, 1232, "نسل سوم — ۵۰×۵۰×۴۰ سانتی‌متر", "Generation 3 — 50 × 50 × 40 cm"],
  ],
  "fa": {
   "title": "پرینترهای سه‌بعدی FDM صنعتی",
   "short": "پنج پرینتر <bdi>FDM</bdi> که از صفر طراحی و ساخته شدند، تا ماشینی صنعتی با حجم کاری ۵۰۰×۵۰۰×۴۰۰ میلی‌متر.",
   "desc": [
    "پنج دستگاه که از صفر طراحی و ساخته شدند و نسل‌به‌نسل بازمهندسی شدند: از یک دستگاه ۲۰۰×۲۰۰×۱۵۰ میلی‌متری تا ماشینی صنعتی با حجم کاری ۵۰۰×۵۰۰×۴۰۰ میلی‌متر که روی همه‌ی محورها بال‌اسکرو و ریل خطی صنعتی دارد.",
    "سازه، مکانیزم، انتخاب موتورها، الکترونیک، فرم‌ور و بهینه‌سازی اسلایسر همه مستقل انجام شد.",
   ],
   "tags": ["پرینت سه‌بعدی", "طراحی مکانیزم", "الکترونیک و فرم‌ور"],
  },
  "en": {
   "title": "Industrial FDM 3D printers",
   "short": "Five FDM printers designed and built from scratch, up to an industrial machine with a 500 × 500 × 400 mm build volume.",
   "desc": [
    "Five machines designed and built from scratch and re-engineered generation by generation: from a 200 × 200 × 150 mm printer to an industrial machine with a 500 × 500 × 400 mm build volume, ball screws and industrial linear rails on every axis.",
    "Frame, mechanism, motor selection, electronics, firmware and slicer tuning were all done independently.",
   ],
   "tags": ["3D printing", "Mechanism design", "Electronics & firmware"],
  },
 },
 {
  "slug": "cable-rehabilitation-robot",
  "date": "2022",
  "service": "custom-machines",
  "who": ["m"],
  "year": {"fa": "۱۴۰۱ تا ۱۴۰۴", "en": "2022–2025"},
  "imgs": [["p-rehab.webp", 780, 585, "", ""]],
  "fa": {
   "title": "ربات کابلی توانبخشی",
   "short": "ربات کابلی برای اصلاح ناراستایی وضعیتی در کودکان دچار فلج مغزی؛ طراحی، ساخت و کنترل.",
   "desc": [
    "طراحی، ساخت و کنترل یک سیستم رباتیک کابلی برای اصلاح ناراستایی وضعیتی در کودکان دچار فلج مغزی. پایان‌نامه‌ی کارشناسی ارشد در دانشگاه صنعتی شریف، زیر نظر دکتر فرزام فرهمند و دکتر محمد دورعلی.",
   ],
   "tags": ["رباتیک پزشکی", "ربات کابلی", "کنترل"],
  },
  "en": {
   "title": "Cable-driven rehabilitation robot",
   "short": "A cable-driven robot to improve postural alignment in children with cerebral palsy: design, fabrication and control.",
   "desc": [
    "A cable-driven robotic system to improve postural alignment in children with cerebral palsy — design, fabrication and control. MSc thesis at Sharif University of Technology, supervised by Dr Farzam Farahmand and Dr Mohammad Durali.",
   ],
   "tags": ["Medical robotics", "Cable-driven robot", "Control"],
  },
 },
 {
  "slug": "waiter-robots",
  "date": "2021",
  "service": "custom-machines",
  "who": ["h"],
  "year": {"fa": "۱۴۰۰", "en": "2021"},
  "imgs": [["p-waiter.webp", 896, 1344, "", ""]],
  "fa": {
   "title": "ربات‌های گارسون",
   "short": "ناوگانی هفت‌تایی از ربات‌های حمل و سرو غذا که روی کف ناهموار رستوران هم پایدار کار می‌کنند.",
   "desc": [
    "طراحی، ساخت و مونتاژ مکانیکی ناوگانی هفت‌تایی از ربات‌های گارسون برای حمل و سرو غذا در رستوران.",
    "تمرکز اصلی روی شاسی و سیستم حرکت بود تا ربات‌ها روی کف ناهموار رستوران هم پایدار و قابل اعتماد کار کنند؛ بدنه هم با در نظر گرفتن ایمنی و ظاهر مناسب محیط پذیرایی طراحی شد.",
   ],
   "tags": ["رباتیک خدماتی", "طراحی بدنه"],
  },
  "en": {
   "title": "Waiter robots",
   "short": "A fleet of seven food delivery and serving robots that stay stable on uneven restaurant floors.",
   "desc": [
    "Design, fabrication and mechanical assembly of a fleet of seven waiter robots for carrying and serving food in a restaurant.",
    "The main focus was the chassis and drive, so the robots stay stable and reliable on uneven restaurant floors; the body was designed with safety and a look suited to a dining room in mind.",
   ],
   "tags": ["Service robotics", "Body design"],
  },
 },
 {
  "slug": "dual-purpose-cnc",
  "date": "2023",
  "service": "custom-machines",
  "who": ["h"],
  "year": {"fa": "۱۴۰۲", "en": "2023"},
  "imgs": [
   ["p-cnc.webp", 1372, 896, "دستگاه", "Machine"],
   ["p-cnc-panel.webp", 1148, 1064, "تابلو برق", "Electrical cabinet"],
   ["p-cnc-panel-open.webp", 952, 1288, "داخل تابلو برق", "Inside the cabinet"],
  ],
  "fa": {
   "title": "CNC صنعتی دوکاره",
   "short": "<bdi>CNC</bdi> ماژولار با میز حدود ۱۰۰×۱۰۰ سانتی‌متر برای چوب و فلزات سبک که با تعویض هد، پرینتر سه‌بعدی می‌شود.",
   "desc": [
    "یک دستگاه <bdi>CNC</bdi> صنعتی برای برش چوب و فلزات سبک با میز کاری بزرگ (حدود ۱۰۰×۱۰۰ سانتی‌متر) که به‌صورت ماژولار طراحی شده است؛ یعنی با تعویض ساده‌ی هد، می‌تواند به یک پرینتر سه‌بعدی قدرتمند تبدیل شود.",
    "طراحی سازه، انتخاب درایوها و موتورها، ساخت تابلو برق و راه‌اندازی سیستم کنترل با <bdi>G-Code</bdi> بخشی از این کار بود. هدف، ساخت یک ماشین چندکاره و مقرون‌به‌صرفه برای کارگاه‌های کوچک و متوسط بود.",
   ],
   "tags": ["<bdi>CNC</bdi>", "<bdi>CAM</bdi>", "طراحی سازه"],
  },
  "en": {
   "title": "Dual-purpose industrial CNC",
   "short": "A modular CNC with a bed of about 100 × 100 cm for wood and light metals that becomes a 3D printer with a head swap.",
   "desc": [
    "An industrial CNC for cutting wood and light metals with a large bed (about 100 × 100 cm), designed as a modular machine: swapping the head turns it into a capable 3D printer.",
    "Structural design, selection of drives and motors, electrical cabinet fabrication and setting up the G-code control system were part of the work. The goal was an affordable multi-purpose machine for small and medium workshops.",
   ],
   "tags": ["CNC", "CAM", "Structural design"],
  },
 },
 {
  "slug": "dental-aligners",
  "date": "2024",
  "service": "parts-manufacturing",
  "who": ["a"],
  "year": {"fa": "۱۴۰۳", "en": "2024"},
  "imgs": [["p-dental.webp", 780, 439, "", ""]],
  "fa": {
   "title": "الاینر ارتودنسی و لمینت دندان",
   "short": "تولید الاینر ارتودنسی و لمینت متحرک دندان با چاپ سه‌بعدی رزینی (<bdi>DLP</bdi>).",
   "desc": ["امکان‌سنجی و تولید الاینر ارتودنسی و لمینت متحرک دندان به روش چاپ سه‌بعدی رزینی (<bdi>DLP</bdi>)."],
   "tags": ["چاپ سه‌بعدی رزینی", "تجهیزات دندانی"],
  },
  "en": {
   "title": "Dental aligners & veneers",
   "short": "Orthodontic aligners and removable dental veneers produced by resin (DLP) 3D printing.",
   "desc": [
    "Feasibility study and production of orthodontic aligners and removable dental veneers by resin (DLP) 3D printing.",
   ],
   "tags": ["Resin 3D printing", "Dental devices"],
  },
 },
 {
  "slug": "conveyor-3d-printer",
  "date": "",
  "service": "custom-machines",
  "who": ["a"],
  "year": {"fa": "", "en": ""},
  "imgs": [["p-conveyor.webp", 586, 780, "", ""]],
  "fa": {
   "title": "پرینتر سه‌بعدی نوار نقاله‌ای (FDM)",
   "short": "پرینتر <bdi>FDM</bdi> با بستر نوار نقاله‌ای برای چاپ پیوسته‌ی قطعات بلند و تولید دسته‌ای.",
   "desc": ["پرینتر <bdi>FDM</bdi> با بستر نوار نقاله‌ای برای چاپ پیوسته‌ی قطعات بلند و تولید دسته‌ای."],
   "tags": ["پرینت سه‌بعدی", "چاپ پیوسته"],
  },
  "en": {
   "title": "Conveyor-belt FDM 3D printer",
   "short": "An FDM printer with a conveyor-belt bed for continuous printing of long parts and batches.",
   "desc": ["An FDM printer with a conveyor-belt bed for continuous printing of long parts and batches."],
   "tags": ["3D printing", "Continuous printing"],
  },
 },
 {
  "slug": "injection-mould",
  "date": "2020",
  "service": "parts-manufacturing",
  "who": ["a"],
  "year": {"fa": "۱۳۹۹", "en": "2020"},
  "imgs": [["p-mold.webp", 735, 820, "", ""]],
  "fa": {
   "title": "قالب تزریق پلاستیک",
   "short": "طراحی و ماشین‌کاری قالب تزریق پلاستیک.",
   "desc": ["طراحی و ماشین‌کاری قالب تزریق پلاستیک."],
   "tags": ["طراحی قالب", "ماشین‌کاری"],
  },
  "en": {
   "title": "Plastic injection mould",
   "short": "Design and machining of a plastic injection mould.",
   "desc": ["Design and machining of a plastic injection mould."],
   "tags": ["Mould design", "Machining"],
  },
 },
 {
  "slug": "jet-engine-model",
  "date": "",
  "service": "parts-manufacturing",
  "who": ["a"],
  "year": {"fa": "", "en": ""},
  "imgs": [["p-maquette.webp", 780, 586, "", ""]],
  "fa": {
   "title": "ماکت برش‌خورده‌ی موتور جت",
   "short": "ماکت برش‌خورده‌ی موتور جت برای نمایش و آموزش، ساخته‌شده با چاپ سه‌بعدی.",
   "desc": ["ماکت برش‌خورده‌ی موتور جت برای نمایش و آموزش، ساخته‌شده با چاپ سه‌بعدی."],
   "tags": ["ماکت‌سازی", "پرینت سه‌بعدی"],
  },
  "en": {
   "title": "Jet engine cutaway model",
   "short": "A 3D-printed cutaway model of a jet engine for display and teaching.",
   "desc": ["A 3D-printed cutaway model of a jet engine for display and teaching."],
   "tags": ["Model making", "3D printing"],
  },
 },
 {
  "slug": "cable-drawing-robot",
  "aparat_video": {
    "aparat": "bnl976a",
    "poster": "farshchian-gift.webp",
    "date": "2026-12-27",
    "duration": "PT1M",
    "fa": [
        "تقدیم به شما | رسم گل رز با ربات فرشچیان",
        "فرشچیان چطور با دو کابل یک گل رز می‌کشد؟ نرم‌افزار ابتدا طرح گل را به مسیر حرکت قلم تبدیل می‌کند. سپس دو موتور با تغییر هماهنگ طول کابل‌ها، قلم را از رگبرگ‌ها تا لبه‌ی گلبرگ‌ها هدایت می‌کنند."
    ],
    "en": [
        "A rose for you | Farshchian in motion",
        "The robot translates the outline of a rose into a pen path. Two motors adjust the cable lengths together to trace each leaf vein and petal."
    ],
    "ar": [
        "وردة لكم | روبوت فرشچیان يرسم وردة",
        "يحوّل الروبوت رسم الوردة إلى مسار للقلم. ويضبط محركان طول الكابلين معاً لرسم عروق الأوراق وحواف البتلات."
    ]
},
  "loops": [{"file": "painter-motion.mp4", "poster": "painter-motion.webp", "fa": "رسم گل رز با ربات نقاش کابلی فرشچیان · نمایش با سرعت چهار برابر", "en": "Farshchian cable drawing robot sketching a rose at 4× speed"}],
  "date": "2020",
  "service": "custom-machines",
  "who": ["h"],
  "year": {"fa": "۱۳۹۹", "en": "2020"},
  "imgs": [["p-painter.webp", 896, 1344, "ربات نقاش کابلی", "Cable drawing robot"]],
  "fa": {
   "title": "ربات نقاش کابلی",
   "short": "ربات نقاش کابلی که هر عکس را به نقاشی سیاه‌قلم تبدیل می‌کند و روی بوم می‌کشد.",
   "desc": [
    "یک ربات نقاش بر پایه‌ی مکانیزم ربات‌های کابلی که قلم را با کنترل طول کابل‌ها در صفحه حرکت می‌دهد. این ربات می‌تواند هر عکس را به یک نقاشی سیاه‌قلم تبدیل کند و روی بوم بکشد (در تصویر، نقشه‌ی ایران را رسم کرده است).",
    "بخش جذاب پروژه، الگوریتم تبدیل تصویر به مسیر قلم و هماهنگی دقیق حرکت کابل‌ها برای رسیدن قلم به نقطه‌ی دلخواه بود.",
   ],
   "tags": ["ربات کابلی", "پردازش تصویر", "کنترل"],
  },
  "en": {
   "title": "Cable-driven drawing robot",
   "short": "A cable-driven drawing robot that turns any photo into a line drawing and draws it on canvas.",
   "desc": [
    "A drawing robot based on a cable-driven mechanism that moves a pen across the canvas by controlling cable lengths. It turns any photo into a line drawing and draws it on the canvas (shown here drawing a map of Iran).",
    "The interesting part was the algorithm that converts an image into a pen path, and the precise coordination of the cables to bring the pen to any point.",
   ],
   "tags": ["Cable robot", "Image processing", "Control"],
  },
 },
]

HONOR_PHOTO = {
 "en": {
  "title": "Trophies and medals",
  "alt": "Alborz Elite Prize trophy, Sharif University of Technology silver medal, and 24th Khwarizmi Youth Festival trophy",
  "caption": "Trophies from the Alborz Elite Prize and the 24th Khwarizmi Youth Festival for the {project}, alongside the Sharif University of Technology silver medal.",
  "project": "knee prosthesis test rig",
  "view": "View larger photo",
 },
 "fa": {
  "title": "تندیس‌ها و مدال‌ها",
  "alt": "تندیس جایزه‌ی البرز نخبگانی، مدال نقره‌ی دانشگاه صنعتی شریف و تندیس بیست‌وچهارمین جشنواره‌ی جوان خوارزمی",
  "caption": "تندیس‌های جایزه‌ی البرز نخبگانی و بیست‌وچهارمین جشنواره‌ی جوان خوارزمی برای {project}، در کنار مدال نقره‌ی دانشگاه صنعتی شریف.",
  "project": "دستگاه تست تقید و پایداری پروتز زانو",
  "view": "مشاهده‌ی عکس در اندازه‌ی بزرگ‌تر",
 },
}

# افتخارات: top=True یعنی در صفحه‌ی اصلی هم نمایش داده شود. [عنوان، توضیح]
HONORS = [
 {
  "icon": "medal",
  "top": True,
  "who": ["h"],
  "fa": [
   "برگزیده‌ی شصت‌وچهارمین جایزه‌ی البرز نخبگانی",
   "یکی از ۱۲ برگزیده‌ی بخش فناوران و مخترعان برای دستگاه تست تقید و پایداری پروتز زانو، همراه با تقدیر و اهدای مدال نقره از سوی دانشگاه صنعتی شریف در سال ۱۴۰۵.",
  ],
  "en": [
   "Laureate, 64th Alborz Elite Prize",
   "One of 12 laureates in the Technologists & Inventors category for the knee prosthesis constraint and stability test rig. Sharif University of Technology also presented a commendation and a silver medal in 2026.",
  ],
 },
 {
  "icon": "trophy",
  "top": True,
  "who": ["h", "a"],
  "fa": ["مقام دوم بیست‌وششمین جشنواره‌ی جوان خوارزمی", "برای ربات‌های سورتر پستی — ۱۴۰۳."],
  "en": ["2nd place, 26th Khwarizmi Youth Festival", "For the postal sorting robots — 2024."],
 },
 {
  "icon": "trophy",
  "top": True,
  "who": ["h"],
  "fa": [
   "مقام دوم بیست‌وچهارمین جشنواره‌ی جوان خوارزمی",
   "برای دستگاه تست پروتز زانو، همراه با گواهی یونسکو و تقدیر رئیس‌جمهور — ۱۴۰۱.",
  ],
  "en": [
   "2nd place, 24th Khwarizmi Youth Festival",
   "For the knee prosthesis test rig, with a UNESCO certificate and a presidential commendation — 2022.",
  ],
 },
 {
  "icon": "trophy",
  "top": False,
  "who": ["h", "a"],
  "fa": ["طرح برتر چهارمین جشنواره‌ی طراحی صنعتی ایران", "برای ربات‌های هوشمند پستی — ۱۴۰۳."],
  "en": ["Best design, 4th Iran Industrial Design Festival", "For the postal sorting robots — 2024."],
 },
 {
  "icon": "star",
  "top": False,
  "who": ["h", "a"],
  "fa": ["استارتاپ برتر پارک علم و فناوری شریف", "برای تیم ربات‌های هوشمند پستی — ۱۴۰۳."],
  "en": ["Top startup, Sharif Science & Technology Park", "For the postal sorting robots team — 2024."],
 },
 {
  "icon": "star",
  "top": False,
  "who": ["m"],
  "fa": ["پژوهشگر و فناور برتر دانشکده‌ی مکانیک شریف", "مقطع کارشناسی ارشد، هفته‌ی پژوهش — ۱۴۰۴."],
  "en": [
   "Top researcher & technologist, Sharif",
   "MSc level, Faculty of Mechanical Engineering, Research Week — 2025.",
  ],
 },
]

# مقاله‌ی اصلی
PUB_MAIN = {
 "title": "Frictional behavior between bone and additively manufactured Ti6Al4V implants is affected by bone density and surface texture under varying loads",
 "journal": "Scientific Reports",
 "publisher": "Nature Portfolio",
 "year": "2025",
 "doi": "https://doi.org/10.1038/s41598-025-25586-0",
 "who": ["h"],
 "authors": "Ali Abedi, Farzam Farahmand, Mohammadjavad Salmanimehrjardi &amp; <b>Hasan Nasiri Khonsari</b>",
 "badge": "Scientific Reports — Nature · <b>Q1</b>",
 "fa": {
  "summary": "بررسی رفتار اصطکاکی میان استخوان و ایمپلنت‌های تیتانیومی (<bdi>Ti6Al4V</bdi>) ساخته‌شده با روش ذوب لیزری انتخابی (<bdi>SLM</bdi>). در این پژوهش، ضریب اصطکاک برای ترکیب‌های مختلف چگالی استخوان، بافت سطح ایمپلنت و میزان بار اندازه‌گیری شد؛ نتایجی که به طراحی ایمپلنت‌های ارتوپدی سفارشی و متناسب با ویژگی‌های استخوانی هر بیمار کمک می‌کند.",
  "role": "نقش ما در این پژوهش: توسعه و ساخت دستگاه آزمون اصطکاک.",
 },
 "en": {
  "summary": "A study of friction between bone and titanium (Ti6Al4V) implants made by selective laser melting (SLM). The friction coefficient was measured for different combinations of bone density, implant surface texture and load — results that support the design of custom orthopaedic implants matched to each patient's bone.",
  "role": "Our role: development and fabrication of the friction test apparatus.",
 },
}

# مقاله‌های دیگر
PUBS = [
 {
  "who": ["a"],
  "title": "Large deformation of shape-memory polymer-based lattice metamaterials",
  "venue": "International Journal of Mechanical Sciences (Elsevier) · <a href=\"https://doi.org/10.1016/j.ijmecsci.2022.107593\" target=\"_blank\" rel=\"noopener\">DOI ↗</a>",
 },
 {
  "who": ["m"],
  "title": "Prediction of Lower Limb Gait Trajectories in Patients with Cerebral Palsy Using Deep Learning Models",
  "venue": "ICRoM 2025 — Best Paper",
 },
 {
  "who": ["m"],
  "title": "Application of Deep Learning Models in Classification of Sagittal Gait Patterns Based on Rodda's Classification System in Patients with Cerebral Palsy",
  "venue": "ICBME 2024",
 },
 {
  "who": ["a"],
  "title": "Simulation and Fabrication of Auxetic Polymer Tube and Shape Memory Behavior",
  "venue": "9th International Conference on Manufacturing Engineering, Tehran · <a href=\"https://civilica.com/doc/2014920\" target=\"_blank\" rel=\"noopener\">Link ↗</a>",
 },
 {
  "who": ["m"],
  "title": "Design and Control of a Cable-Driven Parallel Robot for Postural Alignment Improvement in Cerebral Palsy",
  "venue": "Manuscript in preparation",
 },
]

# مهارت‌ها: [عنوان دسته، [برچسب‌ها]]
SKILLS = [
 {
  "fa": [
   "طراحی و تحلیل",
   [
    "SolidWorks",
    "CATIA",
    "Inventor",
    "ANSYS",
    "Abaqus",
    "طراحی مکانیزم",
    "تحلیل اجزای محدود (<bdi>FEA</bdi>)",
    "تحلیل ارتعاشی",
   ],
  ],
  "en": [
   "Design & analysis",
   ["SolidWorks", "CATIA", "Inventor", "ANSYS", "Abaqus", "Mechanism design", "FEA", "Vibration analysis"],
  ],
 },
 {
  "fa": [
   "ساخت و تولید",
   [
    "ماشین‌کاری <bdi>CNC</bdi>",
    "SolidCAM",
    "Mastercam",
    "PowerMill",
    "GD&amp;T",
    "سازه‌های جوشی",
    "فورج سرد",
    "کامپوزیت",
   ],
  ],
  "en": [
   "Manufacturing",
   [
    "CNC machining",
    "SolidCAM",
    "Mastercam",
    "PowerMill",
    "GD&amp;T",
    "Welded structures",
    "Cold forging",
    "Composites",
   ],
  ],
 },
 {
  "fa": [
   "اتوماسیون و کنترل",
   [
    "<bdi>PLC</bdi> دلتا",
    "Siemens TIA Portal",
    "HMI",
    "LabVIEW",
    "MATLAB / Simulink",
    "ADAMS",
    "کنترل <bdi>PID</bdi> و مود لغزشی",
    "کنترل حرکت",
   ],
  ],
  "en": [
   "Automation & control",
   [
    "Delta PLC",
    "Siemens TIA Portal",
    "HMI",
    "LabVIEW",
    "MATLAB / Simulink",
    "ADAMS",
    "PID & sliding-mode control",
    "Motion control",
   ],
  ],
 },
 {
  "fa": [
   "الکترونیک و نمونه‌سازی",
   ["ARM / STM32", "AVR / Arduino", "Altium", "Proteus", "پرینت سه‌بعدی <bdi>FDM</bdi> و <bdi>DLP</bdi>"],
  ],
  "en": ["Electronics & prototyping", ["ARM / STM32", "AVR / Arduino", "Altium", "Proteus", "FDM & DLP 3D printing"]],
 },
 {
  "fa": [
   "رباتیک و هوش مصنوعی",
   [
    "ربات صنعتی و خدماتی",
    "ربات کابلی",
    "اسکلت بیرونی",
    "یادگیری عمیق (<bdi>CNN</bdi>، <bdi>LSTM</bdi>، <bdi>Transformer</bdi>)",
   ],
  ],
  "en": [
   "Robotics & AI",
   [
    "Industrial & service robots",
    "Cable-driven robots",
    "Exoskeletons",
    "Deep learning (CNN, LSTM, Transformer)",
   ],
  ],
 },
]

# سوابق کاری: [زمان، عنوان، محل، توضیح]؛ team=True یعنی کار خود گروه
EXPERIENCE = [
 {
  "who": ["h", "a", "m"],
  "team": True,
  "fa": [
   "۱۴۰۴ تا اکنون",
   "پیمانکاری طراحی و ساخت — گروه فنی مهندسی انتها",
   "تهران و اصفهان",
   "ساخت قطعات، مجموعه‌ها و سازه‌های صنعتی: برآورد و قیمت‌گذاری، تأمین متریال، مدیریت فرآیندهای ماشین‌کاری، برش لیزر، خم‌کاری، نورد و جوشکاری، کنترل کیفیت و مونتاژ.",
  ],
  "en": [
   "2025 – present",
   "Design & fabrication contracting — Enteha Group",
   "Tehran & Isfahan",
   "Industrial parts, assemblies and structures: estimating and pricing, material procurement, managing machining, laser cutting, bending, rolling and welding, quality control and assembly.",
  ],
 },
 {
  "who": ["h"],
  "team": False,
  "fa": [
   "۱۴۰۴ تا اکنون",
   "مهندس ارشد مکانیک",
   "تهران",
   "طراحی قطعه و مجموعه، بازرسی ابعادی و جوش، و مدیریت کارگاه‌های ماشین‌کاری و ساخت بیرونی؛ تا امروز بیش از ۸٬۰۰۰ قطعه‌ی صنعتی تحویل شده است.",
  ],
  "en": [
   "2025 – present",
   "Senior Mechanical Engineer",
   "Tehran",
   "Part and assembly design, dimensional and weld inspection, and management of machining and external fabrication shops; more than 8,000 industrial parts delivered so far.",
  ],
 },
 {
  "who": ["a"],
  "team": False,
  "fa": [
   "آذر ۱۴۰۴ تا اکنون",
   "مهندس مکانیک تولید (خوداشتغال)",
   "اصفهان",
   "پیمانکاری، ساخت، کنترل کیفی و مونتاژ مجموعه‌قطعات صنعتی و مدیریت تیم مهندسی.",
  ],
  "en": [
   "2025 – present",
   "Production Mechanical Engineer (self-employed)",
   "Isfahan",
   "Contract fabrication, quality control and assembly of industrial part sets; leading an engineering team.",
  ],
 },
 {
  "who": ["m"],
  "team": False,
  "fa": [
   "۱۴۰۴",
   "مهندس تحقیق و توسعه‌ی رباتیک",
   "تهران",
   "ربات اسکلت بیرونی پایین‌تنه: طراحی مفهومی، انتخاب عملگر، طراحی سازه و مکانیزم و طراحی مکانیکی جزئی.",
  ],
  "en": [
   "2025",
   "R&D Robotics Engineer",
   "Tehran",
   "Lower-limb exoskeleton: concept design, actuator selection, structure and mechanism, detailed mechanical design.",
  ],
 },
 {
  "who": ["m"],
  "team": False,
  "fa": [
   "۱۴۰۳ تا ۱۴۰۴",
   "داور ثبت اختراع در حوزه‌ی مکانیک — دانشگاه صنعتی شریف",
   "تهران",
   "بررسی و داوری تقاضانامه‌های ثبت اختراع در حوزه‌ی مهندسی مکانیک.",
  ],
  "en": [
   "2024 – 2025",
   "Patent Examiner, Mechanical Engineering — Sharif University of Technology",
   "Tehran",
   "Reviewing and evaluating patent applications in mechanical engineering.",
  ],
 },
 {
  "who": ["h"],
  "team": False,
  "fa": [
   "۱۴۰۲",
   "مدرس — دانشگاه تهران، پردیس بین‌المللی کیش",
   "کیش",
   "تدریس دروس «روش‌های تولید» و «فیزیک ۲» در نیم‌سال دوم ۱۴۰۲-۱۴۰۳.",
  ],
  "en": [
   "2024",
   "Lecturer — University of Tehran, Kish International Campus",
   "Kish",
   "Taught Manufacturing Processes and Physics 2 in the second semester of 2023–24.",
  ],
 },
 {
  "who": ["m"],
  "team": False,
  "fa": [
   "۱۴۰۲ تا ۱۴۰۴",
   "مدرس و دستیار آموزشی — دانشگاه صنعتی شریف",
   "تهران",
   "تدریس آزمایشگاه‌های دینامیک ماشین و اندازه‌گیری و کنترل؛ دستیار آموزشی دروس کنترل غیرخطی، رباتیک پزشکی، بیومکانیک اسکلتی‌عضلانی و دینامیک پیشرفته.",
  ],
  "en": [
   "2023 – 2025",
   "Lecturer & Teaching Assistant — Sharif University of Technology",
   "Tehran",
   "Taught the Dynamics of Machinery and Measurement & Control laboratories; TA for Nonlinear Control, Medical Robotics, Musculoskeletal Biomechanics and Advanced Dynamics.",
  ],
 },
 {
  "who": ["m"],
  "team": False,
  "fa": [
   "۱۴۰۱ تا اکنون",
   "دستیار پژوهشی — آزمایشگاه رباتیک پزشکی، دانشگاه صنعتی شریف",
   "تهران",
   "پژوهش در رباتیک پزشکی و توانبخشی، زیر نظر دکتر فرزام فرهمند و دکتر سعید بهزادی‌پور.",
  ],
  "en": [
   "2022 – present",
   "Research Assistant — Medical Robotics Lab, Sharif University of Technology",
   "Tehran",
   "Research in medical and rehabilitation robotics, supervised by Dr Farzam Farahmand and Dr Saeed Behzadipour.",
  ],
 },
 {
  "who": ["a"],
  "team": False,
  "fa": [
   "۱۴۰۱ تا ۱۴۰۳",
   "سرپرست تولید — ربات‌های سورتر پستی",
   "تهران",
   "ساخت و مدیریت تولید ربات‌های هوشمند تفکیک مرسولات پست ایران؛ طراحی خط تولید مطابق استانداردهای تولید صنعتی؛ بهینه‌سازی هزینه و فرآیند.",
  ],
  "en": [
   "2022 – 2024",
   "Production Supervisor — Postal Sorting Robots",
   "Tehran",
   "Fabrication and production management of smart parcel-sorting robots for Iran Post; production line design to industrial standards; cost and process optimisation.",
  ],
 },
 {
  "who": ["m"],
  "team": False,
  "fa": [
   "۱۴۰۱",
   "کارآموز مهندسی مکانیک — چاپ سه‌بعدی ساختمان",
   "تهران",
   "طراحی مفهومی، امکان‌سنجی و تحلیل دینامیکی مکانیزم ربات چاپ ساختمان با نرم‌افزار <bdi>ADAMS</bdi>.",
  ],
  "en": [
   "2022",
   "Mechanical Engineering Intern — construction 3D printing",
   "Tehran",
   "Concept design, feasibility study and dynamic analysis of a construction-printing robot in ADAMS.",
  ],
 },
 {
  "who": ["h"],
  "team": False,
  "fa": [
   "۱۴۰۰ تا ۱۴۰۳",
   "مدیر طراحی محصول (پاره‌وقت)",
   "تهران",
   "طراحی مکانیک و الکترونیک ربات متحرک با چرخ‌های همه‌جهته.",
  ],
  "en": [
   "2021 – 2024",
   "Product Design Manager (part-time)",
   "Tehran",
   "Mechanical and electronic design of an omnidirectional mobile robot.",
  ],
 },
 {
  "who": ["h"],
  "team": False,
  "fa": [
   "۱۳۹۹ تا ۱۴۰۴",
   "مدیر واحد مهندسی مکانیک — رباتیک صنعتی",
   "تهران",
   "توسعه‌ی مکانیکی ربات‌های صنعتی؛ مدیریت ساخت ۵۰ ربات سورتر برای مرکز توزیع مرسولات تهران و ۳۰ ربات برای کرمانشاه، هماهنگی کارگاه‌ها و سرپرستی تیم مونتاژ و یکپارچه‌سازی.",
  ],
  "en": [
   "2020 – 2025",
   "Head of Mechanical Engineering — Industrial Robotics",
   "Tehran",
   "Mechanical development of industrial robots; managed the build of 50 sorting robots for Iran Post's Tehran distribution centre and 30 for Kermanshah, coordinating workshops and supervising the assembly and integration team.",
  ],
 },
 {
  "who": ["h", "a"],
  "team": False,
  "fa": [
   "۱۳۹۸",
   "کارآموز پروژه — اتوماسیون تئاتر شهر",
   "تهران",
   "اتوماسیون و تجهیز ماشین‌آلات سالن اصلی تئاتر شهر تهران.",
  ],
  "en": [
   "2019",
   "Project Intern — Tehran City Theatre automation",
   "Tehran",
   "Automation and stage machinery for the main hall of Tehran City Theatre.",
  ],
 },
 {
  "who": ["a"],
  "team": False,
  "fa": [
   "۱۳۹۶ تا ۱۳۹۷",
   "کارشناس فنی و تحقیق و توسعه — شکل‌دهی فلز",
   "اصفهان",
   "طراحی و مونتاژ قطعات ماشین‌آلات، رزوه‌زنی و فورج سرد، اندازه‌گیری و کنترل کیفیت، <bdi>GD&amp;T</bdi>.",
  ],
  "en": [
   "2017 – 2018",
   "Technical & R&D Specialist — metal forming",
   "Isfahan",
   "Design and assembly of machine parts, thread rolling and cold forging, measurement and quality control, GD&amp;T.",
  ],
 },
]

# آیکون کارت‌های سه خدمت (SVG)
SVC_ICONS = {
 "custom-machines": "<svg viewBox=\"0 0 24 24\" width=\"26\" height=\"26\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"3\"/><path d=\"M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1\"/></svg>",
 "automation": "<svg viewBox=\"0 0 24 24\" width=\"26\" height=\"26\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><rect x=\"5\" y=\"7\" width=\"14\" height=\"11\" rx=\"3\"/><path d=\"M12 7V4M9 12h.01M15 12h.01M9 15h6\"/><circle cx=\"12\" cy=\"3.5\" r=\"1\"/></svg>",
 "parts-manufacturing": "<svg viewBox=\"0 0 24 24\" width=\"26\" height=\"26\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 20h16M6 20V9h12v11M9 9V5h6v4\"/><path d=\"M6 14h12\"/></svg>",
}

HOME_FEATURES = [
    dict(slug="knee-prosthesis-test-rig", clip="knee-motion",
         fa=("دستگاه آزمون پروتز زانو", "در این نما، دستگاه به‌طور هم‌زمان در پنج درجه‌ی آزادی حرکت می‌کند."),
         en=("Knee prosthesis test rig", "The rig moves in five degrees of freedom at once in this demonstration.")),
    dict(slug="postal-sorting-robots", clip="sorter-clean",
         fa=("ربات‌های سورتر پستی", "ربات با کج کردن سینی، مرسوله را در محل تعیین‌شده تخلیه می‌کند."),
         en=("Postal sorting robots", "The robot tilts its tray to drop each parcel at its assigned destination.")),
]


def persian_catalogue(name, fa, en):
    return {"files": {"fa": f"Enteha-{name}-FA.pdf"},
            "covers": dict.fromkeys(("fa", "en"), f"Enteha-{name}-FA.jpg"),
            "labels": {"fa": fa, "en": en}}

PROJECT_DOCUMENTS = {
    "dual-purpose-cnc": persian_catalogue("CNC", "جدول فنی مربوط به نسخه‌ی پیشین دستگاه است.", "Specifications refer to the earlier machine version."),
    "cable-drawing-robot": persian_catalogue("Farshchian", "ربات نقاش فرشچیان", "Farshchian drawing robot"),
    "postal-sorting-robots": persian_catalogue("Mobile-Robots", "طراحی مکانیکی ربات‌های حمل بار و خدمات رستورانی", "Mechanical design of cargo and restaurant robots"),
    "knee-prosthesis-test-rig": {
        "models": "ASTM F1223",
        "files": {"fa": "Enteha-Knee-Catalogue-fa.pdf"},
        "covers": dict.fromkeys(("fa","en"), "Enteha-Knee-Catalogue-fa.jpg"),
    },
    "dmd-powder-feeder": {
        "models": "PSM100 / PSM200",
        "files": {lang: f"Enteha-PSM-Catalogue-{lang}-v4.0.pdf" for lang in ("fa", "en")},
        "covers": {lang: f"Enteha-PSM-Catalogue-{lang}-v4.0.jpg" for lang in ("fa", "en")},
    },
}

# واگذاری بخش مکانیکی پروژه به پیمانکار فرعی
SUBCONTRACT = "mechanical-subcontracting"
PACKAGE = {
 "fa": {
  "title": "پیمانکار فرعی ساخت و مونتاژ مکانیکی برای شرکت‌های مهندسی | انتها",
  "nav": "واگذاری بخش مکانیکی پروژه",
  "h1": "پیمانکار فرعی ساخت تجهیزات مکانیکی برای پروژه‌های صنعتی",
  "desc": "بخش مکانیکی پروژه را با یک قرارداد به انتها بسپارید. از بررسی نقشه و تأمین قطعات تا مدیریت کارگاه‌ها، مونتاژ و آزمون در تهران و اصفهان برای سراسر ایران.",
  "lead": "اگر قرارداد اصلی را گرفته‌اید، می‌توانید ساخت یک زیرمجموعه را از خرید قطعات تا آزمون تحویل به انتها بسپارید. تیم شما محل اتصال به دستگاه اصلی و معیار پذیرش را مشخص می‌کند. ما کارگاه‌ها را هماهنگ می‌کنیم و مسئولیت ساخت، کنترل کیفیت و مونتاژ را می‌پذیریم.",
  "who": "چه زمانی برون‌سپاری ساخت به‌صرفه است؟",
  "cases": [
   ("شرکت‌های مهندسی و پیمانکاران اصلی (EPC)", "اگر نقشه‌ها آماده است، محدوده‌ی یک زیرمجموعه را مشخص کنید. تأمین مواد، تراشکاری، برش لیزر، جوشکاری و هماهنگی تحویل قطعات با ماست. تیم شما روی یکپارچه‌سازی پروژه تمرکز می‌کند."),
   ("شرکت‌های برق، الکترونیک و اتوماسیون", "برای ساخت بدنه، شاسی یا پایه‌ی نصب تجهیزات، ابعاد قطعات برقی، محل اتصال‌ها و فضای لازم برای کابل‌کشی و دسترسی را بفرستید. اگر نقشه ندارید، طراحی مکانیکی را جداگانه برآورد می‌کنیم."),
   ("شرکت‌های دولتی و واحدهای تدارکات", "برای استعلام یک مجموعه‌ی کامل، مشخصات فنی، اقلامی که خودتان تأمین می‌کنید و مدارک لازم برای تحویل را اعلام کنید. به این ترتیب می‌توان هزینه‌ی ساخت، مونتاژ و آزمون را در یک پیشنهاد بررسی کرد."),
   ("کارخانه‌ها و خطوط تولید", "برای تعویض یک مجموعه یا سفارش دوره‌ای قطعات، نقشه‌ی آخرین نسخه، تعداد هر سری و فرصت توقف خط را مشخص کنید. اگر قطعه باید با تجهیزات موجود جفت شود، ابعاد محل نصب را هم بررسی می‌کنیم.")],
  "example": "یک تجربه از واگذاری ساخت طبق نقشه",
  "story": "یک شرکت نقشه‌های مجموعه را کامل کرده بود، ولی فقط در دوره‌ی ساخت به نیروی پیگیری کارگاه‌ها نیاز داشت. به‌جای استخدام نیرو برای همین دوره، ساخت و مونتاژ را به ما سپرد. تیم ما کار تراشکار، لیزرکار و جوشکار را هماهنگ کرد، قطعات را کنترل کرد و مجموعه را پس از مونتاژ و آزمون تحویل داد.",
  "steps_h": "قبل از شروع درباره‌ی چه چیزهایی توافق می‌کنیم؟",
  "steps": [
   ("مرز مسئولیت‌ها", "روی فهرست قطعات مشخص می‌کنیم چه اقلامی با کارفرماست، ما چه می‌سازیم و نصب و راه‌اندازی تا کجا در قرارداد است."),
   ("نقشه و نمونه‌ی اول", "نسخه‌ی نقشه، تلرانس‌های حساس و محل اتصال به سایر اجزا را بررسی می‌کنیم. برای تولید سری، روش تأیید نمونه‌ی اول را پیش از شروع تیراژ تعیین می‌کنیم."),
   ("کنترل و تحویل", "درباره‌ی ابعاد کنترلی، آزمون عملکرد و مدارک تحویل توافق می‌کنیم. در سفارش‌های تکراری، در صورت نیاز گیج یا فیکسچر آزمون می‌سازیم.")],
  "brief": "نام شرکت، شرح بخش واگذارشده، تعداد نمونه و تیراژ هر سری، شهر، موعد تحویل و معیار قبولی را بفرستید. اگر طراحی یا تحقیق و توسعه لازم است، آن را جدا از ساخت قیمت‌گذاری می‌کنیم.",
  "work": "تجربه‌های ساخت قطعات و مجموعه‌های صنعتی",
  "caption": "نمونه‌هایی از کار تیم و کارگاه‌های همکار در ساخت تک‌مجموعه و تولید سری",
 },
 "en": {
  "title": "Mechanical Subcontractor for Engineering Projects in Iran | Enteha",
  "nav": "Mechanical subcontracting",
  "h1": "Mechanical fabrication and assembly for prime contractors",
  "desc": "Outsource a mechanical work package to Enteha in Iran. We coordinate sourcing, fabrication, assembly and testing through teams in Tehran and Isfahan.",
  "lead": "If you have won a contract and need a mechanical team for one phase, assign us a subassembly. You define the interfaces and acceptance criteria. We manage the workshops and deliver the assembled, tested unit.",
  "who": "When does it make sense to outsource?",
  "cases": [
   ("Engineering firms and prime contractors", "Define the subassembly on your drawings. We manage materials, machining, laser cutting, welding and part deliveries while your engineers focus on system integration."),
   ("Electrical and automation teams", "For equipment housings, frames or mounts, share component dimensions, mounting points, cable routes and service clearances. We can quote mechanical design separately if drawings are unavailable."),
   ("Public-sector procurement teams", "Specify the technical requirements, customer-supplied items and handover documents. This lets you review fabrication, assembly and testing in one proposal."),
   ("Factories and production lines", "For replacement assemblies or repeat batches, specify drawing revisions, lot sizes and downtime windows. We review mounting dimensions where parts must fit existing equipment.")],
  "example": "A build-to-print handover",
  "story": "A company had finished its assembly drawings and needed someone to supervise suppliers only during fabrication. It outsourced the assembly to us instead of hiring for that phase. We coordinated turning, laser cutting and welding, inspected the parts and delivered the assembled unit after testing.",
  "steps_h": "What we agree before fabrication",
  "steps": [
   ("Scope", "Mark customer-supplied items on the bill of materials. Determine who builds each part and whether installation and commissioning are included."),
   ("Drawings and first article", "Review revisions, critical tolerances and mating interfaces. For batch orders, agree on first-article approval before production."),
   ("Inspection and delivery", "Define measurements, functional tests and handover documents. We build gauges or test fixtures for repeat orders when needed.")],
  "brief": "Include your company, scope, prototype and batch quantities, delivery city, deadline and acceptance criteria. We quote design and R&D separately from fabrication.",
  "work": "Industrial parts and assemblies from our workshop network",
  "caption": "Examples of single assemblies and batch production by our team and partner workshops",
 },
}
WORK_SAMPLES = [
 ("work-frame-welding", ("فریم مکانیزم از فولاد St37", "قوطی و ورق را با لیزر برش دادیم. پس از خم‌کاری ورق، قطعات را با جوش آرگون به هم متصل کردیم و مهره‌پرچ‌ها را نصب کردیم."), ("St37 steel mechanism frame", "We laser-cut the tubing and sheet, bent the panels, TIG-welded the frame and installed rivet nuts.")),
 ("flange-pt", ("مجموعه‌ی آب‌بند استیل ۳۰۴", "پس از تراشکاری و سوراخ‌کاری CNC و جوش آرگون، سطح جوش را با آزمون مایع نافذ (PT) بررسی کردیم و ابعاد نهایی را با نقشه تطبیق دادیم."), ("304 stainless sealing assembly", "After CNC turning, drilling and TIG welding, we used liquid penetrant testing on the weld and checked final dimensions against the drawing.")),
 ("ptfe-part-1", ("تولید سری قطعه و واشر تفلون", "برای آب‌بندی در محیط خورنده، قطعات PTFE را با تراش CNC در تیراژ ساختیم. ابعاد محل آب‌بندی در هر سری اهمیت داشت."), ("Batch production of PTFE seals", "We CNC-turned PTFE parts and washers for use in a corrosive environment, paying particular attention to sealing dimensions across the batch.")),
 ("spline-shaft-1", ("شفت فولادی با دو سر هزارخار", "برای انتقال گشتاور، هر دو سر شفت را ماشین‌کاری کردیم. نحوه‌ی درگیری هزارخار با قطعه‌ی مقابل در هر دو سمت اهمیت داشت."), ("Double-ended splined shaft", "We machined splines at both ends of a steel shaft to transmit torque. Each end needed to engage its mating component correctly.")),
]
