// b1moment.mjs — PUBLISHED PIN from
// research/experiments/parabola-budget0-moment-0200z-20261213/scripts/b1moment.mjs
// (fetched from main @ 06130da0, byte-identical, unmodified)
'use strict';

const C3 = (k) => (BigInt(k) * BigInt(k - 1) * BigInt(k - 2)) / 6n;

function minSumSq(k, S) {
  let best = null;
  const half = Math.floor((k - 1) / 2);
  for (let off = -2; off <= 2; off++) {
    const start = Math.floor(S / k) - half + off;
    let arr = [];
    for (let i = 0; i < k; i++) arr.push(start + i);
    let s = arr.reduce((a, b) => a + b, 0);
    let d = S - s;
    while (d > 0) {
      let idx = -1;
      for (let i = k - 1; i >= 0; i--) {
        if (i === k - 1 || arr[i] + 1 < arr[i + 1]) { idx = i; break; }
      }
      if (idx < 0) break;
      arr[idx]++; d--;
    }
    while (d < 0) {
      let idx = -1;
      for (let i = 0; i < k; i++) {
        if (i === 0 || arr[i] - 1 > arr[i - 1]) { idx = i; break; }
      }
      if (idx < 0) break;
      arr[idx]--; d++;
    }
    if (d !== 0) continue;
    const ss = arr.reduce((a, b) => a + b * b, 0);
    if (best === null || ss < best) best = ss;
  }
  return best;
}

function maxSumSq(k, S, n) {
  let arr = [];
  const half = Math.floor(k / 2);
  for (let i = 0; i < half; i++) { arr.push(-(n - i)); arr.push(n - i); }
  if (k % 2 === 1) arr.push(0);
  arr.sort((a, b) => a - b);
  let s = arr.reduce((a, b) => a + b, 0);
  let d = S - s;
  while (d > 0) {
    let done = false;
    const used = new Set(arr);
    let order = [...arr].sort((a, b) => Math.abs(a) - Math.abs(b));
    for (const x of order) {
      for (let y = x + 1; y <= n; y++) {
        if (!used.has(y)) {
          arr[arr.indexOf(x)] = y; d -= (y - x); done = true; break;
        }
      }
      if (done) break;
    }
    if (!done) return null;
  }
  while (d < 0) {
    let done = false;
    const used = new Set(arr);
    let order = [...arr].sort((a, b) => Math.abs(a) - Math.abs(b));
    for (const x of order) {
      for (let y = x - 1; y >= -n; y--) {
        if (!used.has(y)) {
          arr[arr.indexOf(x)] = y; d += (x - y); done = true; break;
        }
      }
      if (done) break;
    }
    if (!done) return null;
  }
  return arr.reduce((a, b) => a + b * b, 0);
}

function analyze(k) {
  const K = BigInt(k);
  const n = Number((C3(k) + K - 2n) / 2n);
  const D = k * k - 5 * k + 8;
  const A = (k * k * (k - 3) * (k - 3)) / 4 - (k - 2);
  const N = 2n * BigInt(n) * BigInt(n + 1) * BigInt(2 * n + 1) / 3n;
  const Smax = Math.floor((6 * n) / (k * (k - 3)));
  const valid = [];
  for (let S = -Smax; S <= Smax; S++) {
    const num = N + 2n * BigInt(A) * BigInt(S) * BigInt(S);
    if (num % BigInt(D) === 0n) {
      const st2 = Number(num / BigInt(D));
      valid.push({ S, st2, numbig: num });
    }
  }
  const survivors = [];
  for (const v of valid) {
    const st2b = v.numbig / BigInt(D);
    const parOK = ((st2b % 2n) + 2n) % 2n === BigInt(((v.S % 2) + 2) % 2);
    if (!parOK) { v.dead = 'parity'; continue; }
    if (v.st2 < 9007199254740992) {
      const lo = minSumSq(k, v.S);
      const hi = maxSumSq(k, v.S, n);
      if (lo === null || hi === null) { v.dead = 'range-null'; continue; }
      if (v.st2 < lo) { v.dead = 'below-min(' + lo + ')'; continue; }
      if (v.st2 > hi) { v.dead = 'above-max(' + hi + ')'; continue; }
    }
    survivors.push(v);
  }
  return { k, n, D, Smax, valid, survivors };
}

const [kminS, kmaxS, modeS] = process.argv.slice(2);
const kmin = parseInt(kminS || '4', 10);
const kmax = parseInt(kmaxS || '40', 10);
const mode = modeS || 'all';

let kills = 0, robust = 0;
for (let k = kmin; k <= kmax; k++) {
  if (k < 4) continue;
  const C = Number(C3(k));
  const parity = (C + k - 1) % 2;
  if (parity === 0) {
    if (mode === 'all') console.log(`k=${k}: budget-0 board (k≡1 mod 4) — see K2223`);
    continue;
  }
  const r = analyze(k);
  if (r.survivors.length === 0) {
    kills++;
    const why = r.valid.length === 0
      ? 'no integer S (integrality kill)'
      : 'all valid S die: ' + r.valid.map(v => `S=${v.S}:${v.dead}`).join(' ');
    console.log(`k=${k} n=${r.n}: MOMENT-KILL (${why})`);
  } else {
    robust++;
    if (mode === 'all') {
      console.log(`k=${k} n=${r.n}: survives moment — S candidates: ` +
        r.survivors.map(v => `S=${v.S} sumsq=${v.st2}`).join(', '));
    }
  }
}
console.log(`# b1moment: k=${kmin}..${kmax} (k≢1 mod 4): moment-kills=${kills} survivors=${robust}`);
