/* HERO Palaka – the tracing slate. Each item is a few strokes (SVG paths in a 100×100 box); the child follows them
   from the green dot, in order and in the right direction. No timers, no wrong-answer sounds – a stroke just waits. */
(function () {
  const D = window.TRACE, cv = document.getElementById('slate'), cx = cv.getContext('2d');
  const $ = s => document.querySelector(s);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const INK = ['#4FA3D9', '#E86A7A', '#4CAF6A', '#F0A030', '#8E6CD9'];
  const SET = Object.assign({ demo: true, arrows: true, sound: true, voice: true, level: 'normal' }, (() => { try { return JSON.parse(localStorage.getItem('hp-trace') || '{}'); } catch (_) { return {}; } })());
  const keep = () => { try { localStorage.setItem('hp-trace', JSON.stringify(SET)); } catch (_) {} };
  let sparks = [], loop = 0;
  let idx = 0, strokes = [], cur = 0, prog = 0, ink = [], drawing = false, demo = null, size = 0, voiced = false;
  const svgNS = 'http://www.w3.org/2000/svg', probe = document.createElementNS(svgNS, 'path');
  const host = document.createElementNS(svgNS, 'svg'); host.style.cssText = 'position:absolute;width:0;height:0'; host.appendChild(probe); document.body.appendChild(host);

  function sample(d) {                      // points every ~1.5 units along the path
    probe.setAttribute('d', d); const L = probe.getTotalLength(), n = Math.max(2, Math.ceil(L / 1.5)), pts = [];
    for (let i = 0; i <= n; i++) { const p = probe.getPointAtLength(L * i / n); pts.push([p.x, p.y]); }
    return pts;
  }
  function fit() {
    const box = cv.parentElement.getBoundingClientRect();
    size = Math.floor(Math.min(box.width, (document.fullscreenElement ? innerHeight - 150 : innerHeight * 0.62), 720));
    const r = devicePixelRatio || 1; cv.width = size * r; cv.height = size * r; cv.style.width = cv.style.height = size + 'px';
    cx.setTransform(r * size / 100, 0, 0, r * size / 100, 0, 0); draw();
  }
  function load(i) {
    idx = (i + D.items.length) % D.items.length; const it = D.items[idx];
    strokes = it.s.map(d => ({ d, pts: sample(d) })); cur = 0; prog = 0; ink = []; stopDemo();
    $('#tname').textContent = it.n; $('#done').classList.remove('on');
    document.querySelectorAll('.pick button').forEach((b, k) => b.classList.toggle('on', k === idx));
    const on = document.querySelector('.pick button.on'); if (on) on.scrollIntoView({ block: 'nearest', inline: 'center', behavior: calm ? 'auto' : 'smooth' });
    say(it.say || it.n, false); hint('Start at the green dot ' + (strokes.length > 1 ? '– 1, then 2…' : '') + ' 👆'); draw();
    cv.classList.remove('in'); void cv.offsetWidth; cv.classList.add('in');
    clearTimeout(load.t); if (SET.demo && !calm) load.t = setTimeout(show, 700);
  }
  function guides() {                       // writing lines, like a notebook
    cx.lineWidth = .35; cx.setLineDash([]);
    const g = D.lines || []; g.forEach(([y, dash]) => { cx.strokeStyle = dash ? '#E7B9C0' : '#B9D4E8'; cx.setLineDash(dash ? [1.5, 1.5] : []); cx.beginPath(); cx.moveTo(2, y); cx.lineTo(98, y); cx.stroke(); });
    cx.setLineDash([]);
  }
  function path(d) { return new Path2D(d); }
  function draw() {
    cx.clearRect(0, 0, 100, 100); guides();
    cx.lineCap = cx.lineJoin = 'round';
    strokes.forEach((s, k) => {             // the dotted way to go; the current one darker
      cx.setLineDash(k < cur ? [] : [0.1, 3.2]); cx.lineWidth = k < cur ? 6 : 4.2;
      cx.strokeStyle = k < cur ? INK[k % 5] : (k === cur ? '#7d8a84' : '#cdd4d0'); cx.stroke(path(s.d));
    });
    cx.setLineDash([]);
    if (SET.arrows) strokes.forEach((s, k) => { if (k < cur) return; const p = s.pts, step = 14;   // little arrows along the way
      for (let i = step; i < p.length - 4; i += step) { const a = Math.atan2(p[i + 2][1] - p[i][1], p[i + 2][0] - p[i][0]);
        cx.save(); cx.translate(p[i][0], p[i][1]); cx.rotate(a); cx.strokeStyle = k === cur ? 'rgba(76,175,106,.9)' : 'rgba(150,160,155,.5)'; cx.lineWidth = .9;
        cx.beginPath(); cx.moveTo(-1.3, -1.6); cx.lineTo(.9, 0); cx.lineTo(-1.3, 1.6); cx.stroke(); cx.restore(); } });
    if (cur < strokes.length) {             // what is traced so far on this stroke
      const p = strokes[cur].pts; if (prog > 0) { cx.strokeStyle = INK[cur % 5]; cx.lineWidth = 6; cx.beginPath(); cx.moveTo(p[0][0], p[0][1]); for (let i = 1; i <= prog; i++) cx.lineTo(p[i][0], p[i][1]); cx.stroke(); }
      const [sx, sy] = p[0]; cx.fillStyle = '#4CAF6A'; cx.beginPath(); cx.arc(sx, sy, 3.4, 0, 7); cx.fill();
      cx.fillStyle = '#fff'; cx.font = 'bold 3.6px system-ui'; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(cur + 1, sx, sy + .2);
      const q = p[Math.min(p.length - 1, 5)], a = Math.atan2(q[1] - sy, q[0] - sx);  // a little arrow: which way
      cx.save(); cx.translate(sx + Math.cos(a) * 6.5, sy + Math.sin(a) * 6.5); cx.rotate(a); cx.fillStyle = '#4CAF6A';
      cx.beginPath(); cx.moveTo(2, 0); cx.lineTo(-1.4, -1.8); cx.lineTo(-1.4, 1.8); cx.fill(); cx.restore();
    }
    if (demo) { cx.fillStyle = 'rgba(255,200,61,.9)'; cx.shadowColor = '#FFC83D'; cx.shadowBlur = 8; cx.beginPath(); cx.arc(demo[0], demo[1], 2.8, 0, 7); cx.fill(); cx.shadowBlur = 0; }
    sparks.forEach(q => { cx.fillStyle = `rgba(255,200,61,${q.a})`; cx.beginPath(); cx.arc(q.x, q.y, q.r, 0, 7); cx.fill(); });
    ink.forEach(seg => { if (seg.length < 2) return; cx.strokeStyle = 'rgba(34,51,45,.18)'; cx.lineWidth = 3; cx.beginPath(); cx.moveTo(seg[0][0], seg[0][1]); seg.forEach(p => cx.lineTo(p[0], p[1])); cx.stroke(); });
  }
  const tol = () => ({ easy: 12, normal: 8.5, hard: 6 }[SET.level] || 8.5) + (document.fullscreenElement ? 1.5 : 0);
  function at(e) { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * 100 / r.width, (e.clientY - r.top) * 100 / r.height]; }
  function near(a, b) { return Math.hypot(a[0] - b[0], a[1] - b[1]) < tol(); }
  function move(e) {
    if (!drawing || cur >= strokes.length) return; const p = at(e), pts = strokes[cur].pts;
    ink[ink.length - 1].push(p);
    if (!calm) { sparks.push({ x: p[0] + Math.random() * 3 - 1.5, y: p[1] + Math.random() * 3 - 1.5, r: .6 + Math.random(), a: .9 }); if (!loop) tick(); }
    for (let j = Math.min(pts.length - 1, prog + 8); j > prog; j--) if (near(p, pts[j])) { prog = j; break; }  // forward only: the right direction
    if (prog >= pts.length - 2) { cur++; prog = 0; ink = []; ding(); hop('hop'); if (cur >= strokes.length) finish(); else hint('Now number ' + (cur + 1) + ' ✨'); }
    draw();
  }
  cv.addEventListener('pointerdown', e => {
    e.preventDefault(); cv.setPointerCapture(e.pointerId); stopDemo(); voiced = true;
    if (cur >= strokes.length) return; drawing = true; ink.push([at(e)]);
    if (prog === 0 && !near(at(e), strokes[cur].pts[0])) hint('Start at the green dot 🟢');
    else if (prog === 0) prog = 0;
  });
  cv.addEventListener('pointermove', move);
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => cv.addEventListener(t, () => { drawing = false; }));
  function tick() { sparks.forEach(q => { q.a -= .06; q.y -= .25; }); sparks = sparks.filter(q => q.a > 0); draw(); loop = sparks.length ? requestAnimationFrame(tick) : 0; }
  function hop(c) { const h = $('.pal img'); h.classList.remove('hop', 'dance'); void h.offsetWidth; h.classList.add(c); }
  function finish() {
    hop('dance');
    hint('Well done! ⭐'); say(['Well done!', 'Super!', 'Great job!', 'You did it!'][Math.floor(Math.random() * 4)], true);
    $('#done').classList.add('on'); if (!calm) stars();
  }
  function stars() {
    const box = $('#burst'); box.innerHTML = '';
    for (let i = 0; i < 14; i++) { const s = document.createElement('span'); s.textContent = ['⭐', '🌟', '✨', '🎉'][i % 4];
      s.style.setProperty('--x', (Math.random() * 240 - 120) + 'px'); s.style.setProperty('--y', (-Math.random() * 220 - 40) + 'px'); s.style.animationDelay = (i * 0.03) + 's'; box.appendChild(s); }
  }
  function ding() { if (!SET.sound) return; try { const a = new (window.AudioContext || window.webkitAudioContext)(), o = a.createOscillator(), g = a.createGain();
    o.frequency.value = 880; o.connect(g); g.connect(a.destination); g.gain.setValueAtTime(.12, a.currentTime); g.gain.exponentialRampToValueAtTime(.001, a.currentTime + .25); o.start(); o.stop(a.currentTime + .26); } catch (_) {} }
  function say(t, force) { if (!SET.voice || !('speechSynthesis' in window) || (!voiced && !force)) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = 'en-IN'; u.rate = .85; u.pitch = 1.15; speechSynthesis.speak(u); } catch (_) {} }
  function hint(t) { $('#hint').textContent = t; const b = $('#hint'); b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop'); }
  function stopDemo() { if (demo && demo.t) cancelAnimationFrame(demo.t); demo = null; }
  function show() {                          // a glowing dot shows the way, stroke by stroke
    stopDemo(); voiced = true; say(D.items[idx].say || D.items[idx].n, true); const all = strokes.slice(cur).map(s => s.pts); let k = 0, i = 0;
    const step = () => { if (k >= all.length) { demo = null; draw(); return; } const p = all[k][i]; demo = [p[0], p[1]]; demo.t = requestAnimationFrame(step);
      i += 1; if (i >= all[k].length) { k++; i = 0; } draw(); };
    if (calm) { hint('Follow the dots from the green dot'); return; } step();
  }
  $('#show').onclick = show;
  $('#again').onclick = () => load(idx);
  $('#next').onclick = () => load(idx + 1);
  $('#prev').onclick = () => load(idx - 1);
  $('#next2').onclick = () => load(idx + 1);
  $('#sprev').onclick = () => load(idx - 1); $('#snext').onclick = () => load(idx + 1);
  $('#pl').onclick = () => $('.pick').scrollBy({ left: -240, behavior: 'smooth' }); $('#pr').onclick = () => $('.pick').scrollBy({ left: 240, behavior: 'smooth' });
  addEventListener('keydown', e => { if (e.key === 'ArrowRight') load(idx + 1); if (e.key === 'ArrowLeft') load(idx - 1); });
  // ⚙ grown-ups' settings, behind a small sum
  const sd = $('#tset'); $('#gear').onclick = () => { const x = 3 + Math.floor(Math.random() * 7), y = 4 + Math.floor(Math.random() * 6);
    sd.dataset.v = x + y; $('#sq').textContent = x + ' + ' + y + ' = ?'; $('#sa').value = ''; $('#sgate').hidden = false; $('#sbody').hidden = true; sd.showModal(); $('#sa').focus(); };
  const opened = () => { if (+$('#sa').value !== +sd.dataset.v) { $('#sa').value = ''; $('#sa').placeholder = 'Try again'; return; }
    $('#sgate').hidden = true; $('#sbody').hidden = false;
    ['demo', 'arrows', 'sound', 'voice'].forEach(k => { const c = $('#o_' + k); c.checked = !!SET[k]; c.onchange = () => { SET[k] = c.checked; keep(); draw(); }; });
    document.querySelectorAll('[name=lvl]').forEach(r => { r.checked = r.value === SET.level; r.onchange = () => { SET.level = r.value; keep(); }; }); };
  $('#sok').onclick = opened; $('#sa').onkeydown = e => { if (e.key === 'Enter') opened(); };
  sd.querySelectorAll('[data-x]').forEach(b => b.onclick = () => sd.close());
  $('#full').onclick = () => { const w = $('.trace'); if (!document.fullscreenElement) (w.requestFullscreen || w.webkitRequestFullscreen).call(w); else document.exitFullscreen(); };
  document.addEventListener('fullscreenchange', () => { $('.trace').classList.toggle('big', !!document.fullscreenElement); setTimeout(fit, 60); });
  $('#print').onclick = () => {             // a worksheet: this item, dotted, to trace on paper
    const it = D.items[idx], one = `<svg viewBox="0 0 100 100">${(D.lines || []).map(([y, d]) => `<line x1="2" x2="98" y1="${y}" y2="${y}" stroke="${d ? '#e7b9c0' : '#b9d4e8'}" stroke-width=".5" ${d ? 'stroke-dasharray="1.5 1.5"' : ''}/>`).join('')}${it.s.map(d => `<path d="${d}" fill="none" stroke="#888" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="0.1 3.4"/>`).join('')}</svg>`;
    $('#sheet').innerHTML = `<h1>${it.n}</h1><p>Trace with a pencil. Start at the top. ⭐ HERO Palaka · heropalaka.com</p><div class="cells">${one.repeat(12)}</div>`;
    window.print();
  };
  const pk = $('.pick'); pk.innerHTML = D.items.map((it, k) => `<button type="button" aria-label="${it.n}">${it.c || it.n}</button>`).join('');
  pk.querySelectorAll('button').forEach((b, k) => b.onclick = () => { voiced = true; load(k); });
  addEventListener('resize', fit);
  const want = parseInt(location.hash.slice(1), 10); load(isNaN(want) ? 0 : want); fit();
})();
