/* HERO Palaka – every page: grown-ups' settings, the sum before YouTube, the pop-ups of the bottom row, stars. Saved on this device only. */
(function () {
  const $ = s => document.querySelector(s), all = s => document.querySelectorAll(s);
  const DEF = { ytLock: false, cheer: true, demo: true, arrows: true, voice: true, sound: true, level: 'normal', ink: 'rainbow', board: 'paper' };
  let saved = {}; try { saved = JSON.parse(localStorage.getItem('hp-set') || localStorage.getItem('hp-trace') || '{}'); } catch (_) {}
  const SET = window.HPSET = Object.assign({}, DEF, saved);
  window.HPKEEP = () => { try { localStorage.setItem('hp-set', JSON.stringify(SET)); } catch (_) {} document.dispatchEvent(new Event('hp-set')); };

  // pop-ups: a tap outside closes them
  all('[data-close]').forEach(b => b.onclick = () => b.closest('dialog').close());
  all('dialog').forEach(d => d.addEventListener('click', e => { if (e.target === d) { const r = d.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) d.close(); } }));
  const opener = { pick: '#open', inks: '#ink' };
  window.HPSHEET = id => all('.sh').forEach(s => { s.hidden = !(s.id === id && s.hidden); const o = $(opener[s.id]); if (o) o.setAttribute('aria-expanded', !s.hidden);
    if (!s.hidden) { const on = s.querySelector('.ltr .on'); if (on) on.scrollIntoView({ block: 'nearest' }); } });
  // the phone's Back button closes an open pop-up first, instead of leaving the game
  let cw = null; const sheets = window.HPSHEET; window.HPSHEET = id => { sheets(id); const open = !!$('.sh:not([hidden])'); if (open && !cw && window.CloseWatcher) { try { cw = new CloseWatcher(); cw.onclose = () => { cw = null; sheets(null); }; } catch (_) { cw = null; } } else if (!open && cw) { const c = cw; cw = null; c.onclose = null; c.destroy(); } };
  document.addEventListener('pointerdown', e => { if (!e.target.closest('.sh,.bar,dialog')) window.HPSHEET(null); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') window.HPSHEET(null); });

  // stars: a gold ring round a game fills up as it is done
  let PROG = {}; try { PROG = JSON.parse(localStorage.getItem('hp-prog') || '{}'); } catch (_) {}
  all('[data-prog]').forEach(c => { const [k, n] = c.dataset.prog.split('/'), d = Math.min((PROG[k] || []).length, +n); if (d) { c.classList.add('has'); c.style.setProperty('--p', 100 * d / n + '%'); } });
  const pl = $('#myprog .plist'); if (pl) {
    const L = [['lines', 'Lines', 8], ['curves', 'Curves', 8], ['capital', 'ABC', 26], ['small', 'abc', 26], ['pairs', 'Aa', 52], ['digits', '123', 10], ['count', 'Count', 20], ['achulu', 'అ ఆ ఇ', 16], ['hallulu', 'క ఖ గ', 36], ['words', 'Words', 38], ['colours', 'Colours', 10], ['paint', 'Colouring', 12], ['puzzle', 'Puzzle', 12]];
    pl.innerHTML = L.map(([k, t, n]) => { const d = Math.min((PROG[k] || []).length, n); return `<div class="prow"><span>${t}</span><span class="pb2"><i style="width:${100 * d / n}%"></i></span><b>${d}/${n}</b></div>`; }).join('');
    $('#pclear').onclick = () => { if (confirm('Clear all stars on this device?')) { try { localStorage.removeItem('hp-prog'); localStorage.removeItem('hp-last'); } catch (_) {} location.reload(); } };
  }

  // Sravani, at the top right: still while the child writes; she blinks, and waves now and then. A success brings her out of her circle, clapping.
  const srv = $('#srv'); let touch = 0, popT = 0; ['pointerdown', 'pointermove', 'keydown'].forEach(t => document.addEventListener(t, () => { touch = Date.now(); }, { passive: true }));
  const calm = () => SET.cheer === false;
  function act(c, ms) { if (calm() || document.hidden) return; srv.classList.add(c); setTimeout(() => srv.classList.remove(c), ms); }
  (function blink() { setTimeout(() => { act('bl', 170); blink(); }, 3500 + Math.random() * 3500); })();
  setInterval(() => { if (Date.now() - touch > 7000 && !$('.svpop') && !$('dialog[open]')) act('wv', 1700);
    if (!idleSaid && spoke && $('#slate,#free') && Date.now() - touch > 20000 && !$('dialog[open]')) { idleSaid = true; window.HPSRAVANI('idle'); } }, 8000);      // a tracing page, nothing touched for 20 s: once
  // Sravani's own words (owner, 22 Dec 2026): one or two simple English words, a big library so nothing comes back soon; never "no", never about YouTube.
  // top: right first time · good: right after a try or two · streak: every third right in a row · again: a wrong tap · hi: she is tapped · big: a whole set done · idle: nothing touched
  const SV = window.HPSV = {
    top: ['Wow!', 'Awesome!', 'Super!', 'Amazing!', 'Fantastic!', 'Excellent!', 'Brilliant!', 'Perfect!', 'Superstar!', 'That\'s fast!', 'So quick!', 'Woohoo!', 'Yay!', 'Bravo!', 'Cool!', 'Wonderful!', 'Marvellous!', 'Outstanding!', 'Incredible!', 'Terrific!', 'Splendid!', 'Superb!', 'Spectacular!', 'Magnificent!', 'Fabulous!', 'Sensational!', 'Top class!', 'First try!', 'In one go!', 'Like a pro!', 'So smart!', 'Clever you!', 'Genius!', 'Star!', 'Shining star!', 'Rock star!', 'Full marks!', 'Wowee!', 'Hurray!', 'Yippee!', 'Lightning fast!', 'Super fast!', 'Nailed it!', 'Spot on!', 'Exactly!', 'Wow, wow!', 'Oh wow!', 'Super duper!', 'Mega!', 'Fantastic job!', 'Magic!', 'Big wow!', 'Champion!', 'Hero!', 'Zoom!', 'Whoa!', 'Yes, yes, yes!', 'Ten out of ten!'],
    good: ['Good!', 'Very good!', 'Nice!', 'Good job!', 'Well done!', 'You got it!', 'Yes!', 'There you go!', 'Nice work!', 'Great!', 'Right!', 'That\'s it!', 'Got it!', 'Correct!', 'Good work!', 'Nicely done!', 'Great work!', 'You did it!', 'Good going!', 'Very nice!', 'So good!', 'That\'s right!', 'Lovely!', 'Sweet!', 'Neat!', 'Way to go!', 'Good one!', 'Nice one!', 'You found it!', 'Found it!', 'Good eyes!', 'Much better!', 'Getting better!', 'Good effort!', 'Well tried!', 'Yes, that\'s it!', 'Good thinking!', 'There it is!', 'Ta-da!', 'Okay! Good!', 'Good, good!', 'Thumbs up!', 'Hooray!', 'Yay, you did it!', 'Great going!', 'Smart!', 'That was good!', 'Perfect match!', 'Great job!'],
    streak: ['Again! Wow!', 'Three in a row!', 'You\'re on fire!', 'Unstoppable!', 'Another one!', 'And again!', 'On a roll!', 'Can\'t stop you!', 'Again and again!', 'Super streak!', 'Keep it up!', 'Amazing again!', 'So many!', 'Wow, again!', 'Non-stop!', 'Keep going!', 'More, more!', 'Look at you go!'],
    again: ['Oops!', 'Try again!', 'Almost!', 'One more time!', 'Look again!', 'Hmm!', 'Again!', 'Not quite!', 'Nearly!', 'So close!', 'Try once more!', 'Have another go!', 'Let\'s try again!', 'You can do it!', 'Take your time!', 'Look carefully!', 'Hmm, which one?', 'Let\'s see!', 'Oh, almost!', 'One more try!', 'Close!', 'Think, think!', 'Again, again!', 'Whoops!'],
    hi: ['Hi!', 'Hello!', 'Yes?', 'Hi friend!', 'Let\'s play!', 'Hey there!', 'Hello hello!', 'Ready?', 'I\'m here!', 'Hi hi!', 'Let\'s go!', 'Peekaboo!', 'Boo!', 'Hello, buddy!', 'Namaste!', 'Play with me!', 'Hey!', 'Yoo-hoo!', 'Good to see you!', 'Let\'s have fun!'],
    big: ['All done!', 'Hooray!', 'High five!', 'You did it all!', 'Champion!', 'Party time!', 'Yay, all finished!', 'Bravo!', 'Victory!', 'Big clap for you!', 'Gold star!', 'Trophy time!', 'Super champion!', 'You\'re the best!', 'The whole set!', 'Woohoo, all done!', 'Finished! Yay!', 'Grand finish!', 'Celebrate!', 'What a star!'],
    idle: ['Your turn!', 'Try it!', 'Come on!', 'Let\'s go!', 'Ready?', 'Go on!', 'You can do it!', 'Touch here!', 'Let\'s play!', 'I\'m waiting!', 'Your go!', 'Shall we?'] };
  // a shuffled bag for each kind: every word comes once before any comes again (kept for this visit, across pages); the next one is fetched early so she answers at once
  const bag = k => { let b = []; try { b = JSON.parse(sessionStorage.getItem('hp-bag-' + k) || '[]'); } catch (_) {} if (!b.length) { b = SV[k].map((_, i) => i); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } } return b; };
  window.HPLINE = k => { if (!SV[k]) k = 'good'; const b = bag(k), w = SV[k][b.shift()]; try { sessionStorage.setItem('hp-bag-' + k, JSON.stringify(b)); } catch (_) {} if (b.length && window.HPWARM) window.HPWARM(SV[k][b[0]]); return w; };
  let miss = 0, row = 0;      // wrong taps in this round, right answers in a row
  window.HPPRAISE = () => { const k = miss === 0 ? (++row % 3 === 0 ? 'streak' : 'top') : (row = 0, 'good'); miss = 0; return window.HPLINE(k); };
  let lastSay = 0, idleSaid = false;
  const svSay = line => { const t0 = Date.now(); setTimeout(() => { if (lastSay <= t0 && SET.voice && spoke) window.HPSPEAK(line); }, 60); };      // only when the game itself says nothing
  window.HPSRAVANI = (kind, line) => {               // yay: well done · again: try once more · hi: someone tapped her · big: a whole set is done · idle: nothing touched for a while
    if (kind === 'again') { miss++; row = 0; } if (calm()) return; line = line || (kind === 'yay' ? window.HPPRAISE() : SV[kind] ? window.HPLINE(kind) : ''); if (/[A-Za-z]/.test(line)) svSay(line); const old = $('.svpop'); if (old) old.remove(); clearTimeout(popT); srv.classList.remove('out', 'cp', 'wv');
    if (kind === 'big') { const b = $('.svbig'); if (b) { b.innerHTML = ''; b.className = 'svbig cp dn'; b.appendChild(srv.querySelector('svg').cloneNode(true)); } return; }
    const r = srv.getBoundingClientRect(), w = srv.offsetWidth, left = r.right < innerWidth / 2, t = document.createElement('b'), z = 2.15; t.className = 'svpop' + (left ? ' lf' : ''); t.textContent = line;
    t.style.top = r.top + 6 + 'px'; t.style[left ? 'left' : 'right'] = (left ? r.left + w * z + 6 : innerWidth - r.right + w * z + 6) + 'px'; document.body.appendChild(t);
    srv.classList.remove('wv', 'cp', 'th', 'jp'); srv.classList.add('out', ...({ yay: ['cp'], again: ['th'], hi: ['wv', 'jp'], idle: ['wv'] }[kind] || ['wv'])); srv.classList.toggle('lf', left);
    popT = setTimeout(() => { t.remove(); srv.classList.remove('out', 'cp', 'wv', 'th', 'jp'); }, kind === 'yay' ? 2300 : 1800);
  };
  srv.onclick = () => window.HPSRAVANI('hi');

  // shared by the games: voice, ting, stars, a shower of little stars, pictures as big as the room allows
  // one sound engine for the whole page; it sleeps 4 s after the last sound, and at once when the page is left or hidden
  let ACX = null, acT = 0; const acOff = () => { clearTimeout(acT); if (ACX && ACX.state === 'running') ACX.suspend().catch(() => {}); };
  window.HPAC = () => { ACX = ACX || new (window.AudioContext || window.webkitAudioContext)(); if (ACX.state !== 'running') ACX.resume().catch(() => {}); clearTimeout(acT); acT = setTimeout(acOff, 4000); return ACX; };
  // the page is hidden (another tab or app, or the next page): the voice waits, moving pictures stand still; all go on when the child is back
  const seenAgain = () => document.hidden ? new Promise(r => { const f = () => { if (!document.hidden) { document.removeEventListener('visibilitychange', f); r(); } }; document.addEventListener('visibilitychange', f); }) : null;
  const rest = off => { document.documentElement.classList.toggle('away', off); if (off) { acOff(); try { speechSynthesis.cancel(); } catch (_) {} if (va) va.pause(); } else if (va && va.paused && !va.ended) { const a = va; a.play().catch(() => a.onended && a.onended()); } };
  document.addEventListener('visibilitychange', () => rest(document.hidden)); addEventListener('pagehide', () => rest(true)); addEventListener('pageshow', e => { if (e.persisted) rest(false); });
  // Sravani in a game is a still picture (the moving one was drawn again 60 times a second); she only blinks
  setInterval(() => { if (document.hidden || matchMedia('(prefers-reduced-motion:reduce)').matches) return; all('img[data-girl]').forEach(i => { const o = i.dataset.o = i.dataset.o || i.getAttribute('src'), s = new Image(); s.src = o.replace('.webp', '-blink.webp');
    s.decode().then(() => { i.src = s.src; setTimeout(() => { i.src = o; }, 150); }).catch(() => {}); }); }, 3800);
  let AC = null, spoke = false; document.addEventListener('pointerdown', () => { spoke = true; }, { capture: true, passive: true });
  // older phones: 100dvh is not known there and 100vh is taller than the screen, so the menu at the foot fell out of sight – the real height
  const fitH = () => { if (!(window.CSS && CSS.supports('height', '100dvh'))) document.body.style.height = window.innerHeight + 'px'; }; fitH(); addEventListener('resize', fitH);
  // the voice speaks the language of the words (owner, 22 Dec 2026: more languages); English otherwise
  const LANGOF = t => /[\u0D80-\u0DFF]/.test(t) ? 'si-LK' : /[\u0B80-\u0BFF]/.test(t) ? 'ta-IN' : /[\u0C80-\u0CFF]/.test(t) ? 'kn-IN' : /[\u0D00-\u0D7F]/.test(t) ? 'ml-IN' : /[\u0980-\u09FF]/.test(t) ? (document.documentElement.lang === 'as' ? 'as-IN' : 'bn-IN') : /[\u0A80-\u0AFF]/.test(t) ? 'gu-IN' : /[\u0A00-\u0A7F]/.test(t) ? 'pa-IN' : /[\u0B00-\u0B7F]/.test(t) ? 'or-IN' : /[\u0600-\u06FF]/.test(t) ? ({ sd: 'sd-IN', ks: 'ks-IN' }[document.documentElement.lang] || 'ur-IN') : /[\u0900-\u097F]/.test(t) ? ({ mr: 'mr-IN', ne: 'ne-NP' }[document.documentElement.lang] || 'hi-IN') : 'en-IN';
  // our own recorded voice (owner, 22 Dec 2026: "the phone's voice is bad"): Google's voice, made once into small files by voice.yml – nothing is asked of Google
  // while a child plays. A sentence is said part by part; if a part has no file, the phone's own voice says the rest (silent if it has no voice for that language).
  const GOOD = ['en-IN', 'hi-IN', 'te-IN', 'ta-IN', 'kn-IN', 'ml-IN', 'mr-IN', 'bn-IN', 'gu-IN', 'pa-IN', 'ur-IN'];
  const PARTS = t => (String(t).match(/[^!?.\u0964]+[!?.\u0964]*\s*/g) || []).map(s => s.trim().replace(/[!.\u0964]+$/, '').trim()).filter(Boolean);
  const vkey = async (l, t) => { const b = await crypto.subtle.digest('SHA-1', new TextEncoder().encode(l + '|' + t)); return [...new Uint8Array(b)].slice(0, 6).map(x => x.toString(16).padStart(2, '0')).join(''); };
  const synth = (t, l) => { if (!('speechSynthesis' in window)) return; try { const vs = speechSynthesis.getVoices(); if (vs.length && !l.startsWith('en') && !vs.some(v => v.lang.toLowerCase().startsWith(l.slice(0, 2)))) return;
    speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(t); u.lang = l; u.rate = .85; u.pitch = 1.15; speechSynthesis.speak(u); } catch (_) {} };
  let vtok = 0, va = null;
  window.HPSPEAK = async (t, lang) => {
    const k = ++vtok; lastSay = Date.now(); try { speechSynthesis.cancel(); } catch (_) {} if (va) { va.pause(); va = null; }
    const ps = Array.isArray(t) ? t.flatMap(([x, l]) => PARTS(x).map(p => [l || LANGOF(p), p])) : PARTS(t).map(p => [lang || LANGOF(p), p]);      // a list of [text, language]: each part in its own voice
    if (Array.isArray(t)) t = t.map(x => x[0]).join('. ');
    if (!ps.length || !(window.crypto && crypto.subtle) || !ps.every(([l]) => GOOD.includes(l))) return synth(t, lang || LANGOF(t));
    for (let i = 0; i < ps.length; i++) {
      if (document.hidden) await seenAgain();
      if (k !== vtok) return;
      const src = '/assets/voice/' + await vkey(ps[i][0], ps[i][1]) + '.mp3';
      const ok = await new Promise(res => { if (k !== vtok) return res(true); const a = va = new Audio(src); a.onended = () => { if (va === a) va = null; res(true); }; a.onerror = () => res(false); a.play().catch(() => res(false)); });
      if (!ok) { if (k === vtok) synth(ps.slice(i).map(x => x[1]).join('. '), lang || ps[i][0]); return; }
    }
  };
  window.HPWARM = async t => { try { for (const p of PARTS(t)) { const l = LANGOF(p); if (GOOD.includes(l)) fetch('/assets/voice/' + await vkey(l, p) + '.mp3').catch(() => {}); } } catch (_) {} };
  document.addEventListener('pointerdown', () => { Object.keys(SV).forEach(k => { const b = bag(k); if (b.length) window.HPWARM(SV[k][b[0]]); }); }, { once: true, capture: true, passive: true });
  window.HPSAY = t => { if (!SET.voice || !spoke) return; window.HPSPEAK(t); };
  window.HPTING = (f = 880) => { if (!SET.sound) return; try { AC = window.HPAC(); const o = AC.createOscillator(), g = AC.createGain(), t = AC.currentTime; o.frequency.value = f; g.gain.setValueAtTime(.12, t); g.gain.exponentialRampToValueAtTime(.001, t + .35); o.connect(g).connect(AC.destination); o.start(t); o.stop(t + .36); } catch (_) {} };
  window.HPCHEER = () => { if (!SET.sound) return; try { AC = window.HPAC(); const t0 = AC.currentTime;
    if (Math.random() < .5) { for (let i = 0; i < 6; i++) { const n = AC.createBufferSource(), d = AC.createBuffer(1, AC.sampleRate * .06, AC.sampleRate), x = d.getChannelData(0); for (let j = 0; j < x.length; j++) x[j] = (Math.random() * 2 - 1) * Math.pow(1 - j / x.length, 3);
        const f = AC.createBiquadFilter(), g = AC.createGain(); f.type = 'bandpass'; f.frequency.value = 1400 + Math.random() * 600; g.gain.value = .5; n.buffer = d; n.connect(f).connect(g).connect(AC.destination); n.start(t0 + i * .16 + Math.random() * .03); } }      // claps
    else [[523, 0], [659, .12], [784, .24], [1047, .36]].forEach(([fq, at]) => { const o = AC.createOscillator(), g = AC.createGain(); o.type = 'triangle'; o.frequency.value = fq; g.gain.setValueAtTime(.12, t0 + at); g.gain.exponentialRampToValueAtTime(.001, t0 + at + (at > .3 ? .6 : .2)); o.connect(g).connect(AC.destination); o.start(t0 + at); o.stop(t0 + at + .7); });      // ta-da
  } catch (_) {} };
  window.HPGOT = k => PROG[k] || []; window.HPSTAR = (k, i) => { const g = PROG[k] = PROG[k] || []; if (g.includes(i)) return; g.push(i); try { localStorage.setItem('hp-prog', JSON.stringify(PROG)); } catch (_) {} };
  window.HPWELL = () => { const quiet = Math.random() < .3, t = quiet ? '' : window.HPPRAISE(); if (quiet) { miss = 0; window.HPCHEER(); } else { window.HPTING(880); setTimeout(() => window.HPTING(1175), 120); } window.HPSRAVANI('yay', t || '👏'); const b = $('#burst'); if (!b) return t; b.innerHTML = '';
    for (let i = 0; i < 14; i++) { const s = document.createElement('span'); s.textContent = ['⭐', '🌟', '✨', '🎉'][i % 4]; s.style.setProperty('--x', (Math.random() * 240 - 120) + 'px'); s.style.setProperty('--y', (-Math.random() * 200 - 40) + 'px'); b.appendChild(s); } return t; };
  window.HPFIT = (b, n, max = 170, gap = 10) => { const w = b.clientWidth, h = b.clientHeight; let best = 0, cols = 1; if (!w || !h) return; for (let c = 1; c <= n; c++) { const r = Math.ceil(n / c), s = Math.min((w - gap * (c - 1)) / c, (h - gap * (r - 1)) / r, max); if (s > best + .5) { best = s; cols = c; } }
    best = Math.floor(best); b.style.setProperty('--s', best + 'px'); b.style.paddingInline = Math.max(0, Math.floor((w - cols * best - gap * (cols - 1)) / 2) - 1) + 'px'; };
  // an emoji this phone can't draw (an older phone) is left out of the games, never shown as an empty box
  const EOK = {}; let ecx = null, ew = 0;
  window.HPOK = t => { if (!t || /^</.test(t)) return true; if (t in EOK) return EOK[t]; try {
    if (!ecx) { const c = document.createElement('canvas'); c.width = c.height = 32; ecx = c.getContext('2d', { willReadFrequently: true }); ecx.font = '24px sans-serif'; ecx.textBaseline = 'top'; ew = ecx.measureText('😀').width || 24; }
    ecx.clearRect(0, 0, 32, 32); ecx.fillText(t, 0, 2); const d = ecx.getImageData(0, 0, 32, 32).data; let col = false, ink = false;
    for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 40) { ink = true; if (Math.abs(d[i] - d[i + 1]) > 18 || Math.abs(d[i + 1] - d[i + 2]) > 18) { col = true; break; } }
    return (EOK[t] = ink && (col || /[♟🕷]/u.test(t)) && ecx.measureText(t).width < ew * 1.5); } catch (_) { return (EOK[t] = true); } };
  const GAMES = [['/play/find/', '🔍', 'Find it', '#B9A2F0'], ['/play/colouring/', '🎨', 'Colouring', '#FFB3C0'], ['/play/puzzle/', '🧩', 'Puzzle', '#FFB3C0'], ['/english/words/', '🦁', 'Words', '#A8D5F2'],
    ['/english/colours/', '🌈', 'Colours', '#A8D5F2'], ['/numbers/count/', '🍎', 'Count', '#A9E0B8'], ['/english/tracing/capital/', 'A', 'ABC', '#A8D5F2'], ['/numbers/tracing/digits/', '123', '123', '#A9E0B8'],
    ['/telugu/tracing/achulu/', 'అ', 'అ ఆ ఇ', '#FFD79A'], ['/english/words/#space', '🪐', 'Space', '#A8D5F2'], ['/english/words/#flowers', '🌸', 'Flowers', '#A8D5F2']].concat(window.HPMORE || []);
  window.HPOTHERS = () => { const d = $('#lvdone'); if (!d || d.querySelector('.more')) return; const here = location.pathname + location.hash, pick = GAMES.filter(g => g[0] !== here && g[0].split('#')[0] !== location.pathname).sort(() => Math.random() - .5).slice(0, 3);
    const m = document.createElement('div'); m.className = 'more'; m.innerHTML = pick.map((g, i) => `<a href="${g[0]}" style="--c:${g[3]};--d:${.3 + i * .12}s"><i>${g[1]}</i>${g[2]}</a>`).join('') + `<a class="yv" data-gate href="${($('.ytb') || {}).href || '#'}" rel="noopener" style="--c:#fff;--d:.7s"><i><svg viewBox="0 0 24 24" width="40" height="40"><rect x="1.5" y="5" width="21" height="14.5" rx="4.5" fill="#E62117"/><path d="M10 9v6.5l5.5-3.25z" fill="#fff"/></svg></i>Videos</a>`; d.querySelector('.dr').before(m); };
  window.HPDONE = (n, href) => setTimeout(() => { $('#cstars').textContent = '⭐'.repeat(Math.min(n, 26)); if (href !== undefined) window.HPNEXT = href; window.HPOTHERS(); $('#lvdone').showModal(); window.HPSRAVANI('big'); }, 1500);

  // the little friends of the first page: a tap, and they jump
  all('.pal').forEach(b => b.onclick = () => { b.classList.remove('hop'); void b.offsetWidth; b.classList.add('hop'); window.HPTING(660); setTimeout(() => window.HPTING(990), 110);
    for (let i = 0; i < 6; i++) { const s = document.createElement('i'); s.textContent = ['⭐', '✨', '💛'][i % 3]; s.style.setProperty('--x', (Math.random() * 110 - 80) + 'px'); s.style.setProperty('--y', (Math.random() * 70 - 20) + 'px'); b.appendChild(s); setTimeout(() => s.remove(), 900); } });
  setTimeout(() => document.body.classList.add('set'), 1500);      // the icons pop in once, on opening – never again
  all('.in .it i').forEach((x, i) => x.style.setProperty('--d', Math.min(i * 35, 600) + 'ms'));

  // the first page: the slate shows one game after another; that game's icon lights up (scrolled away: one that can be seen)
  const SC = [...all('.sc')], main = $('#main'); if (SC.length && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    let k = 0, still = 0; const games = [...all('.in a.it')], calmDown = () => { still = Date.now() + 1800; }; main.addEventListener('scroll', calmDown, { passive: true }); main.addEventListener('pointerdown', calmDown, { passive: true });
    const seen = x => { const r = x.getBoundingClientRect(), m = main.getBoundingClientRect(); return r.top > m.top - 4 && r.bottom < m.bottom + 4; };
    const nudge = () => { games.forEach(x => x.classList.remove('try')); if (Date.now() < still || $('dialog[open]')) return; const key = SC[k].dataset.k; let t = games.find(x => (x.dataset.prog || '').startsWith(key + '/')); if (!t || !seen(t)) { if (seen($('.hs'))) return; const v = games.filter(seen); t = v[k % (v.length || 1)]; } if (t) t.classList.add('try'); };
    const turn = () => { SC[k].classList.remove('on'); k = (k + 1) % SC.length; SC[k].classList.add('on'); $('.hs').href = SC[k].dataset.u; setTimeout(nudge, 700); };
    setTimeout(nudge, 1900); setInterval(() => { if (!document.hidden) turn(); }, 3400);
  }

  // a parent passes the site on: the phone's own share sheet, else WhatsApp
  const lv = $('#love'), lb = $('#lovebox'); if (lv && lb) lv.onclick = () => { window.HPSHEET && window.HPSHEET(null); views(); lb.showModal(); };
  // total page views since the start, from our own counter: shown only from 100 (owner, 19 Dec 2026)
  function views() {
    const U = window.HPSTATS; if (!U || !/heropalaka\.com$/.test(location.hostname)) return;
    const show = n => { if (n >= 100) all('.gvn').forEach(p => { p.querySelector('b').textContent = n.toLocaleString('en-IN'); p.hidden = false; }); };
    let c = null; try { c = JSON.parse(sessionStorage.hpv || 'null'); } catch (_) {}
    if (c && Date.now() - c.t < 600000) return show(c.n);
    fetch(U).then(r => r.json()).then(d => { const n = Number(d.views) || 0; try { sessionStorage.hpv = JSON.stringify({ n, t: Date.now() }); } catch (_) {} show(n); }).catch(() => {});
  }
  if ($('main .gvn')) views();
  all('[data-copy]').forEach(b => b.onclick = async () => { try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = 'Copied ✓'; } catch (_) { prompt('UPI ID', b.dataset.copy); } });
  all('[data-share]').forEach(b => b.onclick = async () => { const url = b.dataset.share, text = b.dataset.text; if (navigator.share) { try { await navigator.share({ title: 'HERO Palaka', text, url }); } catch (_) {} } else window.open('https://wa.me/?text=' + encodeURIComponent(text + ' ' + url), '_blank', 'noopener'); });

  // a grown-ups' sum: before the settings, and before YouTube if the grown-ups locked it
  let then = null;
  function ask(fn) { const x = 3 + Math.floor(Math.random() * 7), y = 4 + Math.floor(Math.random() * 6); then = fn;
    $('#gq').textContent = x + ' + ' + y + ' = ?'; $('#gq').dataset.v = x + y; $('#ga').value = ''; $('#gate').classList.remove('no'); $('#gate').showModal(); $('#ga').focus(); }
  const ok = () => { const g = $('#gate'); if (+$('#ga').value === +$('#gq').dataset.v) { g.close(); const f = then; then = null; f && f(); } else { $('#ga').value = ''; g.classList.remove('no'); void g.offsetWidth; g.classList.add('no'); $('#ga').focus(); } };
  $('#gok').onclick = ok; $('#ga').onkeydown = e => { if (e.key === 'Enter') ok(); };
  document.addEventListener('click', e => { const a = e.target.closest('a[data-gate]'); if (!a) return; e.preventDefault();
    const go = () => window.open(a.href, '_blank', 'noopener'); if (SET.ytLock) ask(go); else go(); });

  const sd = $('#hpset'), cog = $('#cog');
  cog.onclick = () => { window.HPSHEET(null); ask(() => {
    sd.querySelectorAll('[data-k]').forEach(c => { const k = c.dataset.k; c.checked = !!SET[k]; c.onchange = () => { SET[k] = c.checked; window.HPKEEP(); }; });
    sd.querySelectorAll('[name=lvl]').forEach(r => { r.checked = r.value === SET.level; r.onchange = () => { SET.level = r.value; window.HPKEEP(); }; });
    cog.classList.add('on'); sd.showModal(); }); };
  sd.addEventListener('close', () => cog.classList.remove('on'));

  // pictures that move forever stand still while they are off the screen
  const mv = document.querySelectorAll('.pal, .ridecard, .crayon');
  if (mv.length && 'IntersectionObserver' in window) { const io = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('offs', !e.isIntersecting)), { rootMargin: '60px' }); mv.forEach(x => io.observe(x)); }

  // the site as an app on the home screen (24 Dec 2026): sw.js keeps what was played, so it also opens without internet
  if ('serviceWorker' in navigator) addEventListener('load', () => { const first = !navigator.serviceWorker.controller;
    navigator.serviceWorker.register('/sw.js').then(() => navigator.serviceWorker.ready).then(r => {      // the very first page was loaded before sw.js was there: keep it too
      if (first) r.active.postMessage({ keep: [location.pathname, ...performance.getEntriesByType('resource').map(e => e.name).filter(u => u.startsWith(location.origin))] }); }).catch(() => {}); });
  // no "install" pop-up in front of a child: the button is on the Parents page only
  let inst = null; const box = $('#getapp'), alone = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  addEventListener('beforeinstallprompt', e => { e.preventDefault(); inst = e; if (box) { box.querySelector('.ib').hidden = false; box.querySelector('.ih').hidden = true; } });
  if (box && !alone) { box.hidden = false;
    const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Mac/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
    box.querySelector(ios ? '.ios' : '.oth').hidden = false;
    box.querySelector('.ib').onclick = () => { if (!inst) return; inst.prompt(); inst.userChoice.then(c => { if (c.outcome === 'accepted') box.hidden = true; inst = null; }); };
    addEventListener('appinstalled', () => { box.hidden = true; }); }

  // the Palaka Ride card: village, sea, snow, town, space – the next picture is fetched only when it is its turn, and only while the card is seen
  const rc = $('.ridecard'); if (rc) { const P = [...rc.querySelectorAll('.sc1')]; let k = 0; setInterval(() => { if (document.hidden || rc.classList.contains('offs') || calm()) return; const n = P[(k + 1) % P.length]; if (n.dataset.src) { n.src = n.dataset.src; delete n.dataset.src; } n.decode().then(() => { P[k].classList.remove('on'); k = P.indexOf(n); n.classList.add('on'); }).catch(() => {}); }, 3600); }
})();
