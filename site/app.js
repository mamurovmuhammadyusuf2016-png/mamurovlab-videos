(() => {
  const IG = 'https://www.instagram.com/';
  const nb = (s) => s.replace(/(\d) (?=\d)/g, '$1\u00a0').replace(/ (\$|so‘m)/g, '\u00a0$1');
  const WORKS = (window.WORKS || []).map((w) => ({ ...w, title: nb(w.title) }));

  const $ = (s, el = document) => el.querySelector(s);
  const fmtDur = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;

  /* ---------- analytics ---------- */
  const vid = (() => {
    try {
      let v = localStorage.getItem('ml_v');
      if (!v) { v = Math.random().toString(36).slice(2, 12); localStorage.setItem('ml_v', v); }
      return v;
    } catch { return 'anon'; }
  })();
  const params = new URLSearchParams(location.search);
  const utm = params.get('utm_source') || params.get('src') || '';
  function track(t, extra = {}) {
    const body = JSON.stringify({ t, v: vid, p: location.pathname, r: document.referrer, u: utm, ...extra });
    try {
      if (navigator.sendBeacon && navigator.sendBeacon('/api/track', new Blob([body], { type: 'text/plain' }))) return;
    } catch { /* fall through */ }
    fetch('/api/track', { method: 'POST', body, keepalive: true, headers: { 'Content-Type': 'application/json' } }).catch(() => {});
  }
  try {
    if (!sessionStorage.getItem('ml_pv')) { sessionStorage.setItem('ml_pv', '1'); track('pv'); }
  } catch { track('pv'); }
  const played = new Set();

  /* ---------- grid ---------- */
  const grid = $('#grid');
  $('#workCount').textContent = WORKS.length;
  const playIcon = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l10.5-6.5z"/></svg>';
  grid.innerHTML = WORKS.map((w, i) => `
    <li class="tile" tabindex="0" role="button" data-i="${i}" aria-label="${w.title}">
      <img src="/media/${w.id}.jpg" alt="" loading="${i < 6 ? 'eager' : 'lazy'}" width="540" height="960">
      <span class="tile-dur">${playIcon}${fmtDur(w.dur)}</span>
      <span class="tile-cap">${w.title}</span>
    </li>`).join('');

  grid.addEventListener('click', (e) => { const c = e.target.closest('.tile'); if (c) openPlayer(+c.dataset.i); });
  grid.addEventListener('keydown', (e) => {
    if ((e.key === 'Enter' || e.key === ' ') && e.target.classList.contains('tile')) { e.preventDefault(); openPlayer(+e.target.dataset.i); }
  });

  // muted preview on hover (desktop only)
  if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
    grid.querySelectorAll('.tile').forEach((tile) => {
      let v, t;
      tile.addEventListener('mouseenter', () => {
        t = setTimeout(() => {
          if (!v) {
            v = document.createElement('video');
            Object.assign(v, { muted: true, loop: true, playsInline: true, preload: 'auto' });
            v.src = `/media/${WORKS[+tile.dataset.i].id}.mp4#t=2`;
            tile.insertBefore(v, $('.tile-dur', tile));
          }
          v.play().then(() => tile.classList.add('is-preview')).catch(() => {});
        }, 200);
      });
      tile.addEventListener('mouseleave', () => { clearTimeout(t); if (v) { v.pause(); tile.classList.remove('is-preview'); } });
    });
  }

  /* ---------- player ---------- */
  const dlg = $('#player'), pv = $('#playerVideo');
  function openPlayer(i) {
    const w = WORKS[i];
    pv.src = `/media/${w.id}.mp4`;
    pv.poster = `/media/${w.id}.jpg`;
    $('#playerTitle').textContent = w.title;
    $('#playerMeta').textContent = `${fmtDur(w.dur)} · ${w.cat}`;
    $('#playerIg').href = IG + w.ig;
    dlg.showModal();
    pv.play().catch(() => {});
    if (!played.has(w.id)) { played.add(w.id); track('play', { w: w.id }); }
  }
  function closePlayer() { pv.pause(); pv.removeAttribute('src'); pv.load(); if (dlg.open) dlg.close(); }
  $('#playerClose').addEventListener('click', closePlayer);
  $('#playerOrder').addEventListener('click', closePlayer);
  dlg.addEventListener('click', (e) => { if (e.target === dlg || e.target.classList.contains('player-in')) closePlayer(); });
  dlg.addEventListener('cancel', (e) => { e.preventDefault(); closePlayer(); });

  /* ---------- order form ---------- */
  const form = $('#form'), msg = $('#formMsg'), done = $('#done'), priceNow = $('#priceNow');
  const started = Date.now();
  function showPrice() {
    const r = form.querySelector('input[name=duration]:checked');
    priceNow.innerHTML = r ? `Narxi: <b>${r.dataset.price}\u00a0so‘m</b>` : '';
  }
  form.addEventListener('change', showPrice);
  form.addEventListener('input', (e) => e.target.closest('.field')?.classList.remove('err'));
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    msg.textContent = '';
    const fd = new FormData(form);
    const data = {
      name: fd.get('name'), contact: fd.get('contact'), type: fd.get('type') || '', duration: fd.get('duration') || '',
      details: fd.get('details'), deadline: fd.get('deadline'), reference: fd.get('reference'),
      website: fd.get('website'), elapsed: Date.now() - started, ref: document.referrer, utm,
    };
    const errs = {};
    if (String(data.name).trim().length < 2) errs.name = 1;
    const c = String(data.contact).trim();
    if (c.replace(/\D/g, '').length < 7 && !/@\w{3,}/.test(c)) errs.contact = 1;
    if (!data.duration) errs.duration = 1;
    if (String(data.details).trim().length < 10) errs.details = 1;
    if (Object.keys(errs).length) return showErrors(errs);

    const btn = form.querySelector('button[type=submit]');
    btn.disabled = true;
    try {
      const r = await fetch('/api/order', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) });
      const j = await r.json().catch(() => ({}));
      if (r.ok && j.ok) {
        $('#doneName').textContent = `, ${String(data.name).trim().split(' ')[0]}`;
        form.hidden = true; done.hidden = false;
        form.reset(); showPrice();
      } else if (j.errors) showErrors(j.errors);
      else msg.textContent = r.status === 429 ? 'Juda ko‘p urinish. Birozdan keyin qayta yuboring.' : 'Yuborilmadi. Qayta urinib ko‘ring yoki Instagram’da yozing.';
    } catch {
      msg.textContent = 'Internet bilan muammo. Qayta urinib ko‘ring.';
    } finally { btn.disabled = false; }
  });
  function showErrors(errs) {
    const keys = Object.keys(errs);
    for (const k of keys) (k === 'duration' ? form.querySelector('.dur') : form.elements[k])?.closest('.field')?.classList.add('err');
    const map = { name: 'ismingizni yozing', contact: 'telefon yoki Telegram’ni yozing', duration: 'video uzunligini tanlang', details: 'video haqida bir-ikki gap yozing' };
    msg.textContent = 'Iltimos, ' + keys.map((k) => map[k]).filter(Boolean).join(', ') + '.';
    const first = keys[0] === 'duration' ? form.querySelector('input[name=duration]') : form.elements[keys[0]];
    first?.focus();
  }
  form.querySelector('.dur').addEventListener('change', (e) => e.target.closest('.field')?.classList.remove('err'));
  $('#again').addEventListener('click', () => { done.hidden = true; form.hidden = false; form.elements.name.focus(); });

  /* ---------- theme ---------- */
  $('#themeBtn').addEventListener('click', () => {
    const t = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', t);
    $('#themeColor')?.setAttribute('content', t === 'dark' ? '#000000' : '#ffffff');
    try { localStorage.setItem('ml_theme', t); } catch { /* private mode */ }
  });

  $('#year').textContent = new Date().getFullYear();
})();
