/* HERO Palaka – the parents' page: choose a set, tap a letter, print an A4 sheet of it, dotted, twelve times. */
(function () {
  const $ = s => document.querySelector(s), SETS = window.SETS, wl = $('#wl'); let cur = null;
  const draw = (it, w, dots) => it.s.map(d => `<path d="${d}" fill="none" stroke="${dots ? '#888' : 'currentColor'}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${dots ? ' stroke-dasharray="0.1 3.4"' : ''}/>`).join('');
  function choose(i) {
    cur = SETS[i]; document.querySelectorAll('#wtabs button').forEach((b, k) => b.classList.toggle('on', k === i));
    wl.innerHTML = cur.items.map(it => `<button type="button" aria-label="Print ${it.n}">${it.svg ? `<svg viewBox="-8 -8 116 116">${draw(it, 11)}</svg>` : it.c || it.n}</button>`).join('');
    wl.querySelectorAll('button').forEach((b, k) => b.onclick = () => sheet(cur.items[k]));
  }
  function sheet(it) {
    const one = `<svg viewBox="0 0 100 100">${(it.lines || cur.lines).map(([y, d]) => `<line x1="2" x2="98" y1="${y}" y2="${y}" stroke="${d ? '#e7b9c0' : '#b9d4e8'}" stroke-width=".5" ${d ? 'stroke-dasharray="1.5 1.5"' : ''}/>`).join('')}${draw(it, 2.6, true)}</svg>`;
    $('#sheet').innerHTML = `<h1>${it.n}</h1><p>Trace with a pencil. Start at the top. ⭐ HERO Palaka · heropalaka.com</p><div class="cells">${one.repeat(12)}</div>`;
    window.print();
  }
  document.querySelectorAll('#wtabs button').forEach((b, i) => b.onclick = () => choose(i)); choose(2);
})();
