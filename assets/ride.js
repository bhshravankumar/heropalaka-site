/* HERO Palaka – Palaka Ride (owner, 22 Dec 2026). Palaka is the car and Sravani drives. A level map like a board game: one idea per level,
   from counting to plus and minus, letters in every language. On the road an obstacle comes with a question; a right answer clears it
   with an animation and the car drives on. No timers, no game over, no text for the child – voice and pictures only.
   Progress stays on this device (localStorage hp-ride). */
(function () {
  const D = window.RIDE, $ = s => document.querySelector(s), st = $('#ride');
  const R = a => a[Math.floor(Math.random() * a.length)], shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const wait = ms => new Promise(r => setTimeout(r, ms)), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let S = {}; try { S = JSON.parse(localStorage.getItem('hp-ride') || '{}'); } catch (_) {}
  S.lv = S.lv || {}; S.learned = S.learned || {}; S.stickers = S.stickers || [];
  const keep = () => { try { localStorage.setItem('hp-ride', JSON.stringify(S)); } catch (_) {} };
  const L = () => D.langs.find(x => x.code === S.lang) || D.langs[0];
  const say = (...parts) => { if (window.HPSET && !window.HPSET.voice) return; window.HPSPEAK && window.HPSPEAK(parts.map(p => Array.isArray(p) ? p : [p, 'en-IN'])); };
  const sayL = (pre, letter) => say([pre, 'en-IN'], [letter, L().voice || null]);
  const SET = window.HPSET || {};

  // ── sounds made on the phone: the horn, a pop, a whoosh ──
  let AC = null; const ac = () => (AC = AC || new (window.AudioContext || window.webkitAudioContext)());
  function tone(f, t0, d, type = 'square', v = .08) { const a = ac(), o = a.createOscillator(), g = a.createGain(), t = a.currentTime + t0; o.type = type; o.frequency.value = f; g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(g).connect(a.destination); o.start(t); o.stop(t + d + .02); }
  const horn = () => { if (SET.sound === false) return; try { [0, .22].forEach(t => { tone(392, t, .16, 'square', .06); tone(494, t, .16, 'square', .05); }); } catch (_) {} };
  const pop = () => { if (SET.sound === false) return; try { tone(660, 0, .08, 'triangle', .12); tone(990, .05, .1, 'triangle', .08); } catch (_) {} };
  const chirp = () => { if (SET.sound === false) return; try { const a = ac(), o = a.createOscillator(), g = a.createGain(), t0 = a.currentTime; o.type = 'sine'; o.frequency.setValueAtTime(2400, t0); o.frequency.exponentialRampToValueAtTime(3600, t0 + .08); o.frequency.exponentialRampToValueAtTime(2600, t0 + .16); g.gain.setValueAtTime(.05, t0); g.gain.exponentialRampToValueAtTime(.001, t0 + .18); o.connect(g).connect(a.destination); o.start(t0); o.stop(t0 + .2); } catch (_) {} };
  const splash = () => { if (SET.sound === false) return; try { const a = ac(), n = a.createBufferSource(), b = a.createBuffer(1, a.sampleRate * .6, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < x.length; i++) x[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / x.length, 2) * .4; const f = a.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 1200; n.buffer = b; n.connect(f).connect(a.destination); n.start(); } catch (_) {} };
  const whoosh = () => { if (SET.sound === false) return; try { const a = ac(), n = a.createBufferSource(), b = a.createBuffer(1, a.sampleRate * .5, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < x.length; i++) x[i] = (Math.random() * 2 - 1) * Math.sin(Math.PI * i / x.length) * .25; const f = a.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = 900; n.buffer = b; n.connect(f).connect(a.destination); n.start(); } catch (_) {} };

  // ── the car: Palaka drives himself; Sravani rides with her seatbelt on (no steering wheel – YouTube/kids: a child is never shown driving) ──
  const CAR = `<div class="car" id="car"><i class="shd2"></i><img class="sv" src="/assets/img/sravani-ride.webp" alt=""><img class="sv shut" src="/assets/img/sravani-ride-blink.webp" alt=""><svg class="bd" viewBox="0 0 420 300" aria-hidden="true">
<defs><linearGradient id="rwd" x2="0" y2="1"><stop stop-color="#D08F4E"/><stop offset=".5" stop-color="#B0713A"/><stop offset="1" stop-color="#8F5527"/></linearGradient>
<linearGradient id="rst" x2=".6" y2="1"><stop stop-color="#34534A"/><stop offset="1" stop-color="#1B2E27"/></linearGradient></defs>
<g><rect x="20" y="120" width="380" height="140" rx="30" fill="#6E3F1B"/><rect x="20" y="114" width="380" height="140" rx="30" fill="url(#rwd)"/>
<path d="M44 120H376" stroke="#F3C992" stroke-width="3" stroke-linecap="round" opacity=".8"/><rect x="236" y="96" width="124" height="16" rx="8" fill="#5A3314"/><path d="M242 104H354" stroke="#E8D2AE" stroke-width="2"/>
<g class="bead"><circle cx="252" cy="104" r="7" fill="#E8445A"/><circle cx="268" cy="104" r="7" fill="#F79A1E"/><circle cx="284" cy="104" r="7" fill="#FFD23D"/><circle cx="313" cy="104" r="7" fill="#2FB463"/><circle cx="329" cy="104" r="7" fill="#2C8CEB"/><circle cx="345" cy="104" r="7" fill="#8E44D9"/></g>
<rect x="38" y="132" width="344" height="104" rx="16" fill="#5A3314"/><rect x="42" y="136" width="336" height="96" rx="14" fill="url(#rst)"/>
<g stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none" opacity=".5"><path d="M78 214L98 156L118 214M86 192H110"/><path d="M150 176l6 12 13 2-9 9 2 13-12-6-12 6 2-13-9-9 13-2z" stroke-width="3"/></g>
<g class="face"><ellipse cx="292" cy="172" rx="16" ry="19" fill="#fff"/><ellipse cx="338" cy="172" rx="16" ry="19" fill="#fff"/><g class="eye"><circle cx="299" cy="175" r="8" fill="#20120A"/><circle cx="345" cy="175" r="8" fill="#20120A"/><circle cx="302" cy="171" r="3" fill="#fff"/><circle cx="348" cy="171" r="3" fill="#fff"/></g>
<path class="smile" d="M296 202Q316 222 340 202" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/><path class="oh" d="M308 206Q316 200 324 206Q316 214 308 206" fill="#fff"/>
<ellipse cx="282" cy="200" rx="9" ry="5" fill="#FF8FA8" opacity=".55"/><ellipse cx="352" cy="200" rx="9" ry="5" fill="#FF8FA8" opacity=".55"/></g>
<circle class="lamp" cx="400" cy="190" r="14" fill="#FFE16A" stroke="#8F5527" stroke-width="4"/><rect x="380" y="232" width="34" height="14" rx="7" fill="#C9C2B2"/><rect x="6" y="232" width="30" height="14" rx="7" fill="#C9C2B2"/>
<g class="horn"><circle cx="372" cy="112" r="9" fill="#E8445A" stroke="#8F5527" stroke-width="2.5"/><path d="M380 108h10l14-8v24l-14-8h-10z" fill="#FFD23D" stroke="#8F5527" stroke-width="2.5" stroke-linejoin="round"/></g>
<g transform="rotate(-8 20 220)"><rect x="-6" y="214" width="30" height="12" rx="5" fill="#FFFDF6" stroke="#C9C2B2" stroke-width="2"/></g>
<g class="belt"><path d="M172 101L120 121" stroke="#B3261E" stroke-width="9" stroke-linecap="round"/><path d="M172 101L120 121" stroke="#E8574C" stroke-width="3" stroke-linecap="round" opacity=".8"/><rect x="110" y="112" width="20" height="14" rx="4" fill="#C9C2B2" stroke="#6B6358" stroke-width="2.5"/><rect x="115" y="116" width="10" height="6" rx="2" fill="#6B6358"/></g></g>
</svg><svg class="wh w1" viewBox="65 218 80 80" aria-hidden="true"><circle cx="105" cy="258" r="40" fill="#2B2B2B"/><circle cx="105" cy="258" r="22" fill="#C98A50" stroke="#8F5527" stroke-width="4"/><path d="M105 238v40M85 258h40" stroke="#8F5527" stroke-width="4"/><circle cx="105" cy="258" r="6" fill="#FFD23D"/></svg><svg class="wh w2" viewBox="65 218 80 80" aria-hidden="true"><circle cx="105" cy="258" r="40" fill="#2B2B2B"/><circle cx="105" cy="258" r="22" fill="#C98A50" stroke="#8F5527" stroke-width="4"/><path d="M105 238v40M85 258h40" stroke="#8F5527" stroke-width="4"/><circle cx="105" cy="258" r="6" fill="#FFD23D"/></svg><i class="puff"></i><i class="puff p2"></i></div>`;

  ['sravani-ride', 'sravani-ride-blink'].forEach(n => { new Image().src = '/assets/img/' + n + '.webp'; });      // ready before the map opens, and kept for days without internet
  // Speed (24 Dec 2026): the moving sravani-wave.svg was redrawn 60 times a second and made tablets lag. Here she is two still pictures; this swaps them to blink.
  if (!calm) setInterval(() => { if (document.hidden) return; const c = st.querySelector('.car'); if (!c) return; c.classList.add('blink'); setTimeout(() => c.classList.remove('blink'), 140); }, 3800);

  // ── what each level teaches: blocks of ten, a little harder each block; the tenth is a "boss" ride with one of everything ──
  const ZONES = [['Village', '#A6DA86', '🏡🌾🐄🌳'], ['Town', '#B9D98A', '🏘️🚲🏪🌳'], ['Forest', '#7CC36A', '🌲🦌🍄🌳'], ['Beach', '#F2DFA4', '🏖️🌴🐚⛵'], ['Mountains', '#B8D3A8', '⛰️🏔️🦅🌲'], ['Space', '#C9C3F0', '🚀🪐⭐🌙']];
  const KINDS = { find: '🎈', count: '🐦', colour: '🚦', trace: '🌉', shape: '🚇', plus: '🍎', order: '🪢', minus: '➖', pattern: '🚂', abc: '🪨', first: '🖼️', boss: '🏆' };
  function level(n) {                      // n = 0, 1, 2 …
    const b = Math.floor(n / 10), k = n % 10, lang = L();
    const plan = [['find'], ['count'], [b < 2 ? 'colour' : 'pattern'], ['trace'], ['find'], [b < 1 ? 'shape' : 'abc'], [b < 1 ? 'count' : 'plus'], ['order'], [b < 1 ? (lang.words.length ? 'first' : 'find') : 'minus'], ['boss']][k][0];
    return { n, b, kind: plan, icon: KINDS[plan] };
  }
  const LEVELS = 60;
  const lettersFor = b => { const a = L().letters; const s = Math.min(b * 5, Math.max(0, a.length - 6)); return a.slice(s, s + 6 + b); };
  const LEARN = { find: b => 'Letters ' + lettersFor(b).slice(0, 4).join(' '), count: b => 'Counting to ' + Math.min(3 + 2 * b, 10), colour: () => 'Colours', trace: () => 'Lines and curves (writing)',
    shape: () => 'Shapes', plus: b => 'Plus up to ' + Math.min(5 + 5 * b, 20), order: b => 'Numbers in order to ' + Math.min(3 + b, 9), minus: b => 'Minus up to ' + Math.min(5 + 5 * b, 20),
    pattern: () => 'Patterns', abc: () => 'Letters in order', first: () => 'First letter of a word', boss: () => 'Everything together' };

  // ── screens ──
  function shell(cls, html) { st.className = 'stage ride ' + cls; st.innerHTML = html; }
  function langs() {
    shell('pick', `<div class="lpick">${D.langs.map(x => `<button type="button" data-l="${x.code}" lang="${x.tag}" style="--c:${x.c}" aria-label="${x.en}"><b class="${x.code === 'te' ? 'te' : ''}">${x.first}</b><small>${x.name}</small></button>`).join('')}</div>`);
    st.querySelectorAll('[data-l]').forEach(b => b.onclick = () => { S.lang = b.dataset.l; keep(); say([L().en, 'en-IN']); map(); });
    say(['Pick your language!', 'en-IN']);
  }
  function stars(n) { const s = (S.lv[S.lang] || {})[n] || 0; return s; }
  function map() {
    const got = S.lv[S.lang] = S.lv[S.lang] || {}, open = Math.min(LEVELS - 1, Object.keys(got).length ? Math.max(...Object.keys(got).map(Number)) + 1 : 0);
    const H = 92, top = 60, W = 300, pts = [...Array(LEVELS).keys()].map(n => [50 + 34 * Math.sin(n * 1.05), top + (LEVELS - 1 - n) * H]);
    const path = 'M' + pts.map(p => p[0] * W / 100 + ' ' + p[1]).join(' L');
    let zs = ''; for (let z = 0; z < LEVELS / 10; z++) { const y0 = top + (LEVELS - 10 * (z + 1)) * H - H / 2, [nm, col, emo] = ZONES[z % ZONES.length];
      zs += `<div class="zone" style="top:${y0}px;height:${10 * H}px;background:${col}"><b>${nm}</b>${[...emo].filter(x => x.trim()).map((e, i) => `<i style="top:${15 + i * 23}%;${i % 2 ? 'right' : 'left'}:${4 + (i * 7) % 12}%">${e}</i>`).join('')}</div>`; }
    shell('map', `<div class="mapw"><div class="mapin" style="height:${top + LEVELS * H}px">${zs}<svg class="mroad" viewBox="0 0 ${W} ${top + LEVELS * H}" preserveAspectRatio="none" style="height:${top + LEVELS * H}px"><path d="${path}" fill="none" stroke="#8A8F98" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/><path d="${path}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="12 12"/></svg>
      ${pts.map((p, n) => { const lv = level(n), s = got[n] || 0, cls = n < open || s ? 'done' : n === open ? 'cur' : 'lock';
        return `<button type="button" class="nd ${cls}${lv.kind === 'boss' ? ' boss' : ''}" data-n="${n}" style="left:${p[0]}%;top:${p[1]}px" aria-label="Level ${n + 1}" ${cls === 'lock' ? 'disabled' : ''}><span>${lv.kind === 'find' || lv.kind === 'abc' ? `<b class="${S.lang === 'te' ? 'te' : ''}">${lettersFor(lv.b)[0]}</b>` : lv.icon}</span>${s ? `<em>${'⭐'.repeat(s)}</em>` : ''}</button>`; }).join('')}
      <div class="mcar" style="left:${pts[open][0]}%;top:${pts[open][1]}px">${CAR}</div></div></div>`);
    const w = st.querySelector('.mapw'); requestAnimationFrame(() => { w.scrollTop = pts[open][1] - w.clientHeight * .6; });
    st.querySelectorAll('.nd:not([disabled])').forEach(b => b.onclick = () => { horn(); ride(+b.dataset.n); });
    st.querySelector('.mcar').onclick = () => { horn(); ride(open); };
    $('#rlang').innerHTML = `<b class="${S.lang === 'te' ? 'te' : ''}">${L().first}</b>`;
  }

  // ── the ride ──
  let car, world, busy = false, misses = 0, turn = 0, active = 0;      // active: the ride the questions belong to; an older ride that is still waiting stops quietly
  const go = on => { st.classList.toggle('go', on); };
  const face = c => { car.classList.remove('happy', 'oops', 'look'); if (c) car.classList.add(c); };
  async function ride(n) {
    const lv = level(n), my = ++turn; misses = 0;
    const sky = ZONES[lv.b % ZONES.length];
    shell('drive', `<div class="sky"><i class="sun"></i><i class="cl"></i><i class="cl c2"></i></div><div class="hills" style="--g:${sky[1]}"></div><div class="trees">${[...sky[2]].filter(x => x.trim()).map((e, i) => `<i style="left:${i * 27 + 5}%">${e}</i>`).join('')}</div>
      <div class="road"><i class="dash"></i></div>${CAR}<div class="obs" id="obs"></div><div class="ask" id="rask" hidden></div><div class="ans" id="ans"></div><div class="flag" id="flag" hidden>🏁</div><div class="prog">${'<i></i>'.repeat(lv.kind === 'boss' ? 5 : 4)}</div>`);
    car = $('#car'); world = st;
    const kinds = lv.kind === 'boss' ? shuf(['find', 'count', lv.b < 1 ? 'colour' : 'plus', 'trace', lv.b < 1 ? 'shape' : 'minus']) : Array(4).fill(lv.kind);
    horn(); say(['Let\'s ride!', 'en-IN']); go(true); await wait(1600);
    for (let i = 0; i < kinds.length; i++) {
      if (my !== turn) return;
      await stop(kinds[i], lv.b, my);
      if (my !== turn) return;
      st.querySelectorAll('.prog i')[i].classList.add('on');
    }
    // the finish
    go(true); const f = $('#flag'); f.hidden = false; await wait(1400); go(false); horn();
    const s = misses === 0 ? 3 : misses <= 2 ? 2 : 1, got = S.lv[S.lang] = S.lv[S.lang] || {}; got[n] = Math.max(got[n] || 0, s);
    const lt = (S.learned[S.lang] = S.learned[S.lang] || []), what = LEARN[lv.kind](lv.b); if (!lt.includes(what)) lt.push(what);
    const sticker = R(D.stickers); S.stickers.push(sticker); keep();
    window.HPSTAR && window.HPSTAR('ride', S.stickers.length - 1);
    st.insertAdjacentHTML('beforeend', `<div class="win"><div class="wstars">${[1, 2, 3].map(k => `<i class="${k <= s ? 'on' : ''}" style="--d:${k * .25}s">⭐</i>`).join('')}</div><div class="stk">${sticker}</div><div class="wbtn"><button type="button" class="ico" id="again" aria-label="Again">↻</button><button type="button" class="ico go" id="next" aria-label="Next">▶</button></div></div>`);
    window.HPSRAVANI && window.HPSRAVANI('big'); window.HPCHEER && window.HPCHEER(); say([R(['We made it!', 'You got a sticker!', 'Yay! We made it!']), 'en-IN']);
    $('#again').onclick = () => ride(n); $('#next').onclick = () => (n + 1 < LEVELS ? ride(n + 1) : map());
  }
  const dead = () => active !== turn, never = () => new Promise(() => {});
  function ask(html, ...voice) { if (dead()) return; const a = $('#rask'); a.hidden = false; a.innerHTML = html; a.onclick = () => say(...voice); say(...voice); }
  function right(t) { pop(); face('happy'); if (window.HPWELL) { const w = window.HPWELL(); if (w) say([w, 'en-IN']); } return wait(t || 900); }
  function wrong(b) { misses++; face('oops'); if (b) { b.classList.remove('no'); void b.offsetWidth; b.classList.add('no'); } window.HPSRAVANI && window.HPSRAVANI('again'); setTimeout(() => face('look'), 900); }
  function answers(opts, render, ok) {     // big buttons in a row; resolves when the right one is tapped
    if (dead()) return never();
    return new Promise(res => { const A = $('#ans'); A.innerHTML = opts.map((o, i) => `<button type="button" data-i="${i}">${render(o)}</button>`).join('');
      A.querySelectorAll('button').forEach(b => b.onclick = () => { if (busy) return; const o = opts[+b.dataset.i]; if (ok(o)) { busy = true; b.classList.add('yes'); right().then(() => { A.innerHTML = ''; busy = false; res(); }); } else wrong(b); }); });
  }
  const nums = (v, spread, lo = 0) => shuf([v, ...shuf([...Array(spread * 2 + 1).keys()].map(i => v - spread + i).filter(x => x !== v && x >= lo)).slice(0, 2)]);
  const NUM = n => ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen', 'Twenty'][n] || String(n);
  const lfont = () => (S.lang === 'te' ? ' te' : '');

  async function stop(kind, b, my) {
    active = my;
    const O = $('#obs'); O.className = 'obs k-' + kind; O.innerHTML = ''; go(true); face('');
    await wait(700); if (my !== turn) return;
    O.innerHTML = OBS[kind] ? OBS[kind](b) : ''; O.classList.add('in'); await wait(1300); go(false); face('look'); if (my !== turn) return;
    O.classList.add('show'); if (INTRO[kind]) await INTRO[kind](O); else await wait(700); if (my !== turn) return;
    st.classList.add('focus'); helpOn(kind);
    await TASK[kind](b, O);
    helpOff(); st.classList.remove('focus'); $('#rask').hidden = true; face('happy'); if (OUT[kind]) await OUT[kind](O); O.classList.add('away'); whoosh(); go(true); await wait(900); O.className = 'obs'; O.innerHTML = '';
  }
  // ── a short show before each question, so the child sees what is on the road ──
  const INTRO = {
    count: () => wait(100), minus: () => wait(100),      // the birds land in the task itself
    trace: async O => { const g = O.querySelector('.gap'); g.classList.add('break'); await wait(500); splash(); await wait(700); },
    find: () => wait(1100), colour: () => wait(900), shape: () => wait(900), plus: () => wait(900), order: () => wait(700), abc: () => wait(700), first: () => wait(800), pattern: () => wait(700)
  };
  async function landBirds(O) {            // the birds fly in, one by one, and sit on the wire
    const box = O.querySelector('.birds'); box.dataset.wait = '1';
    for (let i = 0; i < 40 && !box.children.length; i++) await wait(50);
    const bs = [...box.children]; bs.forEach(x => x.classList.add('air'));
    for (const x of bs) { await wait(calm ? 30 : 260); if (dead()) return never(); x.classList.remove('air'); x.classList.add('land'); chirp(); }
    await wait(500);
  }
  // the helping hand: after 6 s with nothing touched, it shows where to play (never the answer itself) and the question is said again
  let helpT = 0, lastTouch = 0; addEventListener('pointerdown', () => { lastTouch = Date.now(); hand(null); }, true);
  function hand(at, path) { let h = $('#hand'); if (!at) { if (h) h.remove(); return; } if (!h) { st.insertAdjacentHTML('beforeend', '<i class="hand" id="hand">👆</i>'); h = $('#hand'); }
    const s = st.getBoundingClientRect(); if (path) { h.className = 'hand trace'; let i = 0; const go2 = () => { if (!$('#hand') || i >= path.length) return; const p = path[i++]; h.style.left = (p[0] - s.left) + 'px'; h.style.top = (p[1] - s.top) + 'px'; requestAnimationFrame(() => setTimeout(go2, 70)); }; go2(); return; }
    const r = at.getBoundingClientRect(); h.className = 'hand tap'; h.style.left = (r.left + r.width / 2 - s.left) + 'px'; h.style.top = (r.top + r.height * .55 - s.top) + 'px'; }
  function helpOn(kind) { lastTouch = Date.now(); clearInterval(helpT); helpT = setInterval(() => { if (busy || Date.now() - lastTouch < 6000) return; lastTouch = Date.now();
      const a = $('#rask'); if (a && !a.hidden) a.onclick && a.onclick();
      if (kind === 'trace' && window.rideTracePts) hand(1, window.rideTracePts()); else hand($('#ans button:not([disabled])') ? $('#ans') : $('#obs .bal, #obs .tl') || $('#obs')); }, 1000); }
  function helpOff() { clearInterval(helpT); hand(null); }
  // what stands on the road before the question
  const OBS = {
    find: () => '<div class="bal"></div>', count: () => '<div class="wire"></div><div class="birds"></div>', minus: () => '<div class="wire"></div><div class="birds"></div>', colour: () => '<div class="tl"></div>',
    trace: () => '<div class="gap"><i class="water"></i><i class="brk b1"></i><i class="brk b2"></i><i class="drop"></i></div>', shape: () => '<div class="tun"></div>', plus: () => '<div class="stall"></div>', order: () => '<div class="hang"></div>',
    pattern: () => '<div class="rail"><i class="gate"></i></div>', abc: () => '<div class="river"></div>', first: () => '<div class="board"></div>'
  };
  const OUT = {
    count: O => { O.querySelectorAll('.bird').forEach((x, i) => setTimeout(() => x.classList.add('fly'), i * 60)); return wait(900); },
    minus: O => { O.querySelectorAll('.bird').forEach(x => x.classList.add('fly')); return wait(900); },
    pattern: O => { const t = document.createElement('i'); t.className = 'train'; t.textContent = '🚂🚃🚃'; O.firstChild.appendChild(t); return wait(1700).then(() => O.querySelector('.gate').classList.add('up')).then(() => wait(500)); },
    shape: O => { O.querySelector('.tun').classList.add('open'); return wait(700); }
  };
  const TASK = {
    // 🎈 balloons with letters: "Find అ!"
    find(b, O) { const set = lettersFor(b), c = R(set), opts = shuf([c, ...shuf(set.filter(x => x !== c)).slice(0, b < 1 ? 2 : 3)]);
      const box = O.querySelector('.bal'); box.innerHTML = opts.map((x, i) => `<button type="button" data-x="${i}" style="--h:${(i * 83) % 360};--d:${i * .2}s"><b class="${lfont()}">${x}</b></button>`).join('');
      ask(`<b class="big${lfont()}">${c}</b>`, ['Find', 'en-IN'], [c, L().voice]);
      return new Promise(res => box.querySelectorAll('button').forEach(bt => bt.onclick = () => { if (busy) return; if (opts[+bt.dataset.x] === c) { busy = true; bt.classList.add('popd'); right().then(() => { busy = false; res(); }); } else { wrong(bt); say([opts[+bt.dataset.x], L().voice]); } })); },
    // 🐦 birds on the road: how many?
    async count(b, O) { const n = 1 + Math.floor(Math.random() * Math.min(3 + 2 * b, 10)); const box = O.querySelector('.birds'); box.innerHTML = [...Array(n)].map((_, i) => `<i class="bird" style="--d:${i * .17}s">🐦</i>`).join(''); await landBirds(O);
      ask('<span>🐦 ?</span>', ['How many birds?', 'en-IN']); return answers(nums(n, 2, 1), x => `<b>${x}</b>`, x => x === n); },
    // ➖ some birds fly away: how many are left?
    async minus(b, O) { const top = Math.min(5 + 5 * b, 20), n = 2 + Math.floor(Math.random() * (Math.min(top, 10) - 1)), k = 1 + Math.floor(Math.random() * (n - 1)), box = O.querySelector('.birds');
      box.innerHTML = [...Array(n)].map((_, i) => `<i class="bird${i < k ? ' off' : ''}" style="--d:${i * .17}s">🐦</i>`).join(''); await landBirds(O); say([NUM(n) + ' birds!', 'en-IN']); await wait(1600);
      if (dead()) return never(); box.querySelectorAll('.off').forEach(x => x.classList.add('fly')); say([NUM(k) + (k === 1 ? ' bird flies away!' : ' birds fly away!'), 'en-IN']); await wait(1800);
      ask(`<span>${n} − ${k} = ?</span>`, ['How many are left?', 'en-IN']); return answers(nums(n - k, 2, 0), x => `<b>${x}</b>`, x => x === n - k); },
    // 🍎 fruit stall: a + b
    plus(b, O) { const top = Math.min(5 + 5 * b, 20), x = 1 + Math.floor(Math.random() * Math.min(top - 1, 9)), y = 1 + Math.floor(Math.random() * Math.min(top - x, 9)), f = R(['🍎', '🥭', '🍌', '🍊', '🍓']);
      O.querySelector('.stall').innerHTML = `<div class="bk">${f.repeat(x)}</div><b>+</b><div class="bk">${f.repeat(y)}</div>`;
      ask(`<span>${x} + ${y} = ?</span>`, [NUM(x) + ' and ' + NUM(y).toLowerCase() + '. How many?', 'en-IN']); return answers(nums(x + y, 2, 1), v => `<b>${v}</b>`, v => v === x + y); },
    // 🚦 a light of many colours: "Tap red!"
    colour(b, O) { const cs = shuf(D.colours).slice(0, 3), c = R(cs), tl = O.querySelector('.tl'); tl.innerHTML = cs.map((x, i) => `<button type="button" data-i="${i}" style="--c:${x[1]}" aria-label="${x[0]}"></button>`).join('');
      ask(`<i class="dot" style="background:${c[1]}"></i>`, ['Tap', 'en-IN'], [c[0], 'en-IN']);
      return new Promise(res => tl.querySelectorAll('button').forEach(bt => bt.onclick = () => { if (busy) return; const x = cs[+bt.dataset.i]; if (x === c) { busy = true; bt.classList.add('lit'); right().then(() => { busy = false; res(); }); } else { wrong(bt); say([x[0], 'en-IN']); } })); },
    // 🚇 which shape fits the tunnel?
    shape(b, O) { const sh = shuf(D.shapes).slice(0, 3), c = R(sh); O.querySelector('.tun').innerHTML = `<svg viewBox="0 0 100 100"><path d="${c[1]}" fill="#20120A"/></svg>`;
      ask('<span>❓</span>', ['Which shape fits?', 'en-IN']); return answers(sh, x => `<svg viewBox="0 0 100 100"><path d="${x[1]}" fill="${x[2]}"/></svg>`, x => x === c); },
    // 🚂 what comes next?
    pattern(b, O) { const ps = shuf(['🔴', '🔵', '🟢', '🟡', '🟣']).slice(0, b < 3 ? 2 : 3), seq = [...Array(5)].map((_, i) => ps[i % ps.length]), next = ps[5 % ps.length];
      ask(`<span class="pat">${seq.join('')}<b>?</b></span>`, ['What comes next?', 'en-IN']); return answers(shuf(ps), x => `<span>${x}</span>`, x => x === next); },
    // 🪢 a hanging bridge: planks 1, 2, 3 … in order
    order(b, O) { const n = Math.min(3 + b, 9), h = O.querySelector('.hang'); h.innerHTML = `<div class="slots">${'<i></i>'.repeat(n)}</div>`;
      ask('<span>1 2 3 …</span>', ['Tap the numbers in order!', 'en-IN']); const A = $('#ans'); A.innerHTML = shuf([...Array(n).keys()].map(x => x + 1)).map(x => `<button type="button" class="pl" data-v="${x}"><b>${x}</b></button>`).join('');
      let at = 1; return new Promise(res => A.querySelectorAll('button').forEach(bt => bt.onclick = () => { if (busy || bt.disabled) return; if (+bt.dataset.v === at) { pop(); say([String(at), 'en-IN']); bt.disabled = true; bt.classList.add('used'); h.querySelectorAll('.slots i')[at - 1].classList.add('on'); h.querySelectorAll('.slots i')[at - 1].textContent = at;
        if (++at > n) { busy = true; right().then(() => { A.innerHTML = ''; busy = false; res(); }); } } else wrong(bt); })); },
    // 🪨 stones over the river: letters in order
    abc(b, O) { const a = L().letters, n = Math.min(3 + Math.floor(b / 2), 5), s0 = Math.floor(Math.random() * Math.max(1, Math.min(a.length - n, 6 + b * 5))), seq = a.slice(s0, s0 + n), r = O.querySelector('.river');
      r.innerHTML = `<div class="slots">${'<i></i>'.repeat(n)}</div>`; ask(`<span class="${lfont()}">${seq[0]} …</span>`, ['Tap the letters in order!', 'en-IN']);
      const A = $('#ans'); A.innerHTML = shuf(seq).map(x => `<button type="button" data-v="${seq.indexOf(x)}"><b class="${lfont()}">${x}</b></button>`).join('');
      let at = 0; return new Promise(res => A.querySelectorAll('button').forEach(bt => bt.onclick = () => { if (busy || bt.disabled) return; if (+bt.dataset.v === at) { pop(); say([seq[at], L().voice]); bt.disabled = true; bt.classList.add('used'); const sl = r.querySelectorAll('.slots i')[at]; sl.classList.add('on'); sl.innerHTML = `<b class="${lfont()}">${seq[at]}</b>`;
        if (++at >= n) { busy = true; right().then(() => { A.innerHTML = ''; busy = false; res(); }); } } else { wrong(bt); say([seq[+bt.dataset.v], L().voice]); } })); },
    // 🖼️ a picture: which letter does its name start with?
    first(b, O) { const w = R(L().words), c = w[2], others = shuf(L().letters.filter(x => x !== c)).slice(0, 2);
      O.querySelector('.board').innerHTML = `<span>${w[1]}</span>`; ask(`<span>${w[1]}</span>`, [w[0], L().voice], ['Which letter does it start with?', 'en-IN']);
      return answers(shuf([c, ...others]), x => `<b class="${lfont()}">${x}</b>`, x => x === c); },
    // 🌉 a broken bridge: trace the line to build it
    async trace(b, O) { const P = D.paths[Math.min(b + Math.floor(Math.random() * 2), D.paths.length - 1)], N = 30;
      const g = O.querySelector('.gap'); g.insertAdjacentHTML('beforeend', `<svg class="tr" viewBox="0 0 200 100"><path class="guide" d="${P}"/><g class="planks"></g><circle class="go" r="9"/><text class="end" font-size="18">➡️</text></svg>`);
      const svg = g.querySelector('svg'), pth = svg.querySelector('.guide'), dot = svg.querySelector('.go'), Ln = pth.getTotalLength(), pts = [...Array(N + 1).keys()].map(i => pth.getPointAtLength(Ln * i / N));
      const pk = svg.querySelector('.planks'); pk.innerHTML = pts.slice(1).map((p, i) => { const q = pts[i], a = Math.atan2(p.y - q.y, p.x - q.x) * 180 / Math.PI; return `<rect x="${(p.x + q.x) / 2 - 3.6}" y="${(p.y + q.y) / 2 - 9}" width="7.2" height="18" rx="2" transform="rotate(${a} ${(p.x + q.x) / 2} ${(p.y + q.y) / 2})"/>`; }).join('');
      const e = pts[N]; svg.querySelector('.end').setAttribute('x', e.x + 4); svg.querySelector('.end').setAttribute('y', e.y + 6);
      const scr = () => { const m = svg.getScreenCTM(); return pts.map(p => { const r = svg.createSVGPoint(); r.x = p.x; r.y = p.y; const q = r.matrixTransform(m); return [q.x, q.y]; }); };
      window.rideTracePts = scr;
      let at = 0, down = false; const show = () => { pk.querySelectorAll('rect').forEach((r, i) => r.classList.toggle('on', i < at)); const p = pts[at]; dot.setAttribute('cx', p.x); dot.setAttribute('cy', p.y); }; show();
      // first, the hand shows the way once, slowly
      ask('<span>✍️</span>', ['Trace the line to build the bridge!', 'en-IN']); await wait(400); if (dead()) return never(); hand(1, scr()); await wait(N * 75 + 700); if (dead()) return never(); hand(null); say(['Your turn!', 'en-IN']); lastTouch = Date.now();
      const loc = ev => { const m = svg.getScreenCTM().inverse(), q = svg.createSVGPoint(); q.x = ev.clientX; q.y = ev.clientY; return q.matrixTransform(m); };
      return new Promise(res => { svg.onpointerdown = ev => { down = true; try { svg.setPointerCapture(ev.pointerId); } catch (_) {} svg.onpointermove(ev); };
        svg.onpointermove = ev => { if (!down || busy) return; const q = loc(ev), was = at; for (let j = at + 1; j <= Math.min(N, at + 4); j++) { if (Math.hypot(pts[j].x - q.x, pts[j].y - q.y) < 24) at = j; } if (at > was && at % 5 === 0) pop(); show();
          if (at >= N) { busy = true; down = false; g.classList.add('built'); window.rideTracePts = null; right(1100).then(() => { busy = false; res(); }); } };
        svg.onpointerup = svg.onpointercancel = () => { down = false; }; }); }
  };

  // ── the row under the game: home is added by the page; the map, the language, the horn ──
  $('#rmap').onclick = () => { turn++; busy = false; map(); };
  $('#rlang').onclick = () => { turn++; busy = false; langs(); };
  $('#rhorn').onclick = () => { horn(); if (car) { car.classList.remove('honk'); void car.offsetWidth; car.classList.add('honk'); } };
  addEventListener('click', e => { if (e.target.closest && e.target.closest('#car,.mcar .car')) { horn(); } }, true);
  if (/^(localhost|127\.)/.test(location.hostname)) window.rideTest = { S: () => S, ride, map, level, TASK, turn: () => turn };
  if (S.lang && D.langs.some(x => x.code === S.lang)) map(); else langs();
})();
