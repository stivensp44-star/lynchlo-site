// Lynchlo Charity Foundation — small, no dependencies.
document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

// Header turns solid once you scroll
const nav = document.querySelector('.nav');
const onScroll = () => nav && nav.classList.toggle('solid', scrollY > 40);
addEventListener('scroll', onScroll, { passive: true }); onScroll();

// Mobile menu
const menuBtn = document.querySelector('.menu-btn');
if (menuBtn) menuBtn.addEventListener('click', () => {
  const list = document.getElementById('menu');
  const open = list.classList.toggle('open');
  menuBtn.setAttribute('aria-expanded', open);
  menuBtn.textContent = open ? 'Close' : 'Menu';
});

// Gentle reveal as sections enter the screen
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .15 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// Statement that lights up word by word as you scroll
document.querySelectorAll('[data-lit]').forEach(el => {
  const hot = (el.dataset.hot || '').split(',');
  el.innerHTML = el.textContent.trim().split(/\s+/).map(w => `<span class="w${hot.includes(w.replace(/[^\w]/g, '').toLowerCase()) ? ' hot' : ''}">${w}</span>`).join(' ');
  const words = [...el.querySelectorAll('.w')];
  if (reduce) { words.forEach(w => w.classList.add('on')); return; }
  const light = () => {
    const r = el.getBoundingClientRect();
    const p = Math.min(1, Math.max(0, (innerHeight * .85 - r.top) / (r.height + innerHeight * .35)));
    const n = Math.round(p * words.length);
    words.forEach((w, i) => w.classList.toggle('on', i < n));
  };
  addEventListener('scroll', light, { passive: true }); light();
});

// Tabs: one page that reads like several. Links like /about#founder open that tab.
document.querySelectorAll('[role="tablist"]').forEach(list => {
  const tabs = [...list.querySelectorAll('[role="tab"]')];
  const show = (tab, push) => {
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute('aria-selected', on); t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
    if (push) history.replaceState(null, '', '#' + tab.dataset.slug);
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => { show(t, true); const top = list.closest('.tabbar').offsetTop; if (scrollY > top) scrollTo({ top, behavior: reduce ? 'auto' : 'smooth' }); });
    t.addEventListener('keydown', e => {
      const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!k) return;
      const n = tabs[(i + k + tabs.length) % tabs.length]; n.focus(); show(n, true);
    });
  });
  const fromHash = () => { const t = tabs.find(t => '#' + t.dataset.slug === location.hash); if (t) { show(t); } };
  fromHash(); addEventListener('hashchange', fromHash);
});

// In-page links that point at a tab on the same page
document.querySelectorAll('a[data-tab]').forEach(a => a.addEventListener('click', e => {
  const t = document.querySelector(`[role="tab"][data-slug="${a.dataset.tab}"]`);
  if (t) { e.preventDefault(); t.click(); const bar = t.closest('.tabbar'); scrollTo({ top: bar.offsetTop - 70, behavior: reduce ? 'auto' : 'smooth' }); }
}));

// Web3Forms: send with fetch, show an in-page thank-you.
document.querySelectorAll('form[data-web3forms]').forEach(form => {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const status = form.querySelector('.form-status');
    const btn = form.querySelector('button[type="submit"]');
    if (/WEB3FORMS_ACCESS_KEY/.test(form.access_key.value)) { status.textContent = 'Preview only: this form gets switched on once the foundation’s email is confirmed.'; return; }
    btn.disabled = true; status.textContent = 'Sending…';
    try {
      const res = await fetch(form.action, { method: 'POST', headers: { Accept: 'application/json' }, body: new FormData(form) });
      const data = await res.json();
      if (!res.ok || !data.success) throw new Error(data.message || 'Send failed');
      if (window.gtag) gtag('event', 'generate_lead', { form_id: form.closest('[id]') ? form.closest('[id]').id : 'form' });
      form.reset();
      status.textContent = form.dataset.thanks || 'Thank you. We got your message and will reply soon.';
    } catch (err) {
      status.textContent = 'That didn’t send. Please try again, or call +1 508-504-0081.';
    } finally { btn.disabled = false; }
  });
});

// ================= Round 2 effects =================
const fine = matchMedia('(hover:hover) and (pointer:fine)').matches && !reduce;
const hasTimeline = CSS.supports('animation-timeline: scroll()');

// Scroll progress line (JS fallback when CSS scroll timelines aren't supported)
const prog = document.querySelector('.progress');
if (prog && !hasTimeline && !reduce) {
  const upd = () => { const h = document.documentElement; prog.style.transform = `scaleX(${scrollY / Math.max(1, h.scrollHeight - innerHeight)})`; };
  addEventListener('scroll', upd, { passive: true }); upd();
}

// Signature: particle portrait. Dots fly in to form the founder's portrait, scatter from the cursor,
// then settle and cross-fade to the sharp photo so her face stays clear.
(function particlePortrait() {
  const box = document.querySelector('[data-particles]');
  if (!box || reduce) return;
  const img = box.querySelector('img');
  const start = () => {
    const c = document.createElement('canvas'); c.setAttribute('aria-hidden', 'true');
    const ctx = c.getContext('2d'); if (!ctx) return;
    box.classList.add('particles'); box.appendChild(c);
    const dpr = Math.min(2, devicePixelRatio || 1);
    const limit = matchMedia('(max-width: 760px)').matches ? 2600 : 6500;
    let W, H, pts = [], mouse = { x: -9999, y: -9999 }, running = true, still = 0;
    const build = () => {
      W = c.clientWidth; H = c.clientHeight; if (!W || !H) return;
      c.width = W * dpr; c.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const off = document.createElement('canvas'); off.width = W; off.height = H;
      const o = off.getContext('2d', { willReadFrequently: true }); o.drawImage(img, 0, 0, W, H);
      const data = o.getImageData(0, 0, W, H).data;
      const step = Math.max(3, Math.ceil(Math.sqrt(W * H * .7 / limit)));
      const old = pts; pts = [];
      for (let y = 0; y < H * .86; y += step) for (let x = 0; x < W; x += step) {
        const i = (y * W + x) * 4; if (data[i + 3] < 140) continue;
        const p = old[pts.length];
        pts.push({ hx: x, hy: y, x: p ? p.x : W / 2 + (Math.random() - .5) * W * 2.2, y: p ? p.y : H / 2 + (Math.random() - .5) * H * 1.6, vx: 0, vy: 0, c: `rgb(${data[i]},${data[i + 1]},${data[i + 2]})`, s: step * .82 });
      }
    };
    build();
    addEventListener('resize', () => { clearTimeout(build.t); build.t = setTimeout(() => { build(); wake(); }, 200); });
    const wake = () => { still = 0; box.classList.remove('settled'); loop(); };
    c.addEventListener('pointermove', e => { const r = c.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; wake(); });
    box.addEventListener('pointermove', e => { if (e.target !== c) { const r = c.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; wake(); } });
    box.addEventListener('pointerleave', () => { mouse.x = mouse.y = -9999; });
    new IntersectionObserver(([e]) => { running = e.isIntersecting; if (running) loop(); }).observe(box);
    function loop() {
      if (loop.on) return; loop.on = true;
      (function frame() {
        ctx.clearRect(0, 0, W, H); let moving = 0;
        for (const p of pts) {
          const dx = p.x - mouse.x, dy = p.y - mouse.y, d2 = dx * dx + dy * dy;
          if (d2 < 6400) { const f = (6400 - d2) / 6400 * 2.6, d = Math.sqrt(d2) || 1; p.vx += dx / d * f; p.vy += dy / d * f; }
          p.vx += (p.hx - p.x) * .06; p.vy += (p.hy - p.y) * .06; p.vx *= .8; p.vy *= .8;
          p.x += p.vx; p.y += p.vy; if (Math.abs(p.vx) + Math.abs(p.vy) > .08) moving++;
          ctx.fillStyle = p.c; ctx.fillRect(p.x, p.y, p.s, p.s);
        }
        still = moving < pts.length * .015 ? still + 1 : 0;
        if (still > 25 && mouse.x < -999) box.classList.add('settled');
        if (running && still < 45) requestAnimationFrame(frame); else loop.on = false;
      })();
    }
    setTimeout(loop, 500);
  };
  img.complete && img.naturalWidth ? start() : img.addEventListener('load', start, { once: true });
})();

// Pointer parallax on hero layers (desktop only)
const hero = document.querySelector('.hero');
if (hero && fine) {
  const layers = [...hero.querySelectorAll('[data-depth]')];
  hero.addEventListener('pointermove', e => {
    const mx = e.clientX / innerWidth - .5, my = e.clientY / innerHeight - .5;
    layers.forEach(l => { const d = +l.dataset.depth; l.style.transform = `translate3d(${mx * d * 30}px,${my * d * 20}px,0)`; });
  });
  hero.addEventListener('pointerleave', () => layers.forEach(l => l.style.transform = ''));
}

// Venom buttons: blobs stretch toward the cursor; a quick bulge on tap
document.querySelectorAll('.venom').forEach(btn => {
  const blobs = [...btn.querySelectorAll('.venom-goo i')];
  blobs.forEach((b, i) => b.style.setProperty('--x', (15 + i * 70 / (blobs.length - 1)) + '%'));
  btn.addEventListener('pointerdown', () => { if (reduce) return; btn.classList.add('pop'); setTimeout(() => btn.classList.remove('pop'), 400); });
  if (!fine) return;
  btn.addEventListener('pointermove', e => {
    const r = btn.getBoundingClientRect();
    blobs.forEach((b, i) => {
      const bx = r.left + r.width * (15 + i * 70 / (blobs.length - 1)) / 100, by = r.top + r.height / 2;
      const dx = (e.clientX - bx) * .35, dy = (e.clientY - by) * .6;
      const pull = Math.max(0, 1 - Math.hypot(dx, dy) / 60);
      b.style.setProperty('--dx', dx * pull + 'px'); b.style.setProperty('--dy', dy * pull + 'px'); b.style.setProperty('--s', 1 + pull * .9);
    });
  });
  btn.addEventListener('pointerleave', () => blobs.forEach(b => { b.style.removeProperty('--dx'); b.style.removeProperty('--dy'); b.style.removeProperty('--s'); }));
});

// Glass cards: 3D tilt + spotlight that follows the cursor (desktop only)
if (fine) document.querySelectorAll('[data-tilt]').forEach(el => {
  el.addEventListener('pointermove', e => {
    const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    el.style.transform = `perspective(900px) rotateY(${(x - .5) * 8}deg) rotateX(${(.5 - y) * 8}deg)`;
    el.style.setProperty('--sx', x * 100 + '%'); el.style.setProperty('--sy', y * 100 + '%');
  });
  el.addEventListener('pointerleave', () => { el.style.transform = ''; });
});

// Image accordion on phones: tap opens a panel (second tap follows the link)
document.querySelectorAll('.acc > a').forEach(a => a.addEventListener('click', e => {
  if (!matchMedia('(max-width: 760px)').matches || a.classList.contains('open')) return;
  e.preventDefault(); a.parentElement.querySelectorAll('.open').forEach(o => o.classList.remove('open')); a.classList.add('open');
}));

// Magnetic buttons: Donate and Volunteer lean toward the cursor (desktop only)
if (fine) document.querySelectorAll('.venom, .btn-orbit, .beat, .gv-btn').forEach(el => {
  el.setAttribute('data-magnet', '');
  el.addEventListener('pointermove', e => {
    const r = el.getBoundingClientRect();
    el.style.transform = `translate(${(e.clientX - r.left - r.width / 2) * .25}px, ${(e.clientY - r.top - r.height / 2) * .35}px)`;
  });
  el.addEventListener('pointerleave', () => { el.style.transform = ''; });
});

// Photo rail: Previous / Next buttons and arrow keys
document.querySelectorAll('.rail').forEach(rail => {
  const go = d => rail.scrollBy({ left: d * Math.min(rail.clientWidth * .8, 460), behavior: reduce ? 'auto' : 'smooth' });
  rail.parentElement.querySelectorAll('.rail-btn').forEach(b => b.addEventListener('click', () => go(+b.dataset.dir)));
  rail.addEventListener('keydown', e => { if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); });
});

// Photo mosaic lightbox
(() => {
  const box = document.querySelector('.lightbox'); if (!box || !box.showModal) return;
  const tiles = [...document.querySelectorAll('.mosaic .tile')];
  const img = box.querySelector('img'), cap = box.querySelector('figcaption');
  let i = 0;
  const show = n => { i = (n + tiles.length) % tiles.length; const t = tiles[i];
    img.src = t.querySelector('a').getAttribute('href'); img.alt = t.querySelector('img').alt; cap.textContent = t.querySelector('figcaption').textContent; };
  tiles.forEach((t, n) => t.querySelector('a').addEventListener('click', e => { e.preventDefault(); show(n); box.showModal(); }));
  box.querySelector('.lb-prev').onclick = () => show(i - 1);
  box.querySelector('.lb-next').onclick = () => show(i + 1);
  box.querySelector('.lb-close').onclick = () => box.close();
  box.addEventListener('click', e => { if (e.target === box) box.close(); });
  box.addEventListener('keydown', e => { if (e.key === 'ArrowRight') show(i + 1); if (e.key === 'ArrowLeft') show(i - 1); });
})();

// Lynchlo TV: play button + episode guide
document.querySelectorAll('.tv').forEach(tv => {
  const scr = tv.querySelector('.screen'), v = scr.querySelector('video'), bg = scr.querySelector('.screen-bg');
  const play = () => { v.controls = true; v.play(); };
  scr.querySelector('.tv-play').addEventListener('click', play);
  v.addEventListener('play', () => scr.classList.add('playing'));
  v.addEventListener('ended', () => { scr.classList.remove('playing'); v.controls = false; });
  tv.querySelectorAll('.ep').forEach(b => b.addEventListener('click', () => {
    tv.querySelectorAll('.ep').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); });
    if (v.getAttribute('src') !== b.dataset.src) { v.src = b.dataset.src; v.poster = b.dataset.poster; bg.style.backgroundImage = `url(${b.dataset.poster})`; }
    scr.querySelector('.now b').textContent = b.dataset.title; scr.querySelector('.now span').textContent = b.dataset.desc;
    play(); scr.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
  }));
});

// Google Analytics events (only if analytics is switched on): donate and contact clicks
if (window.gtag) document.addEventListener('click', e => {
  const a = e.target.closest('a'); if (!a) return;
  const h = a.getAttribute('href') || '';
  if (h.includes('#donate')) gtag('event', 'donate_click', { link_text: a.textContent.trim().slice(0, 60) });
  else if (h.startsWith('tel:') || h.includes('wa.me')) gtag('event', 'contact_click', { method: h.startsWith('tel:') ? 'phone' : 'whatsapp' });
});

// Donate methods: Cash App / Zelle / PayPal "Scan me" popups + copy buttons
document.querySelectorAll('[data-pay-open]').forEach(btn => {
  const dlg = document.getElementById(btn.dataset.payOpen); if (!dlg || !dlg.showModal) return;
  btn.addEventListener('click', e => {
    e.preventDefault(); dlg.showModal();
    const r = dlg.getBoundingClientRect(), b = btn.getBoundingClientRect();
    dlg.style.transformOrigin = `${b.left + b.width / 2 - r.left}px ${b.top + b.height / 2 - r.top}px`; // grow from the tile that opened it
    if (window.gtag) gtag('event', 'donate_method_open', { method: btn.dataset.payOpen.replace('pay-', '') });
  });
  dlg.querySelector('.pay-x').addEventListener('click', () => dlg.close());
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
});
document.querySelectorAll('.pay-copy').forEach(b => b.addEventListener('click', async () => {
  const t = b.dataset.copy;
  try { await navigator.clipboard.writeText(t); }
  catch { const r = document.createRange(); r.selectNodeContents(b.previousElementSibling); const s = getSelection(); s.removeAllRanges(); s.addRange(r); document.execCommand('copy'); }
  b.textContent = 'Copied!'; b.classList.add('done');
  setTimeout(() => { b.textContent = 'Copy'; b.classList.remove('done'); }, 2000);
}));
if (window.gtag) document.addEventListener('click', e => {
  const a = e.target.closest('a[data-pay]'); if (a) gtag('event', 'donate_click', { method: a.dataset.pay });
});
