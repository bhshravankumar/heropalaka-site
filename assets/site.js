/* HERO Palaka – the whole site: grown-ups' settings (header ⚙️), the YouTube question, Sravani in the bar. Saved on this device only. */
(function () {
  const $ = s => document.querySelector(s);
  const DEF = { ytFree: false, cheer: true, demo: true, arrows: true, voice: true, sound: true, level: 'normal', ink: 'rainbow', board: 'paper' };
  let saved = {}; try { saved = JSON.parse(localStorage.getItem('hp-set') || localStorage.getItem('hp-trace') || '{}'); } catch (_) {}
  const SET = window.HPSET = Object.assign({}, DEF, saved);
  window.HPKEEP = () => { try { localStorage.setItem('hp-set', JSON.stringify(SET)); } catch (_) {} document.dispatchEvent(new Event('hp-set')); };
  document.querySelectorAll('[data-open]').forEach(b => b.onclick = () => $('#' + b.dataset.open).showModal());
  document.querySelectorAll('[data-close]').forEach(b => b.onclick = () => b.closest('dialog').close());
  const fr = $('.friend'); if (fr) { $('.friend .me').onclick = e => { e.stopPropagation(); fr.classList.toggle('on'); }; document.addEventListener('click', e => { if (!fr.contains(e.target)) fr.classList.remove('on'); }); }

  // progress everywhere: "carry on" on the home page, ⭐ counts on the activity cards
  let PROG = {}, LAST = null; try { PROG = JSON.parse(localStorage.getItem('hp-prog') || '{}'); LAST = JSON.parse(localStorage.getItem('hp-last') || 'null'); } catch (_) {}
  const cont = $('#carry'); if (cont && LAST) { cont.href = LAST.u; cont.querySelector('b').textContent = 'Carry on: ' + LAST.t; cont.querySelector('small').textContent = 'Last time: ' + LAST.n; cont.hidden = false; }
  document.querySelectorAll('[data-prog]').forEach(c => { const [k, n] = c.dataset.prog.split('/'); const d = (PROG[k] || []).length; if (d) { const ch = c.querySelector('.chip'); ch.textContent = d >= +n ? '✓ Done' : '⭐ ' + d + '/' + n; ch.classList.add('new'); } });
  document.querySelectorAll('.door[data-keys]').forEach(d => { const n = d.dataset.keys.split(',').filter(Boolean).reduce((a, k) => a + (PROG[k] || []).length, 0);
    if (n) d.querySelector('.dch').textContent = '⭐ ' + n; });
  const pl = $('#myprog .plist'); if (pl) {
    const L = [['lines', 'Lines', 8], ['curves', 'Curves & Circles', 8], ['capital', 'Capital letters', 26], ['small', 'Small letters', 26], ['pairs', 'Big and small together', 52], ['digits', 'Numbers 0–9', 10], ['count', 'Count with Hero', 20]];
    pl.innerHTML = L.map(([k, t, n]) => { const d = Math.min((PROG[k] || []).length, n); return `<div class="prow"><span>${t}</span><span class="pb2"><i style="width:${100 * d / n}%"></i></span><b>${d}/${n}</b></div>`; }).join('');
    $('#pclear').onclick = () => { if (confirm('Clear all stars on this device?')) { try { localStorage.removeItem('hp-prog'); localStorage.removeItem('hp-last'); } catch (_) {} location.reload(); } };
  }
  // a grown-ups' sum: before YouTube (unless the grown-ups switched it off) and before the settings
  let then = null;
  function ask(fn) { const x = 3 + Math.floor(Math.random() * 7), y = 4 + Math.floor(Math.random() * 6); then = fn;
    $('#gq').textContent = x + ' + ' + y + ' = ?'; $('#gq').dataset.v = x + y; $('#ga').value = ''; $('#ga').placeholder = ''; $('#gate').showModal(); $('#ga').focus(); }
  const ok = () => { if (+$('#ga').value === +$('#gq').dataset.v) { $('#gate').close(); const f = then; then = null; f && f(); } else { $('#ga').value = ''; $('#ga').placeholder = 'Try again'; } };
  $('#gok').onclick = ok; $('#ga').onkeydown = e => { if (e.key === 'Enter') ok(); };
  document.addEventListener('click', e => { const a = e.target.closest('a[data-gate]'); if (!a) return; e.preventDefault();
    const go = () => window.open(a.href, '_blank', 'noopener'); if (SET.ytFree) go(); else ask(go); });

  // ⚙️ in the header
  const sd = $('#hpset');
  $('#cog').onclick = () => ask(() => {
    sd.querySelectorAll('[data-k]').forEach(c => { const k = c.dataset.k; c.checked = !!SET[k]; c.onchange = () => { SET[k] = c.checked; window.HPKEEP(); }; });
    sd.querySelectorAll('[name=lvl]').forEach(r => { r.checked = r.value === SET.level; r.onchange = () => { SET.level = r.value; window.HPKEEP(); }; });
    sd.showModal(); });
  sd.querySelectorAll('[data-x]').forEach(b => b.onclick = () => sd.close());
})();
