/* HERO Palaka – the small games that take from the word bank, so nearly every round is new:
   memory · odd (odd one out) · next (what comes next) · shadow · spot (spot the difference) · lgrid (letter grid) · wsearch (word search) · maze.
   Every game: a round, Well done, the next round; it gets a little harder every 3 rounds; no timer, a wrong tap only wiggles. */
(function () {
  const $ = s => document.querySelector(s), D = window.GAME, B = $('#pb'), ask = $('#ask'), R = a => a[Math.floor(Math.random() * a.length)];
  const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const G = (D.groups || []).map(g => Object.assign({}, g, { w: g.w.filter(x => window.HPOK(x.p)).map(x => Object.assign({ g: g.k, f: g.f }, x)) })).filter(g => g.w.length >= 4);
  const ALL = G.flatMap(g => g.w), EMO = ALL.filter(x => !/^</.test(x.p));
  const pic = x => /^</.test(x.p) ? x.p : `<span>${x.p}</span>`;
  const INKS = ['#E8445A', '#F08C1A', '#2FB463', '#2C8CEB', '#8E44D9', '#E0457B', '#13A39A'];
  const LOOK = { b: 'dpq', d: 'bpq', p: 'qbd', q: 'pdb', m: 'nw', n: 'mhu', u: 'nv', w: 'mv', E: 'FB', F: 'EP', O: 'QCD', Q: 'OG', C: 'GO', M: 'NW', W: 'MV', '6': '9', '9': '6', '1': '7', '7': '1', '3': '8', '8': '3', 'ఇ': 'ఈ', 'ఉ': 'ఊ', 'ఎ': 'ఏఐ', 'ఒ': 'ఓఔ', 'ద': 'ధథ', 'ప': 'ఫవ', 'బ': 'భ', 'చ': 'ఛ', 'ట': 'ఠ', 'డ': 'ఢ', 'ब': 'वक', 'व': 'ब', 'घ': 'धछ', 'ध': 'घ', 'भ': 'मस', 'म': 'भ', 'प': 'षय', 'ष': 'प', 'ड': 'ङड़', 'ङ': 'ड', 'थ': 'य', 'य': 'थप', 'द': 'ढ', 'ढ': 'द' };
  const SETS = { cap: 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split(''), small: 'abcdefghijklmnopqrstuvwxyz'.split(''), num: '0123456789'.split(''), te: D.te || [], hi: D.hi || [], ...(D.more || {}) };
  const K = 'hp-' + D.key;
  let lvl = +(localStorage.getItem(K + '-lv') || 1), wins = 0, turn = 0, total = +(localStorage.getItem(K + '-n') || 0), sub = (D.modes || []).some(m => m[0] === location.hash.slice(1)) ? location.hash.slice(1) : localStorage.getItem(K + '-m') || (D.modes ? D.modes[0][0] : '');
  const save = () => { try { localStorage.setItem(K + '-lv', lvl); localStorage.setItem(K + '-n', total); localStorage.setItem(K + '-m', sub); } catch (_) {} };
  const say = t => { $('#hint').textContent = t; window.HPSAY(t); };
  const setAsk = (html, t) => { ask.hidden = false; ask.innerHTML = html; ask.onclick = () => window.HPSAY(t); say(t); };
  const no = b => { b.classList.remove('no'); void b.offsetWidth; b.classList.add('no'); window.HPTING(300); window.HPSRAVANI('again'); };
  function won(words) {
    wins++; total++; save(); window.HPSTAR(D.key, total - 1); const t = window.HPWELL(), k = turn; window.HPSAY((words ? words + '! ' : '') + t);
    if (wins % 3 === 0 && lvl < 6) { lvl++; save(); }
    if (wins % 8 === 0) { window.HPDONE(8); return; }
    setTimeout(() => { if (k === turn) round(); }, 2000);
  }
  const fit = (n, max) => window.HPFIT(B, n, max);
  // a square (or a w×h box) as big as the room the board really has left – measured, never guessed from the screen size
  let FITS = [];
  function fitBox(el, ratio = 1) {
    const run = () => { if (!el.isConnected) return; const kids = [...B.children].filter(c => c !== el && getComputedStyle(c).position !== 'absolute'), row = getComputedStyle(B).flexDirection.startsWith('row');
      const used = kids.reduce((a, c) => a + (row ? c.offsetWidth : c.offsetHeight), 0) + 10 * kids.length;
      const W = B.clientWidth - (row ? used : 0) - 4, H = B.clientHeight - (row ? 0 : used) - 4, side = Math.max(60, Math.min(W, H / ratio));
      el.style.width = Math.floor(side) + 'px'; el.style.height = Math.floor(side * ratio) + 'px'; };
    run(); FITS.push(run); }
  function cards(list, max, cls) { B.className = 'grid ' + (cls || ''); B.innerHTML = ''; list.forEach((h, i) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'pic'; b.innerHTML = h; b.style.animationDelay = i * .04 + 's'; B.appendChild(b); }); fit(list.length, max); return [...B.children]; }

  // ── memory: turn two cards; the same picture stays open ──
  function memory() {
    const n = [3, 4, 6, 8, 9, 10, 12][lvl] || 8, g = R(G.filter(x => x.w.length >= n)), w = shuf(g.w).slice(0, n), deck = shuf(w.concat(w));
    setAsk(`<span>${g.i}</span>`, 'Find the pairs');
    let open = [], left = n, lock = false;
    cards(deck.map(x => `<i class="back">?</i><i class="face">${pic(x)}</i>`), 150, 'memo').forEach((b, i) => b.onclick = () => {
      if (lock || b.classList.contains('up')) return; b.classList.add('up'); window.HPTING(500); open.push([b, deck[i]]);
      if (open.length < 2) return;
      const [a, c] = open; open = [];
      if (a[1] === c[1]) { a[0].classList.add('yes'); c[0].classList.add('yes'); window.HPSAY(a[1].n); window.HPTING(880); if (--left === 0) won(); }
      else { lock = true; setTimeout(() => { a[0].classList.remove('up'); c[0].classList.remove('up'); lock = false; }, 900); }
    });
  }
  // ── odd one out: three (or more) of one kind and one that is not ──
  function odd() {
    const n = [3, 3, 4, 5, 6, 6, 7][lvl], g = R(G.filter(x => x.w.length >= n)), same = shuf(g.w).slice(0, n), other = R(ALL.filter(x => x.f !== g.f)), all = shuf(same.concat([other]));
    setAsk('🤔', 'Which one is different?');
    cards(all.map(pic), 180).forEach((b, i) => b.onclick = () => { if (all[i] === other) { b.classList.add('yes'); won('The ' + other.n.toLowerCase() + ' is not in ' + g.n.toLowerCase()); } else { window.HPSAY(all[i].n); no(b); } });
  }
  // ── what comes next: a pattern, then three to choose from ──
  function next() {
    const unit = R([['AB'], ['AB'], ['AAB', 'ABB', 'AB'], ['ABC', 'AABB', 'ABBC', 'ABC'], ['ABCD', 'AABC', 'ABAC', 'ABBC'], ['ABCD', 'AABBC', 'ABCB', 'ABBCC'], ['ABCD', 'AABCD', 'ABCDB', 'AABBCD']][lvl]), rep = unit.repeat(6), long = rep.slice(0, [5, 5, 6, 7, 7, 8, 8][lvl]), ans = rep[long.length];
    const g = R(G.filter(x => x.w.length >= 5)), pick = shuf(g.w).slice(0, 4), map = { A: pick[0], B: pick[1], C: pick[2], D: pick[3] };
    setAsk('❓', 'What comes next?');
    const opts = shuf([...new Set(unit.split(''))].map(c => map[c]).concat(unit.includes('C') ? [] : [map.C]));
    B.className = 'next'; B.innerHTML = `<div class="row">${long.split('').map((c, i) => `<b style="animation-delay:${i * .12}s">${pic(map[c])}</b>`).join('')}<b class="q">?</b></div><div class="opts"></div>`;
    const o = B.querySelector('.opts');
    opts.forEach(x => { const b = document.createElement('button'); b.type = 'button'; b.className = 'pic'; b.innerHTML = pic(x); b.onclick = () => { if (x === map[ans]) { b.classList.add('yes'); const q = B.querySelector('.q'); q.innerHTML = pic(x); q.classList.add('ok'); won(); } else no(b); }; o.appendChild(b); });
  }
  // ── shadows: which picture makes this shadow? ──
  function shadow() {
    const n = [3, 3, 4, 5, 6, 6, 6][lvl], g = R(G), x = R(EMO.filter(y => y.g === g.k)) || R(EMO), others = shuf((lvl >= 2 ? EMO.filter(y => y.g === x.g) : EMO).filter(y => y.p !== x.p)).slice(0, n - 1), all = shuf(others.concat([x]));
    setAsk(`<span class="shd">${x.p}</span>`, 'Whose shadow is this?');
    cards(all.map(pic), 170).forEach((b, i) => b.onclick = () => { if (all[i] === x) { b.classList.add('yes'); ask.querySelector('.shd').classList.add('lit'); won(x.n); } else { window.HPSAY(all[i].n); no(b); } });
  }
  // ── spot the difference: two pictures of a shelf; tap what changed on the right ──
  function spot() {
    const n = [6, 6, 9, 12, 12, 16, 16][lvl], d = [1, 1, 2, 3, 4, 4, 5][lvl], g = R(G.filter(x => x.w.length >= n + d)), base = shuf(g.w).slice(0, n), spare = g.w.filter(x => !base.includes(x)), ch = shuf([...Array(n).keys()]).slice(0, d);
    const right = base.slice(); ch.forEach((k, j) => { right[k] = spare[j % spare.length]; });
    setAsk(`<span>👀</span><span class="cnt">${'<i></i>'.repeat(d)}</span>`, d > 1 ? 'Find ' + d + ' changes in the second picture' : 'What changed in the second picture?');
    const cols = n === 6 ? 3 : n === 9 ? 3 : 4;
    B.className = 'spot'; B.innerHTML = `<div class="pane" style="--c:${cols}">${base.map(x => `<b>${pic(x)}</b>`).join('')}</div><div class="pane two" style="--c:${cols}">${right.map((x, i) => `<button type="button" data-i="${i}">${pic(x)}</button>`).join('')}</div>`;
    const P2 = [...B.querySelectorAll('.pane')], rowsN = n / cols;
    const sp = () => { const row = getComputedStyle(B).flexDirection.startsWith('row'), W = (row ? (B.clientWidth - 14) / 2 : B.clientWidth) - 4, H = (row ? B.clientHeight : (B.clientHeight - 14) / 2) - 4;
      const w = Math.max(80, Math.min(W, H * cols / rowsN, 440)); P2.forEach(p => { p.style.width = Math.floor(w) + 'px'; }); }; sp(); FITS.push(sp);
    let got = 0;
    B.querySelectorAll('.two button').forEach(b => b.onclick = () => { const i = +b.dataset.i; if (b.classList.contains('yes')) return; if (ch.includes(i)) { b.classList.add('yes'); B.querySelectorAll('.pane:not(.two) b')[i].classList.add('yes'); ask.querySelectorAll('.cnt i')[got].classList.add('on'); window.HPTING(700 + got * 100); if (++got === d) won(); } else no(b); });
  }
  // ── letter grid: every one of this letter in the grid ──
  function lgrid() {
    const S = SETS[sub] || SETS.cap, size = [4, 4, 5, 6, 6, 7, 7][lvl], c = R(S), like = (LOOK[c] || '').split('').filter(x => S.includes(x)), k = Math.min(3 + lvl, 9), cells = [];
    for (let i = 0; i < size * size; i++) cells.push(i < k ? c : lvl >= 2 && like.length && Math.random() < .4 ? R(like) : R(S.filter(x => x !== c)));
    const g = shuf(cells), te = sub === 'te';
    setAsk(`<b class="${te ? 'te' : ''}">${c}</b><span class="cnt">${'<i></i>'.repeat(k)}</span>`, te ? 'Find every ' + c : 'Find every ' + (sub === 'num' ? 'number ' : sub === 'small' ? 'small ' : 'letter ') + c);
    B.className = 'box'; B.innerHTML = `<div class="lg${te ? ' te' : ''}${D.more && D.more[sub] ? ' wd' : ''}" style="--n:${size}">${g.map(x => `<button type="button" style="color:${R(INKS)}">${x}</button>`).join('')}</div>`; fitBox(B.firstChild);
    let got = 0;
    B.querySelectorAll('button').forEach((b, i) => b.onclick = () => { if (b.classList.contains('yes')) return; if (g[i] === c) { b.classList.add('yes'); ask.querySelectorAll('.cnt i')[got].classList.add('on'); window.HPTING(600 + got * 80); if (++got === k) won(); } else { no(b); window.HPSAY(te ? g[i] : g[i]); } });
  }
  // ── word search: short words with their pictures, hidden across and down; touch the first letter and slide to the last ──
  function wsearch() {
    const size = [5, 5, 6, 7, 7, 8, 8][lvl], nw = [2, 2, 3, 4, 5, 5, 6][lvl], pool = D.hw ? shuf(D.hw.filter(x => x.c.length >= 2 && x.c.length <= size)) : shuf(EMO.filter(x => /^[A-Za-z]{3,}$/.test(x.n) && x.n.length <= size)).filter((x, i, a) => a.findIndex(y => y.n === x.n) === i);
    let grid, placed;
    for (let tries = 0; tries < 60; tries++) {
      grid = Array(size * size).fill(''); placed = [];
      for (const x of pool) {
        if (placed.length === nw) break;
        const w = D.hw ? x.c : x.n.toUpperCase(), dirs = lvl >= 3 ? [[1, 0], [0, 1], [1, 1]] : [[1, 0], [0, 1]];
        for (let t = 0; t < 40; t++) {
          const [dx, dy] = R(dirs), x0 = Math.floor(Math.random() * (size - dx * (w.length - 1))), y0 = Math.floor(Math.random() * (size - dy * (w.length - 1)));
          const at = [...w].map((_, i) => (y0 + dy * i) * size + x0 + dx * i);
          if (at.every((p, i) => !grid[p] || grid[p] === w[i])) { at.forEach((p, i) => grid[p] = w[i]); placed.push({ x, w, at }); break; }
        }
      }
      if (placed.length === nw) break;
    }
    const AZ = 'ABCDEFGHIJKLMNOPRSTUWY';
    grid = grid.map(c => c || R(D.fill || AZ));
    setAsk('<span>🔎</span>', 'Find the words. Slide your finger from the first letter to the last.');
    B.className = 'ws'; B.innerHTML = `<div class="wl">${placed.map((p, i) => `<button type="button" data-i="${i}">${pic(p.x)}<em>${D.hw ? p.w.join('') : p.w}</em></button>`).join('')}</div><div class="lg ws-g" style="--n:${size}">${grid.map((c, i) => `<button type="button" data-p="${i}">${c}</button>`).join('')}</div>`;
    const cells = [...B.querySelectorAll('.ws-g button')], L = B.querySelector('.ws-g'); let a = null, got = 0, line = []; fitBox(L);
    B.querySelectorAll('.wl button').forEach(b => b.onclick = () => window.HPSAY(D.hw ? placed[+b.dataset.i].x.n : placed[+b.dataset.i].x.n + '. ' + placed[+b.dataset.i].w.split('').join(', ')));
    const cellAt = e => { const el = document.elementFromPoint(e.clientX, e.clientY); return el && el.dataset && el.dataset.p !== undefined && L.contains(el) ? +el.dataset.p : null; };
    const path = (p, q) => { const x0 = p % size, y0 = Math.floor(p / size), x1 = q % size, y1 = Math.floor(q / size), dx = Math.sign(x1 - x0), dy = Math.sign(y1 - y0), n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0));
      if (!(x0 === x1 || y0 === y1 || Math.abs(x1 - x0) === Math.abs(y1 - y0))) return [p]; return [...Array(n + 1).keys()].map(i => (y0 + dy * i) * size + x0 + dx * i); };
    const show = () => cells.forEach((c, i) => c.classList.toggle('sel', line.includes(i)));
    L.onpointerdown = e => { const p = cellAt(e); if (p === null) return; a = p; line = [p]; show(); try { L.setPointerCapture(e.pointerId); } catch (_) {} };
    L.onpointermove = e => { if (a === null) return; const p = cellAt(e); if (p !== null) { line = path(a, p); show(); } };
    L.onpointerup = L.onpointercancel = () => { if (a === null) return; a = null;
      const hit = placed.find(p => !p.ok && (p.at.join() === line.join() || p.at.slice().reverse().join() === line.join()));
      if (hit) { hit.ok = true; hit.at.forEach(i => cells[i].classList.add('yes', 'c' + (got % 4))); B.querySelector(`.wl [data-i="${placed.indexOf(hit)}"]`).classList.add('yes'); window.HPSAY(hit.x.n); window.HPTING(800); if (++got === placed.length) won(); }
      else if (line.length > 1) window.HPTING(300);
      line = []; show(); };
  }
  // ── maze: take the little one to its food; slide or tap the next square ──
  function maze() {
    const n = [4, 5, 7, 9, 10, 11, 12][lvl], wall = Array(n * n).fill(0).map(() => [1, 1, 1, 1]), seen = new Set([0]), st = [0];      // walls: top right bottom left
    while (st.length) { const c = st[st.length - 1], x = c % n, y = Math.floor(c / n), nb = [[0, -1, 0, 2], [1, 0, 1, 3], [0, 1, 2, 0], [-1, 0, 3, 1]].map(([dx, dy, a, b]) => [x + dx, y + dy, a, b]).filter(([X, Y]) => X >= 0 && Y >= 0 && X < n && Y < n && !seen.has(Y * n + X));
      if (!nb.length) { st.pop(); continue; } const [X, Y, a, b] = R(nb), q = Y * n + X; wall[c][a] = 0; wall[q][b] = 0; seen.add(q); st.push(q); }
    const pair = R([['🐰', '🥕'], ['🐭', '🧀'], ['🐶', '🦴'], ['🐝', '🌻'], ['🐵', '🍌'], ['🐻', '🍯'], ['🐔', '🌽'], ['🐟', '🐚'], ['🚗', '🏠'], ['🐘', '🍉']].filter(p => window.HPOK(p[0]) && window.HPOK(p[1])));
    setAsk(`<span>${pair[0]} → ${pair[1]}</span>`, 'Help it find the way');
    B.className = 'box';
    B.innerHTML = `<div class="mz" style="--n:${n}">` + wall.map((w, i) => `<i data-c="${i}" style="border-width:${w.map(v => v ? 'var(--w)' : '0').join(' ')}">${i === n * n - 1 ? `<span>${pair[1]}</span>` : ''}</i>`).join('') + `<b class="me">${pair[0]}</b></div>`; const MZ = B.firstChild; fitBox(MZ);
    let at = 0, trail = [0]; const me = B.querySelector('.me'), cell = [...B.querySelectorAll('i')];
    const put = () => { const c = cell[at]; me.style.transform = `translate(${c.offsetLeft}px,${c.offsetTop}px)`; me.style.width = me.style.height = c.offsetWidth + 'px'; cell.forEach((x, i) => x.classList.toggle('on', trail.includes(i))); };
    const can = (p, q) => { const x = p % n, y = Math.floor(p / n), X = q % n, Y = Math.floor(q / n); if (Math.abs(x - X) + Math.abs(y - Y) !== 1) return false; return !wall[p][X > x ? 1 : X < x ? 3 : Y > y ? 2 : 0]; };
    const go = q => { if (q === null || q === at || !can(at, q)) return; if (trail[trail.length - 2] === q) trail.pop(); else trail.push(q); at = q; put(); window.HPTING(500 + trail.length * 8); if (at === n * n - 1) { B.onpointermove = null; won(); } };
    const under = e => { const el = document.elementFromPoint(e.clientX, e.clientY), c = el && el.closest && el.closest('[data-c]'); return c && B.contains(c) ? +c.dataset.c : null; };
    let down = false; B.onpointerdown = e => { down = true; try { B.setPointerCapture(e.pointerId); } catch (_) {} go(under(e)); };
    B.onpointermove = e => { if (down) go(under(e)); }; B.onpointerup = B.onpointercancel = () => { down = false; };
    requestAnimationFrame(put); new ResizeObserver(put).observe(MZ);
  }

  // ── గుణింతాలు: క + ి = ? ──
  function gun() {
    const S = D.signs, top = [5, 5, 10, 15, 15, 15, 15][lvl], n = [3, 3, 4, 5, 6, 6, 7][lvl], c = R(D.cons), i = 1 + Math.floor(Math.random() * (top - 1)), others = shuf([...Array(top).keys()].filter(j => j !== i)).slice(0, n - 1), all = shuf(others.concat([i]));
    setAsk(`<b class="te">${c}</b><span class="pl">+</span><b class="te sg">◌${S[i]}</b>`, c + S[i]);
    cards(all.map(j => `<b class="te big">${c + S[j]}</b>`), 170).forEach((b, k) => b.onclick = () => { if (all[k] === i) { b.classList.add('yes'); won(c + S[i]); } else no(b); });
  }
  // ── dot to dot: 1 → 2 → 3 …, then the picture comes ──
  function dots() {
    const P = R(D.pics), want = [6, 8, 12, 18, 22, 26, 30][lvl];
    let pts = P.p.map(p => p.slice());
    while (pts.length < want) { let b = 0, bl = -1; pts.forEach((p, i) => { const q = pts[(i + 1) % pts.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l > bl) { bl = l; b = i; } }); const q = pts[(b + 1) % pts.length]; pts.splice(b + 1, 0, [(pts[b][0] + q[0]) / 2, (pts[b][1] + q[1]) / 2]); }
    const st = Math.floor(Math.random() * pts.length); pts = pts.slice(st).concat(pts.slice(0, st));
    setAsk('<span>1 → 2 → 3</span>', 'Join the dots: one, two, three');
    B.className = 'dt'; const N = pts.length;
    B.innerHTML = `<svg viewBox="-6 -6 112 112"><polygon class="fillp" points="${pts.map(p => p.join(',')).join(' ')}" fill="${P.c}" opacity="0"/><polyline class="ln" points="" fill="none" stroke="#3A2A26" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>${pts.map((p, i) => `<g class="d" data-i="${i}"><circle cx="${p[0]}" cy="${p[1]}" r="5.5" fill="transparent"/><circle cx="${p[0]}" cy="${p[1]}" r="2.2" class="dd"/><text x="${p[0] + (p[0] > 50 ? 3.5 : -3.5)}" y="${p[1] - 3}" text-anchor="${p[0] > 50 ? 'start' : 'end'}">${i + 1}</text></g>`).join('')}</svg><div class="dpic"></div>`;
    let at = 0; const ln = B.querySelector('.ln'), G = [...B.querySelectorAll('.d')]; fitBox(B.querySelector('svg'));
    const mark = () => G.forEach((g, i) => { g.classList.toggle('done', i < at); g.classList.toggle('now', i === at); });
    const hit = i => { if (i !== at || at > N) return; at++; ln.setAttribute('points', pts.slice(0, at).concat(at === N ? [pts[0]] : []).map(p => p.join(',')).join(' ')); window.HPTING(500 + at * 25); window.HPSAY(String(at)); mark();
      if (at === N) { at = N + 1; B.querySelector('.fillp').style.opacity = .85; B.querySelector('.dpic').innerHTML = `<span>${P.e}</span><b>${P.n}</b>`; B.classList.add('end'); won(P.n); } };
    G.forEach((g, i) => g.onpointerdown = e => { e.preventDefault(); hit(i); });
    let down = false; B.onpointerdown = () => { down = true; }; B.onpointerup = B.onpointercancel = () => { down = false; };
    B.onpointermove = e => { if (!down) return; const el = document.elementFromPoint(e.clientX, e.clientY), g = el && el.closest && el.closest('.d'); if (g) hit(+g.dataset.i); };
    mark();
  }
  // ── rangoli (was muggu; owner, 23 Dec 2026): a grid of dots and a rangoli to draw over it, dot to dot; every muggu is new and the same all round (8 ways) ──
  function muggu() {
    const n = [5, 5, 5, 7, 7, 7, 9][lvl], c = (n - 1) / 2, key = (a, b) => a < b ? a + '-' + b : b + '-' + a, id = (x, y) => y * n + x;
    const sym = ([x, y]) => { const dx = x - c, dy = y - c; return [[dx, dy], [-dx, dy], [dx, -dy], [-dx, -dy], [dy, dx], [-dy, dx], [dy, -dx], [-dy, -dx]].map(([a, b]) => [a + c, b + c]); };
    const T = new Set(); let guard = 0;
    while (T.size < [12, 12, 24, 40, 48, 56, 72][lvl] && guard++ < 600) {
      const x = Math.floor(Math.random() * n), y = Math.floor(Math.random() * n), [dx, dy] = R([[1, 0], [0, 1], [1, 1], [1, -1], [1, 1], [1, -1]]), X = x + dx, Y = y + dy;
      if (X < 0 || Y < 0 || X >= n || Y >= n) continue;
      const A = sym([x, y]), Bq = sym([X, Y]); A.forEach((p, i) => T.add(key(id(p[0], p[1]), id(Bq[i][0], Bq[i][1])))); }
    const pos = i => [10 + (i % n) * 80 / (n - 1), 10 + Math.floor(i / n) * 80 / (n - 1)], seg = k => k.split('-').map(Number);
    const ink = ['#E8445A', '#F79A1E', '#2FB463', '#2C8CEB', '#8E44D9', '#FF6FA5'];
    setAsk('<span>✳️</span>', 'Draw the rangoli. Go from dot to dot.');
    B.className = 'mg'; B.innerHTML = `<svg viewBox="0 0 100 100">${[...T].map(k => { const [a, b] = seg(k).map(pos); return `<line data-k="${k}" x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}"/>`; }).join('')}${[...Array(n * n).keys()].map(i => `<circle data-i="${i}" cx="${pos(i)[0]}" cy="${pos(i)[1]}" r="2.6"/>`).join('')}</svg>`;
    const sv = B.querySelector('svg'); let last = null, got = 0, down = false; fitBox(sv);
    const at = e => { const r = sv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 100, y = (e.clientY - r.top) / r.height * 100; let best = null, bd = 1e9;
      for (let i = 0; i < n * n; i++) { const p = pos(i), d = Math.hypot(p[0] - x, p[1] - y); if (d < bd) { bd = d; best = i; } } return bd < 40 / (n - 1) * .9 ? best : null; };
    const go = i => { if (i === null) return; if (last !== null && i !== last) { const k = key(last, i), l = B.querySelector(`line[data-k="${k}"]`);
        if (l && !l.classList.contains('on')) { l.classList.add('on'); l.style.stroke = ink[got % ink.length]; got++; window.HPTING(520 + got * 12);
          if (got === T.size) { B.classList.add('end'); won('What a lovely rangoli'); } } }
      last = i; B.querySelectorAll('circle').forEach(cn => cn.classList.toggle('cur', +cn.dataset.i === i)); };
    sv.onpointerdown = e => { down = true; try { sv.setPointerCapture(e.pointerId); } catch (_) {} last = null; go(at(e)); };
    sv.onpointermove = e => { if (down) go(at(e)); }; sv.onpointerup = sv.onpointercancel = () => { down = false; };
  }

  // ── Maths (owner, 23 Dec 2026): add · take away · more or less · share – real things to count, numbers come in later levels; 6 levels each ──
  const ITEMS = () => { const f = EMO.filter(x => ['fruits', 'animals', 'birds'].includes(x.g)); return f.length ? f : EMO; };
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const heap = (x, n, cls = '', off = 0) => `<div class="heap ${cls}">${Array.from({ length: n }, (_, i) => `<i style="animation-delay:${off + i * .07}s">${pic(x)}</i>`).join('')}</div>`;
  function numOpts(ans, max, ok) {
    const set = new Set([ans]); let g = 0;
    while (set.size < 3 && g++ < 50) { const v = ans + R([-3, -2, -1, 1, 2, 3]); if (v >= 0 && v <= Math.max(max, ans + 3)) set.add(v); }
    const o = document.createElement('div'); o.className = 'opts';
    shuf([...set]).forEach(v => { const b = document.createElement('button'); b.type = 'button'; b.className = 'pic nb'; b.innerHTML = `<b>${v}</b>`;
      b.onclick = () => { if (v === ans) { b.classList.add('yes'); window.HPSAY(String(v)); ok(); } else no(b); }; o.appendChild(b); });
    return o; }
  function add() {
    const top = [0, 3, 5, 5, 10, 10, 10][lvl], a = rnd(1, top - 1), b = rnd(1, top - a), x = R(ITEMS()), sums = lvl >= 3, bare = lvl >= 6;
    setAsk('<span>➕</span>', 'How many altogether?');
    B.className = 'mth'; B.innerHTML = (bare ? '' : `<div class="eq">${heap(x, a)}<b class="op">+</b>${heap(x, b, 'late', .5 + a * .07)}</div>`) + (sums ? `<div class="sum">${a} + ${b} = <b class="q">?</b></div>` : '');
    B.appendChild(numOpts(a + b, top, () => { const q = B.querySelector('.q'); if (q) q.textContent = a + b; won(); }));
  }
  function minus() {
    const top = [0, 3, 5, 5, 10, 10, 10][lvl], n = rnd(2, top), k = rnd(1, n - 1), x = R(ITEMS()), sums = lvl >= 3, bare = lvl >= 6;
    setAsk('<span>➖</span>', 'How many are left?');
    B.className = 'mth'; B.innerHTML = (bare ? '' : heap(x, n, 'all')) + (sums ? `<div class="sum">${n} − ${k} = <b class="q">?</b></div>` : '');
    if (!bare) setTimeout(() => B.querySelectorAll('.heap i').forEach((el, i) => { if (i >= n - k) el.classList.add('go'); }), 900 + n * 70);
    B.appendChild(numOpts(n - k, top, () => { const q = B.querySelector('.q'); if (q) q.textContent = n - k; won(); }));
  }
  function compare() {
    const top = [0, 5, 5, 8, 10, 10, 20][lvl], gap = [0, 3, 2, 2, 1, 1, 1][lvl], less = lvl >= 3 && Math.random() < .5, digits = lvl >= 5, x = R(ITEMS());
    let a = rnd(1, top), b; do { b = rnd(1, top); } while (Math.abs(a - b) < gap);
    setAsk(`<span>${less ? '⬇️' : '⬆️'}</span>`, less ? 'Which has less?' : 'Which has more?');
    B.className = 'mth'; B.innerHTML = '<div class="two"></div>';
    [a, b].forEach(v => { const bt = document.createElement('button'); bt.type = 'button'; bt.className = 'side'; bt.innerHTML = digits ? `<b class="big">${v}</b>` : heap(x, v);
      bt.onclick = () => { if ((v === Math.max(a, b)) !== less) { bt.classList.add('yes'); won(); } else no(bt); }; B.firstChild.appendChild(bt); });
  }
  function share() {
    const f = [0, 2, 2, 2, 3, 3, 4][lvl], e = [0, 2, 3, 4, 2, 3, 3][lvl], x = R(EMO.filter(y => y.g === 'fruits')) || R(ITEMS()), kids = shuf(['🧒', '👧', '👦', '🧒🏽', '👧🏽', '👦🏽']).slice(0, f);
    let left = f * e; const got = Array(f).fill(0), askEach = lvl >= 4;
    setAsk('<span>➗</span>', 'Share them. Everyone gets the same.');
    B.className = 'mth'; B.innerHTML = heap(x, left, 'pile') + `<div class="plates">${kids.map((k, i) => `<button type="button" class="plate" data-i="${i}"><span class="kid">${k}</span><span class="on"></span></button>`).join('')}</div>`;
    B.querySelectorAll('.plate').forEach(pl => pl.onclick = () => { const i = +pl.dataset.i; if (!left) return;
      if (got[i] >= e || got[i] > Math.min(...got)) { no(pl); return; }
      got[i]++; left--; window.HPTING(500 + got[i] * 40); const it = B.querySelector('.pile i:not(.gone)'); if (it) it.classList.add('gone');
      pl.querySelector('.on').insertAdjacentHTML('beforeend', `<i>${pic(x)}</i>`);
      if (!left) { if (askEach) { setAsk('<span>➗</span>', 'How many does each one get?'); B.appendChild(numOpts(e, e + 3, () => won())); } else won(); } });
  }

  // ── Science (owner, 23 Dec 2026): grow a plant / life cycles · living or not · float or sink · weather clothes – 6 levels each ──
  function twoWay(items, sides, askT, icon, place) {      // one thing at a time, two big buttons; place(el, k) shows where it went
    let i = 0, wait = false; setAsk(`<span>${icon}</span>`, askT);
    B.className = 'sci'; B.innerHTML = `<div class="stage2"></div><div class="item"></div><div class="two">${sides.map((sd, k) => `<button type="button" class="side2" data-k="${k}">${sd[0]}</button>`).join('')}</div>`;
    const show = () => { wait = false; const it = items[i]; if (!it) return; B.querySelector('.item').innerHTML = `<b>${it[0]}</b>`; B.querySelector('.item b').classList.add('in'); };
    B.querySelectorAll('.side2').forEach(bt => bt.onclick = () => { const it = items[i]; if (!it || wait) return;
      if (+bt.dataset.k !== it[1]) { no(bt); return; }
      bt.classList.remove('yes'); void bt.offsetWidth; bt.classList.add('yes'); window.HPTING(560 + i * 30); place(it, +bt.dataset.k); i++; wait = true;
      if (i >= items.length) { B.querySelector('.item').innerHTML = ''; won(); } else setTimeout(show, 450); });
    show(); }
  function living() {
    const live = EMO.filter(x => ['animals', 'birds', 'sea', 'bugs', 'flowers', 'wild'].includes(x.g)), dead = EMO.filter(x => ['toys', 'travel', 'school', 'tools', 'kitchen', 'clothes'].includes(x.g));
    const n = [0, 4, 4, 6, 6, 8, 10][lvl], items = shuf([...shuf(live).slice(0, Math.ceil(n / 2)).map(x => [x.p, 0]), ...shuf(dead).slice(0, Math.floor(n / 2)).map(x => [x.p, 1])]);
    twoWay(items, [['🌱'], ['🪨']], 'Is it living or not living?', '🌱', (it, k) => { B.querySelectorAll('.side2')[k].insertAdjacentHTML('beforeend', `<i>${it[0]}</i>`); });
  }
  const FLOAT = ['🦆', '🍃', '🪵', '⚽', '🍎', '🛶', '🧽', '🪶', '🥥', '🎈', '🏐', '🍋'], SINK = ['🪨', '🔑', '🪙', '🥄', '⚓', '🔨', '💍', '🔩', '🧲', '✂️', '🔔', '🧱'];
  function float() {
    const n = [0, 3, 3, 4, 5, 6, 8][lvl], items = shuf([...shuf(FLOAT).slice(0, Math.ceil(n / 2)).map(x => [x, 0]), ...shuf(SINK).slice(0, Math.floor(n / 2)).map(x => [x, 1])]);
    twoWay(items, [['<span class="up">⬆️</span>'], ['<span class="dn">⬇️</span>']], 'Will it float or sink?', '💧', (it, k) => {
      const w = B.querySelector('.stage2'); w.insertAdjacentHTML('beforeend', `<i class="${k ? 'sink' : 'float'}" style="left:${8 + Math.random() * 80}%">${it[0]}</i>`); });
    B.querySelector('.stage2').classList.add('tub');
  }
  const CYCLES = [['🌰', '🌱', '🪴', '🌻'], ['🥚', '🐣', '🐥', '🐔'], ['🥚', '🐛', '🦋'], ['👶', '🧒', '🧑', '👵'], ['🌱', '🌿', '🌳', '🍎'], ['🫘', '🌱', '🌾', '🍚']];
  function grow() {
    if (lvl <= 2) {      // grow a plant: seed, water, sun – in that order
      const steps = [['🌰', 'Put the seed in the soil'], ['💧', 'Give it water'], ['☀️', 'Now the sun']], stage = ['', '🌰', '🌱', '🌻'];
      let k = 0; setAsk('<span>🌱</span>', steps[0][1]);
      B.className = 'sci'; B.innerHTML = `<div class="pot"><b class="plant"></b><i class="soil"></i></div><div class="opts">${shuf(steps.map((s2, i) => i)).map(i => `<button type="button" class="pic nb" data-i="${i}"><b>${steps[i][0]}</b></button>`).join('')}</div>`;
      B.querySelectorAll('.opts button').forEach(bt => bt.onclick = () => { if (+bt.dataset.i !== k) { no(bt); return; }
        bt.classList.add('yes'); bt.disabled = true; k++; const pl = B.querySelector('.plant'); pl.textContent = stage[k]; pl.classList.remove('pop'); void pl.offsetWidth; pl.classList.add('pop'); window.HPTING(600 + k * 60);
        if (k >= steps.length) won(); else setAsk('<span>🌱</span>', steps[k][1]); });
      return; }
    const c = R(CYCLES), order = c.slice(0, lvl >= 4 ? c.length : 3), extra = lvl >= 5 ? shuf(CYCLES.flat().filter(e => !c.includes(e))).slice(0, lvl - 4) : [];
    let k = 0; setAsk('<span>🔄</span>', 'Put them in order. What comes first?');
    B.className = 'sci'; B.innerHTML = `<div class="row2">${order.map(() => '<b class="slot"></b>').join('<i>➜</i>')}</div><div class="opts"></div>`;
    const o = B.querySelector('.opts');
    shuf(order.map((e, i) => i).concat(extra.map((e, j) => -1 - j))).forEach(i => { const bt = document.createElement('button'); bt.type = 'button'; bt.className = 'pic nb'; bt.innerHTML = `<b>${i >= 0 ? order[i] : extra[-1 - i]}</b>`;
      bt.onclick = () => { if (i !== k) { no(bt); return; } bt.classList.add('yes'); bt.style.visibility = 'hidden'; const sl = B.querySelectorAll('.slot')[k]; sl.textContent = order[i]; sl.classList.add('ok'); k++; window.HPTING(600 + k * 60); if (k >= order.length) won(); };
      o.appendChild(bt); });
  }
  const WEATHER = [['☀️', 'It is sunny. What does Sravani need?', ['🕶️', '🧢', '👒', '🩴'], ['☂️', '🧣', '🧤', '👢']], ['🌧️', 'It is raining. What does Sravani need?', ['☂️', '👢', '🧥'], ['🕶️', '🩴', '👒', '🧣']], ['❄️', 'It is cold. What does Sravani need?', ['🧣', '🧤', '🧥', '🥾'], ['🕶️', '🩴', '👒', '☂️']]];
  function weather() {
    const w = R(WEATHER), need = [0, 1, 1, 2, 2, 3, 3][lvl], spare = [0, 2, 2, 2, 3, 3, 4][lvl], good = shuf(w[2]).slice(0, need), bad = shuf(w[3]).slice(0, spare);
    let got = 0; setAsk(`<span>${w[0]}</span>`, w[1]);
    B.className = 'sci'; B.innerHTML = `<div class="sky2 ${w[0] === '☀️' ? 'sun' : w[0] === '🌧️' ? 'rain' : 'snow'}"><b>${w[0]}</b><img src="/assets/img/sravani-wave.svg" alt=""><span class="wear"></span></div><div class="opts"></div>`;
    const o = B.querySelector('.opts');
    shuf(good.concat(bad)).forEach(e => { const bt = document.createElement('button'); bt.type = 'button'; bt.className = 'pic nb'; bt.innerHTML = `<b>${e}</b>`;
      bt.onclick = () => { if (!good.includes(e)) { no(bt); return; } bt.classList.add('yes'); bt.disabled = true; bt.style.visibility = 'hidden'; B.querySelector('.wear').insertAdjacentHTML('beforeend', `<i>${e}</i>`); got++; window.HPTING(600 + got * 60); if (got >= need) won(); };
      o.appendChild(bt); });
  }
  const GAMES = { memory, odd, next, shadow, spot, lgrid, wsearch, maze, gun, dots, muggu, add, minus, compare, share, grow, living, float, weather };
  function round() { turn++; FITS = []; B.removeAttribute('style'); B.onpointerdown = B.onpointermove = B.onpointerup = null; $('#now').innerHTML = D.modes ? (D.modes.find(m => m[0] === sub) || D.modes[0])[1] : (lvl <= 3 ? '⭐'.repeat(lvl) : '🌟'.repeat(lvl - 3)); GAMES[D.game](); }
  $('#again').onclick = round;
  $('#lvdone a').onclick = e => { e.preventDefault(); $('#lvdone').close(); round(); };
  $('#lvdone [data-close]').addEventListener('click', round);
  $('#open').onclick = () => window.HPSHEET('pick');
  document.querySelectorAll('#pick [data-l]').forEach(b => { b.classList.toggle('on', +b.dataset.l === lvl); b.onclick = () => { lvl = +b.dataset.l; wins = 0; save(); document.querySelectorAll('#pick [data-l]').forEach(x => x.classList.toggle('on', x === b)); window.HPSHEET(null); round(); }; });
  document.querySelectorAll('#pick [data-m]').forEach(b => { b.classList.toggle('on', b.dataset.m === sub); b.onclick = () => { sub = b.dataset.m; save(); document.querySelectorAll('#pick [data-m]').forEach(x => x.classList.toggle('on', x === b)); window.HPSHEET(null); round(); }; });
  new ResizeObserver(() => { FITS.forEach(fn => fn()); if (B.classList.contains('grid')) fit(B.children.length, B.classList.contains('memo') ? 150 : 180); }).observe(B);
  round();
  if (/^(localhost|127\.)/.test(location.hostname)) window.hpTest = { lvl: () => lvl, total: () => total, round };
})();
