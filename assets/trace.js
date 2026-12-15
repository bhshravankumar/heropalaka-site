/* HERO Palaka – the tracing slate. Each item is a few strokes (SVG paths in a 100×100 box); the child follows them
   from the green dot, in order and in the right direction. No timers, no wrong-answer sounds – a stroke just waits. */
(function () {
  const D = window.TRACE, cv = document.getElementById('slate'), cx = cv.getContext('2d');
  const $ = s => document.querySelector(s);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const INK = ['#4FA3D9', '#E86A7A', '#4CAF6A', '#F0A030', '#8E6CD9'];
  const SET = window.HPSET || { demo: true, arrows: true, sound: true, voice: true, music: false, cheer: true, level: 'normal', ink: 'rainbow' };
  const keep = () => (window.HPKEEP ? window.HPKEEP() : 0);
  const face = m => { const f = $('.face'); if (f) f.className = 'face ' + (m || ''); };
  let sparks = [], loop = 0;
  const TH = () => SET.board === 'slate'
    ? { bg: '#22362E', line: 'rgba(255,255,255,.28)', mid: 'rgba(255,170,185,.45)', cur: 'rgba(255,255,255,.75)', later: 'rgba(255,255,255,.28)', arr: 'rgba(255,224,102,.95)', arr2: 'rgba(255,255,255,.3)', ink: 'rgba(255,255,255,.16)', chalk: '#FFFFFF' }
    : { bg: '#FFFFFF', line: '#B9D4E8', mid: '#E7B9C0', cur: '#7d8a84', later: '#cdd4d0', arr: 'rgba(76,175,106,.95)', arr2: 'rgba(150,160,155,.5)', ink: 'rgba(34,51,45,.16)', chalk: '#22332D' };
  const board = () => { const b = $('.sl'); b.classList.toggle('slate', SET.board === 'slate'); b.classList.toggle('paper', SET.board !== 'slate'); paint(); if (size) fit(); };
  const colour = (k, i, n) => SET.ink === 'chalk' ? TH().chalk : SET.ink !== 'rainbow' ? SET.ink : (n ? `hsl(${(k * 70 + i / n * 300) % 360},85%,55%)` : INK[k % 5]);
  const PK = 'hp-prog'; let PROG = {}; try { PROG = JSON.parse(localStorage.getItem(PK) || '{}'); } catch (_) {}
  const got = () => (PROG[D.key] = PROG[D.key] || []);
  function stars2() {                       // ⭐ on each finished one, the count, ✓ on finished levels
    const g = got(); document.querySelectorAll('.pick button').forEach((b, k) => b.classList.toggle('got', g.includes(k)));
    $('#pcount').textContent = '⭐ ' + g.length + ' / ' + D.items.length; $('#pbar i').style.width = (100 * g.length / D.items.length) + '%';
    document.querySelectorAll('.ttabs [data-lv]').forEach(a => { const n = (PROG[a.dataset.lv] || []).length; a.classList.toggle('lvok', n > 0 && a.dataset.lv in PROG && n >= (+a.dataset.n || 1e9)); });
  }
  let touched = false, idx = 0, strokes = [], cur = 0, prog = 0, ink = [], drawing = false, demo = null, size = 0, voiced = false;
  const svgNS = 'http://www.w3.org/2000/svg', probe = document.createElementNS(svgNS, 'path');
  const host = document.createElementNS(svgNS, 'svg'); host.style.cssText = 'position:absolute;width:0;height:0'; host.appendChild(probe); document.body.appendChild(host);

  function sample(d) {                      // points every ~1.5 units along the path
    probe.setAttribute('d', d); const L = probe.getTotalLength(), n = Math.max(2, Math.ceil(L / 1.5)), pts = [];
    for (let i = 0; i <= n; i++) { const p = probe.getPointAtLength(L * i / n); pts.push([p.x, p.y]); }
    return pts;
  }
  function fit() {
    const box = cv.parentElement.getBoundingClientRect();
    const top = cv.getBoundingClientRect().top + scrollY, below = document.fullscreenElement ? 120 : ($('.crayons').offsetHeight + $('.tools2').offsetHeight + $('.prog').offsetHeight + 40 + (($('.dock') || {}).offsetHeight || 0) + (SET.board === 'slate' ? 40 : 18));
    size = Math.floor(Math.max(220, Math.min(box.width - 16, innerHeight - (document.fullscreenElement ? 140 : top) - below, 720)));
    const r = devicePixelRatio || 1; cv.width = size * r; cv.height = size * r; cv.style.width = cv.style.height = size + 'px';
    cx.setTransform(r * size / 100, 0, 0, r * size / 100, 0, 0); draw();
  }
  function load(i) {
    idx = (i + D.items.length) % D.items.length; const it = D.items[idx];
    touched = false; strokes = it.s.map(d => { const pts = sample(d); return { d, pts, dot: pts.length < 6 }; }); cur = 0; prog = 0; ink = []; stopDemo();
    $('#tname').textContent = it.n; $('#done').classList.remove('on');
    document.querySelectorAll('.pick button').forEach((b, k) => b.classList.toggle('on', k === idx));
    const on = document.querySelector('.pick button.on'); if (on) on.scrollIntoView({ block: 'nearest', inline: 'center', behavior: calm ? 'auto' : 'smooth' });
    const tn = $('#tipn'), tt = $('#tipt'); if (tn) { tn.textContent = it.n + ':'; tt.textContent = it.tip || ''; }
    face(''); say(it.say || it.n, false); hint('Start at the green dot ' + (strokes.length > 1 ? '– 1, then 2…' : '') + ' 👆'); draw();
    cv.classList.remove('in'); void cv.offsetWidth; cv.classList.add('in');
    clearTimeout(load.t); if ((SET.demo || SET.level === 'easy') && !calm) load.t = setTimeout(() => show(true), 650);
  }
  function guides() {                       // writing lines, like a notebook
    cx.lineWidth = .35; cx.setLineDash([]);
    const g = D.lines || []; g.forEach(([y, dash]) => { cx.strokeStyle = dash ? TH().mid : TH().line; cx.setLineDash(dash ? [1.5, 1.5] : []); cx.beginPath(); cx.moveTo(2, y); cx.lineTo(98, y); cx.stroke(); });
    cx.setLineDash([]);
  }
  function path(d) { return new Path2D(d); }
  function draw() {
    cx.clearRect(0, 0, 100, 100); cx.fillStyle = TH().bg; cx.fillRect(0, 0, 100, 100); guides();
    cx.lineCap = cx.lineJoin = 'round';
    strokes.forEach((s, k) => {             // the dotted way to go; the current one darker
      if (s.dot) { const [x, y] = s.pts[0]; cx.setLineDash([]); cx.beginPath(); cx.arc(x, y, 2.6, 0, 7);
        if (k < cur) { cx.fillStyle = colour(k); cx.fill(); } else { cx.lineWidth = 1.2; cx.strokeStyle = k === cur ? TH().arr : TH().later; cx.stroke(); } return; }
      cx.setLineDash(k < cur ? [] : [0.1, 3.2]); cx.lineWidth = k < cur ? 6 : 4.2;
      if (k < cur && SET.ink === 'rainbow') { const p = s.pts; for (let i = 1; i < p.length; i++) { cx.strokeStyle = colour(k, i, p.length); cx.beginPath(); cx.moveTo(p[i - 1][0], p[i - 1][1]); cx.lineTo(p[i][0], p[i][1]); cx.stroke(); } return; }
      cx.strokeStyle = k < cur ? colour(k) : (k === cur ? (SET.ink === 'rainbow' ? 'hsl(' + (k * 70 + 200) % 360 + ',80%,60%)' : colour(k)) : TH().later); cx.stroke(path(s.d));
    });
    cx.setLineDash([]);
    if (SET.arrows) strokes.forEach((s, k) => { if (k < cur || s.dot) return; const p = s.pts, step = 14;   // little arrows along the way
      for (let i = step; i < p.length - 4; i += step) { const a = Math.atan2(p[i + 2][1] - p[i][1], p[i + 2][0] - p[i][0]);
        cx.save(); cx.translate(p[i][0], p[i][1]); cx.rotate(a); cx.strokeStyle = k === cur ? TH().arr : TH().arr2; cx.lineWidth = .9;
        cx.beginPath(); cx.moveTo(-1.3, -1.6); cx.lineTo(.9, 0); cx.lineTo(-1.3, 1.6); cx.stroke(); cx.restore(); } });
    if (cur < strokes.length) {             // what is traced so far on this stroke
      const p = strokes[cur].pts; cx.lineWidth = 6; for (let i = 1; i <= prog; i++) { cx.strokeStyle = colour(cur, i, p.length); cx.beginPath(); cx.moveTo(p[i - 1][0], p[i - 1][1]); cx.lineTo(p[i][0], p[i][1]); cx.stroke(); }
      if (strokes[cur].dot) { const [x, y] = p[0]; cx.fillStyle = '#4CAF6A'; cx.font = 'bold 3.4px system-ui'; cx.textAlign = 'left'; cx.textBaseline = 'middle'; cx.fillText((cur + 1) + ' tap', x + 4, y); }
      else { const [sx, sy] = p[0]; cx.fillStyle = '#4CAF6A'; cx.beginPath(); cx.arc(sx, sy, 3.4, 0, 7); cx.fill();
      cx.fillStyle = '#fff'; cx.font = 'bold 3.6px system-ui'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(cur + 1, sx, sy + .2);
      const q = p[Math.min(p.length - 1, 5)], a = Math.atan2(q[1] - sy, q[0] - sx);  // a little arrow: which way
      cx.save(); cx.translate(sx + Math.cos(a) * 6.5, sy + Math.sin(a) * 6.5); cx.rotate(a); cx.fillStyle = '#4CAF6A';
      cx.beginPath(); cx.moveTo(2, 0); cx.lineTo(-1.4, -1.8); cx.lineTo(-1.4, 1.8); cx.fill(); cx.restore(); }
    }
    if (demo && demo.p) {                    // the pen: lines already shown, the line being drawn, a finger at its tip
      cx.lineWidth = 5; cx.strokeStyle = 'rgba(255,170,40,.85)';
      for (let k = cur; k <= Math.min(demo.k, strokes.length - 1); k++) { const p = strokes[k].pts, end = k < demo.k ? p.length - 1 : demo.i; cx.beginPath(); cx.moveTo(p[0][0], p[0][1]); for (let i = 1; i <= end; i++) cx.lineTo(p[i][0], p[i][1]); cx.stroke(); }
      cx.font = '9px system-ui'; cx.textAlign = 'left'; cx.textBaseline = 'top'; cx.fillText('☝️', demo.p[0] - 2.5, demo.p[1] - 1); }
    sparks.forEach(q => { cx.fillStyle = `rgba(255,200,61,${q.a})`; cx.beginPath(); cx.arc(q.x, q.y, q.r, 0, 7); cx.fill(); });
    ink.forEach(seg => { if (seg.length < 2) return; cx.strokeStyle = TH().ink; cx.lineWidth = 3; cx.beginPath(); cx.moveTo(seg[0][0], seg[0][1]); seg.forEach(p => cx.lineTo(p[0], p[1])); cx.stroke(); });
  }
  const tol = () => ({ easy: 12, normal: 8.5, hard: 6 }[SET.level] || 8.5) + (document.fullscreenElement ? 1.5 : 0);
  function at(e) { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * 100 / r.width, (e.clientY - r.top) * 100 / r.height]; }
  function near(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]) < tol(); }
  function move(e) {
    if (!drawing || cur >= strokes.length) return; const p = at(e), pts = strokes[cur].pts;
    if (!ink.length) ink.push([]); ink[ink.length - 1].push(p);
    if (!calm) { sparks.push({ x: p[0] + Math.random() * 3 - 1.5, y: p[1] + Math.random() * 3 - 1.5, r: .6 + Math.random(), a: .9 }); if (!loop) tick(); }
    if (strokes[cur].dot && near(p, pts[0])) prog = pts.length - 1;
    for (let j = Math.min(pts.length - 1, prog + 8); j > prog; j--) if (near(p, pts[j])) { prog = j; break; }  // forward only: the right direction
    if (prog >= pts.length - 2) { cur++; prog = 0; ink = []; ding(); face('happy'); setTimeout(() => { if (cur < strokes.length) face(''); }, 700); if (cur >= strokes.length) finish(); else hint('Now number ' + (cur + 1) + ' ✨'); }
    draw();
  }
  cv.addEventListener('pointerdown', e => {
    e.preventDefault(); cv.setPointerCapture(e.pointerId); stopDemo(); voiced = true; touched = true;
    if (cur >= strokes.length) return; drawing = true; ink.push([at(e)]);
    if (strokes[cur].dot && near(at(e), strokes[cur].pts[0])) { move(e); return; }
    if (prog === 0 && !near(at(e), strokes[cur].pts[0])) hint('Start at the green dot 🟢');
  });
  cv.addEventListener('pointermove', move);
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => cv.addEventListener(t, () => { drawing = false; }));
  function tick() { sparks.forEach(q => { q.a -= .06; q.y -= .25; }); sparks = sparks.filter(q => q.a > 0); draw(); loop = sparks.length ? requestAnimationFrame(tick) : 0; }
  function finish() {
    const g = got(); const fresh = !g.includes(idx); if (fresh) { g.push(idx); try { localStorage.setItem(PK, JSON.stringify(PROG)); } catch (_) {} } stars2();
    if (fresh && g.length === D.items.length) setTimeout(() => { $('#cstars').textContent = '⭐'.repeat(Math.min(D.items.length, 26)); $('#lvdone').showModal(); }, 1600);
    face('happy big'); if (SET.cheer !== false) { const c = $('.friend'); if (c) { c.classList.remove('yay'); void c.offsetWidth; c.classList.add('yay'); clearTimeout(c.t); c.t = setTimeout(() => c.classList.remove('yay'), 2600); } }
    hint('Well done! ⭐'); say(['Well done!', 'Super!', 'Great job!', 'You did it!'][Math.floor(Math.random() * 4)], true);
    $('#done').classList.add('on'); if (!calm) { stars(); confetti(); const b = $('.sl'); b.classList.remove('win'); void b.offsetWidth; b.classList.add('win'); }
  }
  function stars() {
    const box = $('#burst'); box.innerHTML = '';
    for (let i = 0; i < 14; i++) { const s = document.createElement('span'); s.textContent = ['⭐', '🌟', '✨', '🎉'][i % 4];
      s.style.setProperty('--x', (Math.random() * 240 - 120) + 'px'); s.style.setProperty('--y', (-Math.random() * 220 - 40) + 'px'); s.style.animationDelay = (i * 0.03) + 's'; box.appendChild(s); }
  }
  let AC = null; const ac = () => (AC = AC || new (window.AudioContext || window.webkitAudioContext)());
  function tone(f, t, d, v, type) { const a = ac(), o = a.createOscillator(), g = a.createGain(); o.type = type || 'triangle'; o.frequency.value = f; o.connect(g); g.connect(a.destination);
    g.gain.setValueAtTime(v, a.currentTime + t); g.gain.exponentialRampToValueAtTime(.001, a.currentTime + t + d); o.start(a.currentTime + t); o.stop(a.currentTime + t + d + .02); }
  function confetti() {                     // a colourful blast over the slate
    const c = document.createElement('canvas'), box = $('.sl'), r = box.getBoundingClientRect(), px = devicePixelRatio || 1;
    c.className = 'boom'; c.width = r.width * px; c.height = r.height * px; box.appendChild(c); const g = c.getContext('2d'); g.scale(px, px);
    const cols = ['#E86A7A', '#4FA3D9', '#F0A030', '#4CAF6A', '#8E6CD9', '#FFC83D'], P = [];
    for (let i = 0; i < 90; i++) P.push({ x: r.width / 2, y: r.height * .55, vx: Math.random() * 12 - 6, vy: -Math.random() * 11 - 4, w: 5 + Math.random() * 6, h: 3 + Math.random() * 4, a: Math.random() * 6, va: Math.random() * .4 - .2, c: cols[i % 6] });
    let t = 0; (function f() { g.clearRect(0, 0, r.width, r.height); P.forEach(q => { q.x += q.vx; q.y += q.vy; q.vy += .35; q.vx *= .99; q.a += q.va;
      g.save(); g.translate(q.x, q.y); g.rotate(q.a); g.fillStyle = q.c; g.fillRect(-q.w / 2, -q.h / 2, q.w, q.h); g.restore(); });
      if (++t < 90) requestAnimationFrame(f); else c.remove(); })();
  }
  function ding() { if (!SET.sound) return; try { tone(880, 0, .2, .12); tone(1320, .08, .2, .08); } catch (_) {} }
  function say(t, force) { if (!SET.voice || !('speechSynthesis' in window) || (!voiced && !force)) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = 'en-IN'; u.rate = .85; u.pitch = 1.15; speechSynthesis.speak(u); } catch (_) {} }
  function hint(t) { clearTimeout(hint.t); hint.t = setTimeout(() => $('#hint').classList.add('gone'), 2600); $('#hint').classList.remove('gone'); $('#hint').textContent = t; const b = $('#hint'); b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop'); }
  function stopDemo() { if (demo && demo.t) cancelAnimationFrame(demo.t); if (demo) { demo = null; draw(); } }
  function show(auto) {                     // the way to write it: a pen draws each line in order, along the arrows
    if (cur >= strokes.length || (auto === true && touched)) return;
    stopDemo(); if (auto !== true) { voiced = true; say(D.items[idx].say || D.items[idx].n, true); }
    if (calm) { hint('Follow the arrows from the green dot'); return; }
    const all = strokes.slice(cur); let k = 0, i = 0, wait = 0; hint('Watch how to write it 👀'); face('wow');
    const step = () => {
      if (wait > 0) { wait--; demo.t = requestAnimationFrame(step); return; }
      if (k >= all.length) { demo.end = (demo.end || 0) + 1; if (demo.end > 30) { demo = null; draw(); face(''); hint('Your turn! Start at the green dot 👆'); return; } demo.t = requestAnimationFrame(step); draw(); return; }
      demo = Object.assign(demo || {}, { k: k + cur, i: i, p: all[k].pts[i] }); i += 1;
      if (i >= all[k].pts.length) { k++; i = 0; wait = 18; }
      draw(); demo.t = requestAnimationFrame(step);
    };
    demo = {}; step();
  }
  $('#show').onclick = () => show(false);
  $('#again').onclick = () => load(idx);
  $('#next').onclick = () => load(idx + 1);
  $('#prev').onclick = () => load(idx - 1);
  $('#next2').onclick = () => load(idx + 1);
  $('#pl').onclick = () => $('.pick').scrollBy({ left: -240, behavior: 'smooth' }); $('#pr').onclick = () => $('.pick').scrollBy({ left: 240, behavior: 'smooth' });
  addEventListener('keydown', e => { if (e.key === 'ArrowRight') load(idx + 1); if (e.key === 'ArrowLeft') load(idx - 1); });
  const cr = $('.crayons'); const COLS = ['rainbow', 'chalk', '#FF6B6B', '#FFA94D', '#FFD43B', '#51CF66', '#4DABF7', '#DA77F2'];
  function paint() {
    cr.innerHTML = `<button type="button" class="palk${SET.board === 'slate' ? ' on' : ''}" aria-pressed="${SET.board === 'slate'}" title="Hero Palaka slate">` +
      `<svg viewBox="0 0 34 24"><rect x="1" y="1" width="32" height="22" rx="4" fill="#A0672F"/><rect x="4.5" y="4.5" width="25" height="15" rx="2" fill="#22362E"/><circle cx="13" cy="10" r="1.6" fill="#fff"/><circle cx="21" cy="10" r="1.6" fill="#fff"/><path d="M13 14q4 3 8 0" stroke="#fff" stroke-width="1.4" fill="none" stroke-linecap="round"/></svg></button>` +
      COLS.map(c => `<button type="button" data-c="${c}" aria-label="${c === 'rainbow' ? 'Rainbow' : c === 'chalk' ? 'Chalk' : 'Colour'}" style="--c:${c === 'rainbow' ? 'conic-gradient(red,orange,yellow,green,blue,violet,red)' : c === 'chalk' ? TH().chalk : c}"></button>`).join('');
    cr.querySelectorAll('[data-c]').forEach(b => { b.classList.toggle('on', b.dataset.c === SET.ink); b.onclick = () => { SET.ink = b.dataset.c; keep(); paint(); draw(); try { tone(660, 0, .12, .06); } catch (_) {}
      const sl = $('.sl'); sl.style.setProperty('--tint', b.dataset.c === 'rainbow' ? '#FF6B6B' : b.dataset.c === 'chalk' ? TH().chalk : b.dataset.c); sl.classList.remove('tint'); void sl.offsetWidth; sl.classList.add('tint');
      const nb = cr.querySelector('[data-c="' + b.dataset.c + '"]'); if (nb) { nb.classList.add('boing'); } }; });
    cr.querySelector('.palk').onclick = () => { SET.board = SET.board === 'slate' ? 'paper' : 'slate'; keep(); };
  }
  document.addEventListener('hp-set', () => { board(); draw(); });
  $('#full').onclick = () => { const w = $('.trace'); if (!document.fullscreenElement) (w.requestFullscreen || w.webkitRequestFullscreen).call(w); else document.exitFullscreen(); };
  document.addEventListener('fullscreenchange', () => { $('.trace').classList.toggle('big', !!document.fullscreenElement); setTimeout(fit, 60); });
  $('#print').onclick = () => {             // a worksheet: this item, dotted, to trace on paper
    const it = D.items[idx], one = `<svg viewBox="0 0 100 100">${(D.lines || []).map(([y, d]) => `<line x1="2" x2="98" y1="${y}" y2="${y}" stroke="${d ? '#e7b9c0' : '#b9d4e8'}" stroke-width=".5" ${d ? 'stroke-dasharray="1.5 1.5"' : ''}/>`).join('')}${it.s.map(d => `<path d="${d}" fill="none" stroke="#888" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0.1 3.4"/>`).join('')}</svg>`;
    $('#sheet').innerHTML = `<h1>${it.n}</h1><p>Trace with a pencil. Start at the top. ⭐ HERO Palaka · heropalaka.com</p><div class="cells">${one.repeat(12)}</div>`;
    window.print();
  };
  const pk = $('.pick'); pk.innerHTML = D.items.map((it, k) => `<button type="button" aria-label="${it.n}">${it.svg ? `<svg viewBox="-8 -8 116 116">${it.s.map(d => `<path d="${d}" fill="none" stroke="currentColor" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</svg>` : (it.c || it.n)}</button>`).join('');
  pk.querySelectorAll('button').forEach((b, k) => b.onclick = () => { voiced = true; load(k); });
  addEventListener('resize', fit); board();
  document.querySelectorAll('#lvdone [data-x]').forEach(b => b.onclick = () => $('#lvdone').close());
  const want = parseInt(location.hash.slice(1), 10); load(isNaN(want) ? 0 : want); fit(); stars2();
})();
