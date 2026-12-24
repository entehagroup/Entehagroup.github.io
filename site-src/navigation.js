
(function(){
  const menu = document.getElementById('main-menu');
  if (!menu) return;
  const nav = menu.closest('nav');
  const burger = nav.querySelector('.nav-burger');
  const groups = Array.from(menu.querySelectorAll('.nav-group'));
  const mobile = matchMedia('(max-width:1120px)');
  let opened = null;
  let timer;

  function show(group){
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
    if (opened){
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
    if (!nav.contains(event.target)) close();
    else if (opened && !opened.contains(event.target)) show(null);
  });
  mobile.addEventListener('change', close);
  nav.classList.add('nav-ready');
})();
