/* HERO Palaka – Puzzle: 4, 6 or 9 big pieces of our own pictures. Drag a piece near its place and it clicks in. */
(function () {
  const $ = s => document.querySelector(s), D = window.GAME, stage = $('.stage'), board = $('#board'), V = 200;
  let idx = 0, cut = 4, P = [], left = 0, B = 0, cw, ch, cols, rows, z = 1; try { const c = +localStorage.getItem('hp-cut'); if ([4, 6, 9].includes(c)) cut = c; } catch (_) {}
  const svg = i => `<svg viewBox="0 0 200 200">${D.pics[i].s}</svg>`, M = .27;                  // M: room round a piece for its knobs
  function edge(x1, y1, x2, y2, s) {     // from corner to corner; s = 1 knob out, -1 in, 0 straight
    if (!s) return `L${x2} ${y2}`; const K = Math.min(V / cols, V / rows), L = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / L, uy = (y2 - y1) / L, nx = uy * s, ny = -ux * s, mid = L / 2, p = (a, b) => `${(x1 + ux * (mid + a * K) + nx * b * K).toFixed(1)} ${(y1 + uy * (mid + a * K) + ny * b * K).toFixed(1)}`;
    return `L${p(-.1, 0)}C${p(-.03, .05)} ${p(-.2, .24)} ${p(0, .24)}C${p(.2, .24)} ${p(.03, .05)} ${p(.1, 0)}L${x2} ${y2}`;
  }
  function load(i) {
    idx = (i + D.pics.length) % D.pics.length; [cols, rows] = { 4: [2, 2], 6: [3, 2], 9: [3, 3] }[cut]; $('#next2').hidden = true; $('#now').innerHTML = svg(idx); $('#hint').textContent = D.pics[idx].n; window.HPSAY(D.pics[idx].n);
    stage.querySelectorAll('.pc').forEach(x => x.remove()); board.className = ''; stage.classList.remove('whole'); cw = V / cols; ch = V / rows; left = cut; const K = Math.min(cw, ch) * M, H = [], U = [], sg = () => Math.random() < .5 ? 1 : -1;
    for (let r = 0; r <= rows; r++) H.push([...Array(cols)].map(() => r && r < rows ? sg() : 0)); for (let r = 0; r < rows; r++) U.push([...Array(cols + 1)].map((_, c) => c && c < cols ? sg() : 0));
    let lines = ''; P = []; for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const x = c * cw, y = r * ch, X = x + cw, Y = y + ch, d = `M${x} ${y}` + edge(x, y, X, y, -H[r][c]) + edge(X, y, X, Y, U[r][c + 1]) + edge(X, Y, x, Y, H[r + 1][c]) + edge(x, Y, x, y, -U[r][c]) + 'Z', id = `c${r}${c}`, e = document.createElement('div');
      lines += `<path d="${d}"/>`; e.className = 'pc'; e.innerHTML = `<svg viewBox="${x - K} ${y - K} ${cw + 2 * K} ${ch + 2 * K}"><clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})">${D.pics[idx].s}</g><path class="rim" d="${d}" fill="none" stroke="#fff" stroke-width="2"/><path d="${d}" fill="none" stroke="rgba(60,40,20,.45)" stroke-width="1"/></svg>`;
      const q = { e, r, c, in: false, rot: Math.random() }; drag(q); stage.appendChild(e); P.push(q);
    }
    board.innerHTML = `<svg viewBox="0 0 200 200"><g opacity=".16">${D.pics[idx].s}</g><g fill="none" stroke="#9FB3C6" stroke-width="1.6" stroke-dasharray="4 3">${lines}</g></svg>`;
    const o = P.map((_, k) => k).sort(() => Math.random() - .5); P.forEach((q, k) => q.slot = o[k]); if (o.every((v, k) => v === k)) P.reverse().forEach((q, k) => q.slot = k); place();
  }
  function place() {                      // board first; the pieces wait below it (or beside it), smaller if they must
    const W = stage.clientWidth, H = stage.clientHeight; if (!W || !H || !P.length) return; const wide = W > H * 1.15; B = Math.floor(wide ? Math.min(H - 16, W * .56) : Math.min(W - 16, H * .58)); const x0 = wide ? 10 : (W - B) / 2, y0 = wide ? (H - B) / 2 : 8;
    board.style.cssText = `left:${x0}px;top:${y0}px;width:${B}px;height:${B}px`; const f = B / V, w = cw * f, h = ch * f, T = wide ? [x0 + B + 8, 6, W - x0 - B - 14, H - 12] : [6, y0 + B + 8, W - 12, H - y0 - B - 14]; let best = [0, 1];
    for (let c = 1; c <= cut; c++) { const r = Math.ceil(cut / c), s = Math.min(T[2] / c / (w + 1.8 * Math.min(w, h) * M), T[3] / r / (h + 1.8 * Math.min(w, h) * M), 1); if (s > best[0]) best = [s, c]; }
    z = best[0]; const tc = best[1], tr = Math.ceil(cut / tc), K = Math.min(w, h) * M;
    P.forEach(q => { q.W = w + 2 * K; q.H = h + 2 * K; q.hx = x0 + q.c * w - K; q.hy = y0 + q.r * h - K; const sc = q.slot % tc, sr = Math.floor(q.slot / tc); q.tx = T[0] + T[2] * (sc + .5) / tc - q.W / 2; q.ty = T[1] + T[3] * (sr + .5) / tr - q.H / 2; q.e.style.width = q.W + 'px'; q.e.style.height = q.H + 'px'; q.in ? put(q, q.hx, q.hy, 1) : put(q, q.tx, q.ty, z); });
  }
  function put(q, x, y, s) { q.x = x; q.y = y; q.e.style.transform = `translate(${x}px,${y}px) scale(${s})`; }
  let top = 2;
  function drag(q) {
    let at = null; const e = q.e;
    e.onpointerdown = v => { if (q.in || at) return; v.preventDefault(); const b = stage.getBoundingClientRect(); at = [v.pointerId, b.left + q.W / 2, b.top + q.H / 2 + (v.pointerType === 'touch' ? 24 : 0)]; try { e.setPointerCapture(v.pointerId); } catch (_) {} e.style.zIndex = ++top; e.classList.add('up'); put(q, v.clientX - at[1], v.clientY - at[2], 1); window.HPTING(440); };
    e.onpointermove = v => { if (at && v.pointerId === at[0]) put(q, v.clientX - at[1], v.clientY - at[2], 1); };
    e.onpointerup = e.onpointercancel = v => { if (!at || v.pointerId !== at[0]) return; at = null; e.classList.remove('up'); const same = Math.hypot(q.x - q.hx, q.y - q.hy) < Math.min(cw, ch) * B / V * .45; if (!same || v.type === 'pointercancel') { put(q, q.tx, q.ty, z); return; }
      q.in = true; e.classList.add('set'); e.style.zIndex = 1; put(q, q.hx, q.hy, 1); window.HPTING(700); if (!--left) done(); };
  }
  function done() { const had = window.HPGOT('puzzle').length; window.HPSTAR('puzzle', idx); board.className = 'full'; stage.classList.add('whole'); window.HPSAY(D.pics[idx].n + '! ' + window.HPWELL()); $('#next2').hidden = false; const n = window.HPGOT('puzzle').length; if (n > had && n === D.pics.length) window.HPDONE(n); }
  function thumbs() { const g = window.HPGOT('puzzle'), t = $('.thumbs'); t.innerHTML = D.pics.map((p, i) => `<button type="button" aria-label="${p.n}" class="${i === idx ? 'on' : ''}${g.includes(i) ? ' ok' : ''}">${svg(i)}</button>`).join(''); t.querySelectorAll('button').forEach((b, i) => b.onclick = () => { window.HPSHEET(null); load(i); }); document.querySelectorAll('#cuts button').forEach(b => { b.classList.toggle('on', +b.dataset.n === cut); b.onclick = () => { cut = +b.dataset.n; try { localStorage.setItem('hp-cut', cut); } catch (_) {} window.HPSHEET(null); load(idx); }; }); }
  $('#prev').onclick = () => load(idx - 1); $('#next').onclick = $('#next2').onclick = () => load(idx + 1); $('#again').onclick = () => load(idx); $('#open').onclick = () => { thumbs(); window.HPSHEET('pick'); };
  new ResizeObserver(place).observe(stage); const f = D.pics.findIndex((_, i) => !window.HPGOT('puzzle').includes(i)); load(Math.max(0, f));
  if (/^(localhost|127\.)/.test(location.hostname)) window.hpTest = { P: () => P, left: () => left };
})();
