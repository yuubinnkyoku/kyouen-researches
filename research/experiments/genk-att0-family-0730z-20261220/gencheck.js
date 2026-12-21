'use strict';
// Numeric high-precision check of the general-k at-t0 degeneration family (k=4..12).
// h(form) = (form - box) polynomial, evaluated at t0 = cot(pi/(4k-4)) with 80-digit
// fixed-point arithmetic (pi computed via Machin, no transcribed constants).
const trim = (a) => { let n = a.length; while (n > 0 && a[n - 1] === 0n) n--; return a.slice(0, n); };
const padd = (a, b) => { const n = Math.max(a.length, b.length), r = new Array(n).fill(0n);
  for (let i = 0; i < a.length; i++) r[i] += a[i];
  for (let i = 0; i < b.length; i++) r[i] += b[i]; return trim(r); };
const psub = (a, b) => { const n = Math.max(a.length, b.length), r = new Array(n).fill(0n);
  for (let i = 0; i < a.length; i++) r[i] += a[i];
  for (let i = 0; i < b.length; i++) r[i] -= b[i]; return trim(r); };
const pmul = (a, b) => { if (!a.length || !b.length) return [];
  const r = new Array(a.length + b.length - 1).fill(0n);
  for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) r[i + j] += a[i] * b[j];
  return trim(r); };
const pscale = (a, k) => trim(a.map(c => c * k));
const onePt2 = [1n, 0n, 1n];
const pow1Pt2 = (k) => { let r = [1n]; for (let i = 0; i < k; i++) r = pmul(r, onePt2); return r; };
const cmul = (a, b) => ({ re: psub(pmul(a.re, b.re), pmul(a.im, b.im)), im: padd(pmul(a.re, b.im), pmul(a.im, b.re)) });
const W2 = { re: [-1n, 0n, 1n], im: [0n, 2n] };
const cpowCache = [null, W2];
function cpow(r) { if (cpowCache[r]) return cpowCache[r]; let w = W2;
  for (let k = 2; k <= r; k++) w = cmul(w, W2); cpowCache[r] = w; return w; }
const fNum = (r) => psub(cpow(r).im, cpow(r).re);
const gNum = (r) => padd(cpow(r).im, cpow(r).re);
// ---- fixed point ----
const D = 80n;
const SCALE = 10n ** D;
function atanInv(x) { // atan(1/x) * 10^80
  let term = SCALE / x, sum = term, m = 1n, x2 = x * x;
  while (term !== 0n) {
    term = term / x2;
    const t = term / (2n * m + 1n);
    if (t === 0n) break;
    sum += (m % 2n === 1n) ? -t : t;
    m++;
  }
  return sum;
}
const PI = 16n * atanInv(5n) - 4n * atanInv(239n);
const piStr = PI.toString();
console.log('pi check:', piStr.slice(0, 25), '(expect 31415926535897932384626433)');
function sinCos(x) { // x = value*10^80, 0 < x < 1
  const x2 = x * x / SCALE;
  let s = x, term = x, n = 1n;
  while (true) {
    term = term * x2 / SCALE / ((2n * n) * (2n * n + 1n));
    if (term === 0n) break;
    s += (n % 2n === 1n) ? -term : term; n++;
  }
  let c = SCALE, t2 = SCALE, m = 0n;
  while (true) {
    t2 = t2 * x2 / SCALE / ((2n * m + 1n) * (2n * m + 2n));
    if (t2 === 0n) break;
    c += (m % 2n === 0n) ? -t2 : t2; m++;
  }
  return { s, c };
}
function evalP(P, tn) { const d = P.length - 1; let s = 0n;
  for (let i = 0; i <= d; i++) s += P[i] * tn ** BigInt(i) * SCALE ** BigInt(d - i);
  return s; }
console.log('k | n | t0 | max relative |h(t0)| over 8 forms');
let allok = true;
for (let k = 4; k <= 12; k++) {
  const n = 4 * k - 4;
  const phi = PI / BigInt(n);
  const { s, c } = sinCos(phi);
  const t0 = c * SCALE / s;
  const NA = 2 * k + 1;
  const box = new Array(NA).fill(0); box[1] = 1; box[2 * k - 1] = 1; // g2 + g_{2k}
  const idx = (name) => { const ty = name[0], num = parseInt(name.slice(1)); const r = num / 2;
    return ty === 'f' ? 2 * (r - 1) : 2 * (r - 1) + 1; };
  const A = 2 * k - 4, B = 2 * k;
  const forms = [
    ['-f2+g2', [['f2', -1], ['g2', 1]]],
    ['-f2+g' + A, [['f2', -1], ['g' + A, 1]]],
    ['-f2+f' + B, [['f2', -1], ['f' + B, 1]]],
    ['+g2+f' + A, [['g2', 1], ['f' + A, 1]]],
    ['+f' + A + 'g' + A, [['f' + A, 1], ['g' + A, 1]]],
    ['+f' + A + 'f' + B, [['f' + A, 1], ['f' + B, 1]]],
    ['+g' + A + 'g' + B, [['g' + A, 1], ['g' + B, 1]]],
    ['+f' + B + 'g' + B, [['f' + B, 1], ['g' + B, 1]]],
  ];
  let maxRel = 0;
  for (const [name, atoms] of forms) {
    const d = new Array(NA).fill(0);
    for (const [a, co] of atoms) d[idx(a)] += co;
    const dd = d.map((x, i) => x - box[i]);
    let P = [];
    for (let i = 0; i < NA; i++) {
      if (dd[i] === 0) continue;
      let num, kk;
      if (i === NA - 1) { num = [BigInt(dd[i])]; kk = k; }
      else { const rr = Math.floor(i / 2) + 1;
        num = pscale(i % 2 === 0 ? fNum(rr) : gNum(rr), BigInt(dd[i])); kk = k - rr; }
      P = padd(P, pmul(num, pow1Pt2(kk)));
    }
    const v = evalP(P, t0);
    const deg = P.length - 1;
    // term scale T = max_i |P[i]|*tn^i*SCALE^(d-i) (BigInt); relative = |v|/T
    let T = 0n;
    for (let i = 0; i <= deg; i++) {
      const a = (P[i] < 0n ? -P[i] : P[i]) * t0 ** BigInt(i) * SCALE ** BigInt(deg - i);
      if (a > T) T = a;
    }
    const av = v < 0n ? -v : v;
    // rel = av/T as float via 100-digit fixed ratio (0 if av==0); the 80-digit
    // t0 approximation alone forces rel ~< 1e-60, so a measured rel around
    // 1e-70..1e-85 confirms cancellation to the precision floor
    const rel = av === 0n ? 0 : Number(av * (10n ** 100n) / T) / 1e100;
    if (rel > maxRel) maxRel = rel;
  }
  const ok = maxRel < 1e-60;
  if (!ok) allok = false;
  console.log(k, '|', n, '|', (Number(t0) / 1e80).toFixed(10), '|', maxRel.toExponential(3), ok ? 'OK' : 'FAIL');
}
console.log('ALL:', allok ? 'family vanishes at t0 for k=4..12 (80-digit numeric)' : 'FAILURE');
