(() => {
  const IG = 'https://www.instagram.com/';
  const WORKS = (window.WORKS || []).map((w) => ({ ...w, title: w.title.replace(/(\d) (?=\d)/g, '$1\u00a0').replace(/ (\$|so‘m)/g, '\u00a0$1') }));

  const $ = (s, el = document) => el.querySelector(s);
  const LANG = document.documentElement.lang === 'ru' ? 'ru' : 'uz';
  const T = {
    uz: {
      price: 'Narxi:', sum: 'so‘m', month: ' / oy', please: 'Iltimos, ',
      name: 'ismingizni yozing', contact: 'telefon yoki Telegram’ni yozing', duration: 'video uzunligini yoki paketni tanlang', details: 'video haqida bir-ikki gap yozing',
      rate: 'Juda ko‘p urinish. Birozdan keyin qayta yuboring.', fail: 'Yuborilmadi. Qayta urinib ko‘ring yoki Telegram’da yozing: @mamurovlab.', net: 'Internet bilan muammo. Qayta urinib ko‘ring.',
    },
    ru: {
      price: 'Цена:', sum: 'сум', month: ' / мес', please: 'Пожалуйста, ',
      name: 'укажите имя', contact: 'укажите телефон или Telegram', duration: 'выберите длину ролика или пакет', details: 'опишите видео в паре предложений',
      rate: 'Слишком много попыток. Попробуйте чуть позже.', fail: 'Не отправилось. Попробуйте ещё раз или напишите в Telegram: @mamurovlab.', net: 'Проблема с интернетом. Попробуйте ещё раз.',
    },
  }[LANG];
  const CAT = LANG === 'ru' ? { Iqtisod: 'Экономика', Texnologiya: 'Технологии', Ilm: 'Наука', Hikoya: 'Истории' } : {};
  const catName = (c) => CAT[c] || c;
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
    const body = JSON.stringify({ t, v: vid, p: location.pathname, r: document.referrer, u: utm, l: LANG, ...extra });
    try {
      if (navigator.sendBeacon && navigator.sendBeacon('/api/track', new Blob([body], { type: 'text/plain' }))) return;
    } catch { /* fall through */ }
    fetch('/api/track', { method: 'POST', body, keepalive: true, headers: { 'Content-Type': 'application/json' } }).catch(() => {});
  }
  try {
    if (!sessionStorage.getItem('ml_pv')) { sessionStorage.setItem('ml_pv', '1'); track('pv'); }
  } catch { track('pv'); }
  const played = new Set();
  // Telegram link clicks (counted in the admin stats)
  document.addEventListener('click', (e) => { if (e.target.closest('[data-tg]')) track('tg'); });

  /* ---------- grid ---------- */
  const grid = $('#grid');
  const canHover = matchMedia('(hover: hover) and (pointer: fine)').matches;
  grid.innerHTML = WORKS.map((w, i) => `
    <li class="card" tabindex="0" data-i="${i}" data-cat="${w.cat}" aria-label="${w.title}">
      <div class="card-media">
        <img src="/media/${w.id}.jpg" alt="" loading="${i < 4 ? 'eager' : 'lazy'}" width="540" height="960">
        <span class="card-n">№${w.id}</span>
        <span class="card-play" aria-hidden="true"></span>
      </div>
      <h3>${w.title}</h3>
      <p class="card-meta"><span>${fmtDur(w.dur)}</span><span>${catName(w.cat)}</span></p>
    </li>`).join('');

  grid.addEventListener('click', (e) => { const c = e.target.closest('.card'); if (c) openPlayer(+c.dataset.i); });
  grid.addEventListener('keydown', (e) => {
    if ((e.key === 'Enter' || e.key === ' ') && e.target.classList.contains('card')) { e.preventDefault(); openPlayer(+e.target.dataset.i); }
  });

  // muted hover preview on desktop
  if (canHover) {
    grid.querySelectorAll('.card').forEach((card) => {
      let v, t;
      card.addEventListener('mouseenter', () => {
        t = setTimeout(() => {
          if (!v) {
            v = document.createElement('video');
            Object.assign(v, { muted: true, loop: true, playsInline: true, preload: 'auto' });
            v.src = `/media/${WORKS[+card.dataset.i].id}.mp4#t=2`;
            $('.card-media', card).insertBefore(v, $('.card-n', card));
          }
          v.play().then(() => card.classList.add('is-preview')).catch(() => {});
        }, 180);
      });
      card.addEventListener('mouseleave', () => { clearTimeout(t); if (v) { v.pause(); card.classList.remove('is-preview'); } });
    });
  }

  // filters
  document.querySelectorAll('.filters .chip').forEach((chip) => chip.addEventListener('click', () => {
    document.querySelectorAll('.filters .chip').forEach((c) => c.classList.toggle('is-on', c === chip));
    const cat = chip.dataset.cat;
    grid.querySelectorAll('.card').forEach((c) => { c.hidden = cat !== 'all' && c.dataset.cat !== cat; });
  }));

  /* ---------- player ---------- */
  const dlg = $('#player'), pv = $('#playerVideo');
  function openPlayer(i) {
    const w = WORKS[i];
    pv.src = `/media/${w.id}.mp4`;
    pv.poster = `/media/${w.id}.jpg`;
    $('#playerN').textContent = `№${w.id} · ${catName(w.cat)}`;
    $('#playerTitle').textContent = w.title;
    $('#playerMeta').textContent = fmtDur(w.dur);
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
  const form = $('#form'), msg = $('#formMsg'), done = $('#done');
  const started = Date.now();
  form.addEventListener('input', (e) => e.target.closest('.field')?.classList.remove('err'));
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    msg.textContent = '';
    const fd = new FormData(form);
    const data = {
      name: fd.get('name'), contact: fd.get('contact'), type: fd.get('type') || '', platforms: fd.getAll('platforms'),
      duration: fd.get('duration') || '', details: fd.get('details'), deadline: fd.get('deadline'),
      reference: fd.get('reference'), website: fd.get('website'), elapsed: Date.now() - started, ref: document.referrer, utm, lang: LANG,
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
        done.scrollIntoView({ behavior: 'smooth', block: 'center' });
        form.reset(); showPrice();
      } else if (j.errors) showErrors(j.errors);
      else msg.textContent = r.status === 429 ? T.rate : T.fail;
    } catch {
      msg.textContent = T.net;
    } finally { btn.disabled = false; }
  });
  function showErrors(errs) {
    const keys = Object.keys(errs);
    for (const k of keys) (k === 'duration' ? form.querySelector('.opts-dur') : form.elements[k])?.closest('.field')?.classList.add('err');
    msg.textContent = T.please + keys.map((k) => T[k]).filter(Boolean).join(', ') + '.';
    (keys[0] === 'duration' ? form.querySelector('input[name=duration]') : form.elements[keys[0]])?.focus();
  }
  const priceNow = $('#priceNow');
  function showPrice() {
    const r = form.querySelector('input[name=duration]:checked');
    priceNow.innerHTML = r ? `${T.price} <b>${r.dataset.price}\u00a0${T.sum}${'month' in r.dataset ? T.month : ''}</b>` : '';
    if (r) r.closest('.field').classList.remove('err');
  }
  form.addEventListener('change', showPrice);
  // "Tanlash" on a package card: pick it in the form and jump there
  document.querySelectorAll('[data-pick]').forEach((b) => b.addEventListener('click', () => {
    const r = form.querySelector(`input[name=duration][value="${b.dataset.pick}"]`);
    if (!r) return;
    done.hidden = true; form.hidden = false;
    r.checked = true; showPrice();
    $('#buyurtma').scrollIntoView({ behavior: 'smooth', block: 'start' });
    setTimeout(() => form.elements.name.focus({ preventScroll: true }), 600);
  }));
  $('#again').addEventListener('click', () => { done.hidden = true; form.hidden = false; form.elements.name.focus(); });

  // showreel: some mobile browsers skip the autoplay attribute — start it manually
  const reel = $('.reel video');
  if (reel) {
    reel.muted = true;
    const kick = () => { if (reel.paused) reel.play().catch(() => {}); };
    kick(); reel.addEventListener('canplay', kick, { once: true });
    ['touchstart', 'scroll', 'pointerdown'].forEach((ev) => addEventListener(ev, kick, { once: true, passive: true }));
  }

  // theme toggle (light: white/blue/black, dark: black/blue)
  $('#themeBtn').addEventListener('click', () => {
    const t = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', t);
    $('#themeColor')?.setAttribute('content', t === 'dark' ? '#05060c' : '#ffffff');
    try { localStorage.setItem('ml_theme', t); } catch { /* private mode */ }
  });

  $('#year').textContent = new Date().getFullYear();
})();
