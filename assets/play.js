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
  const LOOK = { b: 'dpq', d: 'bpq', p: 'qbd', q: 'pdb', m: 'nw', n: 'mhu', u: 'nv', w: 'mv', E: 'FB', F: 'EP', O: 'QCD', Q: 'OG', C: 'GO', M: 'NW', W: 'MV', '6': '9', '9': '6', '1': '7', '7': '1', '3': '8', '8': '3', 'ఇ': 'ఈ', 'ఉ': 'ఊ', 'ఎ': 'ఏఐ', 'ఒ': 'ఓఔ', 'ద': 'ధథ', 'ప': 'ఫవ', 'బ': 'భ', 'చ': 'ఛ', 'ట': 'ఠ', 'డ': 'ఢ' };
  const SETS = { cap: 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split(''), small: 'abcdefghijklmnopqrstuvwxyz'.split(''), num: '0123456789'.split(''), te: D.te || [] };
  const K = 'hp-' + D.key;
  let lvl = +(localStorage.getItem(K + '-lv') || 1), wins = 0, turn = 0, total = +(localStorage.getItem(K + '-n') || 0), sub = localStorage.getItem(K + '-m') || (D.modes ? D.modes[0][0] : '');
  const save = () => { try { localStorage.setItem(K + '-lv', lvl); localStorage.setItem(K + '-n', total); localStorage.setItem(K + '-m', sub); } catch (_) {} };
  const say = t => { $('#hint').textContent = t; window.HPSAY(t); };
  const setAsk = (html, t) => { ask.hidden = false; ask.innerHTML = html; ask.onclick = () => window.HPSAY(t); say(t); };
  const no = b => { b.classList.remove('no'); void b.offsetWidth; b.classList.add('no'); window.HPTING(300); window.HPSRAVANI('again'); };
  function won(words) {
    wins++; total++; save(); window.HPSTAR(D.key, total - 1); const t = window.HPWELL(), k = turn; window.HPSAY((words ? words + '! ' : '') + t);
    if (wins % 3 === 0 && lvl < 3) { lvl++; save(); }
    if (wins % 8 === 0) { window.HPDONE(8); return; }
    setTimeout(() => { if (k === turn) round(); }, 2000);
  }
  const fit = (n, max) => window.HPFIT(B, n, max);
  function cards(list, max, cls) { B.className = 'grid ' + (cls || ''); B.innerHTML = ''; list.forEach((h, i) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'pic'; b.innerHTML = h; b.style.animationDelay = i * .04 + 's'; B.appendChild(b); }); fit(list.length, max); return [...B.children]; }

  // ── memory: turn two cards; the same picture stays open ──
  function memory() {
    const n = [3, 4, 6, 8][lvl] || 8, g = R(G.filter(x => x.w.length >= n)), w = shuf(g.w).slice(0, n), deck = shuf(w.concat(w));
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
    const n = [3, 3, 4, 5][lvl], g = R(G.filter(x => x.w.length >= n)), same = shuf(g.w).slice(0, n), other = R(ALL.filter(x => x.f !== g.f)), all = shuf(same.concat([other]));
    setAsk('🤔', 'Which one is different?');
    cards(all.map(pic), 180).forEach((b, i) => b.onclick = () => { if (all[i] === other) { b.classList.add('yes'); won('The ' + other.n.toLowerCase() + ' is not in ' + g.n.toLowerCase()); } else { window.HPSAY(all[i].n); no(b); } });
  }
  // ── what comes next: a pattern, then three to choose from ──
  function next() {
    const unit = R([['AB'], ['AB'], ['AAB', 'ABB', 'AB'], ['ABC', 'AABB', 'ABBC', 'ABC']][lvl]), rep = unit.repeat(6), long = rep.slice(0, [5, 5, 6, 7][lvl]), ans = rep[long.length];
    const g = R(G.filter(x => x.w.length >= 4)), pick = shuf(g.w).slice(0, 3), map = { A: pick[0], B: pick[1], C: pick[2] };
    setAsk('❓', 'What comes next?');
    const opts = shuf([map.A, map.B, map.C].filter((x, i, a) => a.indexOf(x) === i).slice(0, 3));
    B.className = 'next'; B.innerHTML = `<div class="row">${long.split('').map((c, i) => `<b style="animation-delay:${i * .12}s">${pic(map[c])}</b>`).join('')}<b class="q">?</b></div><div class="opts"></div>`;
    const o = B.querySelector('.opts');
    opts.forEach(x => { const b = document.createElement('button'); b.type = 'button'; b.className = 'pic'; b.innerHTML = pic(x); b.onclick = () => { if (x === map[ans]) { b.classList.add('yes'); const q = B.querySelector('.q'); q.innerHTML = pic(x); q.classList.add('ok'); won(); } else no(b); }; o.appendChild(b); });
  }
  // ── shadows: which picture makes this shadow? ──
  function shadow() {
    const n = [3, 3, 4, 5][lvl], g = R(G), x = R(EMO.filter(y => y.g === g.k)) || R(EMO), others = shuf((lvl >= 2 ? EMO.filter(y => y.g === x.g) : EMO).filter(y => y.p !== x.p)).slice(0, n - 1), all = shuf(others.concat([x]));
    setAsk(`<span class="shd">${x.p}</span>`, 'Whose shadow is this?');
    cards(all.map(pic), 170).forEach((b, i) => b.onclick = () => { if (all[i] === x) { b.classList.add('yes'); ask.querySelector('.shd').classList.add('lit'); won(x.n); } else { window.HPSAY(all[i].n); no(b); } });
  }
  // ── spot the difference: two pictures of a shelf; tap what changed on the right ──
  function spot() {
    const n = [6, 6, 9, 12][lvl], d = [1, 1, 2, 3][lvl], g = R(G.filter(x => x.w.length >= n + d)), base = shuf(g.w).slice(0, n), spare = g.w.filter(x => !base.includes(x)), ch = shuf([...Array(n).keys()]).slice(0, d);
    const right = base.slice(); ch.forEach((k, j) => { right[k] = spare[j % spare.length]; });
    setAsk(`<span>👀</span><span class="cnt">${'<i></i>'.repeat(d)}</span>`, d > 1 ? 'Find ' + d + ' changes in the second picture' : 'What changed in the second picture?');
    const cols = n === 6 ? 3 : n === 9 ? 3 : 4;
    B.className = 'spot'; B.innerHTML = `<div class="pane" style="--c:${cols}">${base.map(x => `<b>${pic(x)}</b>`).join('')}</div><div class="pane two" style="--c:${cols}">${right.map((x, i) => `<button type="button" data-i="${i}">${pic(x)}</button>`).join('')}</div>`;
    let got = 0;
    B.querySelectorAll('.two button').forEach(b => b.onclick = () => { const i = +b.dataset.i; if (b.classList.contains('yes')) return; if (ch.includes(i)) { b.classList.add('yes'); B.querySelectorAll('.pane:not(.two) b')[i].classList.add('yes'); ask.querySelectorAll('.cnt i')[got].classList.add('on'); window.HPTING(700 + got * 100); if (++got === d) won(); } else no(b); });
  }
  // ── letter grid: every one of this letter in the grid ──
  function lgrid() {
    const S = SETS[sub] || SETS.cap, size = [4, 4, 5, 6][lvl], c = R(S), like = (LOOK[c] || '').split('').filter(x => S.includes(x)), k = Math.min(3 + lvl, 7), cells = [];
    for (let i = 0; i < size * size; i++) cells.push(i < k ? c : lvl >= 2 && like.length && Math.random() < .4 ? R(like) : R(S.filter(x => x !== c)));
    const g = shuf(cells), te = sub === 'te';
    setAsk(`<b class="${te ? 'te' : ''}">${c}</b><span class="cnt">${'<i></i>'.repeat(k)}</span>`, te ? 'Find every ' + c : 'Find every ' + (sub === 'num' ? 'number ' : sub === 'small' ? 'small ' : 'letter ') + c);
    B.className = 'lg' + (te ? ' te' : ''); B.style.setProperty('--n', size); B.innerHTML = g.map(x => `<button type="button" style="color:${R(INKS)}">${x}</button>`).join('');
    let got = 0;
    B.querySelectorAll('button').forEach((b, i) => b.onclick = () => { if (b.classList.contains('yes')) return; if (g[i] === c) { b.classList.add('yes'); ask.querySelectorAll('.cnt i')[got].classList.add('on'); window.HPTING(600 + got * 80); if (++got === k) won(); } else { no(b); window.HPSAY(te ? g[i] : g[i]); } });
  }
  // ── word search: short words with their pictures, hidden across and down; touch the first letter and slide to the last ──
  function wsearch() {
    const size = [5, 5, 6, 7][lvl], nw = [2, 2, 3, 4][lvl], pool = shuf(EMO.filter(x => /^[A-Za-z]{3,}$/.test(x.n) && x.n.length <= size)).filter((x, i, a) => a.findIndex(y => y.n === x.n) === i);
    let grid, placed;
    for (let tries = 0; tries < 60; tries++) {
      grid = Array(size * size).fill(''); placed = [];
      for (const x of pool) {
        if (placed.length === nw) break;
        const w = x.n.toUpperCase(), dirs = lvl >= 3 ? [[1, 0], [0, 1], [1, 1]] : [[1, 0], [0, 1]];
        for (let t = 0; t < 40; t++) {
          const [dx, dy] = R(dirs), x0 = Math.floor(Math.random() * (size - dx * (w.length - 1))), y0 = Math.floor(Math.random() * (size - dy * (w.length - 1)));
          const at = [...w].map((_, i) => (y0 + dy * i) * size + x0 + dx * i);
          if (at.every((p, i) => !grid[p] || grid[p] === w[i])) { at.forEach((p, i) => grid[p] = w[i]); placed.push({ x, w, at }); break; }
        }
      }
      if (placed.length === nw) break;
    }
    const AZ = 'ABCDEFGHIJKLMNOPRSTUWY';
    grid = grid.map(c => c || R(AZ));
    setAsk('<span>🔎</span>', 'Find the words. Slide your finger from the first letter to the last.');
    B.className = 'ws'; B.innerHTML = `<div class="wl">${placed.map((p, i) => `<button type="button" data-i="${i}">${pic(p.x)}<em>${p.w}</em></button>`).join('')}</div><div class="lg ws-g" style="--n:${size}">${grid.map((c, i) => `<button type="button" data-p="${i}">${c}</button>`).join('')}</div>`;
    const cells = [...B.querySelectorAll('.ws-g button')], L = B.querySelector('.ws-g'); let a = null, got = 0, line = [];
    B.querySelectorAll('.wl button').forEach(b => b.onclick = () => window.HPSAY(placed[+b.dataset.i].x.n + '. ' + placed[+b.dataset.i].w.split('').join(', ')));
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
    const n = [4, 5, 7, 9][lvl], wall = Array(n * n).fill(0).map(() => [1, 1, 1, 1]), seen = new Set([0]), st = [0];      // walls: top right bottom left
    while (st.length) { const c = st[st.length - 1], x = c % n, y = Math.floor(c / n), nb = [[0, -1, 0, 2], [1, 0, 1, 3], [0, 1, 2, 0], [-1, 0, 3, 1]].map(([dx, dy, a, b]) => [x + dx, y + dy, a, b]).filter(([X, Y]) => X >= 0 && Y >= 0 && X < n && Y < n && !seen.has(Y * n + X));
      if (!nb.length) { st.pop(); continue; } const [X, Y, a, b] = R(nb), q = Y * n + X; wall[c][a] = 0; wall[q][b] = 0; seen.add(q); st.push(q); }
    const pair = R([['🐰', '🥕'], ['🐭', '🧀'], ['🐶', '🦴'], ['🐝', '🌻'], ['🐵', '🍌'], ['🐻', '🍯'], ['🐔', '🌽'], ['🐟', '🐚'], ['🚗', '🏠'], ['🐘', '🍉']].filter(p => window.HPOK(p[0]) && window.HPOK(p[1])));
    setAsk(`<span>${pair[0]} → ${pair[1]}</span>`, 'Help it find the way');
    B.className = 'mz'; B.style.setProperty('--n', n);
    B.innerHTML = wall.map((w, i) => `<i data-c="${i}" style="border-width:${w.map(v => v ? 'var(--w)' : '0').join(' ')}">${i === n * n - 1 ? `<span>${pair[1]}</span>` : ''}</i>`).join('') + `<b class="me">${pair[0]}</b>`;
    let at = 0, trail = [0]; const me = B.querySelector('.me'), cell = [...B.querySelectorAll('i')];
    const put = () => { if (Math.abs(B.offsetHeight - B.offsetWidth) > 2) B.style.height = B.offsetWidth + 'px'; const c = cell[at]; me.style.transform = `translate(${c.offsetLeft}px,${c.offsetTop}px)`; me.style.width = me.style.height = c.offsetWidth + 'px'; cell.forEach((x, i) => x.classList.toggle('on', trail.includes(i))); };
    const can = (p, q) => { const x = p % n, y = Math.floor(p / n), X = q % n, Y = Math.floor(q / n); if (Math.abs(x - X) + Math.abs(y - Y) !== 1) return false; return !wall[p][X > x ? 1 : X < x ? 3 : Y > y ? 2 : 0]; };
    const go = q => { if (q === null || q === at || !can(at, q)) return; if (trail[trail.length - 2] === q) trail.pop(); else trail.push(q); at = q; put(); window.HPTING(500 + trail.length * 8); if (at === n * n - 1) { B.onpointermove = null; won(); } };
    const under = e => { const el = document.elementFromPoint(e.clientX, e.clientY), c = el && el.closest && el.closest('[data-c]'); return c && B.contains(c) ? +c.dataset.c : null; };
    let down = false; B.onpointerdown = e => { down = true; try { B.setPointerCapture(e.pointerId); } catch (_) {} go(under(e)); };
    B.onpointermove = e => { if (down) go(under(e)); }; B.onpointerup = B.onpointercancel = () => { down = false; };
    requestAnimationFrame(put); new ResizeObserver(put).observe(B);
  }

  const GAMES = { memory, odd, next, shadow, spot, lgrid, wsearch, maze };
  function round() { turn++; B.removeAttribute('style'); B.onpointerdown = B.onpointermove = B.onpointerup = null; $('#now').innerHTML = D.modes ? (D.modes.find(m => m[0] === sub) || D.modes[0])[1] : '⭐'.repeat(lvl); GAMES[D.game](); }
  $('#again').onclick = round;
  $('#lvdone a').onclick = e => { e.preventDefault(); $('#lvdone').close(); round(); };
  $('#lvdone [data-close]').addEventListener('click', round);
  $('#open').onclick = () => window.HPSHEET('pick');
  document.querySelectorAll('#pick [data-l]').forEach(b => { b.classList.toggle('on', +b.dataset.l === lvl); b.onclick = () => { lvl = +b.dataset.l; wins = 0; save(); document.querySelectorAll('#pick [data-l]').forEach(x => x.classList.toggle('on', x === b)); window.HPSHEET(null); round(); }; });
  document.querySelectorAll('#pick [data-m]').forEach(b => { b.classList.toggle('on', b.dataset.m === sub); b.onclick = () => { sub = b.dataset.m; save(); document.querySelectorAll('#pick [data-m]').forEach(x => x.classList.toggle('on', x === b)); window.HPSHEET(null); round(); }; });
  new ResizeObserver(() => { if (B.classList.contains('grid')) fit(B.children.length, B.classList.contains('memo') ? 150 : 180); }).observe(B);
  round();
  if (/^(localhost|127\.)/.test(location.hostname)) window.hpTest = { lvl: () => lvl, total: () => total, round };
})();
