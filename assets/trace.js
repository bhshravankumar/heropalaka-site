/* HERO Palaka – the tracing slate. Each item is a few strokes (SVG paths in a 100×100 box); the child follows them
   from the green dot, in order and in the right direction. No timers, no wrong-answer sounds – a stroke just waits. */
(function () {
  const D = window.TRACE, cv = document.getElementById('slate'), cx = cv.getContext('2d');
  const $ = s => document.querySelector(s);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const INK = ['#4FA3D9', '#E86A7A', '#4CAF6A', '#F0A030', '#8E6CD9'];
  const SET = window.HPSET || { demo: true, arrows: true, sound: true, voice: true, music: false, cheer: true, level: 'normal', ink: 'rainbow' };
  const TE = D.lang === 'te', HI = D.lang === 'hi';
  const keep = () => (window.HPKEEP ? window.HPKEEP() : 0);
  let sparks = [], loop = 0;
  const TH = () => SET.board === 'slate'
    ? { bg: '#22362E', line: 'rgba(255,255,255,.28)', mid: 'rgba(255,170,185,.45)', cur: 'rgba(255,255,255,.75)', later: 'rgba(255,255,255,.28)', arr: 'rgba(255,224,102,.95)', arr2: 'rgba(255,255,255,.3)', ink: 'rgba(255,255,255,.16)', chalk: '#FFFFFF' }
    : { bg: '#FFFFFF', line: '#B9D4E8', mid: '#E7B9C0', cur: '#7d8a84', later: '#cdd4d0', arr: 'rgba(76,175,106,.95)', arr2: 'rgba(150,160,155,.5)', ink: 'rgba(34,51,45,.16)', chalk: '#22332D' };
  const board = () => { $('.stage').classList.toggle('slate', SET.board === 'slate'); paint(); if (size) fit(); };
  const colour = (k, i, n) => SET.ink === 'chalk' ? TH().chalk : SET.ink !== 'rainbow' ? SET.ink : (n ? `hsl(${(k * 70 + i / n * 300) % 360},85%,55%)` : INK[k % 5]);
  const PK = 'hp-prog'; let PROG = {}; try { PROG = JSON.parse(localStorage.getItem(PK) || '{}'); } catch (_) {}
  const got = () => (PROG[D.key] = PROG[D.key] || []);
  function stars2() {                       // green = already written
    const g = got(); document.querySelectorAll('#pick .ltr button').forEach((b, k) => b.classList.toggle('ok', g.includes(k)));
  }
  let lift = 0, touched = false, idx = 0, strokes = [], cur = 0, prog = 0, ink = [], drawing = false, demo = null, size = 0, voiced = false;
  const svgNS = 'http://www.w3.org/2000/svg', probe = document.createElementNS(svgNS, 'path');
  const host = document.createElementNS(svgNS, 'svg'); host.style.cssText = 'position:absolute;width:0;height:0'; host.appendChild(probe); document.body.appendChild(host);

  function sample(d) {                      // points every ~1.5 units along the path
    probe.setAttribute('d', d); const L = probe.getTotalLength(), n = Math.max(2, Math.ceil(L / 1.5)), pts = [];
    for (let i = 0; i <= n; i++) { const p = probe.getPointAtLength(L * i / n); pts.push([p.x, p.y]); }
    return pts;
  }
  function fit() {
    const s = cv.parentElement, w = s.clientWidth, h = s.clientHeight; if (!w || !h) return;
    size = Math.floor(Math.max(120, Math.min(w - 4, h - 8, 900)));
    const r = Math.min(devicePixelRatio || 1, 2); cv.width = size * r; cv.height = size * r; cv.style.width = cv.style.height = size + 'px';
    cx.setTransform(r * size / 100, 0, 0, r * size / 100, 0, 0); draw();
  }
  function load(i) {
    idx = (i + D.items.length) % D.items.length; const it = D.items[idx]; W = it.w || 11;
    touched = false; strokes = it.s.map(d => { const pts = sample(d); return { d, pts, dot: pts.length < 6 }; }); cur = 0; prog = 0; ink = []; stopDemo();
    $('#next2').hidden = true; $('#now').innerHTML = glyph(it);
    document.querySelectorAll('#pick .ltr button').forEach((b, k) => { b.classList.toggle('on', k === idx); b.setAttribute('aria-pressed', k === idx); });
    say(it.say || it.n, false); hint(it.n); draw();
    cv.classList.remove('in'); void cv.offsetWidth; cv.classList.add('in');
    clearTimeout(load.t); if ((SET.demo || SET.level === 'easy') && !calm) load.t = setTimeout(() => show(true), 650);
  }
  function guides() {                       // writing lines, like a notebook
    cx.lineWidth = .35; cx.setLineDash([]);
    const g = D.items[idx].lines || D.lines || []; g.forEach(([y, dash]) => { cx.strokeStyle = dash ? TH().mid : TH().line; cx.setLineDash(dash ? [1.5, 1.5] : []); cx.beginPath(); cx.moveTo(2, y); cx.lineTo(98, y); cx.stroke(); });
    cx.setLineDash([]);
  }
  function path(d) { return new Path2D(d); }
  let W = 11;                                 // how wide the road is (of 100); letters with small loops have a narrower one
  function line(p, a, b, col, w) { cx.strokeStyle = col; cx.lineWidth = w; cx.beginPath(); cx.moveTo(p[a][0], p[a][1]); for (let i = a + 1; i <= b; i++) cx.lineTo(p[i][0], p[i][1]); cx.stroke(); }
  function rainbow(p, a, b, k, w) { cx.lineWidth = w; for (let i = Math.max(1, a + 1); i <= b; i++) { cx.strokeStyle = colour(k, i, p.length); cx.beginPath(); cx.moveTo(p[i - 1][0], p[i - 1][1]); cx.lineTo(p[i][0], p[i][1]); cx.stroke(); } }
  function fill(k, upto) { const p = strokes[k].pts; if (upto < 1) return; if (SET.ink === 'rainbow') rainbow(p, 0, upto, k, W); else line(p, 0, upto, colour(k), W); }
  function heroFace(x, y, r) {             // Hero Palaka riding at the tip: a little slate with a face
    cx.save(); cx.translate(x, y); cx.fillStyle = '#A0672F'; cx.beginPath(); cx.roundRect(-r, -r * .78, 2 * r, 1.56 * r, r * .3); cx.fill();
    cx.fillStyle = '#22362E'; cx.beginPath(); cx.roundRect(-r * .78, -r * .56, 1.56 * r, 1.12 * r, r * .18); cx.fill();
    cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(-r * .3, -r * .12, r * .16, 0, 7); cx.arc(r * .3, -r * .12, r * .16, 0, 7); cx.fill();
    cx.strokeStyle = '#fff'; cx.lineWidth = r * .1; cx.beginPath(); cx.arc(0, r * .05, r * .32, .3, Math.PI - .3); cx.stroke(); cx.restore(); }
  function star(x, y, r, col) { cx.save(); cx.translate(x, y); cx.fillStyle = col; cx.beginPath();
    for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * .45 : r; cx.lineTo(Math.cos(a) * q, Math.sin(a) * q); } cx.closePath(); cx.fill(); cx.restore(); }
  let LOOK = 'road'; try { LOOK = localStorage.getItem('hp-look') || 'road'; } catch (_) {}      // road · dots (only dots to follow) · write (nothing to follow: from memory)
  function dots(p, c) { cx.fillStyle = c; for (let i = 0; i < p.length; i += 4) { cx.beginPath(); cx.arc(p[i][0], p[i][1], 1.25, 0, 7); cx.fill(); } }
  function draw() {
    cx.clearRect(0, 0, 100, 100); if (SET.board === 'slate') { cx.fillStyle = TH().bg; cx.fillRect(0, 0, 100, 100); } guides();
    cx.lineCap = cx.lineJoin = 'round'; cx.setLineDash([]);
    const slate = SET.board === 'slate', road = slate ? 'rgba(255,255,255,.16)' : 'rgba(79,163,217,.16)', roadNow = slate ? 'rgba(255,255,255,.28)' : 'rgba(79,163,217,.28)';
    strokes.forEach((s, k) => {             // every line is a wide road; the one to do now a little stronger; done ones in colour
      if (s.dot) { const [x, y] = s.pts[0]; cx.fillStyle = k < cur ? colour(k) : (k === cur ? roadNow : road); cx.beginPath(); cx.arc(x, y, W / 2, 0, 7); cx.fill(); return; }
      if (k < cur) fill(k, s.pts.length - 1); else if (LOOK === 'dots') dots(s.pts, k === cur ? (slate ? 'rgba(255,255,255,.8)' : 'rgba(42,120,171,.8)') : (slate ? 'rgba(255,255,255,.4)' : 'rgba(42,120,171,.4)')); else if (LOOK === 'road') line(s.pts, 0, s.pts.length - 1, k === cur ? roadNow : road, W);
    });
    if (cur < strokes.length) fill(cur, prog);
    if (SET.arrows && LOOK === 'road') strokes.forEach((s, k) => { if (k < cur || s.dot) return; const p = s.pts, step = 8;   // arrows inside the road
      for (let i = Math.max(step, k === cur ? prog + 4 : step); i < p.length - 3; i += step) {
        let back = false; for (let j = 0; j < i - 6; j += 2) if (Math.hypot(p[j][0] - p[i][0], p[j][1] - p[i][1]) < 2.5) { back = true; break; }   // going back over the same road: one set of arrows is enough
        if (back) continue; const a = Math.atan2(p[i + 2][1] - p[i][1], p[i + 2][0] - p[i][0]);
        cx.save(); cx.translate(p[i][0], p[i][1]); cx.rotate(a); cx.strokeStyle = k === cur ? (slate ? 'rgba(255,224,102,.95)' : '#fff') : (slate ? 'rgba(255,255,255,.35)' : 'rgba(255,255,255,.8)');
        cx.lineWidth = 1.3; cx.beginPath(); cx.moveTo(-1.6, -2.2); cx.lineTo(1, 0); cx.lineTo(-1.6, 2.2); cx.stroke(); cx.restore(); } });
    if (cur < strokes.length) {             // ⭐ where this line ends, Hero where to go next (he rides along as the child traces)
      const s = strokes[cur], p = s.pts, e = p[p.length - 1];
      if (s.dot) { star(e[0], e[1], 4, '#FFC83D'); cx.fillStyle = slate ? '#fff' : '#22332D'; cx.font = '7px system-ui'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.fillText('👆', e[0] + 4.5, e[1] + 3); }
      else { if (LOOK !== 'write') star(e[0], e[1], 3.6, '#FFC83D'); const h = p[prog]; heroFace(h[0], h[1] - lift, Math.max(3.6, 4.6 * W / 11)); }
      if (strokes.length > 1) { cx.fillStyle = slate ? '#fff' : '#22332D'; cx.font = 'bold 3.2px system-ui'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; const st = p[0]; cx.fillText(cur + 1, st[0] - 6.5, st[1] - 5); }
    }
    if (demo && demo.p) {                    // the pen shows the way: the road fills in order, a finger at its tip
      for (let k = cur; k <= Math.min(demo.k, strokes.length - 1); k++) { const p = strokes[k].pts; line(p, 0, k < demo.k ? p.length - 1 : demo.i, 'rgba(255,170,40,.75)', W * .62); }
      cx.font = '9px system-ui'; cx.textAlign = 'left'; cx.textBaseline = 'top'; cx.fillText('☝️', demo.p[0] - 2.5, demo.p[1] - 1); }
    sparks.forEach(q => { cx.fillStyle = `rgba(255,200,61,${q.a})`; cx.beginPath(); cx.arc(q.x, q.y, q.r, 0, 7); cx.fill(); });
  }
  const tol = () => ({ easy: 13, normal: 10, hard: 7 }[SET.level] || 10) * (W + 4) / 15;
  function at(e) { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * 100 / r.width, (e.clientY - r.top) * 100 / r.height]; }
  function near(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]) < tol(); }
  function move(e) {
    if (!drawing || cur >= strokes.length) return; const p = at(e), pts = strokes[cur].pts;
    if (!ink.length) ink.push([]); ink[ink.length - 1].push(p);
    if (!calm) { sparks.push({ x: p[0] + Math.random() * 3 - 1.5, y: p[1] + Math.random() * 3 - 1.5, r: .6 + Math.random(), a: .9 }); if (!loop) tick(); }
    if (strokes[cur].dot && near(p, pts[0])) prog = pts.length - 1;
    for (let j = Math.min(pts.length - 1, prog + 8); j > prog; j--) if (near(p, pts[j])) { prog = j; break; }  // forward only: the right direction
    if (prog >= pts.length - 2) { cur++; prog = 0; ink = []; ding(); if (cur >= strokes.length) finish(); else hint('Line ' + (cur + 1)); }
    draw();
  }
  cv.addEventListener('pointerdown', e => {
    e.preventDefault(); cv.setPointerCapture(e.pointerId); stopDemo(); voiced = true; touched = true;
    if (cur >= strokes.length) return; drawing = true; ink.push([at(e)]);
    if (strokes[cur].dot && near(at(e), strokes[cur].pts[0])) { move(e); return; }
    if (prog === 0 && !near(at(e), strokes[cur].pts[0])) { hint('Start where Hero sits'); hop(); }
  });
  cv.addEventListener('pointermove', move);
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => cv.addEventListener(t, () => { drawing = false; }));
  function tick() { sparks.forEach(q => { q.a -= .06; q.y -= .25; }); sparks = sparks.filter(q => q.a > 0); draw(); loop = sparks.length ? requestAnimationFrame(tick) : 0; }
  function finish() {
    const g = got(); const fresh = !g.includes(idx); if (fresh) { g.push(idx); try { localStorage.setItem(PK, JSON.stringify(PROG)); } catch (_) {} } stars2();
    if (fresh && g.length === D.items.length) setTimeout(() => { $('#cstars').textContent = '⭐'.repeat(Math.min(D.items.length, 26)); window.HPOTHERS && window.HPOTHERS(); $('#lvdone').showModal(); window.HPSRAVANI('big'); }, 1600);
    const line = window.HPPRAISE ? window.HPPRAISE() : 'Well done!'; window.HPSRAVANI('yay', line); hint(line); if (window.HPSPEAK) { if (SET.voice) window.HPSPEAK(line, 'en-IN'); } else say(line, true);      // Sravani praises in English, in every language (owner, 22 Dec 2026)
    $('#next2').hidden = false; if (!calm) { stars(); confetti(); }
  }
  let hopT = 0; function hop() { if (calm || hopT) return; let k = 0; hopT = 1; (function f() { lift = Math.abs(Math.sin(k / 24 * Math.PI * 3)) * 5; draw(); if (++k <= 24) requestAnimationFrame(f); else { lift = hopT = 0; draw(); } })(); }      // Hero jumps: start here
  function stars() {
    const box = $('#burst'); box.innerHTML = '';
    for (let i = 0; i < 14; i++) { const s = document.createElement('span'); s.textContent = ['⭐', '🌟', '✨', '🎉'][i % 4];
      s.style.setProperty('--x', (Math.random() * 240 - 120) + 'px'); s.style.setProperty('--y', (-Math.random() * 220 - 40) + 'px'); s.style.animationDelay = (i * 0.03) + 's'; box.appendChild(s); }
  }
  let AC = null; const ac = () => (AC = window.HPAC());
  function tone(f, t, d, v, type) { const a = ac(), o = a.createOscillator(), g = a.createGain(); o.type = type || 'triangle'; o.frequency.value = f; o.connect(g); g.connect(a.destination);
    g.gain.setValueAtTime(v, a.currentTime + t); g.gain.exponentialRampToValueAtTime(.001, a.currentTime + t + d); o.start(a.currentTime + t); o.stop(a.currentTime + t + d + .02); }
  function confetti() {                     // a colourful blast over the slate
    const c = document.createElement('canvas'), box = $('.stage'), r = box.getBoundingClientRect(), px = Math.min(devicePixelRatio || 1, 2);
    c.className = 'boom'; c.width = r.width * px; c.height = r.height * px; box.appendChild(c); const g = c.getContext('2d'); g.scale(px, px);
    const cols = ['#E86A7A', '#4FA3D9', '#F0A030', '#4CAF6A', '#8E6CD9', '#FFC83D'], P = [];
    for (let i = 0; i < 90; i++) P.push({ x: r.width / 2, y: r.height * .55, vx: Math.random() * 12 - 6, vy: -Math.random() * 11 - 4, w: 5 + Math.random() * 6, h: 3 + Math.random() * 4, a: Math.random() * 6, va: Math.random() * .4 - .2, c: cols[i % 6] });
    let t = 0; (function f() { g.clearRect(0, 0, r.width, r.height); P.forEach(q => { q.x += q.vx; q.y += q.vy; q.vy += .35; q.vx *= .99; q.a += q.va;
      g.save(); g.translate(q.x, q.y); g.rotate(q.a); g.fillStyle = q.c; g.fillRect(-q.w / 2, -q.h / 2, q.w, q.h); g.restore(); });
      if (++t < 90) requestAnimationFrame(f); else c.remove(); })();
  }
  function ding() { if (!SET.sound) return; try { tone(880, 0, .2, .12); tone(1320, .08, .2, .08); } catch (_) {} }
  function say(t, force) { if (!SET.voice || (!voiced && !force)) return; if (window.HPSPEAK) { window.HPSPEAK(t, TE ? 'te-IN' : HI ? 'hi-IN' : 'en-IN'); return; } if (!('speechSynthesis' in window)) return; try { const te = (TE || HI) && speechSynthesis.getVoices(); if (te && te.length && !te.some(v => (TE ? /^te/i : /^hi/i).test(v.lang))) return;      // no Telugu voice on this device: better silent than wrong
    speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = TE ? 'te-IN' : HI ? 'hi-IN' : 'en-IN'; u.rate = .85; u.pitch = 1.15; speechSynthesis.speak(u); } catch (_) {} }
  function hint(t) { $('#hint').textContent = t; }
  function stopDemo() { if (demo && demo.t) cancelAnimationFrame(demo.t); if (demo) { demo = null; draw(); } }
  function show(auto) {                     // the way to write it: a pen draws each line in order, along the arrows
    if (cur >= strokes.length || (auto === true && touched)) return;
    stopDemo(); if (auto !== true) { voiced = true; say(D.items[idx].say || D.items[idx].n, true); }
    if (calm) return;
    const all = strokes.slice(cur); let k = 0, i = 0, wait = 0, odd = 0;
    const step = () => {
      if (wait > 0) { wait--; demo.t = requestAnimationFrame(step); return; }
      if (k >= all.length) { demo.t = 0; draw(); const d = demo; setTimeout(() => { if (demo !== d) return; demo = null; draw(); hop(); }, 500); return; }
      demo = Object.assign(demo || {}, { k: k + cur, i: i, p: all[k].pts[i] }); i += 1;
      if (i >= all[k].pts.length) { k++; i = 0; wait = 18; }
      if ((odd ^= 1) || wait) draw(); demo.t = requestAnimationFrame(step);      // drawn every second frame: half the work, the same pace
    };
    demo = {}; step();
  }
  $('#again').onclick = () => { voiced = true; load(idx); clearTimeout(load.t); setTimeout(() => show(true), 350); };
  $('#next').onclick = $('#next2').onclick = () => { voiced = true; load(idx + 1); };
  $('#prev').onclick = () => { voiced = true; load(idx - 1); };
  addEventListener('keydown', e => { if (document.querySelector('dialog[open]')) return; if (e.key === 'ArrowRight') load(idx + 1); if (e.key === 'ArrowLeft') load(idx - 1); });
  const cr = $('.crayons'); const COLS = ['rainbow', 'chalk', '#FF6B6B', '#FFA94D', '#FFD43B', '#51CF66', '#4DABF7', '#DA77F2'];
  function paint() {
    cr.innerHTML = `<button type="button" class="palk${SET.board === 'slate' ? ' on' : ''}" aria-pressed="${SET.board === 'slate'}" aria-label="Hero Palaka slate">` +
      `<svg viewBox="0 0 34 24"><rect x="1" y="1" width="32" height="22" rx="4" fill="#A0672F"/><rect x="4.5" y="4.5" width="25" height="15" rx="2" fill="#22362E"/><circle cx="13" cy="10" r="1.6" fill="#fff"/><circle cx="21" cy="10" r="1.6" fill="#fff"/><path d="M13 14q4 3 8 0" stroke="#fff" stroke-width="1.4" fill="none" stroke-linecap="round"/></svg></button>` +
      COLS.map(c => `<button type="button" data-c="${c}" aria-label="${c === 'rainbow' ? 'Rainbow' : c === 'chalk' ? 'Chalk' : 'Colour'}" style="--c:${c === 'rainbow' ? 'conic-gradient(red,orange,yellow,green,blue,violet,red)' : c === 'chalk' ? TH().chalk : c}"></button>`).join('');
    cr.querySelectorAll('[data-c]').forEach(b => { b.classList.toggle('on', b.dataset.c === SET.ink); b.onclick = () => { SET.ink = b.dataset.c; keep(); paint(); draw(); try { tone(660, 0, .12, .06); } catch (_) {}
      HPSHEET(null); }; });
    $('#ink i').style.background = SET.ink === 'rainbow' ? '' : SET.ink === 'chalk' ? TH().chalk : SET.ink;
    cr.querySelector('.palk').onclick = () => { SET.board = SET.board === 'slate' ? 'paper' : 'slate'; keep(); HPSHEET(null); };
  }
  document.addEventListener('hp-set', () => { board(); draw(); });
  function glyph(it) { return it.svg ? `<svg viewBox="-8 -8 116 116">${it.s.map(d => `<path d="${d}" fill="none" stroke="currentColor" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</svg>` : (it.c || it.n); }
  document.querySelectorAll('#pick [data-look]').forEach(b => { b.classList.toggle('on', b.dataset.look === LOOK); b.onclick = () => { LOOK = b.dataset.look; try { localStorage.setItem('hp-look', LOOK); } catch (_) {}
    document.querySelectorAll('#pick [data-look]').forEach(x => x.classList.toggle('on', x === b)); HPSHEET(null); draw(); }; });
  const pk = $('#pick .ltr'); pk.innerHTML = D.items.map(it => `<button type="button" aria-label="${it.n}">${glyph(it)}</button>`).join('');
  pk.querySelectorAll('button').forEach((b, k) => b.onclick = () => { voiced = true; HPSHEET(null); load(k); });
  const HPSHEET = window.HPSHEET; $('#open').onclick = () => HPSHEET('pick'); $('#ink').onclick = () => HPSHEET('inks');
  new ResizeObserver(fit).observe($('.stage')); board();
  // where to begin: the one in the address, else the first not yet written
  const want = parseInt(location.hash.slice(1), 10), first = D.items.findIndex((_, k) => !got().includes(k)); load(isNaN(want) ? Math.max(0, first) : want); fit(); stars2();
  if (location.hash === '#pick') { HPSHEET('pick'); history.replaceState(null, '', location.pathname); }
  if (/^(localhost|127\.)/.test(location.hostname)) window.hpTest = { strokes: () => strokes, cur: () => cur, idx: () => idx, size: () => size };      // only for our own checks
})();
