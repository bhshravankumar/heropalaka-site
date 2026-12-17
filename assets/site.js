/* HERO Palaka – every page: grown-ups' settings, the sum before YouTube, the pop-ups of the bottom row, stars. Saved on this device only. */
(function () {
  const $ = s => document.querySelector(s), all = s => document.querySelectorAll(s);
  const DEF = { ytFree: false, cheer: true, demo: true, arrows: true, voice: true, sound: true, level: 'normal', ink: 'rainbow', board: 'paper' };
  let saved = {}; try { saved = JSON.parse(localStorage.getItem('hp-set') || localStorage.getItem('hp-trace') || '{}'); } catch (_) {}
  const SET = window.HPSET = Object.assign({}, DEF, saved);
  window.HPKEEP = () => { try { localStorage.setItem('hp-set', JSON.stringify(SET)); } catch (_) {} document.dispatchEvent(new Event('hp-set')); };

  // pop-ups: a tap outside closes them
  all('[data-close]').forEach(b => b.onclick = () => b.closest('dialog').close());
  all('dialog').forEach(d => d.addEventListener('click', e => { if (e.target === d) { const r = d.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) d.close(); } }));
  const opener = { pick: '#open', inks: '#ink' };
  window.HPSHEET = id => all('.sh').forEach(s => { s.hidden = !(s.id === id && s.hidden); const o = $(opener[s.id]); if (o) o.setAttribute('aria-expanded', !s.hidden);
    if (!s.hidden) { const on = s.querySelector('.ltr .on'); if (on) on.scrollIntoView({ block: 'nearest' }); } });
  document.addEventListener('pointerdown', e => { if (!e.target.closest('.sh,.bar,dialog')) window.HPSHEET(null); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') window.HPSHEET(null); });

  // stars: a gold ring round a game fills up as it is done
  let PROG = {}; try { PROG = JSON.parse(localStorage.getItem('hp-prog') || '{}'); } catch (_) {}
  all('[data-prog]').forEach(c => { const [k, n] = c.dataset.prog.split('/'), d = Math.min((PROG[k] || []).length, +n); if (d) { c.classList.add('has'); c.style.setProperty('--p', 100 * d / n + '%'); } });
  const pl = $('#myprog .plist'); if (pl) {
    const L = [['lines', 'Lines', 8], ['curves', 'Curves', 8], ['capital', 'ABC', 26], ['small', 'abc', 26], ['pairs', 'Aa', 52], ['digits', '123', 10], ['count', 'Count', 20]];
    pl.innerHTML = L.map(([k, t, n]) => { const d = Math.min((PROG[k] || []).length, n); return `<div class="prow"><span>${t}</span><span class="pb2"><i style="width:${100 * d / n}%"></i></span><b>${d}/${n}</b></div>`; }).join('');
    $('#pclear').onclick = () => { if (confirm('Clear all stars on this device?')) { try { localStorage.removeItem('hp-prog'); localStorage.removeItem('hp-last'); } catch (_) {} location.reload(); } };
  }

  // Sravani, at the top right: still while the child writes; she blinks, and waves now and then. A success brings her out of her circle, clapping.
  const srv = $('#srv'); let touch = 0, popT = 0; ['pointerdown', 'pointermove', 'keydown'].forEach(t => document.addEventListener(t, () => { touch = Date.now(); }, { passive: true }));
  const calm = () => SET.cheer === false;
  function act(c, ms) { if (calm() || document.hidden) return; srv.classList.add(c); setTimeout(() => srv.classList.remove(c), ms); }
  (function blink() { setTimeout(() => { act('bl', 170); blink(); }, 3500 + Math.random() * 3500); })();
  setInterval(() => { if (Date.now() - touch > 7000 && !$('.svpop') && !$('dialog[open]')) act('wv', 1700); }, 16000);
  window.HPSRAVANI = kind => {               // yay: well done · again: try once more · hi: someone tapped her · big: a whole set is done
    if (calm()) return; const old = $('.svpop'); if (old) old.remove(); clearTimeout(popT); srv.classList.remove('out');
    if (kind === 'big') { const b = $('.svbig'); if (b) { b.innerHTML = ''; b.appendChild(full('cp')); } return; }
    const r = srv.getBoundingClientRect(), left = r.left < innerWidth / 2, p = document.createElement('div'); p.className = 'svpop ' + (left ? 'lf ' : '') + (kind === 'yay' ? 'joy' : ''); p.setAttribute('aria-hidden', 'true');
    p.style.top = Math.max(2, r.top - 2) + 'px'; p.style[left ? 'left' : 'right'] = (left ? r.right + 4 : Math.max(2, innerWidth - r.right - 2)) + 'px';
    const t = document.createElement('b'); t.textContent = { yay: 'Yay!', again: 'Try again!', hi: 'Hi!' }[kind]; p.append(full(kind === 'yay' ? 'cp' : 'wv'), t); document.body.appendChild(p); srv.classList.add('out');
    popT = setTimeout(() => { p.classList.add('bye'); setTimeout(() => { p.remove(); if (!$('.svpop')) srv.classList.remove('out'); }, 260); }, kind === 'yay' ? 2500 : 1500);
  };
  function full(c) { const v = srv.querySelector('svg').cloneNode(true); v.setAttribute('viewBox', '0 20 600 980'); v.setAttribute('class', 'sv ' + c); return v; }
  srv.onclick = () => window.HPSRAVANI('hi');

  // a grown-ups' sum: before YouTube (unless the grown-ups switched it off) and before the settings
  let then = null;
  function ask(fn) { const x = 3 + Math.floor(Math.random() * 7), y = 4 + Math.floor(Math.random() * 6); then = fn;
    $('#gq').textContent = x + ' + ' + y; $('#gq').dataset.v = x + y; $('#ga').value = ''; $('#gate').classList.remove('no'); $('#gate').showModal(); $('#ga').focus(); }
  const ok = () => { const g = $('#gate'); if (+$('#ga').value === +$('#gq').dataset.v) { g.close(); const f = then; then = null; f && f(); } else { $('#ga').value = ''; g.classList.remove('no'); void g.offsetWidth; g.classList.add('no'); $('#ga').focus(); } };
  $('#gok').onclick = ok; $('#ga').onkeydown = e => { if (e.key === 'Enter') ok(); };
  document.addEventListener('click', e => { const a = e.target.closest('a[data-gate]'); if (!a) return; e.preventDefault();
    const go = () => window.open(a.href, '_blank', 'noopener'); if (SET.ytFree) go(); else ask(go); });

  const sd = $('#hpset'), cog = $('#cog');
  cog.onclick = () => { window.HPSHEET(null); ask(() => {
    sd.querySelectorAll('[data-k]').forEach(c => { const k = c.dataset.k; c.checked = !!SET[k]; c.onchange = () => { SET[k] = c.checked; window.HPKEEP(); }; });
    sd.querySelectorAll('[name=lvl]').forEach(r => { r.checked = r.value === SET.level; r.onchange = () => { SET.level = r.value; window.HPKEEP(); }; });
    cog.classList.add('on'); sd.showModal(); }); };
  sd.addEventListener('close', () => cog.classList.remove('on'));
})();
