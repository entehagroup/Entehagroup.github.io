/* رفتارهای مشترک همه‌ی صفحه‌های سایت انتها. محتوای صفحه در HTML ساخته شده است؛
   این فایل فقط نمایش تدریجی، گالری، فرم تماس و آمار را اضافه می‌کند. */
(function(){
  var L = document.documentElement.lang;
  var T = {
    ar: {close:'إغلاق', prev:'السابق', next:'التالي', send:'إرسال الطلب', sending:'جارٍ الإرسال…',
         ok:'تم إرسال طلبك. سنتواصل معك قريباً.', err:'تعذر الإرسال. حاول مجدداً أو راسلنا بالبريد الإلكتروني.', net:'يرجى التحقق من الاتصال بالإنترنت.'},
    fa: {close:'بستن', prev:'قبلی', next:'بعدی', send:'ارسال پیام', sending:'در حال ارسال…',
         ok:'پیام شما ارسال شد. به‌زودی پاسخ می‌دهیم.', err:'ارسال انجام نشد. لطفاً دوباره تلاش کنید یا از ایمیل استفاده کنید.', net:'ارسال انجام نشد. اتصال اینترنت را بررسی کنید.'},
    en: {close:'Close', prev:'Previous', next:'Next', send:'Send message', sending:'Sending…',
         ok:"Your message has been sent. We'll get back to you soon.", err:'Sending failed. Please try again or use email.', net:'Sending failed. Please check your connection.'}
  }[L];
  function fmt(n){ return L === 'en' ? String(n) : String(n).replace(/\d/g, function(d){ return (L === 'ar' ? '٠١٢٣٤٥٦٧٨٩' : '۰۱۲۳۴۵۶۷۸۹')[d]; }); }

  /* آمار کلیک‌ها با شناسه‌ی ثابت انگلیسی (slug) در label.
     دانلود فایل‌ها و لینک‌های بیرونی را «Enhanced measurement» خود گوگل ثبت می‌کند. */
  window.track = function(name, params){ try{ gtag('event', name, params || {}); }catch(e){} };
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('a,button'); if(!a) return;
    var pc = a.closest('[data-project]');
    if(pc){ track('project_open', {label: pc.getAttribute('data-project'), place: pc.getAttribute('data-place') || 'page'}); return; }
    var svc = a.closest('[data-service]');
    if(svc){ track('service_click', {label: svc.getAttribute('data-service'), place: svc.getAttribute('data-place') || 'page'}); return; }
    var href = a.getAttribute('href') || '';
    if(a.classList.contains('lang')) track('lang_switch', {label: a.hreflang});
    else if(href.indexOf('tel:') === 0) track('contact_click', {label: 'phone'});
    else if(href.indexOf('mailto:') === 0){
      track('contact_click', {label: 'email'});
      if(href.includes('?subject=')) track('quote_email_click', {place: a.closest('#contact') ? 'contact' : 'hero', language: L});
    }
    else if(a.hasAttribute('data-contact')) track('contact_click', {label: a.getAttribute('data-contact')});
  }, true);

  /* آمار پخش ویدیوهای خود سایت؛ هم‌زمان فقط یک ویدیو پخش شود */
  var vids = document.querySelectorAll('video[data-id]');
  vids.forEach(function(v){
    var sent = false;
    v.addEventListener('play', function(){
      vids.forEach(function(o){ if(o !== v) o.pause(); });
      if(!sent){ sent = true; track('video_play', {label: v.getAttribute('data-id')}); }
    });
  });

  /* نمایش تدریجی بخش‌ها */
  if('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } });
    }, {threshold: 0.12});
    document.querySelectorAll('.reveal').forEach(function(el, i){ el.style.transitionDelay = (i % 3 * 0.08) + 's'; io.observe(el); });
  } else {
    document.querySelectorAll('.reveal').forEach(function(el){ el.classList.add('in'); });
  }

  /* اسکرول نرم به بخش‌های همین صفحه */
  document.querySelectorAll('a[href^="#"]').forEach(function(a){
    a.addEventListener('click', function(e){
      var t = document.getElementById(a.getAttribute('href').slice(1)); if(!t) return;
      e.preventDefault();
      var y = t.getBoundingClientRect().top + window.pageYOffset - document.querySelector('nav').offsetHeight - 12;
      window.scrollTo({top: y, behavior: 'smooth'});
    });
  });

  /* گالری تصاویر صفحه‌ی پروژه: هر دکمه با data-full، در گروه data-lb */
  var lb, list = [], idx = 0;
  function show(i){
    idx = (i + list.length) % list.length;
    lb.querySelector('img').src = list[idx].src; lb.querySelector('img').alt = list[idx].alt || '';
    lb.querySelector('.lb-c').textContent = (list[idx].alt ? list[idx].alt + ' — ' : '') + fmt(idx + 1) + ' / ' + fmt(list.length);
  }
  function close(){ lb.classList.remove('show'); document.body.style.overflow = ''; }
  function open(items, i){
    if(!lb){
      lb = document.createElement('div'); lb.className = 'm-lb'; lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true');
      lb.innerHTML = '<img alt=""><button type="button" class="lb-x" aria-label="' + T.close + '">×</button>'
        + '<button type="button" class="lb-p" aria-label="' + T.prev + '">' + (L === 'en' ? '‹' : '›') + '</button>'
        + '<button type="button" class="lb-n" aria-label="' + T.next + '">' + (L === 'en' ? '›' : '‹') + '</button><div class="lb-c"></div>';
      lb.onclick = function(e){ if(e.target === lb) close(); };
      lb.querySelector('.lb-x').onclick = close;
      lb.querySelector('.lb-p').onclick = function(){ show(idx - 1); };
      lb.querySelector('.lb-n').onclick = function(){ show(idx + 1); };
      document.addEventListener('keydown', function(e){
        if(!lb.classList.contains('show')) return;
        if(e.key === 'Escape') close();
        else if(e.key === 'ArrowRight') show(idx + (L === 'en' ? 1 : -1));
        else if(e.key === 'ArrowLeft') show(idx + (L === 'en' ? -1 : 1));
      });
      document.body.appendChild(lb);
    }
    list = items; show(i); lb.classList.add('show'); document.body.style.overflow = 'hidden'; lb.querySelector('.lb-x').focus();
  }
  document.querySelectorAll('[data-lb]').forEach(function(g){
    var btns = Array.prototype.slice.call(g.querySelectorAll('button[data-full]'));
    var seen = [], items = [];
    btns.forEach(function(b){ var s = b.getAttribute('data-full'); if(seen.indexOf(s) < 0){ seen.push(s); items.push({src: s, alt: b.getAttribute('data-alt') || ''}); } });
    btns.forEach(function(b){ b.addEventListener('click', function(){ open(items, seen.indexOf(b.getAttribute('data-full'))); }); });
  });

  /* فرم تماس (Formspree) بدون رفرش صفحه */
  var cform = document.getElementById('contactForm');
  if(cform){
    cform.addEventListener('submit', function(e){
      e.preventDefault();
      var status = document.getElementById('cfStatus'), btn = cform.querySelector('.cf-btn');
      status.textContent = ''; status.className = 'cf-status';
      btn.disabled = true; btn.textContent = T.sending;
      fetch(cform.action, {method: 'POST', body: new FormData(cform), headers: {'Accept': 'application/json'}})
        .then(function(res){
          if(res.ok){ track('contact_form_sent'); cform.reset(); status.textContent = T.ok; status.className = 'cf-status ok'; }
          else { status.textContent = T.err; status.className = 'cf-status err'; }
        })
        .catch(function(){ status.textContent = T.net; status.className = 'cf-status err'; })
        .then(function(){ btn.disabled = false; btn.textContent = T.send; });
    });
  }
})();

document.querySelectorAll('.feature-card video').forEach(function(video){
  var fa = document.documentElement.lang === 'fa';
  var toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'feature-toggle';
  var resume = !matchMedia('(prefers-reduced-motion: reduce)').matches;
  function play(){
    video.play().catch(function(){
      if (resume) { video.controls = true; toggle.hidden = true; }
    });
  }
  function sync(){
    toggle.classList.toggle('paused', video.paused);
    toggle.setAttribute('aria-label', (video.paused ? (fa ? 'پخش' : document.documentElement.lang === 'ar' ? 'تشغيل' : 'Play') : (fa ? 'مکث' : document.documentElement.lang === 'ar' ? 'إيقاف مؤقت' : 'Pause')) + ' · ' + video.getAttribute('aria-label'));
  }
  toggle.onclick = function(){
    resume = video.paused;
    if (resume) play(); else video.pause();
  };
  video.addEventListener('play', sync);
  video.addEventListener('pause', sync);
  video.controls = false;
  video.parentNode.appendChild(toggle);
  sync();
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function(entries){
      if (!entries[entries.length-1].isIntersecting) video.pause();
      else if (resume) play();
    }).observe(video);
  } else if (resume) play();
});

document.querySelectorAll('.motion-gallery').forEach(function(gallery){
  var panels = gallery.querySelector('.motion-stage').children;
  var choices = gallery.querySelectorAll('.thumbs button');
  var caption = gallery.querySelector('.cap');
  var active = panels[0];
  function play(){
    if (active.tagName === 'VIDEO') active.play().catch(function(){ /* Native controls remain available. */ });
  }
  choices.forEach(function(button, index){
    button.addEventListener('click', function(){
      if (active.tagName === 'VIDEO') active.pause();
      active.hidden = true;
      active = panels[index];
      active.hidden = false;
      choices.forEach(function(item){ item.setAttribute('aria-pressed', String(item === button)); });
      caption.textContent = button.getAttribute('aria-label');
      play();
    });
  });
  function showPhoto(){
    if (location.hash !== '#photos') return;
    var index = Array.from(panels).findIndex(panel => panel.matches('[data-full]'));
    if (choices[index]) choices[index].click();
  }
  showPhoto();
  window.addEventListener('hashchange', showPhoto);
  if ('IntersectionObserver' in window) {
    var resume = true;
    active.autoplay = false;
    new IntersectionObserver(function(entries){
      if (active.tagName !== 'VIDEO') return;
      if (entries[entries.length - 1].isIntersecting) {
        if (resume) play();
      } else {
        resume = !active.paused || active.currentTime === 0;
        active.pause();
      }
    }).observe(gallery);
  }
});

// Keep the short previews unobstructed while retaining keyboard playback controls.
document.querySelectorAll('.motion-stage video').forEach(function(video){
  var toggle = document.createElement('button');
  var fa = document.documentElement.lang === 'fa';
  toggle.type = 'button';
  toggle.className = 'loop-toggle';
  function sync(){
    toggle.classList.toggle('is-paused', video.paused);
    toggle.setAttribute('aria-label', video.paused ? (fa ? 'پخش' : document.documentElement.lang === 'ar' ? 'تشغيل' : 'Play') : (fa ? 'مکث' : document.documentElement.lang === 'ar' ? 'إيقاف مؤقت' : 'Pause'));
  }
  toggle.onclick = function(){
    if (video.paused) video.play().catch(function(){ video.controls = true; toggle.hidden = true; });
    else video.pause();
  };
  video.controls = false;
  video.addEventListener('play', sync);
  video.addEventListener('pause', sync);
  video.parentElement.appendChild(toggle);
  var update = function(){ toggle.hidden = video.hidden; };
  new MutationObserver(update).observe(video, {attributes:true, attributeFilter:['hidden']});
  sync();
  update();
});

document.querySelectorAll('.strip-head').forEach(function(header){
  var strip = header.nextElementSibling;
  header.querySelectorAll('button').forEach(function(button){
    button.addEventListener('click',function(){
      var direction = getComputedStyle(strip).direction === 'rtl' ? -1 : 1;
      var step = strip.firstElementChild.getBoundingClientRect().width + parseFloat(getComputedStyle(strip).columnGap);
      strip.scrollBy({left: direction * Number(button.dataset.step) * step, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'});
    });
  });
});

// Deep links from the project menu open the secondary portfolio.
function showAdditionalProjects(){
  const target = document.querySelector('details.case-more');
  if (target && location.hash === '#more') target.open = true;
}
window.addEventListener('hashchange', showAdditionalProjects);
showAdditionalProjects();

(function(){
  const modal = document.querySelector('.press-preview');
  if (!modal || !modal.showModal) return;
  const slot = modal.querySelector('div');
  document.querySelectorAll('[data-preview]').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const frame = document.createElement('iframe');
      frame.title = link.getAttribute('aria-label');
      frame.allow = 'autoplay; fullscreen; picture-in-picture';
      frame.src = link.dataset.preview + '?autoplay=true';
      slot.replaceChildren(frame);
      modal.querySelector('a').href = link.href;
      modal.setAttribute('aria-label',frame.title);
      modal.showModal();
    });
  });
  modal.addEventListener('close', () => slot.replaceChildren());
  modal.addEventListener('click', e => {
    if (e.target === modal || e.target.closest('button')) modal.close();
  });
})();

(function(){
  const menu = document.getElementById('main-menu');
  if (!menu) return;
  const nav = menu.closest('nav');
  const burger = nav.querySelector('.nav-burger');
  const groups = Array.from(menu.querySelectorAll('.nav-group'));
  const mobile = matchMedia('(max-width:1120px)');
  let opened = null;
  let timer;

  const products = menu.querySelectorAll('.nav-product');
  let currentProduct, productTimer;
  function expandProduct(row){
    clearTimeout(productTimer);
    currentProduct = row;
    products.forEach(item => {
      item.querySelector('.product-toggle').setAttribute('aria-expanded', String(row === item));
      item.querySelector('.nav-resources').hidden = row !== item;
    });
  }
  products.forEach(row => {
    const button = row.querySelector('.product-toggle');
    button.addEventListener('click', () => expandProduct(currentProduct === row ? null : row));
    row.addEventListener('pointerenter', e => {
      if (!mobile.matches && e.pointerType === 'mouse') expandProduct(row);
    });
    row.addEventListener('pointerleave', e => {
      if (!mobile.matches && e.pointerType === 'mouse' && currentProduct === row)
        productTimer = setTimeout(() => expandProduct(null), 180);
    });
    row.addEventListener('keydown', e => {
      if (e.key === 'ArrowDown' && !e.target.closest('.nav-resources')){
        e.preventDefault();
        expandProduct(row);
        row.querySelector('.nav-resources a').focus();
      }
    });
  });
  function show(group){
    if (opened !== group) expandProduct(null);
    clearTimeout(timer);
    opened = group;
    for (const item of groups){
      item.querySelector('.nav-expand').setAttribute('aria-expanded', String(item === group));
      item.querySelector('.nav-sub').hidden = item !== group;
    }
  }
  function close(){
    show(null);
    burger.setAttribute('aria-expanded', 'false');
  }
  burger.addEventListener('click', () => {
    const expand = burger.getAttribute('aria-expanded') !== 'true';
    close();
    burger.setAttribute('aria-expanded', String(expand));
    menu.scrollTop = 0;
  });
  for (const group of groups){
    const toggle = group.querySelector('.nav-expand');
    group.querySelector("a").addEventListener("focus", () => { if (!mobile.matches) show(group); });
    toggle.addEventListener('click', () => show(group === opened ? null : group));
    group.addEventListener('pointerenter', event => {
      if (!mobile.matches && event.pointerType === 'mouse') show(group);
    });
    group.addEventListener('pointerleave', event => {
      if (!mobile.matches && event.pointerType === 'mouse' && opened === group){
        timer = setTimeout(() => {
          if (!group.contains(document.activeElement)) show(null);
        }, 160);
      }
    });
    group.addEventListener('keydown', event => {
      if (event.key === 'ArrowDown' && !event.target.closest('.nav-sub')){
        event.preventDefault();
        show(group);
        group.querySelector('.nav-sub a').focus();
      }
    });
  }
  const current = menu.querySelectorAll('a[href]');
  for (const link of current){
    if (link.pathname === location.pathname && !link.hash) link.setAttribute('aria-current','page');
  }
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    if (currentProduct){
      currentProduct.querySelector('.product-toggle').focus();
      expandProduct(null);
    } else if (opened){
      opened.querySelector('.nav-expand').focus();
      show(null);
    } else if (burger.getAttribute('aria-expanded') === 'true'){
      close();
      burger.focus();
    }
  });
  document.addEventListener('click', event => {
    if (!nav.contains(event.target) || event.target.closest('a')) close();
  });
  document.addEventListener('focusin', event => {
    if (!mobile.matches && currentProduct && !currentProduct.contains(event.target)) expandProduct(null);
    if (!nav.contains(event.target)) close();
    else if (opened && !opened.contains(event.target)) show(null);
  });
  mobile.addEventListener('change', close);
  nav.classList.add('nav-ready');
})();
