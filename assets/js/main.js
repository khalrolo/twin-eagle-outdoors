/* Twin Eagle Outdoors | site interactions */
(function(){
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const header = document.querySelector('.site-header');
  const callBar = document.querySelector('.mobile-call');

  // Header state + mobile call bar
  const onScroll = () => {
    const y = window.scrollY;
    header && header.classList.toggle('scrolled', y > 40);
    callBar && callBar.classList.toggle('show', y > window.innerHeight * 0.6);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, {passive:true});

  // Mobile menu
  const toggle = document.querySelector('.menu-toggle');
  toggle && toggle.addEventListener('click', () => {
    const open = document.body.classList.toggle('menu-open');
    toggle.setAttribute('aria-expanded', open);
  });
  document.querySelectorAll('.mobile-menu a').forEach(a => a.addEventListener('click', () => {
    document.body.classList.remove('menu-open'); toggle && toggle.setAttribute('aria-expanded', false);
  }));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') document.body.classList.remove('menu-open'); });

  // Reveal on scroll
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, {threshold:.15, rootMargin:'0px 0px -40px 0px'});
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
  // Clip-path reveals are invisible to IntersectionObserver, so check their position directly
  let clipEls = [...document.querySelectorAll('.reveal-img')];
  const checkClip = () => {
    const vh = window.innerHeight;
    clipEls = clipEls.filter(el => {
      const r = el.getBoundingClientRect();
      if (r.top < vh * 0.88 && r.bottom > 0) { el.classList.add('in'); return false; }
      return true;
    });
    if (!clipEls.length) window.removeEventListener('scroll', checkClip);
  };
  window.addEventListener('scroll', checkClip, {passive:true});
  window.addEventListener('resize', checkClip);
  checkClip();

  // Count-up numbers
  const cio = new IntersectionObserver(entries => {
    entries.forEach(en => {
      if (!en.isIntersecting) return;
      const el = en.target, end = parseFloat(el.dataset.count), suffix = el.dataset.suffix || '';
      cio.unobserve(el);
      if (reduce) { el.textContent = end + suffix; return; }
      const t0 = performance.now(), dur = 1800;
      const tick = t => { const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(end * e) + suffix; if (p < 1) requestAnimationFrame(tick); };
      requestAnimationFrame(tick);
    });
  }, {threshold:.6});
  document.querySelectorAll('[data-count]').forEach(el => cio.observe(el));

  // Parallax
  const px = [...document.querySelectorAll('[data-parallax]')];
  if (px.length && !reduce) {
    let ticking = false;
    const update = () => {
      const vh = window.innerHeight;
      px.forEach(el => {
        const host = el.parentElement, r = host.getBoundingClientRect();
        if (r.bottom < -100 || r.top > vh + 100) return;
        const speed = parseFloat(el.dataset.parallax) || .2;
        const offset = (r.top + r.height / 2 - vh / 2) * -speed;
        el.style.transform = `translate3d(0,${offset.toFixed(1)}px,0)`;
      });
      ticking = false;
    };
    window.addEventListener('scroll', () => { if (!ticking) { requestAnimationFrame(update); ticking = true; } }, {passive:true});
    window.addEventListener('resize', update); update();
  }

  // Horizontal project scroller
  document.querySelectorAll('[data-scroller]').forEach(nav => {
    const track = document.getElementById(nav.dataset.scroller);
    nav.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
      track.scrollBy({left: (b.dataset.dir === 'next' ? 1 : -1) * track.clientWidth * .8, behavior:'smooth'});
    }));
  });

  // Footer year
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
})();
