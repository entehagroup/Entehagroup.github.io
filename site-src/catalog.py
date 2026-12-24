"""Navigation targets, portfolio order and customer guide."""
PRIMARY = ("stainless-seal", "mechanism-frame-st37", "rail-guided-test-platform")
EQUIPMENT = ("knee-prosthesis-test-rig", "dmd-powder-feeder")
ROBOTS = ("postal-sorting-robots", "karnak")
VISIBLE = PRIMARY + EQUIPMENT + ROBOTS + ("cnc-kettle-spinning", "injection-mould")
LABELS = {
 "fa": dict(products="محصولات", guide="راهنمای سفارش و همکاری", projects="پروژه‌ها", selected="پروژه‌های منتخب", all="مشاهده‌ی همه‌ی پروژه‌ها", more="مشاهده‌ی پروژه‌های بیشتر", view="جزئیات پروژه ←",
     equipment="تجهیزات آزمون و تغذیه‌ی پودر", mobile="ربات‌های متحرک", cooperation="همکاری مهندسی", start="درخواست بررسی پروژه",
     intro="برای سفارش دستگاه، مشخصات کاربردتان را بفرستید. امکان ساخت، زمان تحویل و قیمت را برای همان سفارش بررسی می‌کنیم.",
     robot="سورتر پستی و کارناک دو نمونه از تجربه‌ی تیم در طراحی مکانیک ربات متحرک‌اند. برای طراحی پلتفرم متناسب با کار شما، وزن بار، ابعاد مسیر، نوع کف و زمان کارکرد را بررسی می‌کنیم. ساخت عین نمونه‌های قبلی نیاز به بررسی جداگانه دارد.",
     guide_intro="برای شروع، نقشه یا عکس قطعه، تعداد و موعد تحویل را بفرستید. اگر در مرحله‌ی ایده هستید، کارکرد مورد انتظار دستگاه را توضیح بدهید.",
     steps=[("استعلام و بررسی فنی","نقشه‌های ساخت و مونتاژ، فهرست قطعات و ابعاد حساس را مرور می‌کنیم. برآورد اولیه رایگان است و معمولاً یک تا دو هفته زمان می‌برد. طراحی، تحقیق و توسعه یا تهیه‌ی نقشه از روی نمونه را جداگانه برآورد می‌کنیم."),
            ("توافق روی محدوده‌ی کار","پیش از شروع، نسخه‌ی نقشه، مسئول خرید هر قلم، قیمت، برنامه‌ی تحویل و معیار پذیرش را مشخص می‌کنیم. برای تولید سری، روش تأیید نمونه‌ی اول را هم تعیین می‌کنیم."),
            ("ساخت، کنترل کیفیت و تحویل","انتخاب کارگاه، تأمین مواد، ماشین‌کاری، جوشکاری و مونتاژ را طبق قرارداد پیگیری می‌کنیم. ابعاد و عملکرد مجموعه را با معیارهای مورد توافق می‌سنجیم و درباره‌ی نصب و مدارک تحویل از ابتدا هماهنگ می‌شویم.")],
     terms="اگر تیم شما به مهندس مکانیک نیاز دارد، می‌توانیم طراحی، بررسی تلرانس‌ها یا نظارت بر ساخت را با حق‌الزحمه‌ی مشخص بر عهده بگیریم. در پروژه‌های منتخب، مشارکت در سود هم قابل بررسی است. پیش از شروع، سهم هر طرف، هزینه‌ها، مالکیت طرح و روش تسویه باید به‌صورت مکتوب روشن شود."),
 "en": dict(products="Products", guide="Ordering and collaboration guide", projects="Projects", selected="Selected projects", all="View all projects", more="Show more projects", view="Project details →",
     equipment="Test equipment and powder feeding", mobile="Mobile robots", cooperation="Engineering partnerships", start="Discuss your project",
     intro="Send your application requirements. We review feasibility, delivery and pricing for each order.",
     robot="The postal sorter and Karnak illustrate our mechanical design experience. We size a new mobile platform around payload, clearances, floor conditions and duty cycle. Reproducing an earlier model requires a separate review.",
     guide_intro="Send a drawing or photo, quantity and target date. If you are still developing the concept, describe the task the machine needs to perform.",
     steps=[("Initial review","We check drawings, the bill of materials and critical dimensions. An initial estimate is free and usually takes one to two weeks. Design, R&D and preparing drawings from a sample are quoted separately."),
            ("Agreeing the scope","We agree the drawing revision, sourcing responsibilities, price, schedule and acceptance criteria. For batches, we also agree on first-article approval."),
            ("Production and handover","We coordinate workshops, materials, machining, welding and assembly as agreed. We check dimensions and function against the agreed criteria. Installation and documentation requirements are defined upfront.")],
     terms="We can join your team for mechanical design, tolerance reviews or fabrication supervision for an agreed fee. We also consider profit sharing on selected projects. The parties agree in writing on costs, shares, design ownership and settlement before starting."),
 "ar": dict(products="المنتجات", guide="دليل الطلب والتعاون", projects="المشاريع", selected="مشاريع مختارة", all="عرض جميع المشاريع", more="عرض المزيد من المشاريع", view="تفاصيل المشروع ←",
     equipment="معدات الاختبار وتغذية المسحوق", mobile="الروبوتات المتحركة", cooperation="التعاون الهندسي", start="ناقش مشروعك معنا",
     intro="أرسل مواصفات الاستخدام لنراجع إمكانية التصنيع والسعر وموعد التسليم لكل طلب.",
     robot="روبوت الفرز وكارناك مثالان على خبرة الفريق في التصميم الميكانيكي. ندرس وزن الحمولة وعرض الممرات ونوع الأرضية ومدة التشغيل لتصميم منصة مناسبة. يتطلب تصنيع نسخة مطابقة دراسة مستقلة.",
     guide_intro="أرسل رسماً أو صورة للقطعة والكمية ومدينة التسليم والموعد المطلوب. إذا كان المشروع في مرحلة الفكرة، اشرح الوظيفة المطلوبة من الآلة.",
     steps=[("المراجعة الأولية","نراجع المخططات وقائمة القطع والأبعاد الحرجة. التقدير الأولي مجاني ويستغرق عادة من أسبوع إلى أسبوعين. نسعّر التصميم والبحث والتطوير وإعداد الرسومات من العينة بشكل منفصل."),
            ("تحديد نطاق العمل","نتفق على نسخة المخطط ومسؤوليات الشراء والسعر والجدول الزمني ومعايير الاستلام وآلية اعتماد العينة الأولى للدفعات."),
            ("التصنيع والفحص والتسليم","ننسق عمل الورش وشراء المواد والتشغيل واللحام والتجميع حسب العقد. نفحص الأبعاد والأداء وفق المعايير المتفق عليها. للطلبات من العراق نراجع خيارات الشحن والتكاليف قبل تأكيد الطلب.")],
     terms="يمكننا مساندة فريقكم في التصميم الميكانيكي أو مراجعة التفاوتات أو الإشراف على التصنيع مقابل أتعاب متفق عليها. ندرس أيضاً تقاسم الأرباح في مشاريع مختارة بعد تحديد الحصص والتكاليف وملكية التصميم وآلية التسوية كتابةً.")
}
