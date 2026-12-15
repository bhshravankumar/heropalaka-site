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
