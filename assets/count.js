/* HERO Palaka – Count with Hero. Touch each thing once (one touch, one number), then pick how many. Calm: no timer, a wrong pick just says "count again". */
(function () {
  const $ = s => document.querySelector(s), SET = window.HPSET || {};
  const THINGS = (window.HPTHINGS || ['🥭', '⭐', '🎈', '🐟', '🍎', '🦋', '🌼', '🚗', '🐤', '🍌']).filter(t => !window.HPOK || window.HPOK(t));      // ~250 things from the word bank: something new to count nearly every time
  const WORDS = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty'];
  let max = 5, n = 0, counted = 0, voiced = false, PROG = {};
  try { PROG = JSON.parse(localStorage.getItem('hp-prog') || '{}'); max = +(localStorage.getItem('hp-count-max') || 5); } catch (_) {}
  const got = () => (PROG.count = PROG.count || []);
  function say(t) { if (SET.voice === false || !voiced || !('speechSynthesis' in window)) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = 'en-IN'; u.rate = .9; u.pitch = 1.15; speechSynthesis.speak(u); } catch (_) {} }
  let AC; function ding(f) { if (SET.sound === false) return; try { AC = AC || new (window.AudioContext || window.webkitAudioContext)(); const o = AC.createOscillator(), g = AC.createGain();
    o.type = 'triangle'; o.frequency.value = f; o.connect(g); g.connect(AC.destination); g.gain.setValueAtTime(.1, AC.currentTime); g.gain.exponentialRampToValueAtTime(.001, AC.currentTime + .25); o.start(); o.stop(AC.currentTime + .26); } catch (_) {} }
  function hint(t) { $('#hint').textContent = t; }
  function fit() {                          // the things as big as the screen allows
    const b = $('#things'), w = b.clientWidth, h = b.clientHeight, gap = 10; let best = 0, cols = 1; if (!w || !h) return;
    for (let c = 1; c <= n; c++) { const r = Math.ceil(n / c), s = Math.min((w - gap * (c - 1)) / c, (h - gap * (r - 1)) / r, 150); if (s > best + .5) { best = s; cols = c; } }
    b.style.gridTemplateColumns = `repeat(${cols},${Math.floor(best)}px)`; b.style.setProperty('--s', Math.floor(best) + 'px');
  }
  let turn = 0;
  function round() {
    turn++; n = 1 + Math.floor(Math.random() * max); counted = 0; const t = THINGS[Math.floor(Math.random() * THINGS.length)];
    const box = $('#things'); box.innerHTML = '';
    for (let i = 0; i < n; i++) { const b = document.createElement('button'); b.type = 'button'; b.className = 'thing'; b.innerHTML = '<span>' + t + '</span><i></i>';
      b.style.animationDelay = (i * 0.04) + 's'; b.onclick = () => tap(b); box.appendChild(b); }
    box.firstChild.classList.add('tapme'); $('#answers').innerHTML = ''; $('#now').textContent = '1–' + max; hint('Tap each one to count'); fit();
  }
  function tap(b) {
    voiced = true; if (b.classList.contains('done')) return; counted++; const t = $('.tapme'); if (t) t.classList.remove('tapme'); b.classList.add('done'); b.querySelector('i').textContent = counted;
    ding(440 + counted * 30); say(WORDS[counted]);
    if (counted === n) { const k = turn; setTimeout(() => { if (k === turn && counted === n) ask(); }, 500); }
  }
  function ask() {
    hint('How many? Pick the number'); const opts = new Set([n]); while (opts.size < Math.min(3, max)) { const k = Math.max(1, Math.min(max, n + Math.floor(Math.random() * 5) - 2)); opts.add(k); }
    const a = $('#answers'); a.innerHTML = [...opts].sort(() => Math.random() - .5).map(k => `<button type="button" data-k="${k}">${k}</button>`).join('');
    a.querySelectorAll('button').forEach(b => b.onclick = () => pick(b));
  }
  function pick(b) {
    if ($('#answers .yes')) return;
    if (+b.dataset.k === n) {
      b.classList.add('yes'); ding(880); setTimeout(() => ding(1175), 120); say(WORDS[n] + '! Well done!'); hint('Yes! ' + n + ' ⭐');
      const g = got(); if (!g.includes(n)) { g.push(n); try { localStorage.setItem('hp-prog', JSON.stringify(PROG)); } catch (_) {} } window.HPSRAVANI('yay');
      const k = turn; burst(); setTimeout(() => { if (k === turn) round(); }, 1900);
    } else { b.classList.add('no'); setTimeout(() => b.classList.remove('no'), 500); hint("Let's count again"); window.HPSRAVANI('again'); say("Let's count again");
      document.querySelectorAll('.thing').forEach(t => { t.classList.remove('done'); t.querySelector('i').textContent = ''; }); counted = 0; $('#answers').innerHTML = ''; }
  }
  function burst() { if (matchMedia('(prefers-reduced-motion: reduce)').matches) return; const box = $('#burst'); box.innerHTML = '';
    for (let i = 0; i < 14; i++) { const s = document.createElement('span'); s.textContent = ['⭐', '🌟', '✨', '🎉'][i % 4]; s.style.setProperty('--x', (Math.random() * 240 - 120) + 'px'); s.style.setProperty('--y', (-Math.random() * 200 - 40) + 'px'); box.appendChild(s); } }
  document.querySelectorAll('.lvlpick button').forEach(b => { b.classList.toggle('on', +b.dataset.max === max); b.onclick = () => { max = +b.dataset.max; try { localStorage.setItem('hp-count-max', max); } catch (_) {}
    document.querySelectorAll('.lvlpick button').forEach(x => x.classList.toggle('on', x === b)); window.HPSHEET(null); round(); }; });
  $('#again').onclick = round;
  $('#open').onclick = () => window.HPSHEET('pick'); new ResizeObserver(fit).observe($('#things'));
  round();
})();
