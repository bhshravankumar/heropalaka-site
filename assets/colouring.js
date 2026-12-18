/* HERO Palaka – Colouring: choose a colour, tap a part. Every picture stays as the child left it (on this device). */
(function () {
  const $ = s => document.querySelector(s), D = window.GAME, art = $('#art'), pal = $('#pal');
  const COLS = ['#E53935', '#F7861B', '#FFD21F', '#36A64F', '#7BD06A', '#1E7BE0', '#7FD0F5', '#8646C9', '#FF8FBF', '#8A5733', '#A9B8C9', '#3A3A40', '#FFE0BD', '#FFFFFF'];
  let idx = 0, ink = COLS[0], kept = {}; try { kept = JSON.parse(localStorage.getItem('hp-paint') || '{}'); } catch (_) {}
  const svg = (i, bare) => `<svg viewBox="0 0 200 200">${bare ? D.pics[i].s.replace(/data-c="[^"]*" fill="[^"]*"/g, 'fill="#fff"') : D.pics[i].s}</svg>`;
  const keep = () => { try { localStorage.setItem('hp-paint', JSON.stringify(kept)); } catch (_) {} };
  function thumbs() { const g = window.HPGOT('paint'), t = $('.thumbs'); t.innerHTML = D.pics.map((p, i) => `<button type="button" aria-label="${p.n}" class="${i === idx ? 'on' : ''}${g.includes(i) ? ' ok' : ''}">${svg(i)}</button>`).join(''); t.querySelectorAll('button').forEach((b, i) => b.onclick = () => { window.HPSHEET(null); load(i); }); }
  function load(i) {
    idx = (i + D.pics.length) % D.pics.length; $('#next2').hidden = true; art.innerHTML = svg(idx, true); art.className = ''; $('#now').innerHTML = svg(idx); $('#hint').textContent = D.pics[idx].n; window.HPSAY(D.pics[idx].n);
    const R = [...art.querySelectorAll('.r')], my = kept[idx] = kept[idx] && kept[idx].length === R.length ? kept[idx] : R.map(() => '');
    R.forEach((g, k) => { g.setAttribute('fill', my[k] || '#fff'); g.onclick = () => { const was = my.every(Boolean); my[k] = ink === '#FFFFFF' && my[k] ? '' : ink; g.setAttribute('fill', my[k] || '#fff'); window.HPTING(520 + k * 40); keep(); if (!was && my.every(Boolean)) done(); else if (was && !my.every(Boolean)) art.className = ''; }; });
    if (my.every(Boolean)) live(false);
  }
  // 🎉 a finished picture comes alive: the animal hops, the fish swims, the flower sways, the rocket flies – and little hearts and stars float up
  function live(party) {
    art.className = ''; void art.offsetWidth; art.className = 'alive m-' + (D.pics[idx].m || 'hop');
    if (!party || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const box = document.createElement('div'); box.className = 'floaty'; art.appendChild(box);
    for (let i = 0; i < 16; i++) { const s = document.createElement('i'); s.textContent = ['💛', '⭐', '💖', '✨', '🎵'][i % 5]; s.style.left = (8 + Math.random() * 84) + '%'; s.style.animationDelay = (i * .18) + 's'; s.style.fontSize = (18 + Math.random() * 18) + 'px'; box.appendChild(s); }
    setTimeout(() => box.remove(), 6000);
  }
  function done() { live(true); const all = window.HPGOT('paint').length; window.HPSTAR('paint', idx); window.HPSAY(D.pics[idx].n + '! ' + window.HPWELL()); $('#next2').hidden = false; const n = window.HPGOT('paint').length; if (n > all && n === D.pics.length) window.HPDONE(n); }
  pal.innerHTML = COLS.map(c => `<button type="button" data-c="${c}" style="--c:${c}" aria-label="${c === '#FFFFFF' ? 'White' : 'Colour'}"></button>`).join('');
  pal.onclick = e => { const b = e.target.closest('button'); if (!b) return; ink = b.dataset.c; mark(); }; const mark = () => pal.querySelectorAll('button').forEach(b => { const on = b.dataset.c === ink; b.classList.toggle('on', on); b.setAttribute('aria-pressed', on); }); mark();
  $('#prev').onclick = () => load(idx - 1); $('#next').onclick = $('#next2').onclick = () => load(idx + 1); $('#again').onclick = () => { delete kept[idx]; keep(); load(idx); };
  $('#open').onclick = () => { thumbs(); window.HPSHEET('pick'); };
  const f = D.pics.findIndex((_, i) => !window.HPGOT('paint').includes(i)); load(Math.max(0, f));
})();
