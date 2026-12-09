/* Afeez Laguda portfolio: shared behaviour for every page */
(function () {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasGsap = !!window.gsap && !!window.ScrollTrigger;
  const body = document.body;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  /* ---------- year, top bar ---------- */
  $$('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
  if (sessionStorage.getItem('af-nobar')) body.classList.add('nobar');
  const barX = $('#barX');
  if (barX) barX.onclick = () => { body.classList.add('nobar'); sessionStorage.setItem('af-nobar', 1); };

  /* ---------- theme toggle ---------- */
  $$('.theme').forEach(btn => btn.addEventListener('click', () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    localStorage.setItem('af-theme', next);
    btn.setAttribute('aria-label', next === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
  }));

  /* ---------- mobile menu ---------- */
  let lenis = null;
  const burger = $('#burger'), menu = $('#menu');
  const setMenu = open => {
    menu.classList.toggle('open', open); burger.setAttribute('aria-expanded', open);
    body.style.overflow = open ? 'hidden' : ''; if (lenis) open ? lenis.stop() : lenis.start();
  };
  if (burger) burger.onclick = () => setMenu(!menu.classList.contains('open'));
  addEventListener('keydown', e => { if (e.key === 'Escape' && menu && menu.classList.contains('open')) setMenu(false); });

  /* ---------- smooth scroll (desktop) ---------- */
  if (window.Lenis && !reduce && matchMedia('(pointer:fine)').matches) {
    lenis = new Lenis({ lerp: .1 });
    document.documentElement.classList.add('lenis');
    if (hasGsap) { lenis.on('scroll', ScrollTrigger.update); gsap.ticker.add(t => lenis.raf(t * 1000)); gsap.ticker.lagSmoothing(0); }
    else { const raf = t => { lenis.raf(t); requestAnimationFrame(raf); }; requestAnimationFrame(raf); }
  }
  $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
    const id = a.getAttribute('href'); if (id.length < 2) return;
    const el = document.querySelector(id); if (!el) return;
    e.preventDefault(); if (menu && menu.classList.contains('open')) setMenu(false);
    if (lenis) lenis.scrollTo(el, { offset: -80 });
    else scrollTo({ top: el.getBoundingClientRect().top + scrollY - 80, behavior: reduce ? 'auto' : 'smooth' });
  }));

  /* ---------- scroll state ---------- */
  const toTop = $('#toTop');
  if (toTop) toTop.onclick = () => lenis ? lenis.scrollTo(0) : scrollTo({ top: 0, behavior: 'smooth' });
  const onScroll = () => {
    body.classList.toggle('scrolled', scrollY > 40);
    if (toTop) toTop.classList.toggle('show', scrollY > innerHeight);
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ---------- project filters ---------- */
  const fbtns = $$('.filters button');
  if (fbtns.length) {
    const apply = cat => {
      fbtns.forEach(b => b.setAttribute('aria-pressed', b.dataset.f === cat));
      $$('.pgrid .pcard').forEach(c => c.hidden = !(cat === 'all' || c.dataset.cat === cat));
      if (hasGsap) ScrollTrigger.refresh();
    };
    fbtns.forEach(b => b.addEventListener('click', () => { apply(b.dataset.f); history.replaceState(null, '', b.dataset.f === 'all' ? location.pathname : '#' + b.dataset.f); }));
    const h = location.hash.slice(1);
    if (h && fbtns.some(b => b.dataset.f === h)) apply(h);
  }

  /* ---------- contact form (Formspree) ---------- */
  const form = $('#contactForm');
  if (form) form.addEventListener('submit', async e => {
    e.preventDefault();
    const btn = form.querySelector('[type=submit]'), msg = $('#fmsg'), original = btn.innerHTML;
    btn.textContent = 'Sending…'; btn.disabled = true; msg.className = 'fmsg'; msg.textContent = '';
    try {
      const res = await fetch('https://formspree.io/f/xykvqyea', { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
      if (!res.ok) throw new Error();
      form.reset(); msg.className = 'fmsg ok'; msg.textContent = 'Thank you! Your message has been sent. I usually reply within one working day.';
    } catch {
      msg.className = 'fmsg err'; msg.textContent = 'Sorry, something went wrong. Please reach me on LinkedIn or by phone instead.';
    }
    btn.innerHTML = original; btn.disabled = false;
  });

  /* ---------- statement words ---------- */
  const stmt = $('#stmt');
  let words = [];
  if (stmt) {
    stmt.innerHTML = stmt.innerHTML.replace(/<span class="hl">(.*?)<\/span>|([^\s<]+)/g, (m, hl, w) => hl ? `<span class="w hl">${hl}</span>` : `<span class="w">${w}</span>`);
    words = $$('.w', stmt);
  }

  /* ---------- hero: live lakehouse panel ---------- */
  const lp = $('#lp');
  if (lp) {
    const cv = $('.lp-cv', lp), ctx = cv.getContext('2d');
    const srcs = $$('.src', lp), core = $('#lpCore'), outs = $$('.out', lp);
    const COLORS = srcs.map(s => getComputedStyle(s).getPropertyValue('--c').trim());
    let W = 0, H = 0, dpr = 1, inPaths = [], outPaths = [], vertical = false, focus = -1, running = false, visible = true;
    const parts = [];
    const rel = el => { const a = el.getBoundingClientRect(), b = lp.getBoundingClientRect(); return { x: a.left - b.left, y: a.top - b.top, w: a.width, h: a.height }; };
    const curve = (x0, y0, x1, y1, vert) => vert
      ? [x0, y0, x0, y0 + (y1 - y0) * .55, x1, y1 - (y1 - y0) * .55, x1, y1]
      : [x0, y0, x0 + (x1 - x0) * .55, y0, x1 - (x1 - x0) * .55, y1, x1, y1];
    const layout = () => {
      const b = lp.getBoundingClientRect(); dpr = Math.min(devicePixelRatio || 1, 2);
      W = b.width; H = b.height; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const c = rel(core); vertical = getComputedStyle($('.lp-grid', lp)).gridTemplateColumns.split(' ').length < 2;
      inPaths = srcs.map((s, i) => { const r = rel(s);
        return vertical ? curve(r.x + r.w / 2, r.y + r.h, c.x + c.w * (.3 + i * .1), c.y + 6, true)
                        : curve(r.x + r.w, r.y + r.h / 2, c.x + 14, c.y + c.h * (.28 + i * .1), false); });
      outPaths = outs.map((o, i) => { const r = rel(o);
        if (!vertical) return curve(c.x + c.w - 14, c.y + c.h * .5, r.x, r.y + Math.min(r.h / 2, 60), false);
        const side = r.x > c.x + c.w / 2 ? 1 : (r.x + r.w < c.x + c.w / 2 ? -1 : 0);
        return curve(c.x + c.w / 2 + side * 30, c.y + c.h - 4, r.x + r.w / 2, r.y, true); });
    };
    const pt = (p, t) => { const u = 1 - t;
      return [u*u*u*p[0] + 3*u*u*t*p[2] + 3*u*t*t*p[4] + t*t*t*p[6], u*u*u*p[1] + 3*u*u*t*p[3] + 3*u*t*t*p[5] + t*t*t*p[7]]; };
    const stroke = (p, col, a, w) => { ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.bezierCurveTo(p[2], p[3], p[4], p[5], p[6], p[7]);
      ctx.strokeStyle = col; ctx.globalAlpha = a; ctx.lineWidth = w; ctx.stroke(); ctx.globalAlpha = 1; };
    const rec = $('#lpRec'), sync = $('#lpSync'), syncBar = $('#lpSyncBar');
    let records = 512384, synced = 6240;
    sync.textContent = synced.toLocaleString('en-GB'); syncBar.style.width = (synced / 13983 * 100) + '%';
    const spawn = () => {
      const i = focus >= 0 && Math.random() < .7 ? focus : Math.floor(Math.random() * srcs.length);
      parts.push({ k: 'in', i, t: 0, v: .006 + Math.random() * .006, c: COLORS[i] });
    };
    const arrive = p => {
      if (p.k === 'in') {
        records += 40 + Math.floor(Math.random() * 260); if (rec) rec.textContent = records.toLocaleString('en-GB');
        core.classList.add('hit'); clearTimeout(core._t); core._t = setTimeout(() => core.classList.remove('hit'), 160);
        if (Math.random() < .55) { const o = Math.random() < .55 ? 0 : 1; parts.push({ k: 'out', i: o, t: 0, v: .009 + Math.random() * .005, c: o ? '#00A1E0' : '#F5C84C' }); }
      } else {
        const o = outs[p.i]; o.classList.add('hit'); clearTimeout(o._t); o._t = setTimeout(() => o.classList.remove('hit'), 220);
        if (p.i === 1) { synced = synced >= 13983 ? 0 : Math.min(13983, synced + 300 + Math.floor(Math.random() * 500));
          sync.textContent = synced.toLocaleString('en-GB'); syncBar.style.width = (synced / 13983 * 100) + '%'; }
      }
    };
    let last = 0, acc = 0;
    const frame = now => {
      if (!running) return;
      const dt = Math.min(50, now - (last || now)); last = now; acc += dt;
      if (acc > (focus >= 0 ? 110 : 170)) { acc = 0; spawn(); }
      ctx.clearRect(0, 0, W, H);
      inPaths.forEach((p, i) => stroke(p, focus === i ? COLORS[i] : '#ffffff', focus === i ? .7 : (focus >= 0 ? .05 : .11), focus === i ? 2 : 1.2));
      outPaths.forEach(p => stroke(p, '#ffffff', .11, 1.2));
      for (let j = parts.length - 1; j >= 0; j--) {
        const p = parts[j], path = (p.k === 'in' ? inPaths : outPaths)[p.i];
        p.t += p.v * dt / 16;
        if (p.t >= 1) { parts.splice(j, 1); arrive(p); continue; }
        const dim = p.k === 'in' && focus >= 0 && p.i !== focus;
        for (let s = 0; s < 6; s++) { const tt = p.t - s * .012; if (tt < 0) break;
          const [x, y] = pt(path, tt); ctx.beginPath(); ctx.arc(x, y, 3.2 - s * .45, 0, 7);
          ctx.fillStyle = p.c; ctx.globalAlpha = (dim ? .25 : 1) * (1 - s / 6); ctx.fill(); }
        const [x, y] = pt(path, p.t); ctx.globalAlpha = dim ? .1 : .35; ctx.beginPath(); ctx.arc(x, y, 9, 0, 7); ctx.fill(); ctx.globalAlpha = 1;
      }
      requestAnimationFrame(frame);
    };
    const start = () => { if (running || reduce || !visible) return; running = true; last = 0; requestAnimationFrame(frame); };
    const stop = () => { running = false; };
    layout();
    if (reduce) { inPaths.forEach(p => stroke(p, '#fff', .15, 1.2)); outPaths.forEach(p => stroke(p, '#fff', .15, 1.2)); }
    new ResizeObserver(() => { layout(); if (reduce) { inPaths.forEach(p => stroke(p, '#fff', .15, 1.2)); outPaths.forEach(p => stroke(p, '#fff', .15, 1.2)); } }).observe(lp);
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; visible ? start() : stop(); }).observe(lp);
    document.addEventListener('visibilitychange', () => document.hidden ? stop() : start());
    addEventListener('load', layout);

    /* hover a source: highlight its stream and log it */
    const LOGS = [
      ['bronze.salesforce_contracts', '+1,204 rows', 'k'], ['silver.contracts', 'validated ✓ 13,983 rows', 'k'], ['dedupe hubspot.contacts', '−37 duplicates', 'o'],
      ['scd2 silver.customers', '42 changes tracked', 'k'], ['gold.fact_contract_health', 'refreshed ✓', 'k'], ['reverse_etl → salesforce', '70 composite calls', 'o'],
      ['powerbi semantic model', 'refreshed · 0 errors', 'k'], ['netsuite.invoices', 'reconciled ✓', 'k'], ['pendo.events', '+18,440 events', 'k'],
      ['yaypay.ar_aging', '+312 rows', 'k'], ['quality checks', '214 / 214 passed', 'k'], ['unity_catalog', 'lineage updated', 'k']];
    const SRC_LOG = [['bronze.salesforce_contracts', '+1,204 rows'], ['bronze.hubspot_contacts', '+862 rows'], ['bronze.netsuite_orders', '+419 rows'], ['bronze.yaypay_invoices', '+312 rows'], ['bronze.pendo_events', '+18,440 events']];
    const log = $('#lpLog'), clock = $('#lpClock');
    const ts = () => new Date().toLocaleTimeString('en-GB', { timeZone: 'Europe/London' });
    const addLog = ([a, b, k]) => { if (!log) return; const d = document.createElement('div');
      d.innerHTML = `<time>${ts()}</time><span>${a}</span><span class="${k || 'k'}">${b}</span>`; log.prepend(d); while (log.children.length > 7) log.lastChild.remove(); };
    for (let i = 0; i < 6; i++) addLog(LOGS[i]);
    let li = 6;
    setInterval(() => { if (running) addLog(LOGS[li++ % LOGS.length]); if (clock) clock.textContent = 'London ' + ts(); }, 1400);
    if (clock) clock.textContent = 'London ' + ts();
    srcs.forEach((s, i) => {
      const on = () => { focus = i; lp.classList.add('focus'); srcs.forEach(x => x.classList.toggle('on', x === s)); addLog([...SRC_LOG[i], 'k']); for (let n = 0; n < 4; n++) parts.push({ k: 'in', i, t: n * .08, v: .01, c: COLORS[i] }); };
      const off = () => { focus = -1; lp.classList.remove('focus'); s.classList.remove('on'); };
      s.addEventListener('mouseenter', on); s.addEventListener('focus', on); s.addEventListener('mouseleave', off); s.addEventListener('blur', off);
      s.addEventListener('click', () => focus === i ? off() : on());
    });
    /* source counters, chart and spotlight */
    const ems = srcs.map(s => $('em', s));
    const tickRates = () => ems.forEach(e => { const r = +e.dataset.rate; e.textContent = Math.round(r * (.7 + Math.random() * .6)); });
    tickRates(); setInterval(() => running && tickRates(), 1000);
    const line = $('#lpLine'), area = $('#lpArea'), bars = $$('.mbars i', lp);
    const series = Array.from({ length: 14 }, (_, i) => 62 - i * 3 + Math.random() * 10);
    const draw = () => {
      const pts = series.map((v, i) => [i * (300 / (series.length - 1)), v]);
      let d = `M${pts[0][0]} ${pts[0][1].toFixed(1)}`;
      for (let i = 1; i < pts.length; i++) { const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], mx = (x0 + x1) / 2; d += ` C${mx} ${y0.toFixed(1)} ${mx} ${y1.toFixed(1)} ${x1} ${y1.toFixed(1)}`; }
      line.setAttribute('d', d); area.setAttribute('d', d + ' L300 90 L0 90Z');
    };
    draw();
    setInterval(() => { if (!running) return;
      series.shift(); const lastV = series[series.length - 1]; let n = lastV - 4 + Math.random() * 9; if (n < 14) n = 60 + Math.random() * 10; series.push(n); draw();
      bars.forEach(b => b.style.height = (30 + Math.random() * 70) + '%'); }, 1500);
    if (matchMedia('(pointer:fine)').matches) lp.addEventListener('pointermove', e => {
      const b = lp.getBoundingClientRect(); lp.style.setProperty('--mx', (e.clientX - b.left) + 'px'); lp.style.setProperty('--my', (e.clientY - b.top) + 'px'); });
  }

  /* ---------- pipeline demo: messy to trusted ---------- */
  const demo = $('#demo');
  if (demo) {
    const tabs = $$('.dstep', demo), DUR = 6000;
    let stage = 0, timer = null, auto = !reduce, seen = false;
    demo.style.setProperty('--dur', DUR / 1000 + 's');
    const go = s => {
      stage = s; demo.dataset.stage = s;
      tabs.forEach((t, i) => { t.setAttribute('aria-selected', i === s); t.tabIndex = i === s ? 0 : -1; });
      const bar = $('.ds-bar', tabs[s]); bar.style.animation = 'none'; bar.offsetWidth; bar.style.animation = '';
      clearTimeout(timer); if (auto && seen) timer = setTimeout(() => go((stage + 1) % tabs.length), DUR);
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => { auto = false; demo.classList.remove('playing'); go(i); });
      t.addEventListener('keydown', e => { const d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0;
        if (d) { e.preventDefault(); auto = false; demo.classList.remove('playing'); const n = (stage + d + tabs.length) % tabs.length; go(n); tabs[n].focus(); } });
    });
    new IntersectionObserver(([e]) => {
      if (e.isIntersecting && !seen) { seen = true; if (auto) { demo.classList.add('playing'); go(0); } }
      else if (!e.isIntersecting && auto) { clearTimeout(timer); demo.classList.remove('playing'); seen = false; }
    }, { threshold: .35 }).observe(demo);
    go(0);
  }

  /* ---------- no animation library or reduced motion: show everything ---------- */
  const pre = $('#pre');
  const finishLoad = () => { if (pre) pre.remove(); body.classList.remove('loading'); };
  if (!hasGsap || reduce) { finishLoad(); body.classList.add('no-anim'); return; }

  gsap.registerPlugin(ScrollTrigger);

  /* ---------- intro (home: loader once per visit) ---------- */
  const intro = gsap.timeline({ onComplete: () => { finishLoad(); ScrollTrigger.refresh(); } });
  if (pre) {
    if (!sessionStorage.getItem('af-seen')) {
      sessionStorage.setItem('af-seen', 1);
      const c = { v: 0 }, n = $('#preN');
      intro.to(c, { v: 100, duration: 1.3, ease: 'power2.inOut', onUpdate: () => n.textContent = Math.round(c.v) })
           .to(pre, { clipPath: 'circle(0% at 50% 50%)', duration: .85, ease: 'power3.inOut' });
    } else intro.to(pre, { opacity: 0, duration: .25 });
  } else body.classList.remove('loading');

  if ($('h1 .l')) {
    intro.from('h1 .l > span', { yPercent: 110, duration: 1.05, ease: 'power4.out', stagger: .08 }, pre ? '-=.45' : 0);
    if ($('h1 em path')) intro.fromTo('h1 em path', { strokeDashoffset: 420 }, { strokeDashoffset: 0, duration: 1, ease: 'power2.inOut' }, '-=.4');
  }
  const introBits = $$('.hello, .hero .lede, .hero .cta-row, .badges, .phero .lede, .phero .crumbs, .phero .eyebrow, .cs-hero .crumbs, .cs-hero .hook, .cs-meta');
  if (introBits.length) intro.from(introBits, { y: 22, opacity: 0, duration: .8, ease: 'power3.out', stagger: .06 }, '<-.5');
  if ($('#lp')) intro.from('#lp', { y: 60, opacity: 0, duration: 1.2, ease: 'power3.out' }, '<.15')
                     .from('#lp .src, #lp .out, #lp .core', { y: 18, opacity: 0, duration: .6, ease: 'power3.out', stagger: .05 }, '<.35');
  if ($('.chart .ln')) {
    const ln = $('.chart .ln'), L = ln.getTotalLength();
    intro.fromTo(ln, { strokeDasharray: L, strokeDashoffset: L }, { strokeDashoffset: 0, duration: 1.6, ease: 'power2.out' }, '<');
  }
  if ($('.stats li')) intro.from('.stats li', { y: 24, opacity: 0, duration: .7, stagger: .06, ease: 'power3.out' }, '<.1');
  if ($('.cs-banner')) intro.from('.cs-banner', { y: 40, opacity: 0, duration: 1, ease: 'power3.out' }, '<.1');

  $$('[data-count]').forEach(el => {
    const end = +el.dataset.count, o = { v: 0 }, fmt = v => Math.round(v).toLocaleString('en-GB');
    gsap.to(o, { v: end, duration: 1.6, ease: 'power2.out', onUpdate: () => el.textContent = fmt(o.v),
      scrollTrigger: { trigger: el, start: 'top 92%', once: true } });
  });

  /* ---------- reveals ---------- */
  $$('.rv').forEach(el => gsap.from(el, { y: 44, opacity: 0, duration: .95, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 90%' } }));
  $$('.stagger').forEach(g => gsap.from(g.children, { y: 40, opacity: 0, duration: .8, ease: 'power3.out', stagger: .07, scrollTrigger: { trigger: g, start: 'top 88%' } }));
  $$('.cmp-row .track3 i').forEach(i => gsap.from(i, { scaleX: 0, duration: 1.4, ease: 'power3.out', scrollTrigger: { trigger: i, start: 'top 90%' } }));
  if (words.length) gsap.to(words, { opacity: 1, stagger: .1, ease: 'none', scrollTrigger: { trigger: '.state', start: 'top 75%', end: 'bottom 60%', scrub: true } });

  /* ---------- home: pinned horizontal projects ---------- */
  const track = $('#track'), wc = $('#wc');
  if (track && $('.work')) {
    const items = $$('.pcard, .allcard', track);
    ScrollTrigger.matchMedia({
      '(min-width: 1001px)': () => {
        const dist = () => track.scrollWidth - innerWidth;
        gsap.to(track, { x: () => -dist(), ease: 'none',
          scrollTrigger: { trigger: '.work', start: 'top top', end: () => '+=' + dist(), pin: true, scrub: .6, invalidateOnRefresh: true,
            onUpdate: s => { gsap.set('#wbar', { scaleX: s.progress }); if (wc) wc.textContent = String(Math.min(items.length - 1, Math.floor(s.progress * (items.length - 1)) + 1)).padStart(2, '0'); } } });
      },
      '(max-width: 1000px)': () => {
        const upd = () => { const i = Math.round(track.scrollLeft / (items[0].offsetWidth + 18)); if (wc) wc.textContent = String(Math.min(items.length - 1, i + 1)).padStart(2, '0'); };
        track.addEventListener('scroll', upd, { passive: true });
        return () => track.removeEventListener('scroll', upd);
      }
    });
  }
  addEventListener('load', () => ScrollTrigger.refresh());
})();
