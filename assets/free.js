/* HERO Palaka – free tracing for the other languages (owner, 22 Dec 2026). The letter or small word is drawn with the phone's own font,
   light and big; the child paints over it with a finger. When most of it is covered, it is done. No stroke order is shown, no timers, no wrong marks. */
(function () {
  const D = window.GAME, $ = s => document.querySelector(s), cv = $('#free'), cx = cv.getContext('2d');
  const mk = document.createElement('canvas'), mx = mk.getContext('2d', { willReadFrequently: true });      // the letter alone, to measure how much is covered
  const pt = document.createElement('canvas'), px = pt.getContext('2d', { willReadFrequently: true });      // the child's paint
  const INK = ['#4FA3D9', '#E86A7A', '#4CAF6A', '#F0A030', '#8E6CD9'];
  let i = 0, W = 0, H = 0, r = 1, box = null, mask = null, near = null, total = 1, down = null, done = false, brush = 20, last = null, k = 0;
  const items = D.items, it = () => items[i], word = () => !!it().p;
  function font(sz) { return `600 ${sz}px ${D.font}`; }
  function layout() {
    const s = cv.parentElement; W = s.clientWidth; H = s.clientHeight; if (!W || !H) return false;
    r = Math.min(devicePixelRatio || 1, 2);
    [cv, mk, pt].forEach(c => { c.width = W * r; c.height = H * r; }); cv.style.width = W + 'px'; cv.style.height = H + 'px';
    return true;
  }
  function place() {                      // the biggest size that fits, centred (a small word gets its picture above)
    const t = it().t, top = word() ? Math.min(H * .22, 120) : 0, aw = W * .86, ah = (H - top) * .78;
    mx.setTransform(1, 0, 0, 1, 0, 0); mx.font = font(100); mx.direction = D.dir || 'ltr'; const m = mx.measureText(t);
    const w0 = m.width || 1, h0 = (m.actualBoundingBoxAscent + m.actualBoundingBoxDescent) || 100, sz = Math.min(100 * aw / w0, 100 * ah / h0, 420);
    const asc = (m.actualBoundingBoxAscent || 80) * sz / 100, h = h0 * sz / 100;
    box = { t, sz, x: W / 2, y: top + (H - top - h) / 2 + asc, top };
    brush = Math.max(14, sz * .1);
  }
  function measure() {
    mx.setTransform(r, 0, 0, r, 0, 0); mx.clearRect(0, 0, W, H); mx.font = font(box.sz); mx.textAlign = 'center'; mx.textBaseline = 'alphabetic'; mx.direction = D.dir || 'ltr'; mx.fillStyle = '#000'; mx.fillText(box.t, box.x, box.y);
    const d = mx.getImageData(0, 0, mk.width, mk.height).data; mask = []; const st = Math.max(2, Math.round(3 * r));
    for (let y = 0; y < mk.height; y += st) for (let x = 0; x < mk.width; x += st) if (d[(y * mk.width + x) * 4 + 3] > 128) mask.push(y * mk.width + x);
    total = mask.length || 1;
    mx.lineWidth = brush * 1.3; mx.lineJoin = 'round'; mx.strokeStyle = '#000'; mx.strokeText(box.t, box.x, box.y);      // near the letter: painting there is fine
    near = mx.getImageData(0, 0, mk.width, mk.height).data;
  }
  function draw() {
    cx.setTransform(r, 0, 0, r, 0, 0); cx.clearRect(0, 0, W, H);
    if (word()) { cx.font = `${Math.min(box.top * .8, 96)}px sans-serif`; cx.textAlign = 'center'; cx.textBaseline = 'middle'; cx.fillText(it().p, W / 2, box.top * .55); }
    cx.font = font(box.sz); cx.textAlign = 'center'; cx.textBaseline = 'alphabetic'; cx.direction = D.dir || 'ltr';
    cx.fillStyle = '#E3EEF8'; cx.fillText(box.t, box.x, box.y);
    cx.lineWidth = Math.max(1.5, box.sz / 120); cx.strokeStyle = '#9CC3E2'; cx.setLineDash([6, 6]); cx.strokeText(box.t, box.x, box.y); cx.setLineDash([]);
    cx.setTransform(1, 0, 0, 1, 0, 0); cx.drawImage(pt, 0, 0);
  }
  function load(n) {
    i = (n + items.length) % items.length; done = false; $('#next2').hidden = true;
    if (!layout()) return; place(); measure(); px.setTransform(1, 0, 0, 1, 0, 0); px.clearRect(0, 0, pt.width, pt.height); draw();
    $('#now').textContent = it().t; $('#hint').textContent = it().t;
    document.querySelectorAll('#pick .ltr button').forEach((b, j) => { b.classList.toggle('on', j === i); b.classList.toggle('ok', window.HPGOT(D.key).includes(j)); });
    window.HPSAY(it().say || it().t);
  }
  function covered() {                    // how much of the letter is painted, and how much paint went far from it (scribbling all over is not writing)
    const d = px.getImageData(0, 0, pt.width, pt.height).data, st = Math.max(2, Math.round(3 * r)) * 4; let n = 0, all = 0, out = 0;
    for (const p of mask) if (d[p * 4 + 3] > 40) n++;
    for (let q = 3; q < d.length; q += st) if (d[q] > 40) { all++; if (near[q] < 128) out++; }
    return out > all * .3 ? 0 : n / total;
  }
  function stroke(a, b) {
    px.setTransform(r, 0, 0, r, 0, 0); px.lineCap = px.lineJoin = 'round'; px.lineWidth = brush; px.strokeStyle = INK[k % INK.length];
    px.beginPath(); px.moveTo(a[0], a[1]); px.lineTo(b[0], b[1]); px.stroke(); draw();
  }
  const at = e => { const q = cv.getBoundingClientRect(); return [e.clientX - q.left, e.clientY - q.top]; };
  cv.onpointerdown = e => { if (done) return; down = e.pointerId; last = at(e); stroke(last, [last[0] + .1, last[1]]); try { cv.setPointerCapture(e.pointerId); } catch (_) {} };
  cv.onpointermove = e => { if (down !== e.pointerId) return; const p = at(e); stroke(last, p); last = p; };
  cv.onpointerup = cv.onpointercancel = () => {
    if (down === null) return; down = null; k++;
    if (!done && covered() >= (D.need || .75)) {
      done = true; window.HPSTAR(D.key, i); const w = window.HPWELL(); window.HPSAY((it().say || it().t) + '! ' + w); $('#next2').hidden = false;
      if (window.HPGOT(D.key).length >= items.length && i === items.length - 1) window.HPDONE(items.length);
    }
  };
  $('#next2').onclick = () => load(i + 1); $('#next').onclick = () => load(i + 1); $('#prev').onclick = () => load(i - 1); $('#again').onclick = () => load(i);
  $('#open').onclick = () => window.HPSHEET('pick');
  $('#pick .ltr').innerHTML = items.map((x, j) => `<button type="button" lang="${D.lang}" style="font-family:${D.font.replace(/"/g, "'")}" aria-label="${x.t}">${x.p || x.t}</button>`).join('');
  document.querySelectorAll('#pick .ltr button').forEach((b, j) => b.onclick = () => { window.HPSHEET(null); load(j); });
  $('#lvdone [data-close]').addEventListener('click', () => load(0));
  let rt = 0; new ResizeObserver(() => { clearTimeout(rt); rt = setTimeout(() => { const s = cv.parentElement; if (Math.abs(s.clientWidth - W) > 2 || Math.abs(s.clientHeight - H) > 2) load(i); }, 150); }).observe(cv.parentElement);
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(() => load(Math.max(0, items.findIndex(x => x.t === decodeURIComponent(location.hash.slice(1))))));
})();
