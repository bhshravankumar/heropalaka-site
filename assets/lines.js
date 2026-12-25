/* The separator lines of the first page (owner, 25 Dec 2026): 10 kinds of line × 10 little pictures = 100, and the 10 lines without a picture.
   A new one on every opening, none of the last 30 again. The top one is written by the pencil; the one above Palaka Ride is simply there.
   Drawn once and then still, so it costs nothing afterwards. */
(() => {
  'use strict';
  const INK = '#3A2A26', H = 30, M = 15, n1 = v => Math.round(v * 10) / 10;
  // a line from a to b (pixels), around the middle: k whole pieces, so it always ends where it should
  const rep = (a, b, p, f) => { const k = Math.max(1, Math.round((b - a) / p)), w = (b - a) / k; let d = `M${n1(a)} ${M}`; for (let i = 0; i < k; i++) d += f(a + i * w, w, i); return d; };
  const flat = (a, b) => `M${n1(a)} ${M}H${n1(b)}`;
  const LINES = [
    ['straight', flat, 3.6], ['dots', flat, 6, '0 13'], ['dashes', flat, 4, '13 11'], ['dash-dot', flat, 4.4, '14 11 0 11'],
    ['wave', (a, b) => rep(a, b, 32, (x, w) => `q${n1(w / 4)} -9 ${n1(w / 2)} 0t${n1(w / 2)} 0`), 3.6],
    ['zigzag', (a, b) => rep(a, b, 24, (x, w) => `l${n1(w / 4)} -6l${n1(w / 2)} 12l${n1(w / 4)} -6`), 3.4],
    ['bumps', (a, b) => rep(a, b, 24, (x, w) => `a${n1(w / 2)} 10 0 0 1 ${n1(w)} 0`), 3.4],
    ['loops', (a, b) => { a += 5; b -= 5; const k = Math.max(1, Math.round((b - a) / 22)), w = (b - a) / k; let d = `M${n1(a)} ${M + 6}`; for (let j = 1; j <= k * 14; j++) { const q = j / 14 * 2 * Math.PI; d += `L${n1(a + w * j / 14 - 8 * Math.sin(q))} ${n1(M - 1 + 7 * Math.cos(q))}`; } return d; }, 3],
    ['two lines', (a, b) => `M${n1(a)} ${M - 4}H${n1(b)}M${n1(a)} ${M + 4}H${n1(b)}`, 2.8],
    ['steps', (a, b) => rep(a, b, 28, (x, w) => `v-5h${n1(w / 2)}v10h${n1(w / 2)}v-5`), 3.2]];
  const ell = (n, rx, ry, cy, c) => Array.from({ length: n }, (_, i) => `<ellipse cx="0" cy="${cy}" rx="${rx}" ry="${ry}" fill="${c}" transform="rotate(${i * 360 / n})"/>`).join('');
  // the little pictures, each in a box from -12 to 12
  const PICS = [
    ['star', '<path d="M0-10.5L3-3.6 10.4-3 4.8 2 6.5 9.3 0 5.4-6.5 9.3-4.8 2-10.4-3-3-3.6Z" fill="#FFC83D"/>'],
    ['heart', '<path d="M0 9.5C-7 4.5-10.5 1-10-3.5-9.5-8.5-3-9.5 0-4.5 3-9.5 9.5-8.5 10-3.5 10.5 1 7 4.5 0 9.5Z" fill="#F0506E"/>'],
    ['flower', ell(6, 3.3, 4.2, -6, '#F58BC0') + '<circle r="3.6" fill="#FFD23D"/>'],
    ['leaf', '<path d="M-10 7C-10-5-1-9.5 10-9 10 3 3 10-7 6.5Z" fill="#4DB868"/><path d="M-10.5 10C-6 4-1 0 5-4" fill="none"/>'],
    ['sun', '<path d="M0-11V-8M0 8V11M-11 0H-8M8 0H11M-7.8-7.8L-5.7-5.7M5.7 5.7L7.8 7.8M-7.8 7.8L-5.7 5.7M5.7-5.7L7.8-7.8" stroke="#F79A1E" stroke-width="2.6"/><circle r="6" fill="#FFD23D"/>'],
    ['moon', '<path d="M4-10A10.2 10.2 0 1 0 9.5 5 8.4 8.4 0 0 1 4-10Z" fill="#FFE07A"/><circle cx="7.5" cy="-4.5" r="1.5" fill="#FFC83D" stroke="none"/>'],
    ['butterfly', '<path d="M0-1C-3-10-11-10-10.5-3-10 1-5 2 0 1ZM0-1C3-10 11-10 10.5-3 10 1 5 2 0 1Z" fill="#9B6CE0"/><path d="M0 1C-7 1-9 8-5 9-2 9.5 0 5 0 1ZM0 1C7 1 9 8 5 9 2 9.5 0 5 0 1Z" fill="#F79A1E"/><path d="M0-5V7M0-5L-2.5-9M0-5L2.5-9" fill="none"/>'],
    ['fish', '<path d="M4 0L11-6V6Z" fill="#F79A1E"/><path d="M-10.5 0C-7-8 3-8 6 0 3 8-7 8-10.5 0Z" fill="#3FA9F5"/><circle cx="-5.5" cy="-1.5" r="1.3" fill="#3A2A26" stroke="none"/><path d="M-1-4.5Q1.5 0-1 4.5" fill="none"/>'],
    ['balloon', '<path d="M0 6Q3 8 0 11.5" fill="none"/><ellipse cy="-2.5" rx="7" ry="8.3" fill="#F0506E"/><path d="M-1.8 5.7H1.8L0 7.8Z" fill="#F0506E"/><path d="M-3.5-5.5Q-2.5-8 0-8" fill="none" stroke="#fff" stroke-width="1.6"/>'],
    ['muggu', '<g fill="none" stroke="#E8445A" stroke-width="1.9"><path d="M0-10.5L10.5 0 0 10.5-10.5 0Z"/><path d="M0 0C-7-3-3-9 0-5 3-9 7-3 0 0ZM0 0C-7 3-3 9 0 5 3 9 7 3 0 0Z" stroke="#2FB463"/></g><g stroke="none" fill="#2C8CEB"><circle cx="-6" r="1.4"/><circle cx="6" r="1.4"/></g>']];
  const INKS = [['#E8445A', '#F79A1E', '#FFD23D', '#2FB463', '#2C8CEB', '#8E44D9', '#E8445A'], ['#F0506E', '#F79A1E', '#FFC21F'], ['#2FB463', '#17A79B', '#2C8CEB'], ['#8E6CD9', '#E667A8', '#F79A1E'], ['#2C8CEB', '#8E44D9', '#F0506E'], ['#F79A1E', '#2FB463', '#2C8CEB']];
  let ids = 0;
  // c: the number of the line (0–99 with a picture, 100–109 without), k: the colours
  function draw(el, c, k, still) {
    const w = el.clientWidth; if (!w) return; el._l = [c, k, w];
    const [, f, th, dash] = LINES[c % 10], pic = c < 100 ? PICS[Math.floor(c / 10)] : null, id = 'ln' + (++ids), cols = INKS[k], end = w - 5, at = [];
    if (pic) { const n = Math.max(2, Math.round(w / 125)); for (let i = 0; i < n; i++) at.push(w * (i + .5) / n); }
    let d = '', a = 5; at.forEach(x => { d += f(a, x - 19); a = x + 19; }); d += f(a, end);
    const when = x => .3 + 1.8 * (.5 - Math.sin(Math.asin(1 - 2 * x / w) / 3));      // the moment the pencil passes here
    el.classList.toggle('new', !still);
    el.querySelectorAll('.ln').forEach(x => x.remove());
    el.insertAdjacentHTML('afterbegin', `<svg class="ln" viewBox="0 0 ${w} ${H}"><defs><linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="${w}" y2="0">${cols.map((q, i) => `<stop offset="${n1(100 * i / (cols.length - 1))}%" stop-color="${q}"/>`).join('')}</linearGradient></defs>` +
      `<path class="lw" d="${d}" fill="none" stroke="url(#${id})" stroke-width="${th}" stroke-linecap="round" stroke-linejoin="round"${dash ? ` stroke-dasharray="${dash}"` : ''}/>` +
      at.map(x => `<g transform="translate(${n1(x)} ${M})"><g class="lp" style="--t:${when(x).toFixed(2)}s" stroke="${INK}" stroke-width="1.3" stroke-linejoin="round" stroke-linecap="round">${pic[1]}</g></g>`).join('') + '</svg>');
  }
  const KEY = 'hp-lines'; let old = []; try { old = JSON.parse(localStorage.getItem(KEY) || '[]'); if (!Array.isArray(old)) old = []; } catch (_) {}
  const pick = () => { let c; do c = Math.floor(Math.random() * (LINES.length * (PICS.length + 1))); while (old.includes(c)); old.push(c); old = old.slice(-30); return c; };
  const els = [...document.querySelectorAll('.crayon')]; let last = -1;
  els.forEach(el => { const c = pick(); let k; do k = Math.floor(Math.random() * INKS.length); while (k === last); last = k; draw(el, c, k, el.classList.contains('quiet')); });
  try { localStorage.setItem(KEY, JSON.stringify(old)); } catch (_) {}
  let t = 0; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(() => els.forEach(el => { const l = el._l; if (!l || Math.abs(l[2] - el.clientWidth) > 1) l ? draw(el, l[0], l[1], true) : draw(el, pick(), 0, true); }), 150); });      // the tablet is turned: the same line, in the new width
  window.HPLINES = { draw, LINES: LINES.map(x => x[0]), PICS: PICS.map(x => x[0]), n: LINES.length * (PICS.length + 1) };
})();
