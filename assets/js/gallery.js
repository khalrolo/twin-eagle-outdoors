/* Gallery filter + lightbox */
(function(){
  const grid = document.querySelector('.masonry');
  if (!grid) return;
  const tiles = [...grid.querySelectorAll('.tile')];
  const buttons = [...document.querySelectorAll('.filters button')];
  let visible = tiles;

  const applyFilter = cat => {
    buttons.forEach(b => b.classList.toggle('active', b.dataset.filter === cat));
    tiles.forEach(t => t.classList.add('fade'));
    setTimeout(() => {
      tiles.forEach(t => t.classList.toggle('hide', cat !== 'all' && !t.dataset.cat.split(' ').includes(cat)));
      visible = tiles.filter(t => !t.classList.contains('hide'));
      requestAnimationFrame(() => visible.forEach((t,i) => setTimeout(() => t.classList.remove('fade'), Math.min(i,14) * 35)));
    }, 250);
    history.replaceState(null, '', cat === 'all' ? location.pathname : '#' + cat);
  };
  buttons.forEach(b => b.addEventListener('click', () => applyFilter(b.dataset.filter)));
  const initial = location.hash.slice(1);
  if (initial && buttons.some(b => b.dataset.filter === initial)) applyFilter(initial);

  // Lightbox
  const lb = document.querySelector('.lightbox'), img = lb.querySelector('img'), cap = lb.querySelector('.lb-cap'), count = lb.querySelector('.lb-count');
  let idx = 0, lastFocus;
  const show = i => {
    idx = (i + visible.length) % visible.length;
    const t = visible[idx], tImg = t.querySelector('img');
    img.classList.add('swap');
    const next = new Image(); next.src = t.dataset.full;
    next.onload = () => { img.src = next.src; img.alt = tImg.alt; img.classList.remove('swap'); };
    cap.innerHTML = `<small>${t.dataset.label}</small>${tImg.alt}`;
    count.textContent = String(idx + 1).padStart(2,'0') + ' / ' + String(visible.length).padStart(2,'0');
  };
  const open = i => { lastFocus = document.activeElement; lb.classList.add('open'); document.body.style.overflow = 'hidden'; show(i); lb.querySelector('.lb-close').focus(); };
  const close = () => { lb.classList.remove('open'); document.body.style.overflow = ''; lastFocus && lastFocus.focus(); };
  tiles.forEach(t => {
    t.addEventListener('click', () => open(visible.indexOf(t)));
    t.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(visible.indexOf(t)); } });
  });
  lb.querySelector('.lb-close').addEventListener('click', close);
  lb.querySelector('.lb-prev').addEventListener('click', () => show(idx - 1));
  lb.querySelector('.lb-next').addEventListener('click', () => show(idx + 1));
  lb.addEventListener('click', e => { if (e.target === lb || e.target.classList.contains('lb-stage')) close(); });
  document.addEventListener('keydown', e => {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(idx - 1); if (e.key === 'ArrowRight') show(idx + 1);
  });
  let sx = null;
  lb.addEventListener('touchstart', e => sx = e.touches[0].clientX, {passive:true});
  lb.addEventListener('touchend', e => { if (sx === null) return; const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1)); sx = null; });
})();
