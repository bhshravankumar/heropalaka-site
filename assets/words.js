/* HERO Palaka – Words and Colours: look (tap, hear the name) → find (three to choose from) → colours also: put things in the right bucket. No timers, no wrong marks. */
(function () {
  const $ = s => document.querySelector(s), D = window.GAME, box = $('#pics'), ask = $('#ask'), shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  let si = 0, mode = 'see', seen, queue, cur, n = 1, turn = 0, busy = false;
  const set = () => D.sets[si], base = i => D.sets.slice(0, i).reduce((a, x) => a + x.w.length, 0), first = () => document.createElement('button');
  const blob = c => `<svg viewBox="0 0 100 100"><path d="M50 8C70 4 78 20 88 34C100 52 90 66 84 78C74 94 58 88 46 92C28 96 14 86 10 68C6 52 14 44 18 32C24 14 34 12 50 8Z" fill="${c}" stroke="${c === '#FFFFFF' ? '#B9B19E' : 'rgba(0,0,0,.18)'}" stroke-width="2.5"/></svg>`;
  const face = w => w.c ? blob(w.c) : w.p.length > 9 ? w.p : `<span>${w.p}</span>`;
  function card(w, label) { const b = first(); b.type = 'button'; b.className = 'pic'; b.setAttribute('aria-label', w.n); b.innerHTML = face(w) + (label ? `<em>${w.n}</em>` : ''); return b; }
  function grid(a) { box.className = ''; box.innerHTML = ''; a.forEach((b, i) => { b.style.animationDelay = i * .04 + 's'; box.appendChild(b); }); n = a.length; window.HPFIT(box, n, 190); }
  function start(m) {
    mode = m; turn++; busy = false; $('#next2').hidden = true; ask.hidden = m === 'see'; ['see', 'find', 'sort'].forEach(k => { const b = $('#m-' + k); if (b) b.classList.toggle('on', k === m); });
    if ($('#now')) { $('#now').textContent = set().i; document.querySelectorAll('#pick button').forEach((b, i) => b.classList.toggle('on', i === si)); }
    if (m === 'see') { seen = new Set(); grid(set().w.map((w, i) => { const b = card(w, true); b.onclick = () => { seen.add(i); b.classList.add('seen'); b.classList.remove('jump'); void b.offsetWidth; b.classList.add('jump'); window.HPSAY(w.n); $('#hint').textContent = w.n; if (seen.size === set().w.length) $('#next2').hidden = false; }; return b; })); box.firstChild.classList.add('tapme'); box.addEventListener('click', () => box.querySelectorAll('.tapme').forEach(x => x.classList.remove('tapme')), { once: true }); return; }
    queue = m === 'find' ? shuf(set().w.map((_, i) => i)) : shuf(set().w.map((_, i) => i)).slice(0, 8); next();
  }
  function next() {
    if (!queue.length) { finish(); return; }
    cur = queue.shift(); busy = false; const W = set().w, o = shuf([cur].concat(shuf(W.map((_, i) => i).filter(i => i !== cur)).slice(0, 2)));
    if (mode === 'find') { grid(o.map(i => { const b = card(W[i], false); b.onclick = () => pick(b, i); return b; })); q(W[cur].n); }
    else sort(o, W);
  }
  function q(name) { const t = D.ask + (D.key === 'colours' ? name.toLowerCase() : name.toLowerCase() + '?'); ask.innerHTML = '🔊 ' + name; const say = /s$/.test(name) && D.key === 'words' ? t.replace('is', 'are') : t; ask.onclick = () => window.HPSAY(say); $('#hint').textContent = t; window.HPSAY(say); }
  function right(b) { busy = true; b.classList.add('yes'); window.HPSTAR(D.key, base(si) + cur); const w = window.HPWELL(), k = turn; window.HPSAY(set().w[cur].n + '! ' + w); setTimeout(() => { if (k === turn) next(); }, 2000); }
  function wrong(b) { b.classList.remove('no'); void b.offsetWidth; b.classList.add('no'); window.HPSRAVANI('again'); setTimeout(() => !busy && ask.onclick && ask.onclick(), 700); }
  function pick(b, i) { if (busy) return; if (i === cur) right(b); else { window.HPSAY(set().w[i].n); wrong(b); } }

  // sorting: drag the thing to its bucket, or just tap the bucket
  function sort(o, W) {
    const t = W[cur].t, thing = t[Math.floor(Math.random() * t.length)]; box.className = 'sorting'; box.style.paddingInline = ''; box.innerHTML = `<div class="thg"><span>${thing}</span></div><div class="bks">${o.map(i => `<button type="button" data-i="${i}" aria-label="${W[i].n}"><svg viewBox="0 0 100 100"><path d="M22 34Q50 -14 78 34" fill="none" stroke="#8A8F98" stroke-width="5"/><path d="M10 34H90L80 94H20Z" fill="${W[i].c}" stroke="${W[i].c === '#FFFFFF' ? '#B9B19E' : 'rgba(0,0,0,.25)'}" stroke-width="4" stroke-linejoin="round"/><path d="M6 28H94V42H6Z" fill="${W[i].c}" stroke="${W[i].c === '#FFFFFF' ? '#B9B19E' : 'rgba(0,0,0,.25)'}" stroke-width="4" stroke-linejoin="round"/></svg></button>`).join('')}</div>`;
    ask.innerHTML = '🔊 ' + W[cur].n; ask.onclick = () => window.HPSAY('Put it in the ' + W[cur].n.toLowerCase() + ' bucket'); $('#hint').textContent = 'Put it in the ' + W[cur].n.toLowerCase() + ' bucket'; ask.onclick();
    const th = box.querySelector('.thg'); let at = null;
    const into = b => { if (busy) return; if (+b.dataset.i === cur) { const a = th.getBoundingClientRect(), z = b.getBoundingClientRect(), c = th.dx || [0, 0]; th.style.transition = 'transform .35s'; th.style.transform = `translate(${c[0] + z.left + z.width / 2 - a.left - a.width / 2}px,${c[1] + z.top + z.height * .4 - a.top - a.height / 2}px) scale(.35)`; right(b); } else { back(); wrong(b); } };
    const back = () => { th.style.transition = 'transform .3s'; th.style.transform = ''; th.dx = null; };
    box.querySelectorAll('.bks button').forEach(b => b.onclick = () => into(b));
    th.onpointerdown = e => { if (busy) return; at = [e.clientX, e.clientY]; try { th.setPointerCapture(e.pointerId); } catch (_) {} th.style.transition = ''; };
    th.onpointermove = e => { if (!at || busy) return; th.dx = [e.clientX - at[0], e.clientY - at[1]]; th.style.transform = `translate(${th.dx[0]}px,${th.dx[1]}px) scale(1.1)`; };
    th.onpointerup = th.onpointercancel = e => { if (!at || busy) return; at = null; let b = null, m = 1e9; box.querySelectorAll('.bks button').forEach(x => { const z = x.getBoundingClientRect(), d = Math.hypot(e.clientX - z.left - z.width / 2, e.clientY - z.top - z.height / 2); if (d < m) { m = d; b = x; } }); if (e.type === 'pointerup' && m < b.offsetWidth * .85) into(b); else back(); };
  }
  function finish() {
    const last = si === D.sets.length - 1, go = $('#lvdone a'); window.HPDONE(set().w.length);
    go.onclick = e => { if (mode === 'find' && $('#m-sort')) { e.preventDefault(); $('#lvdone').close(); start('sort'); } else if (!last) { e.preventDefault(); $('#lvdone').close(); si++; start('see'); } };
  }
  $('#lvdone [data-close]').addEventListener('click', () => start(mode));
  $('#next2').onclick = () => start('find'); $('#again').onclick = () => start(mode);
  ['see', 'find', 'sort'].forEach(k => { const b = $('#m-' + k); if (b) b.onclick = () => start(k); });
  if ($('#open')) { $('#open').onclick = () => window.HPSHEET('pick'); document.querySelectorAll('#pick button').forEach((b, i) => b.onclick = () => { si = i; window.HPSHEET(null); window.HPSAY(set().n); start('see'); }); }
  new ResizeObserver(() => { if (mode !== 'sort') window.HPFIT(box, n, 190); }).observe(box);
  start('see');
  if (/^(localhost|127\.)/.test(location.hostname)) window.hpTest = { cur: () => cur, mode: () => mode, set: () => si };
})();
