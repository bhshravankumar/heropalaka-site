/* HERO Palaka – Find it: many pictures, numbers or letters all over the screen; find every one that is asked for. Every round is new, and it slowly gets harder
   (more things, smaller, look-alike letters). No timer; a wrong tap only wiggles and says what it was. */
(function () {
  const $ = s => document.querySelector(s), D = window.GAME, F = $('#field'), ask = $('#ask'), R = a => a[Math.floor(Math.random() * a.length)];
  const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const G = D.groups.map(g => Object.assign({}, g, { w: g.w.filter(x => window.HPOK(x.p)) })).filter(g => g.w.length >= 4);
  const ALL = G.flatMap(g => g.w.map(x => Object.assign({ g: g.k, f: g.f }, x)));
  const INKS = ['#E8445A', '#F08C1A', '#2FB463', '#2C8CEB', '#8E44D9', '#E0457B', '#13A39A', '#C2410C'];
  const LOOK = { b: 'dpq', d: 'bpq', p: 'qbd', q: 'pdb', m: 'nw', n: 'mhu', u: 'nv', w: 'mv', E: 'FB', F: 'EP', O: 'QCD', Q: 'OG', C: 'GO', M: 'NW', W: 'MV', '6': '9', '9': '6', '1': '7', '7': '1', '3': '8', '8': '3', 'అ': 'ఆఅ', 'ఇ': 'ఈ', 'ఉ': 'ఊ', 'ఎ': 'ఏఐ', 'ఒ': 'ఓఔ', 'ద': 'ధథ', 'ప': 'ఫవ', 'బ': 'భ', 'చ': 'ఛ', 'ట': 'ఠ', 'డ': 'ఢ', 'ब': 'वक', 'व': 'ब', 'घ': 'धछ', 'ध': 'घ', 'भ': 'मस', 'म': 'भ', 'प': 'षय', 'ष': 'प', 'ड': 'ङड़', 'ङ': 'ड', 'थ': 'य', 'य': 'थप', 'द': 'ढ', 'ढ': 'द' };
  const SETS = { num: '0123456789'.split(''), cap: 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split(''), small: 'abcdefghijklmnopqrstuvwxyz'.split(''), te: D.te, hi: D.hi || [] };
  const COL = { r: 'red', b: 'blue', g: 'green', y: 'yellow', o: 'orange', p: 'pink', u: 'purple', n: 'brown', k: 'black', w: 'white' };
  let mode = localStorage.getItem('hp-find-mode') || 'mix', lvl = 1, wins = 0, turn = 0, need = 0, got = 0, total = +(localStorage.getItem('hp-find-n') || 0);
  const save = () => { try { localStorage.setItem('hp-find-mode', mode); localStorage.setItem('hp-find-n', total); } catch (_) {} };

  function make() {                              // → {say, show, targets:[thing], others:[thing]}; a thing: {p (picture) | t (text), n (its name)}
    const N = Math.min(8 + (lvl - 1) * 3, 30), k = Math.min(2 + Math.ceil(lvl / 2), 6), kinds = mode === 'mix' ? ['kind', 'kind', 'same', 'num', 'cap', 'small', 'col', 'te'] : [mode];
    const m = R(kinds), rest = N - k;
    if (['num', 'cap', 'small', 'te', 'hi'].includes(m)) {
      const S = SETS[m], c = R(S), like = (LOOK[c] || '').split('').filter(x => S.includes(x)), name = m === 'num' ? 'number ' + c : m === 'cap' ? 'letter ' + c : m === 'small' ? 'small ' + c : 'అక్షరం';
      const pool = S.filter(x => x !== c), oth = [];
      for (let i = 0; i < rest; i++) oth.push(lvl >= 3 && like.length && Math.random() < .45 ? R(like) : R(pool));
      const t = x => ({ t: x, n: m === 'num' ? 'number ' + x : m === 'te' || m === 'hi' ? x : 'letter ' + x, te: m === 'te' });
      return { say: m === 'te' || m === 'hi' ? 'Find every ' + c : 'Find every ' + name, show: `<b class="${m === 'te' ? 'te' : ''}">${c}</b>`, targets: Array(k).fill(0).map(() => t(c)), others: oth.map(t) };
    }
    if (m === 'col') {
      const cs = Object.keys(COL).filter(c => ALL.filter(x => x.c === c).length >= k), c = R(cs), yes = shuf(ALL.filter(x => x.c === c)).slice(0, k);
      return { say: 'Find all the ' + COL[c] + ' things', show: `<i class="dot" style="background:${D.cols[c]}"></i>`, targets: yes, others: shuf(ALL.filter(x => x.c && x.c !== c)).slice(0, rest) };
    }
    const groups = mode === 'mix' || mode === 'kind' || mode === 'same' ? G : G.filter(g => g.k === mode), g = R(groups);
    if (m === 'same' || (mode !== 'mix' && Math.random() < .5)) {    // one thing many times, among its own kind (harder) or among everything
      const x = R(g.w), near = lvl >= 3 || mode !== 'mix' ? g.w.filter(y => y.p !== x.p) : ALL.filter(y => y.p !== x.p && y.n !== x.n);
      return { say: 'Find every ' + x.n.toLowerCase(), show: pic(x), targets: Array(k).fill(x), others: shuf(near.length >= 3 ? near : ALL.filter(y => y.p !== x.p)).slice(0, rest).concat([]).map(y => y) };
    }
    const names = new Set(g.w.map(x => x.n)), pics = new Set(g.w.map(x => x.p));
    return { say: 'Find all the ' + g.n.toLowerCase(), show: `<span>${g.i}</span><em>${g.n}</em>`, targets: shuf(g.w).slice(0, k), others: shuf(ALL.filter(y => y.f !== g.f && !names.has(y.n) && !pics.has(y.p))).slice(0, rest) };
  }
  const pic = x => x.t !== undefined ? `<b class="${x.te ? 'te' : ''}" style="color:${R(INKS)}">${x.t}</b>` : /^</.test(x.p) ? x.p : `<span>${x.p}</span>`;

  function round() {
    turn++; const r = make(), all = shuf(r.targets.map(x => [x, 1]).concat(r.others.map(x => [x, 0]))), n = all.length;
    need = r.targets.length; got = 0; $('#next2').hidden = true;
    const w = F.clientWidth, h = F.clientHeight; let cols = 1, best = 0;
    for (let c = 1; c <= n; c++) { const rr = Math.ceil(n / c), s = Math.min(w / c, h / rr); if (s > best) { best = s; cols = c; } }
    const rows = Math.ceil(n / cols), cw = w / cols, ch = h / rows, sz = Math.min(cw, ch, 150), cells = shuf([...Array(cols * rows).keys()]).slice(0, n);
    F.innerHTML = ''; F.style.setProperty('--s', Math.floor(sz * .78) + 'px');
    all.forEach(([x, yes], i) => {
      const b = document.createElement('button'), c = cells[i], s = sz * (.7 + Math.random() * .2);
      b.type = 'button'; b.className = 'fd'; b.innerHTML = pic(x); b.setAttribute('aria-label', x.n);
      const m = s * .12, cl = (v, hi) => Math.max(m, Math.min(hi - s - m, v));
      b.style.cssText = `width:${s}px;height:${s}px;font-size:${s * .62}px;left:${cl((c % cols) * cw + (cw - s) / 2 + (Math.random() - .5) * (cw - s) * .9, w)}px;top:${cl(Math.floor(c / cols) * ch + (ch - s) / 2 + (Math.random() - .5) * (ch - s) * .9, h)}px;--r:${(Math.random() - .5) * (lvl > 2 ? 40 : 16)}deg;animation-delay:${i * .025}s`;
      b.onclick = () => tap(b, x, yes); F.appendChild(b);
    });
    ask.innerHTML = `<span class="q">${r.show}</span><span class="cnt">${'<i></i>'.repeat(need)}</span>`; ask.onclick = () => window.HPSAY(r.say); $('#hint').textContent = r.say; window.HPSAY(r.say);
    $('#now').textContent = (D.modes.find(x => x[0] === mode) || D.modes[0])[1]; $('#lv').textContent = lvl;
  }
  function tap(b, x, yes) {
    if (b.classList.contains('got') || got >= need) return;
    if (!yes) { b.classList.remove('no'); void b.offsetWidth; b.classList.add('no'); window.HPSAY(x.te ? x.t : x.n); window.HPTING(300); return; }
    b.classList.add('got'); got++; ask.querySelectorAll('.cnt i')[got - 1].classList.add('on'); window.HPTING(600 + got * 90);
    if (got === need) {
      wins++; total++; save(); window.HPSTAR('find', total - 1); const t = window.HPWELL(), k = turn; window.HPSAY(t);
      if (wins % 2 === 0 && lvl < 9) lvl++;
      if (wins % 8 === 0) { window.HPDONE(8); return; }
      setTimeout(() => { if (k === turn) round(); }, 1900);
    }
  }
  $('#lvdone a').onclick = e => { e.preventDefault(); $('#lvdone').close(); round(); };
  $('#lvdone [data-close]').addEventListener('click', round);
  $('#again').onclick = round;
  $('#open').onclick = () => window.HPSHEET('pick');
  document.querySelectorAll('#pick [data-m]').forEach(b => { b.classList.toggle('on', b.dataset.m === mode); b.onclick = () => { mode = b.dataset.m; lvl = 1; wins = 0; save(); document.querySelectorAll('#pick [data-m]').forEach(y => y.classList.toggle('on', y === b)); window.HPSHEET(null); round(); }; });
  document.querySelectorAll('#pick [data-l]').forEach(b => b.onclick = () => { lvl = +b.dataset.l; wins = 0; window.HPSHEET(null); round(); });
  let rt = 0, lw = 0, lh = 0; new ResizeObserver(() => { clearTimeout(rt); rt = setTimeout(() => { const w = F.clientWidth, h = F.clientHeight; if (!w || !h) return; const big = Math.abs(w - lw) > lw * .15 || Math.abs(h - lh) > lh * .15; lw = w; lh = h; if (big && (got < need || !need)) round(); }, 200); }).observe(F);
  if (/^(localhost|127\.)/.test(location.hostname)) window.hpTest = { lvl: () => lvl, need: () => need, got: () => got, total: () => total, mode: () => mode, groups: () => G.length };
})();
