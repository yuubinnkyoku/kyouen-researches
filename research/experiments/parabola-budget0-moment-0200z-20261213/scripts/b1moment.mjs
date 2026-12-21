// b1moment.mjs — budget-1 moment lemma scanner (0200z session, 2026-12-13).
//
// Lemma (paper, this session): let T ⊆ board(n) = [-n,n], |T| = k, be a
// saturated set on a budget-1 board: #ext = (2n+1) - k = C(k,3) - 1.
// Saturation forces an injection ext -> triples (each exterior p needs a
// triple tau with sum(tau) = -p; distinct p need distinct tau), leaving exactly
// ONE unused triple u. Then for EVERY choice of injection:
//   sum(u) = S * k(k-3)/2            (S := sum(T))
//   sum(t^2) = 2n(n+1)(2n+1)/(3D) + 2*S^2*[k^2(k-3)^2/4 - (k-2)]/D
//     where D = k^2 - 5k + 8 = (k-2)(k-3)+2.
// Necessarily |sum(u)| <= 3n  =>  |S| <= 6n/(k(k-3)).
// If no integer S with |S| <= 6n/(k(k-3)) makes sum(t^2) an integer, the
// board is KILLED (paper proof + arithmetic only).
//
// Additional necessary checks for surviving S:
//   parity:  sum(t^2) ≡ S (mod 2)   (t^2 ≡ t mod 2)
//   range:   minSumSq(k,S) <= sum(t^2) <= maxSumSq(k,S,n)
//
// Usage: node b1moment.mjs <kmin> <kmax> [mode]
//   mode=all: print every k; mode=kills: print only moment-kills.
'use strict';

const C3 = (k) => (BigInt(k) * BigInt(k - 1) * BigInt(k - 2)) / 6n;

// min sum of squares of k distinct integers with sum S (greedy: cluster near S/k)
function minSumSq(k, S) {
  // place k distinct integers as tightly as possible around S/k.
  // standard construction: take the k consecutive integers closest to S/k,
  // then shift by the remainder.
  const q = Math.floor(S / k); // may be negative
  // candidate multiset: {q - floor((k-1)/2) ... } consecutive, then adjust
  // we do a small local search instead: start from consecutive run containing
  // the densest cluster, then fix the sum by moving the extreme elements.
  let best = null;
  const half = Math.floor((k - 1) / 2);
  for (let off = -2; off <= 2; off++) {
    const start = q - half + off;
    let arr = [];
    for (let i = 0; i < k; i++) arr.push(start + i);
    let s = arr.reduce((a, b) => a + b, 0);
    let d = S - s;
    // adjust: increase the largest elements if d>0, decrease smallest if d<0
    while (d > 0) {
      // find element that can be increased without collision, prefer largest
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
  return best; // null if S unreachable (shouldn't happen in our range)
}

// max sum of squares of k distinct integers in [-n,n] with sum S
function maxSumSq(k, S, n) {
  // greedy: pair up extremes +-x to keep sum 0, then fix remainder
  // simple approach: local search from symmetric-extreme config
  let arr = [];
  const half = Math.floor(k / 2);
  for (let i = 0; i < half; i++) { arr.push(-(n - i)); arr.push(n - i); }
  if (k % 2 === 1) arr.push(0);
  arr.sort((a, b) => a - b);
  let s = arr.reduce((a, b) => a + b, 0);
  let d = S - s;
  // adjust by moving the smallest-magnitude elements
  while (d > 0) {
    // increase some element to a free value, prefer keeping extremes:
    // find element with smallest |x| that can move up to a free slot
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
  const A = (k * k * (k - 3) * (k - 3)) / 4 - (k - 2); // integer: k(k-3) even
  const N = 2n * BigInt(n) * BigInt(n + 1) * BigInt(2 * n + 1) / 3n; // integer
  const Smax = Math.floor((6 * n) / (k * (k - 3)));
  const valid = [];
  for (let S = -Smax; S <= Smax; S++) {
    const num = N + 2n * BigInt(A) * BigInt(S) * BigInt(S);
    if (num % BigInt(D) === 0n) {
      const st2 = Number(num / BigInt(D));
      valid.push({ S, st2, numbig: num });
    }
  }
  // apply parity + range checks
  // parity is EXACT (BigInt): t^2 = t mod 2 => sum(t^2) = S mod 2.
  // range checks use Number magnitude and are only trustworthy when
  // sum(t^2) < 2^53 (k <~ 1000); they are annotations, never kill-deciders
  // for large k (v1 of this scanner had a false parity-kill at k=7887 from
  // Number conversion of a >2^53 sumsq — fixed here).
  const survivors = [];
  for (const v of valid) {
    const st2b = v.numbig / BigInt(D);
    const parOK = ((st2b % 2n) + 2n) % 2n === BigInt(((v.S % 2) + 2) % 2);
    if (!parOK) { v.dead = 'parity'; continue; }
    if (v.st2 < 9007199254740992) { // exact Number regime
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
  const parity = (C + k - 1) % 2; // 0 => budget-0 board at n_max (k≡1 mod 4)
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
