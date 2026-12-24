/* Blue Turtle Landworks — site behavior */
{
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const store = { get(k){try{return JSON.parse(sessionStorage.getItem(k))}catch(e){return null}}, set(k,v){try{sessionStorage.setItem(k,JSON.stringify(v))}catch(e){}} };

/* header: transparent over hero, solid after, hides on scroll down */
const hd = $('.hd'); let lastY = 0;
const onScroll = () => {
  const y = scrollY;
  hd.classList.toggle('solid', y > 40);
  hd.classList.toggle('hide', y > 500 && y > lastY + 4 && !document.body.classList.contains('lock'));
  if (y < lastY - 4) hd.classList.remove('hide');
  lastY = y;
};
addEventListener('scroll', onScroll, { passive: true }); onScroll();

/* full-screen menu with image preview */
const mn = $('.mn');
const openMenu = on => { mn.classList.toggle('on', on); document.body.classList.toggle('lock', on); document.body.style.overflow = on ? 'hidden' : ''; $$('.mb').forEach(b => b.setAttribute('aria-expanded', on)); if (on) $('.mn .big')?.focus(); };
$$('.mb').forEach(b => b.addEventListener('click', () => openMenu(true)));
$('.mn .x')?.addEventListener('click', () => openMenu(false));
addEventListener('keydown', e => { if (e.key === 'Escape' && mn?.classList.contains('on')) openMenu(false); });
const mimgs = $$('.mn .r img');
$$('.mn .big').forEach((a, i) => a.addEventListener('mouseenter', () => mimgs.forEach((m, k) => m.classList.toggle('on', k === i))));

/* reveal on scroll */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
$$('[data-r],.fig').forEach(el => io.observe(el));

/* hero: slow cinematic crossfade with counter */
const hero = $('.hero[data-slides]');
if (hero) {
  const sl = $$('.sl', hero), lbl = $('.ix .t', hero), num = $('.ix b', hero), bar = $('.ix .bar', hero);
  const D = 9000; let i = 0, t0 = performance.now();
  const show = n => { i = n; sl.forEach((s, k) => { s.classList.toggle('on', k === i); const v = s.querySelector('video'); if (v) { if (k === i) { v.muted = true; v.currentTime = 0; v.play().catch(() => {}); } else v.pause(); } }); if (num) num.textContent = String(i + 1).padStart(2, '0'); if (lbl) lbl.textContent = sl[i].dataset.t || ''; t0 = performance.now(); };
  show(0);
  if (sl.length > 1 && !RM) {
    const tick = t => { const p = Math.min(1, (t - t0) / D); bar?.style.setProperty('--p', p); if (p >= 1) show((i + 1) % sl.length); requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
    sl.forEach(s => { const im = $('img', s); if (im && im.loading === 'lazy') im.loading = 'eager'; });
  }
}

/* gentle parallax on marked images */
const px = $$('[data-px]');
if (px.length && !RM) {
  const run = () => { const vh = innerHeight; px.forEach(el => { const r = el.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return; const k = (r.top + r.height / 2 - vh / 2) / vh; el.style.transform = `translate3d(0,${(k * -6).toFixed(2)}%,0) scale(1.12)`; }); };
  addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); run();
}

/* full-screen showcase: scroll moves the camera, and it keeps drifting on its own */
$$('.cine').forEach(sec => {
  const cs = $$('.cs', sec), ims = cs.map(c => $('img', c)), n = cs.length; let live = false, raf = 0;
  const cl = v => Math.max(0, Math.min(1, v));
  const draw = t => {
    const vw = sec.clientWidth, vh = $('.stage', sec).clientHeight, r = sec.getBoundingClientRect();
    const p = cl(-r.top / Math.max(1, r.height - vh)), at = Math.min(n - 1, Math.floor(p * n));
    sec.style.setProperty('--p', p.toFixed(4));
    ims.forEach((im, i) => {
      cs[i].classList.toggle('on', i === at);
      if (Math.abs(i - at) > 1 || !im.naturalWidth) { if (Math.abs(i - at) < 2) im.loading = 'eager'; return; }
      const q = cl(p * n - i), s = Math.max(vw / im.naturalWidth, vh / im.naturalHeight), w = im.naturalWidth * s, h = im.naturalHeight * s;
      const d = RM ? 0 : (Math.sin(t / 5200 + i) + 1) / 2, z = 1.05 + (RM ? 0 : q * .09 + d * .035);
      const ox = (w * z - vw) * parseFloat(cs[i].dataset.pos) / 100, oy = (h * z - vh) * (RM ? .5 : .92 - Math.min(1, q * 1.3) * (.92 - (+cs[i].dataset.to || .06)) - d * .03);
      im.style.width = w + 'px'; im.style.transformOrigin = '0 0';
      im.style.transform = `translate3d(${-ox.toFixed(2)}px,${-oy.toFixed(2)}px,0) scale(${z.toFixed(4)})`;
    });
    if (live && !RM) raf = requestAnimationFrame(draw);
  };
  new IntersectionObserver(e => { live = e[0].isIntersecting; cancelAnimationFrame(raf); if (live) raf = requestAnimationFrame(draw); }).observe(sec);
  if (RM) addEventListener('scroll', () => requestAnimationFrame(draw), { passive: true });
  addEventListener('resize', () => requestAnimationFrame(draw)); requestAnimationFrame(draw);
});

/* videos: play only while on screen */
const vio = new IntersectionObserver(es => es.forEach(e => { const v = e.target; if (e.isIntersecting) { v.muted = true; v.play().catch(() => {}); } else v.pause(); }), { threshold: .2 });
$$('video[data-auto]').forEach(v => { v.muted = true; vio.observe(v); });

/* calculator — every result leads to an estimate */
const MATS = [
  ['#57 stone', 1.4, 'ton'], ['Road base', 1.4, 'ton'], ['Millings', 1.25, 'ton'], ['Fill dirt', 1.2, 'ton'], ['Sand', 1.35, 'ton'],
  ['White marble chips', 1.4, 'yd'], ['River rock', 1.35, 'yd'], ['Rainbow river rock', 1.35, 'yd'], ['Lava rock', 0.5, 'yd'], ['Mulch', 0, 'yd']
];
$$('.calc[data-calc]').forEach(root => {
  const chips = $('.chips', root); let mi = 0;
  chips.innerHTML = MATS.map((m, i) => `<button type="button" aria-pressed="${!i}">${m[0]}</button>`).join('');
  const bs = $$('button', chips);
  bs.forEach((b, i) => b.addEventListener('click', () => { mi = i; bs.forEach((x, k) => x.setAttribute('aria-pressed', k === i)); calc(); }));
  const pairs = ['l', 'w', 'd'].map(k => [$(`[data-n=${k}]`, root), $(`[data-s=${k}]`, root)]);
  const fill = r => r.style.setProperty('--p', ((r.value - r.min) / (r.max - r.min) * 100) + '%');
  pairs.forEach(([n, r]) => { r.addEventListener('input', () => { n.value = r.value; fill(r); calc(); }); n.addEventListener('input', () => { r.value = n.value; fill(r); calc(); }); fill(r); });
  const tw = {};
  const anim = (el, to, dec) => { const from = parseFloat(el.dataset.v || 0); el.dataset.v = to; const t0 = performance.now(); cancelAnimationFrame(tw[el.className]);
    const f = t => { const k = RM ? 1 : Math.min(1, (t - t0) / 700), e = 1 - Math.pow(1 - k, 3); el.textContent = (from + (to - from) * e).toFixed(dec); if (k < 1) tw[el.className] = requestAnimationFrame(f); }; tw[el.className] = requestAnimationFrame(f); };
  let last = {};
  function calc() {
    const [L, W, D] = pairs.map(([n]) => +n.value || 0), sq = L * W, yd = sq * D / 12 / 27, m = MATS[mi];
    anim($('.oy', root), yd, 1);
    const tons = m[1] ? yd * m[1] : 0;
    if (m[1]) { anim($('.ot', root), tons, 1); $('.otl', root).textContent = 'Tons, approx.'; }
    else { $('.ot', root).textContent = '—'; $('.ot', root).dataset.v = 0; $('.otl', root).textContent = 'Sold by the yard'; }
    anim($('.osf', root), sq, 0);
    $('.osq', root).textContent = `At ${D}" deep. A planning estimate only; we confirm exact quantities with your quote.`;
    last = { material: m[0], qty: m[1] ? `${yd.toFixed(1)} cu yd (about ${tons.toFixed(1)} tons)` : `${yd.toFixed(1)} cu yd`, dims: `${L} x ${W} ft at ${D} in` };
    const sms = $('.osms', root);
    if (sms) sms.href = 'sms:+19413703998?&body=' + encodeURIComponent(`Hi Blue Turtle Landworks, I'd like an estimate for ${last.qty} of ${last.material} (${last.dims}). Address/ZIP: `);
  }
  calc();
  $('.ouse', root)?.addEventListener('click', e => {
    store.set('bt-est', last);
    const f = $('form.est');
    if (f) { e.preventDefault(); prefill(f); f.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }); }
  });
});

/* estimate forms: prefill from calculator, submit to Web3Forms (lead goes to the owner's email) */
function prefill(f) {
  const d = store.get('bt-est'); if (!d) return;
  const m = $('[name=material]', f), q = $('[name=quantity]', f), det = $('[name=details]', f);
  if (m) { const o = [...m.options].find(o => o.value === d.material || o.text === d.material); if (o) m.value = o.value; }
  if (q && d.qty) q.value = d.qty;
  if (det && !det.value && d.dims) det.value = `Area: ${d.dims}.`;
  const svc = $('[name=service][value="Material delivery"]', f); if (svc) svc.checked = true;
}
$$('form.est').forEach(f => {
  prefill(f);
  const pre = new URLSearchParams(location.search).get('service');
  if (pre) { const r = $$('[name=service]', f).find(x => x.value === pre); if (r) r.checked = true; }
  f.addEventListener('submit', e => {
    e.preventDefault();
    const msg = $('.msg', f), btn = $('button[type=submit]', f);
    if (btn.disabled) return;
    const say = t => { msg.textContent = t; msg.style.display = 'block'; };
    /* clean up and check the entries before anything is sent */
    $$('input:not([type=hidden]):not([type=radio]):not([type=checkbox]),textarea', f).forEach(i => { i.value = i.value.replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '').trim(); });
    const ph = $('[name=phone]', f);
    ph.setCustomValidity(ph.value && ph.value.replace(/\D/g, '').length < 10 ? 'Please enter a full phone number with area code.' : '');
    ph.oninput = () => ph.setCustomValidity('');
    if (!f.reportValidity()) return;
    /* slow down repeat sends from the same visitor */
    if (Date.now() - (store.get('bt-sent') || 0) < 30000) { say('Your request was just sent. To add something, please wait a moment or call or text 941-370-3998.'); return; }
    btn.disabled = true; btn.querySelector('.t').textContent = 'Sending';
    fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(f) })
      .then(r => r.json()).then(j => {
        if (!j.success) throw 0;
        store.set('bt-sent', Date.now());
        msg.textContent = 'Thank you. Your request is in, and we will be in touch shortly with your estimate.';
        msg.style.display = 'block'; f.reset(); try { sessionStorage.removeItem('bt-est'); } catch (e) {}
        if (typeof gtag === 'function') gtag('event', 'conversion', { send_to: 'AW-18461010832/xHnrCLXVlqgdEJDX8uJE', event_label: 'estimate_form' });
      })
      .catch(() => { msg.textContent = 'This form could not be sent from here. Please call or text 941-370-3998 and we will take care of you.'; msg.style.display = 'block'; })
      .finally(() => { btn.disabled = false; btn.querySelector('.t').textContent = 'Send request'; });
  });
});

/* Google Ads: every call or text tap counts as a lead */
$$('[data-track]').forEach(el => el.addEventListener('click', () => { if (typeof gtag === 'function') gtag('event', 'conversion', { send_to: 'AW-18461010832/xHnrCLXVlqgdEJDX8uJE', event_label: el.dataset.track }); }));


/* material showroom: pick a stone, see it large, send it to the calculator and estimate */
const mats = window.BT_MATS, list = $('#mlist');
if (mats && list) {
  const stg = $('#stg'); let grp = 'ton', cur = null;
  stg.innerHTML = mats.map(m => `<img src="img/${m.i}.webp" alt="${m.n}" loading="lazy">`).join('');
  const imgs = $$('img', stg);
  const pick = k => { cur = k; const m = mats[k]; imgs.forEach((im, j) => im.classList.toggle('on', j === k));
    $('#sgn').textContent = m.n; $('#sgd').textContent = m.d; $('#sgu').textContent = m.g === 'ton' ? 'Aggregate · sold by the ton' : 'Sold by the yard';
    $$('li', list).forEach(li => li.setAttribute('aria-current', +li.dataset.k === k)); };
  const draw = () => { list.innerHTML = mats.map((m, k) => m.g !== grp ? '' : `<li data-k="${k}"><img src="img/${m.i}.webp" alt="" loading="lazy"><div><b>${m.n}</b><small>${m.d}</small></div><em>${m.g === 'ton' ? 'Ton' : 'Yard'}</em><button type="button" aria-label="Show ${m.n}"></button></li>`).join('');
    $$('li', list).forEach(li => li.addEventListener('click', () => pick(+li.dataset.k)));
    pick(mats.findIndex(m => m.g === grp)); };
  $$('.tabs button').forEach(b => b.addEventListener('click', () => { grp = b.dataset.g; $$('.tabs button').forEach(x => x.setAttribute('aria-selected', x === b)); draw(); }));
  draw();
  $('#sgo').addEventListener('click', e => {
    const n = mats[cur].n.toLowerCase();
    const chip = $$('.chips button').find(c => c.textContent.toLowerCase() === n); if (chip) chip.click();
    const sel = $('form.est [name=material]'); if (sel) { const o = [...sel.options].find(o => o.text.toLowerCase() === n); sel.value = o ? o.value : 'Other / not sure'; }
    const svc = $('form.est [name=service][value="Material delivery"]'); if (svc) svc.checked = true;
  });
}


/* statement: words light up as it scrolls through */
$$('.stm').forEach(st => {
  const wds = $$('.wd', st);
  const run = () => { const r = st.getBoundingClientRect(), vh = innerHeight; const p = Math.min(1, Math.max(0, (vh * .85 - r.top) / (r.height + vh * .35))); const n = Math.round(p * wds.length); wds.forEach((w, i) => w.classList.toggle('lit', RM || i < n)); };
  addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); run();
});

/* pinned story: full-screen chapters change as you scroll */
$$('.story').forEach(sto => {
  const ch = $$('.ch', sto), nv = $$('.nav span', sto), tx = $('.tx .sw', sto), data = ch.map(c => c.dataset);
  let cur = -1;
  const set = i => { if (i === cur) return; cur = i; ch.forEach((c, k) => c.classList.toggle('on', k === i)); nv.forEach((n, k) => n.classList.toggle('on', k === i));
    tx.classList.add('out'); setTimeout(() => { $('.k', tx).textContent = String(i + 1).padStart(2, '0'); $('h2', tx).innerHTML = data[i].h; $('p', tx).textContent = data[i].p; tx.classList.remove('out'); }, cur < 0 ? 0 : 350);
    const v = $('video', ch[i]); if (v) { v.muted = true; v.play().catch(() => {}); } };
  const run = () => { const r = sto.getBoundingClientRect(), tot = r.height - innerHeight; const p = Math.min(.999, Math.max(0, -r.top / tot)); set(Math.floor(p * ch.length)); };
  addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); run();
});

/* horizontal gallery: drag, buttons, slow drift */
$$('.hg').forEach(g => {
  let down = false, sx = 0, sl = 0, hold = 0;
  g.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse') return; down = true; sx = e.clientX; sl = g.scrollLeft; g.style.cursor = 'grabbing'; });
  addEventListener('pointerup', () => { down = false; g.style.cursor = ''; });
  g.addEventListener('pointermove', e => { if (down) { g.scrollLeft = sl - (e.clientX - sx); hold = performance.now(); } });
  g.addEventListener('wheel', () => hold = performance.now(), { passive: true });
  g.addEventListener('touchstart', () => hold = performance.now(), { passive: true });
  const box = g.closest('section'); const step = d => { hold = performance.now(); g.scrollBy({ left: g.closest('.hgfu') ? (Math.round(g.scrollLeft / g.clientWidth) + d) * g.clientWidth - g.scrollLeft : d * g.clientWidth * .6, behavior: 'smooth' }); };
  $('.hgc .p', box)?.addEventListener('click', () => step(-1)); $('.hgc .n', box)?.addEventListener('click', () => step(1));
  if (g.closest('.hgfu')) { if (!RM) setInterval(() => { const r = g.getBoundingClientRect(); if (down || document.hidden || r.bottom < 0 || r.top > innerHeight || performance.now() - hold < 4500) return; g.scrollLeft + g.clientWidth >= g.scrollWidth - 4 ? g.scrollTo({ left: 0, behavior: 'smooth' }) : g.scrollTo({ left: (Math.round(g.scrollLeft / g.clientWidth) + 1) * g.clientWidth, behavior: 'smooth' }); }, 5000); return; }
  if (!RM) { let x = 0; const drift = t => { if (performance.now() - hold > 2500 && !down) { x += .35; if (x >= 1) { g.scrollLeft += 1; x = 0; } if (g.scrollLeft + g.clientWidth >= g.scrollWidth - 2) g.scrollLeft = 0; } requestAnimationFrame(drift); }; requestAnimationFrame(drift); }
});

/* full-bleed bands drift with scroll */
const bands = $$('.band>img,.band>video');
if (bands.length && !RM) { const run = () => bands.forEach(el => { if (!el.parentElement) return; const r = el.parentElement.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return; el.style.transform = `translate3d(0,${(r.top / innerHeight * -6).toFixed(2)}%,0)`; }); addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); run(); }


/* horizontal run: vertical scroll drives the rail sideways */
$$('.hs').forEach(hs => {
  const rail = $('.rail', hs), prog = $('.prog', hs);
  const size = () => { if (innerWidth <= 800) { hs.style.height = ''; rail.style.transform = ''; return; } const extra = rail.scrollWidth - innerWidth; hs.style.height = (innerHeight + extra) + 'px'; };
  const run = () => { if (innerWidth <= 800) return; const r = hs.getBoundingClientRect(), extra = rail.scrollWidth - innerWidth; const p = Math.min(1, Math.max(0, -r.top / (hs.offsetHeight - innerHeight))); rail.style.transform = `translate3d(${-p * extra}px,0,0)`; prog?.style.setProperty('--p', p); };
  addEventListener('resize', () => { size(); run(); }); addEventListener('load', () => { size(); run(); });
  addEventListener('scroll', () => requestAnimationFrame(run), { passive: true }); size(); run();
});

/* stone picker: auto-advances slowly, tap to choose */
$$('.pick').forEach(pk => {
  const bs = $$('li button', pk), ii = $$('.st img.i', pk), cc = $$('.cl img', pk), ds = $('.ds', pk), bar = $('.bar2', pk), go = $('.go2', pk);
  const D = 6500; let i = 0, t0 = performance.now(), user = false;
  const show = k => { i = k; bs.forEach((b, j) => b.setAttribute('aria-pressed', j === k)); ii.forEach((m, j) => m.classList.toggle('on', j === k)); cc.forEach((m, j) => m.classList.toggle('on', j === k)); ds.textContent = bs[k].dataset.d; if (go) go.dataset.m = bs[k].dataset.m; t0 = performance.now(); };
  bs.forEach((b, k) => b.addEventListener('click', () => { user = true; show(k); }));
  go?.addEventListener('click', () => store.set('bt-est', { material: go.dataset.m, qty: '', dims: '' }));
  show(0);
  if (!RM) { const tick = t => { const p = Math.min(1, (t - t0) / D); bar?.style.setProperty('--p', user ? 0 : p); if (!user && p >= 1) show((i + 1) % bs.length); requestAnimationFrame(tick); }; requestAnimationFrame(tick); }
});


/* marquee: always drifting, and scrolling pushes it faster */
$$('.mq .tr').forEach(tr => {
  let x = 0, last = performance.now(), lastY = scrollY, boost = 0;
  const half = () => tr.scrollWidth / 2;
  const step = t => { const dt = Math.min(64, t - last); last = t; const dy = scrollY - lastY; lastY = scrollY;
    boost = boost * 0.9 + dy * 0.9; x -= (RM ? 0 : 0.06 * dt) + boost * 0.15; const h = half(); if (h) { x %= h; if (x > 0) x -= h; }
    tr.style.transform = `translate3d(${x}px,0,0)`; requestAnimationFrame(step); };
  requestAnimationFrame(step);
});

/* scroll parallax on every photo: images drift against the scroll */
const pxs = $$('.fig img,.fig video,.chap .im img,.tile img,.tile video,.hg img,.hg video,.pick .st img.i,.close .bg img,.stg img,.ml img').filter(el => !el.closest('.hero'));
pxs.forEach(el => el.classList.add('pxl'));
if (!RM) {
  const runP = () => { const vh = innerHeight; pxs.forEach(el => { if (!el.parentElement) return; const box = el.parentElement.getBoundingClientRect(); if (box.bottom < -50 || box.top > vh + 50) return; const k = (box.top + box.height / 2 - vh / 2) / vh; el.style.translate = `0 ${(k * -16).toFixed(2)}%`; }); };
  addEventListener('scroll', () => requestAnimationFrame(runP), { passive: true }); addEventListener('resize', runP); runP();
}


/* living photos: two-layer depth parallax, floating dust, light sweep */
{
  const hosts = [];
  $$('.hero .sl, .story .ch, .band, .close .bg').forEach(h => {
    const img = h.querySelector(':scope > img'); if (!img) return;
    const box = document.createElement('div'); box.className = 'live';
    const bk = img.cloneNode(); bk.className = 'bk'; bk.removeAttribute('data-px'); bk.classList.remove('pxl', 'kb');
    const fg = img.cloneNode(); fg.className = 'fg'; fg.alt = ''; fg.setAttribute('aria-hidden', 'true'); fg.classList.remove('pxl', 'kb');
    const cv = document.createElement('canvas'); cv.className = 'dust';
    const sw = document.createElement('div'); sw.className = 'sweep';
    box.append(bk, fg, cv, sw); img.replaceWith(box);
    const parts = Array.from({ length: 70 }, () => ({ x: Math.random(), y: Math.random(), r: Math.random() * 1.8 + .4, s: Math.random() * .25 + .05, a: Math.random() * .45 + .1, p: Math.random() * 6.28 }));
    hosts.push({ h, bk, fg, cv, ctx: cv.getContext('2d'), parts, seed: Math.random() * 10 });
  });
  let mx = 0, my = 0, tx = 0, ty = 0;
  addEventListener('pointermove', e => { if (e.pointerType !== 'mouse') return; tx = e.clientX / innerWidth - .5; ty = e.clientY / innerHeight - .5; }, { passive: true });
  const frame = t => {
    mx += (tx - mx) * .05; my += (ty - my) * .05;
    const vh = innerHeight, s = t / 1000;
    hosts.forEach(o => {
      const r = o.h.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return;
      if (o.h.classList.contains('sl') && !o.h.classList.contains('on')) return;
      if (o.h.classList.contains('ch') && !o.h.classList.contains('on')) return;
      const k = (r.top + r.height / 2 - vh / 2) / vh;
      const sx = Math.sin(s * .23 + o.seed) * 1.1, sy = Math.cos(s * .19 + o.seed) * .7;
      const z = 1 + (Math.sin(s * .15 + o.seed) + 1) * .025;
      o.bk.style.transform = `translate3d(${sx * .5 - mx * 1.2}%,${sy * .5 - my * .8 + k * 3}%,0) scale(${z})`;
      o.fg.style.transform = `translate3d(${sx * 1.8 - mx * 3.4}%,${sy * 1.2 - my * 2.2 + k * 7}%,0) scale(${z + .035})`;
      const c = o.cv, w = c.clientWidth, hh = c.clientHeight;
      if (c.width !== w) { c.width = w; c.height = hh; }
      const g = o.ctx; g.clearRect(0, 0, w, hh);
      o.parts.forEach(p => { p.y -= p.s * .0009; p.x += Math.sin(s * .5 + p.p) * .00025 + .00012; if (p.y < -.02) { p.y = 1.02; p.x = Math.random(); } if (p.x > 1.02) p.x = -.02;
        const al = p.a * (.6 + .4 * Math.sin(s * 1.3 + p.p)); g.beginPath(); g.fillStyle = `rgba(255,240,215,${al})`; g.arc(p.x * w, p.y * hh, p.r, 0, 6.283); g.fill(); });
    });
    requestAnimationFrame(frame);
  };
  if (!RM) requestAnimationFrame(frame);
}

$$('.yr').forEach(e => e.textContent = new Date().getFullYear());
}
