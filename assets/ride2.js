/* HERO Palaka – Palaka Ride, the driving trial (owner, 25 Dec 2026). The road is seen from behind the car. ← → change the lane, a pedal goes fast,
   a brake, a horn. Palaka drives himself and Sravani rides with him (a child is never shown driving); the player tells Palaka what to do.
   Without any button the car rolls on slowly, so a two-year-old needs only the arrows. No crash, no game over, no timer: a wrong gate is a soft "boing".
   One canvas, drawn in fewer pixels by itself when the tablet is slow. */
(() => {
  'use strict';
  const D = window.RIDE, el = document.getElementById('r2'), $ = s => el.querySelector(s), SET = window.HPSET || {};
  const R = a => a[Math.floor(Math.random() * a.length)], clamp = (v, a, b) => Math.max(a, Math.min(b, v)), shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  let S = {}; try { S = JSON.parse(localStorage.getItem('hp-ride2') || '{}'); } catch (_) {}
  if (!S.lang) try { S.lang = JSON.parse(localStorage.getItem('hp-ride') || '{}').lang; } catch (_) {}
  S = Object.assign({ car: 'palaka', col: 0, stars: 0 }, S); const keep = () => { try { localStorage.setItem('hp-ride2', JSON.stringify(S)); } catch (_) {} };
  const L = () => D.langs.find(x => x.code === S.lang) || D.langs[0];
  const say = (...p) => { if (SET.voice === false || !window.HPSPEAK) return; window.HPSPEAK(p.map(x => Array.isArray(x) ? x : [x, 'en-IN'])); };
  const NUM = 'Zero One Two Three Four Five Six'.split(' ');
  const COLS = [['#C98445', '#8F5527'], ['#E8445A', '#A92638'], ['#2C8CEB', '#1B62AD'], ['#F7B51E', '#B87E0A']];
  const INK = '#2B1B12';

  // ── sounds, made on the phone ──
  const ac = () => window.HPAC(), on = () => SET.sound !== false;
  function tone(f, t0, d, type = 'square', v = .07, f2) { if (!on()) return; try { const a = ac(), o = a.createOscillator(), g = a.createGain(), t = a.currentTime + t0; o.type = type; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + d); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(g).connect(a.destination); o.start(t); o.stop(t + d + .02); } catch (_) {} }
  function noise(d, v, freq, type = 'lowpass') { if (!on()) return; try { const a = ac(), b = a.createBuffer(1, a.sampleRate * d, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < x.length; i++) x[i] = (Math.random() * 2 - 1) * (1 - i / x.length); const n = a.createBufferSource(), f = a.createBiquadFilter(), g = a.createGain(); n.buffer = b; f.type = type; f.frequency.value = freq; g.gain.value = v; n.connect(f).connect(g).connect(a.destination); n.start(); } catch (_) {} }
  const horn = () => S.car === 'auto' ? [0, .2].forEach(t => tone(233, t, .15, 'sawtooth', .09, 210)) : [0, .22].forEach(t => { tone(392, t, .16, 'square', .06); tone(494, t, .16, 'square', .05); });
  const boing = () => { tone(180, 0, .35, 'sine', .22, 520); tone(300, .12, .3, 'triangle', .08, 140); }, moo = () => tone(170, .1, .7, 'sawtooth', .07, 105), pop = () => { tone(660, 0, .08, 'triangle', .12); tone(990, .05, .12, 'triangle', .09); };
  let eng = null; function engine(sp) { if (!on() || sp === null) { if (eng) { try { eng.o.stop(); } catch (_) {} eng = null; } return; } try { const a = ac(); if (!eng) { const o = a.createOscillator(), f = a.createBiquadFilter(), g = a.createGain(); o.type = 'sawtooth'; f.type = 'lowpass'; f.frequency.value = 260; g.gain.value = .035; o.connect(f).connect(g).connect(a.destination); o.start(); eng = { o }; } eng.o.frequency.setTargetAtTime(48 + sp * 4.2, a.currentTime, .12); } catch (_) {} }

  // ── drawings: the cars from behind (a box 200 wide, the ground at y 0) ──
  function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
  function blob(c, x, y, rx, ry, col) { c.fillStyle = col; c.beginPath(); c.ellipse(x, y, rx, ry, 0, 0, 7); c.fill(); }
  function hair(c, y) {      // Sravani from behind: black hair, two bunches, jasmine and a pink flower
    const K = '#1E1413'; blob(c, -40, y + 24, 14, 22, K); blob(c, 40, y + 24, 14, 22, K); blob(c, 0, y + 6, 37, 38, K); c.strokeStyle = '#3B2A28'; c.lineWidth = 2.5; c.lineCap = 'round'; c.beginPath(); c.moveTo(0, y - 28); c.lineTo(0, y + 26); c.moveTo(-14, y - 22); c.quadraticCurveTo(-22, y, -18, y + 20); c.moveTo(14, y - 22); c.quadraticCurveTo(22, y, 18, y + 20); c.stroke();
    for (let i = 0; i < 9; i++) { const a = Math.PI * (.12 + i * .095); blob(c, Math.cos(a) * 31, y - 2 + Math.sin(a) * 20, 4.3, 4.3, '#FFFDF3'); } blob(c, -36, y + 4, 7, 7, '#E8445A'); blob(c, 36, y + 4, 7, 7, '#E8445A'); for (let i = 0; i < 5; i++) blob(c, 22 + Math.cos(i * 1.257) * 6, y - 20 + Math.sin(i * 1.257) * 6, 4.6, 4.6, '#FF8FC0'); blob(c, 22, y - 20, 4, 4, '#FFD23D'); }
  function face(c, y, k, mood, blink) { [-1, 1].forEach(s => { const x = s * 25 * k; if (blink) { c.strokeStyle = '#fff'; c.lineWidth = 4 * k; c.beginPath(); c.moveTo(x - 11 * k, y); c.lineTo(x + 11 * k, y); c.stroke(); } else { blob(c, x, y, 13 * k, 15.5 * k, '#fff'); blob(c, x + (mood === 'oops' ? 0 : 2 * k), y + (mood === 'oops' ? -5 : 2) * k, 7 * k, 7.5 * k, '#20120A'); blob(c, x + 4 * k, y - 2 * k, 2.5 * k, 2.5 * k, '#fff'); } blob(c, x * 1.62, y + 20 * k, 8 * k, 4.5 * k, 'rgba(255,143,168,.6)'); });
    c.strokeStyle = '#fff'; c.lineWidth = 5 * k; c.lineCap = 'round'; c.beginPath(); if (mood === 'oops') c.ellipse(0, y + 24 * k, 6 * k, 5 * k, 0, 0, 7); else { c.moveTo(-15 * k, y + 19 * k); c.quadraticCurveTo(0, y + (mood === 'happy' ? 42 : 32) * k, 15 * k, y + 19 * k); } c.stroke(); }
  function wheel(c, x, w, ph, hub) { c.fillStyle = '#232323'; rr(c, x - w / 2, -46, w, 48, 9); c.fill(); c.strokeStyle = '#4A4A4A'; c.lineWidth = 3; for (let i = 0; i < 4; i++) { const y = -46 + ((i * 12 + ph * 12) % 48); c.beginPath(); c.moveTo(x - w / 2 + 4, y); c.lineTo(x + w / 2 - 4, y); c.stroke(); } }
  const lamp = (c, x, y, br) => { if (br) blob(c, x, y, 17, 17, 'rgba(255,70,70,.45)'); blob(c, x, y, 9, 9, br ? '#FF5050' : '#B3261E'); c.strokeStyle = INK; c.lineWidth = 2.5; c.beginPath(); c.arc(x, y, 9, 0, 7); c.stroke(); };
  const CARS = {
    palaka(c, [a, b], o) { hair(c, -168); wheel(c, -74, 34, o.ph); wheel(c, 74, 34, o.ph); c.lineWidth = 4; c.strokeStyle = INK;
      c.fillStyle = b; rr(c, -96, -136, 192, 116, 26); c.fill(); c.fillStyle = a; rr(c, -96, -141, 192, 114, 26); c.fill(); rr(c, -96, -141, 192, 121, 26); c.stroke();
      c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 4; c.beginPath(); c.moveTo(-72, -133); c.lineTo(72, -133); c.stroke(); c.fillStyle = '#5A3314'; rr(c, -80, -126, 160, 84, 15); c.fill(); c.fillStyle = '#24403A'; rr(c, -75, -121, 150, 74, 12); c.fill(); face(c, -92, 1, o.mood, o.blink);
      c.fillStyle = '#5A3314'; rr(c, -46, -156, 92, 14, 7); c.fill(); ['#E8445A', '#F79A1E', '#FFD23D', '#2FB463', '#2C8CEB', '#8E44D9'].forEach((q, i) => blob(c, -36 + i * 14.5, -149, 6, 6, q)); lamp(c, -82, -33, o.br); lamp(c, 82, -33, o.br); c.fillStyle = '#FFFDF6'; rr(c, -30, -39, 60, 17, 4); c.fill(); c.strokeStyle = INK; c.lineWidth = 2; c.stroke(); c.fillStyle = INK; c.font = '900 13px system-ui'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('HERO', 0, -30); },
    auto(c, [a, b], o) { wheel(c, -66, 26, o.ph); wheel(c, 66, 26, o.ph); c.strokeStyle = INK; c.lineWidth = 4; c.fillStyle = '#2F2B38'; c.beginPath(); c.moveTo(-82, -84); c.lineTo(-70, -178); c.quadraticCurveTo(-66, -202, -40, -204); c.lineTo(40, -204); c.quadraticCurveTo(66, -202, 70, -178); c.lineTo(82, -84); c.closePath(); c.fill(); c.stroke();
      c.save(); rr(c, -52, -180, 104, 82, 16); c.fillStyle = '#CFEBFF'; c.fill(); c.clip(); hair(c, -128); c.restore(); rr(c, -52, -180, 104, 82, 16); c.stroke(); c.fillStyle = b; rr(c, -86, -96, 172, 78, 20); c.fill(); c.fillStyle = a; rr(c, -86, -99, 172, 72, 20); c.fill(); rr(c, -86, -99, 172, 81, 20); c.stroke(); c.fillStyle = '#FFD23D'; c.fillRect(-84, -95, 168, 7);
      c.fillStyle = '#24403A'; rr(c, -60, -85, 120, 51, 14); c.fill(); face(c, -66, .7, o.mood, o.blink); lamp(c, -72, -42, o.br); lamp(c, 72, -42, o.br); }
  };
  function car(c, x, y, w, o) { c.save(); c.translate(x, y); c.scale(w / 200, w / 200); if (o.air !== undefined) { c.save(); c.translate(0, 0); blob(c, 0, 0, 96 * (1 - Math.min(.4, o.air / 300)), 13, 'rgba(0,0,0,.25)'); c.restore(); c.translate(0, -o.air); } c.rotate(o.tilt || 0); c.scale(1, o.sq || 1); CARS[o.car || S.car](c, COLS[o.col === undefined ? S.col : o.col], o); c.restore(); }
  // pictures and letters are drawn once and then only copied
  const PIC = {}; function pic(e) { if (PIC[e]) return PIC[e]; const k = document.createElement('canvas'); k.width = k.height = 160; const c = k.getContext('2d'); c.font = '124px system-ui,"Apple Color Emoji","Noto Color Emoji",sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(e, 80, 90); return PIC[e] = k; }
  function balloon(t, col, te) { const key = 'b' + t + col; if (PIC[key]) return PIC[key]; const k = document.createElement('canvas'); k.width = 200; k.height = 250; const c = k.getContext('2d'); blob(c, 100, 108, 88, 100, col); c.save(); c.clip(); c.restore(); c.strokeStyle = INK; c.lineWidth = 6; c.beginPath(); c.ellipse(100, 108, 88, 100, 0, 0, 7); c.stroke(); c.fillStyle = col; c.beginPath(); c.moveTo(88, 226); c.lineTo(112, 226); c.lineTo(100, 207); c.closePath(); c.fill(); c.stroke(); c.strokeStyle = 'rgba(255,255,255,.75)'; c.lineWidth = 11; c.lineCap = 'round'; c.beginPath(); c.arc(100, 108, 70, 3.5, 4.3); c.stroke();
    if (t) { c.font = '900 112px ' + (te ? 'Mandali,"Noto Sans Telugu",' : '') + 'Inter,system-ui,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineWidth = 14; c.lineJoin = 'round'; c.strokeStyle = 'rgba(40,20,20,.55)'; c.strokeText(t, 100, 114); c.fillStyle = '#fff'; c.fillText(t, 100, 114); } return PIC[key] = k; }

  // ── the garage: choose the car, its colour and the language ──
  function garage() {
    cancelAnimationFrame(raf); raf = 0; G = null; engine(null);
    el.innerHTML = `${X}<div class="garage"><canvas width="720" height="626"></canvas><div class="row cars">${Object.keys(CARS).map(k => `<button type="button" data-car="${k}" aria-label="${k}"><canvas width="168" height="146"></canvas></button>`).join('')}</div><div class="row">${COLS.map((q, i) => `<button type="button" data-col="${i}" style="--c:${q[0]}" aria-label="Colour ${i + 1}"></button>`).join('')}</div><div class="row">${D.langs.map(x => `<button type="button" data-l="${x.code}" lang="${x.tag}" class="${x.code === 'te' ? 'te' : ''}" aria-label="${x.en}">${x.first}</button>`).join('')}</div><button type="button" class="go" aria-label="Go"><svg viewBox="0 0 24 24" fill="#fff"><path d="M6 3l15 9-15 9z"/></svg></button></div>`;
    const big = $('.garage>canvas'), c = big.getContext('2d'); let hop = 0;
    const show = () => { c.clearRect(0, 0, 720, 626); car(c, 360, 590, 510, { ph: 0, mood: hop ? 'happy' : '', air: hop }); el.querySelectorAll('[data-car]').forEach(b => { b.classList.toggle('on', b.dataset.car === S.car); const q = b.firstChild.getContext('2d'); q.clearRect(0, 0, 168, 146); car(q, 84, 138, 122, { ph: 0, car: b.dataset.car, air: 0 }); }); el.querySelectorAll('[data-col]').forEach(b => b.classList.toggle('on', +b.dataset.col === S.col)); el.querySelectorAll('[data-l]').forEach(b => b.classList.toggle('on', b.dataset.l === L().code)); };
    const jump = () => { let k = 0; (function f() { hop = Math.sin(++k / 14 * Math.PI) * 26; if (k >= 14) hop = 0; if (!big.isConnected) return; show(); if (k < 14) requestAnimationFrame(f); })(); };
    show(); el.onclick = e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.car) { S.car = b.dataset.car; horn(); } else if (b.dataset.col) { S.col = +b.dataset.col; pop(); } else if (b.dataset.l) { S.lang = b.dataset.l; say(L().en); } else if (b.classList.contains('go')) { keep(); el.onclick = null; ride(); return; } else return; keep(); jump(); };
  }
  const X = '<a class="x" href="/" aria-label="Home – all games"><svg viewBox="0 0 40 40"><rect x="3" y="5" width="34" height="30" rx="6" fill="#B0713A"/><rect x="7" y="9" width="26" height="22" rx="3" fill="#22362E"/><path d="M12 22l8-7 8 7M14.5 20.5V27h11v-6.5" fill="none" stroke="#FFD84D" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>';

  // ── the road of one level: about a minute ──
  function course() {
    const o = [], star = (z, x, n = 3, h = 0) => { for (let i = 0; i < n; i++) o.push({ t: 'star', z: z + i * 4, x, h }); };
    const set = L().letters.slice(0, 6), letters = z => { const three = shuf(set).slice(0, 3), c = R(three); return { t: 'gate', z, opts: three, ok: three.indexOf(c), q: `<small>🔊</small><b class="${L().code === 'te' ? 'te' : ''}">${c}</b>`, v: [['Find', 'en-IN'], [c, L().voice]] }; };
    star(20, 0); star(36, -1); star(52, 1); o.push(letters(86));
    o.push({ t: 'puddle', z: 106, x: 0 }); star(114, 1); o.push({ t: 'herd', z: 144 });
    o.push({ t: 'ramp', z: 172, x: 0 }); star(179, 0, 3, 1); star(196, -1); o.push(letters(228));
    const n = 2 + Math.floor(Math.random() * 3), ns = shuf([n, ...shuf([1, 2, 3, 4, 5].filter(x => x !== n)).slice(0, 2)]); o.push({ t: 'light', z: 268, n });
    o.push({ t: 'gate', z: 312, opts: ns.map(String), ok: ns.indexOf(n), q: '<small>🔊</small>🦆 ?', v: [['How many?', 'en-IN']] });
    o.push({ t: 'puddle', z: 328, x: 1 }); star(336, 0, 4); o.push({ t: 'ramp', z: 362, x: 0, fast: 1 }); star(369, 0, 4, 1);
    const cs = shuf(D.colours.filter(x => /Red|Blue|Green|Yellow|Pink|Orange/.test(x[0]))).slice(0, 3), ok = Math.floor(Math.random() * 3); o.push({ t: 'gate', z: 424, opts: cs.map(() => ''), cols: cs.map(x => x[1]), ok, q: `<small>🔊</small><i class="dot" style="background:${cs[ok][1]}"></i>`, v: [['Find', 'en-IN'], [cs[ok][0], 'en-IN']] });
    star(436, 0, 4); o.push({ t: 'finish', z: 466 });
    const side = ['🌳', '🏡', '🌾', '🌴', '🌻', '🌳', '🌲', '🛖'];
    for (let z = 4; z < 560; z += 9) [-1, 1].forEach(s => o.push({ t: 'side', z: z + Math.random() * 5, x: s * (2.4 + Math.random() * 1.7), e: R(side), k: .9 + Math.random() * .6 }));
    return o.sort((a, b) => a.z - b.z);
  }

  let G = null, raf = 0, cv, c, W, H, q = Math.min(devicePixelRatio || 1, 1.5), back;
  const BTN = (cls, d, label) => `<button type="button" class="${cls}" data-k="${cls.split(' ').pop()}" aria-label="${label}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">${d}</svg></button>`;
  function ride() {
    el.innerHTML = `<canvas></canvas>${X}<button type="button" class="q" hidden></button><div class="got">⭐ <span>0</span></div><div class="road1"><i></i></div>
      <div class="ctl l">${BTN('ar left', '<path d="M19 12H5M11 5l-7 7 7 7"/>', 'Left')}${BTN('ar right', '<path d="M5 12h14M13 5l7 7-7 7"/>', 'Right')}</div>
      <div class="ctl r">${BTN('hrn', '<path d="M3 10h4l8-5v14l-8-5H3zM19 8q3 4 0 8"/>', 'Horn')}${BTN('brk', '<path d="M8 6v12M16 6v12"/>', 'Brake')}${BTN('gas', '<path d="M6 13l6-6 6 6M6 19l6-6 6 6"/>', 'Fast')}</div>`;
    cv = $('canvas'); c = cv.getContext('2d', { alpha: false });
    G = { o: course(), pos: 0, x: 0, lane: 0, v: 0, y: 0, vy: 0, t: 0, got: 0, bits: [], k: {}, mood: '', moodT: 0, blink: 0, hint: '', used: {}, back: null, end: 0, slow: 0, fr: [] };
    size(); bind(); horn(); say('Let\'s ride!'); last = 0; cancelAnimationFrame(raf); raf = requestAnimationFrame(step);
    if (/^(localhost|127\.)/.test(location.hostname)) window.R2 = G;
  }
  function size() { if (!G) return; W = el.clientWidth; H = el.clientHeight; cv.width = W * q; cv.height = H * q; const up = W < 700 && H > W; G.hy = H * (up ? .34 : .36); G.gy = H * (up ? .735 : .88); G.lw = Math.min(W * (up ? .285 : .2), H * .36);
    back = document.createElement('canvas'); const bw = Math.ceil(W * 1.3), bh = Math.ceil(G.hy + 4); back.width = bw * q; back.height = bh * q; const b = back.getContext('2d'); b.scale(q, q); const g = b.createLinearGradient(0, 0, 0, bh); g.addColorStop(0, '#7CC6FF'); g.addColorStop(1, '#DDF3FF'); b.fillStyle = g; b.fillRect(0, 0, bw, bh); blob(b, bw * .73, bh * .42, bh * .13, bh * .13, '#FFE27A');
    b.globalAlpha = .9; [[.2, .3, 1], [.5, .2, .8], [.88, .56, .7]].forEach(([x, y, s]) => { const r = bh * .075 * s; blob(b, bw * x, bh * y, r * 1.5, r, '#fff'); blob(b, bw * x + r * 1.4, bh * y + r * .3, r * 1.2, r * .8, '#fff'); blob(b, bw * x - r * 1.4, bh * y + r * .35, r * 1.1, r * .7, '#fff'); }); b.globalAlpha = 1;
    for (let i = 0; i < 7; i++) blob(b, bw * (i * .17 + .02), bh * 1.08, bw * .13, bh * (.3 + (i * 37 % 5) * .03), i % 2 ? '#8CCB79' : '#7ABF6C'); }
  addEventListener('resize', () => size());

  // ── the controls: buttons, a finger on the road, or the keyboard ──
  const lane = d => { if (!G || G.back || G.end) return; G.lane = clamp(G.lane + d, -1, 1); G.used.ar = (G.used.ar || 0) + 1; tone(300 + d * 40, 0, .06, 'triangle', .05); };
  function press(k) { if (!G) return; if (k === 'left') lane(-1); else if (k === 'right') lane(1); else if (k === 'hrn') { horn(); G.honk = 1; G.used.hrn = 1; } else { if (!G.k[k] && k === 'gas') noise(.35, .1, 700, 'bandpass'); if (!G.k[k] && k === 'brk' && G.v > 3) noise(.25, .06, 2600, 'highpass'); G.k[k] = 1; G.used[k] = 1; } }
  function bind() {
    el.querySelectorAll('.ctl button').forEach(b => { const k = b.dataset.k, off = () => { b.classList.remove('dn'); if (G) G.k[k] = 0; };
      b.onpointerdown = e => { e.preventDefault(); try { b.setPointerCapture(e.pointerId); } catch (_) {} b.classList.add('dn'); press(k); }; b.onpointerup = b.onpointercancel = b.onlostpointercapture = off; });
    const aim = e => { if (!G || G.back || G.end) return; const l = clamp(Math.round((e.clientX - W / 2) / G.lw), -1, 1); if (l !== G.lane) { G.lane = l; G.used.ar = (G.used.ar || 0) + 1; } }; let dn = false;
    cv.onpointerdown = e => { dn = true; aim(e); }; cv.onpointermove = e => { if (dn) aim(e); }; cv.onpointerup = cv.onpointercancel = () => { dn = false; };
    $('.q').onclick = () => { if (G.gate) say(...G.gate.v); };
  }
  el.addEventListener('contextmenu', e => e.preventDefault());
  const KEYS = { ArrowLeft: 'left', ArrowRight: 'right', ArrowUp: 'gas', ArrowDown: 'brk', ' ': 'hrn' };
  addEventListener('keydown', e => { const k = KEYS[e.key]; if (!k || !G || document.querySelector('dialog[open]')) return; e.preventDefault(); if (!e.repeat) press(k); }); addEventListener('keyup', e => { const k = KEYS[e.key]; if (k && G) G.k[k] = 0; });
  document.addEventListener('visibilitychange', () => { if (document.hidden) { engine(null); if (G) G.k = {}; } last = 0; }); addEventListener('pagehide', () => engine(null));

  // ── one step of the world ──
  let last = 0; const mood = (m, t = 1.2) => { G.mood = m; G.moodT = t; };
  const near = z => z - G.pos;
  function bits(x, y, n, cols, up = 7) { for (let i = 0; i < n; i++) G.bits.push({ x, y, vx: (Math.random() - .5) * 9, vy: -Math.random() * up - 2, c: R(cols), r: 3 + Math.random() * 5, a: 1 }); }
  const CONF = ['#E8445A', '#F79A1E', '#FFD23D', '#2FB463', '#2C8CEB', '#8E44D9'];
  function step(now) {
    raf = requestAnimationFrame(step); if (!G) return; const dt = last ? Math.min(.05, (now - last) / 1000) : .016;
    if (last && !document.hidden) { G.fr.push(now - last); if (G.fr.length >= 70) { const m = G.fr.slice().sort((a, b) => a - b)[45]; G.fr = []; if (m > 21 && q > .7) { q = Math.max(.7, q * .8); size(); } } } last = now;
    G.t += dt; G.moodT -= dt; if (G.moodT < 0) G.mood = ''; G.blink -= dt; if (G.blink < -3.5) G.blink = .14;
    let cap = G.k.brk ? 0 : G.k.gas ? 21 : 10, hint = '';
    if (G.back) {                                  // a wrong gate: a soft bounce back
      const b = G.back; b.t += dt / .8; const e = Math.min(1, b.t); G.pos = b.from - 30 * (1 - (1 - e) * (1 - e)); G.y = Math.sin(e * Math.PI) * .9; G.v = 0; if (e >= 1) { G.back = null; G.y = 0; G.vy = 0; if (G.gate) say(...G.gate.v); } }
    else {
      for (const o of G.o) { const d = near(o.z); if (d > 60) break; if (d < -4) continue;
        if (o.t === 'gate' && !o.done) { if (d < 48 && !o.asked) { o.asked = 1; G.gate = o; const el2 = $('.q'); el2.innerHTML = o.q; el2.hidden = false; el2.classList.remove('in'); void el2.offsetWidth; el2.classList.add('in'); say(...o.v); }
          if (d < 40) cap = Math.min(cap, 9); if (d < 34 && o.miss && G.lane !== o.ok - 1) hint = o.ok - 1 < G.lane ? 'left' : 'right';
          if (d <= 0) { const l = clamp(Math.round(G.x), -1, 1) + 1, sx = W / 2 + (l - 1) * G.lw; if (l === o.ok) { o.done = 1; G.gate = null; $('.q').hidden = true; pop(); bits(sx, G.gy - G.lw * 1.5, 34, CONF, 9); mood('happy', 1.8); G.got += 3; tally(); say(window.HPLINE ? window.HPLINE(o.miss ? 'good' : 'top') : 'Wow!'); } else { o.miss = (o.miss || 0) + 1; o.sh = 1; G.back = { from: o.z, t: 0 }; mood('oops'); boing(); say(window.HPLINE ? window.HPLINE('again') : 'Try again!'); break; } } }
        else if (o.t === 'herd' && !o.gone) { const s = d - 9; cap = Math.min(cap, s > 0 ? Math.sqrt(26 * s) : 0); if (s < 16) hint = 'hrn'; if (s < 14 && !o.said) { o.said = 1; moo(); say('Press the horn!'); } if (G.honk && d < 45) { o.gone = G.t; moo(); mood('happy'); say(window.HPLINE ? window.HPLINE('good') : 'Good!'); } }
        else if (o.t === 'light' && !o.green) { const s = d - 6; cap = Math.min(cap, s > 0 ? Math.sqrt(26 * s) : 0); if (d < 44 && !o.said) { o.said = 1; say('Red light! Stop!'); } if (d < 34 && G.v > 1.5) hint = 'brk';
          if (G.v < .3 && s < 18) { o.w = (o.w || 0) + dt; o.go = 1; const k = Math.floor(o.w / .95 - .4); if (k >= 0 && k < o.n && k !== o.c) { o.c = k; say(NUM[k + 1]); tone(900, 0, .05, 'square', .04, 600); } if (o.w > o.n * .95 + 2.2) { o.green = 1; mood('happy'); pop(); say('Green! Go!'); } } }
        else if (o.t === 'star' && !o.done && d < .8 && Math.abs(G.x - o.x) < .5 && (!o.h || G.y > .25)) { o.done = 1; G.got++; tally(); tone(700 + (G.got % 6) * 90, 0, .16, 'triangle', .1); bits(W / 2 + o.x * G.lw, G.gy - G.lw * .5, 6, ['#FFD23D', '#fff'], 5); }
        else if (o.t === 'puddle' && !o.done && d < .8) { o.done = 1; if (Math.abs(G.x - o.x) < .6 && G.y < .1) { noise(.5, .35, 1200); bits(W / 2 + o.x * G.lw, G.gy, 26, ['#8FD3FF', '#5DB7F2', '#fff'], 9); mood('happy'); } }
        else if (o.t === 'ramp' && !o.done && d < 1) { o.done = 1; if (Math.abs(G.x - o.x) < .6) { G.vy = 3.1 + G.v * .07; G.y = .02; tone(260, 0, .4, 'sine', .14, 760); mood('happy', 1.6); } }
        else if (o.t === 'ramp' && o.fast && !o.done && d < 40 && !G.used.gas) hint = 'gas';
        else if (o.t === 'finish' && d <= 0 && !G.end) finish();
        if (o.t === 'star' && !hint && (G.used.ar || 0) < 2 && !o.done && d > 2 && d < 22 && Math.abs(o.x - G.lane) > .5) hint = o.x < G.lane ? 'left' : 'right';
      }
      if (G.end) cap = 0; const a = cap > G.v ? 14 : G.k.brk ? 34 : 24; G.v += clamp(cap - G.v, -a * dt, a * dt); if (!G.back) G.pos += G.v * dt;
      if (G.y > 0 || G.vy > 0) { G.vy -= 7.2 * dt; G.y += G.vy * dt; if (G.y <= 0) { G.y = 0; G.vy = 0; G.sq = 1; noise(.12, .2, 300); } }
    }
    G.honk = 0; G.sq = Math.max(0, (G.sq || 0) - dt * 4); const dx = G.lane - G.x; G.x += dx * Math.min(1, dt * 8.5); G.tilt = dx * .1;
    if (hint !== G.hint) { G.hint = hint; el.querySelectorAll('.ctl button').forEach(b => b.classList.toggle('hint', b.dataset.k === hint)); }
    G.bits = G.bits.filter(b => { b.x += b.vx * dt * 60; b.y += b.vy * dt * 60; b.vy += .35 * dt * 60; b.a -= dt * .9; return b.a > 0; });
    if (!G.end) { G.et = (G.et || 0) - dt; if (G.et <= 0) { G.et = .15; engine(G.v); $('.road1 i').style.transform = `scaleX(${clamp(G.pos / 466, 0, 1)})`; } }
    draw();
  }
  const tally = () => { $('.got span').textContent = G.got; };
  function finish() { G.end = 1; engine(null); S.stars += G.got; keep(); mood('happy', 99); for (let i = 0; i < 4; i++) setTimeout(() => G && bits(W * (.2 + i * .2), H * .4, 30, CONF, 9), i * 260); if (window.HPCHEER) window.HPCHEER(); say('We made it!');
    setTimeout(() => { if (!G) return; el.insertAdjacentHTML('beforeend', `<div class="end"><b>⭐ ${G.got}</b><div><button type="button" class="gar" aria-label="Garage">🔧</button><button type="button" class="go" aria-label="Again"><svg viewBox="0 0 24 24" fill="#fff"><path d="M6 3l15 9-15 9z"/></svg></button></div></div>`); setTimeout(() => { if (G && G.end) { cancelAnimationFrame(raf); raf = 0; } }, 2500); $('.end .gar').onclick = garage; $('.end .go').onclick = ride; }, 1900); }

  // ── the picture ──
  const DD = 10; let bend = 0; const sc = z => DD / (DD + z), PY = s => G.hy + (G.gy - G.hy) * s, PX = (x, s) => W / 2 + (x - G.x * .3) * G.lw * s + G.x * .3 * G.lw * Math.min(1, s) * 1 + bend * (1 - Math.min(1, s)) * (1 - Math.min(1, s)) * W * .3;
  function strip(x1, x2, z1, z2, col) { const a = sc(z1), b = sc(z2); c.fillStyle = col; c.beginPath(); c.moveTo(PX(x1, a), PY(a)); c.lineTo(PX(x2, a), PY(a)); c.lineTo(PX(x2, b), PY(b)); c.lineTo(PX(x1, b), PY(b)); c.fill(); }
  function put(img, x, z, w, h, lift = 0) { const s = sc(z), pw = w * G.lw * s, ph = h * G.lw * s; c.drawImage(img, PX(x, s) - pw / 2, PY(s) - ph - lift * G.lw * s, pw, ph); }
  function draw() {
    c.setTransform(q, 0, 0, q, 0, 0); bend = Math.sin(G.pos * .014) * .9; c.drawImage(back, -W * .15 - bend * W * .1, 0, W * 1.3, G.hy + 4); c.fillStyle = '#8ACB6B'; c.fillRect(0, G.hy, W, H - G.hy);
    const Z0 = -4.8, LEN = 6, off = G.pos % (LEN * 2);
    for (let i = 13; i >= -1; i--) { const z = i * LEN - off + (i < 0 ? 0 : 0), a = Math.max(Z0, z), b = z + LEN; if (b <= Z0) continue; const odd = ((i % 2) + 2) % 2; if (odd) strip(-14, 14, a, b, '#7FC161'); strip(-1.72, 1.72, a, b, odd ? '#fff' : '#E8445A'); strip(-1.58, 1.58, a, b, odd ? '#666B77' : '#6B707C'); if (odd) { strip(-.53, -.47, a, Math.min(b, a + 3.5), '#fff'); strip(.47, .53, a, Math.min(b, a + 3.5), '#fff'); } }
    let drawn = false; for (let i = G.o.length - 1; i >= 0; i--) { const o = G.o[i], d = near(o.z); if (d > 78) continue; if (d < -3.6) break; if (!drawn && d <= 0) { me(); drawn = true; } thing(o, d); } if (!drawn) me();
    if (G.v > 14) { c.strokeStyle = 'rgba(255,255,255,.55)'; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); for (let i = 0; i < 12; i++) { const a = i * .524 + (G.t * 3 % .5), r = Math.max(W, H) * (.36 + (G.t * 1.7 + i * .37) % .3); c.moveTo(W / 2 + Math.cos(a) * r, G.hy + Math.sin(a) * r); c.lineTo(W / 2 + Math.cos(a) * (r + 60), G.hy + Math.sin(a) * (r + 60)); } c.stroke(); }
    G.bits.forEach(b => { c.globalAlpha = Math.min(1, b.a * 1.5); c.fillStyle = b.c; c.fillRect(b.x - b.r, b.y - b.r, b.r * 2, b.r * 1.5); }); c.globalAlpha = 1;
  }
  function me() { const w = G.lw * .82, bump = G.v > 1 && !G.y ? Math.sin(G.t * 26) * 1.2 : 0; car(c, PX(G.x, 1), G.gy + 6, w, { ph: G.pos * .9 % 4, mood: G.mood, blink: G.blink > 0, br: G.k.brk || (G.v < .5 && !G.end), tilt: G.tilt, air: G.y * G.lw / w * 200 + bump, sq: 1 - (G.sq || 0) * .12 }); }
  const BC = ['#E8445A', '#2C8CEB', '#F79A1E'];
  function thing(o, d) {
    const s = sc(d); if (o.t === 'side') { put(pic(o.e), o.x, d, 1.3 * o.k, 1.3 * o.k); return; }
    if (o.t === 'star') { if (!o.done) { const w = Math.abs(Math.cos(G.t * 3 + o.z)) * .3 + .24; put(pic('⭐'), o.x, d, .54 * (w + .46) / 1, .54, .16 + (o.h ? .75 : 0)); } return; }
    if (o.t === 'puddle') { c.fillStyle = '#5DB7F2'; c.beginPath(); c.ellipse(PX(o.x, s), PY(s), G.lw * .42 * s, G.lw * .1 * s, 0, 0, 7); c.fill(); blob(c, PX(o.x, s) - G.lw * .1 * s, PY(s) - G.lw * .025 * s, G.lw * .15 * s, G.lw * .025 * s, '#BFE6FF'); return; }
    if (o.t === 'ramp') { const b = sc(d + 2.6), x1 = PX(o.x - .4, s), x2 = PX(o.x + .4, s), y = PY(s), X1 = PX(o.x - .4, b), X2 = PX(o.x + .4, b), Y = PY(b) - G.lw * .26 * b; c.fillStyle = '#F7A51E'; c.beginPath(); c.moveTo(x1, y); c.lineTo(x2, y); c.lineTo(X2, Y); c.lineTo(X1, Y); c.fill(); c.strokeStyle = '#fff'; c.lineWidth = Math.max(1, G.lw * .05 * s); c.lineJoin = c.lineCap = 'round'; c.beginPath(); [.25, .6].forEach(k => { const yy = y + (Y - y) * k, m = (x1 + x2) / 2, hw = (x2 - x1) * .22; c.moveTo(m - hw, yy); c.lineTo(m, yy - G.lw * .07 * s); c.lineTo(m + hw, yy); }); c.stroke(); return; }
    if (o.t === 'gate') { if (o.sh) o.sh = Math.max(0, o.sh - .03); for (let i = 0; i < 3; i++) { if (o.done && i === o.ok) continue; const x = i - 1, big = o.miss > 1 && i === o.ok ? 1 + Math.sin(G.t * 6) * .07 : 1, sway = Math.sin(G.t * 2 + i * 2) * .03, bx = PX(x + sway, s), by = PY(s) - G.lw * .3 * s; c.strokeStyle = '#fff'; c.lineWidth = Math.max(1, 4 * s); c.beginPath(); c.moveTo(PX(x, s), PY(s)); c.lineTo(bx, by); c.stroke(); put(balloon(o.opts[i], o.cols ? o.cols[i] : BC[i], L().code === 'te'), x + sway, d, .95 * big, 1.19 * big, .26); } return; }
    if (o.t === 'herd') { ['🐄', '🐐', '🐓'].forEach((e, i) => { const k = o.gone ? (G.t - o.gone) * 2.4 : 0, x = i - 1 + (o.gone ? (i === 1 ? 1 : i - 1) * k : 0); if (k < 6) put(pic(e), x, d, i === 2 ? .55 : .85, i === 2 ? .55 : .85, o.gone ? Math.abs(Math.sin(G.t * 12)) * .12 : 0); }); return; }
    if (o.t === 'light') { for (let i = 0; i < 6; i++) strip(-1.5 + i * .52, -1.5 + i * .52 + .3, Math.max(-4.5, d), Math.max(-4.4, d + 2.6), '#fff'); if (o.go) for (let i = 0; i < o.n; i++) { const x = -2.6 + ((o.w || 0) - i * .95) * 1.9; if (x > -2.6 && x < 3.2 && (o.w - i * .95) > 0) put(pic('🦆'), x, d + 1.3, .5, .5, Math.abs(Math.sin(G.t * 9 + i)) * .06); else if (x >= 3.2) put(pic('🦆'), 3.2 + i * .4, d + 1.3, .5, .5); }
      const x = PX(1.95, s), y = PY(s), u = G.lw * s; c.fillStyle = '#4A4F5C'; c.fillRect(x - u * .05, y - u * 1.5, u * .1, u * 1.5); c.fillStyle = '#2B2F3A'; rr(c, x - u * .24, y - u * 2.2, u * .48, u * .92, u * .12); c.fill(); blob(c, x, y - u * 1.96, u * .17, u * .17, o.green ? '#5A2A2E' : '#FF4B4B'); blob(c, x, y - u * 1.52, u * .17, u * .17, o.green ? '#3BE07A' : '#1F4A30'); return; }
    if (o.t === 'finish') { const u = G.lw * s, y = PY(s), a = PX(-1.75, s), b = PX(1.75, s), n = 14, w = (b - a) / n; c.fillStyle = '#E8445A'; c.fillRect(a - u * .05, y - u * 1.9, u * .1, u * 1.9); c.fillRect(b - u * .05, y - u * 1.9, u * .1, u * 1.9); for (let i = 0; i < n; i++) for (let j = 0; j < 2; j++) { c.fillStyle = (i + j) % 2 ? '#222' : '#fff'; c.fillRect(a + i * w, y - u * (1.9 - j * .2), w + .5, u * .2 + .5); } }
  }
  if (document.fonts && document.fonts.load) document.fonts.load('40px Mandali', 'అ').catch(() => {});
  garage();
})();
