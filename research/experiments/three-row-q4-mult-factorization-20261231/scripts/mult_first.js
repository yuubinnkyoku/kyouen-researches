// mult_first.js — certified first-occurrence determination for
// mult(s) = M (3xM q=4 comp2, K8269 closed form, PROVED for all s >= 3).
//
// mult(s) = (D - S)/2, D = prod_{p^f || s^2+8, p = 1 (8)} (f+1),
// S = 1 iff all split exponents even; 0 if some q = 3 (8) has odd
// exponent.  For mult(s) = M every admissible split f-vector has
// prod(f+1) in {2M, 2M+1}, so SOME split prime p has exponent
// e >= emin(M) (the min over f-vectors of the max exponent).
// Hence every solution s lies in a residue class s = +-r mod p^emin
// (r^2 = -8 mod p^emin, Hensel-lifted), and p^emin <= s^2+8.
// We enumerate exactly those classes up to S_cap, factor the
// remaining quotient, and compute mult exactly.  This is a complete
// (certified) enumeration of all s < S_cap with mult(s) = M — not a
// sample.  All arithmetic in BigInt; Miller-Rabin deterministic
// (< 3.317e24), Brent-rho factoring.
//
// Usage: node mult_first.js <M> <S_cap> [time_limit_s]
'use strict';
const fs = require('fs');
const STATE_DIR = '.';

// ---------- small primes / sieve ----------
function sieve(n) {
  const b = Buffer.alloc(n + 1, 1); b[0] = b[1] = 0;
  for (let i = 2; i * i <= n; i++) if (b[i]) for (let j = i * i; j <= n; j += i) b[j] = 0;
  const ps = []; for (let i = 2; i <= n; i++) if (b[i]) ps.push(i);
  return ps;
}
const SMALL = sieve(2000);

// ---------- deterministic MR (< 3.317e24) ----------
function powmod(b, e, m) { b %= m; if (b < 0n) b += m; let r = 1n; while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; } return r; }
function isPrime(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n === p) return true; if (n % p === 0n) return false;
  }
  let d = n - 1n, r = 0n;
  while ((d & 1n) === 0n) { d >>= 1n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    let x = powmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 1n; i < r; i++) { x = x * x % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}

// ---------- Brent-rho ----------
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a < 0n ? -a : a; }
function brent(n) {
  if ((n & 1n) === 0n) return 2n;
  for (let c = 1n; c < 200n; c++) {
    let y = 2n, g = 1n, r = 1n, q = 1n, x = 2n, ys = 2n, fail = false;
    let iter = 0n;
    while (g === 1n) {
      x = y;
      for (let i = 0n; i < r; i++) { y = y * y % n + c; if (y >= n) y -= n; }
      let k = 0n;
      while (k < r && g === 1n) {
        ys = y;
        const lim = r - k > 128n ? 128n : r - k;
        for (let i = 0n; i < lim; i++) {
          y = y * y % n + c; if (y >= n) y -= n;
          const d = x > y ? x - y : y - x;
          if (d === 0n) { fail = true; break; }
          q = q * d % n;
          iter++;
        }
        if (fail) break;
        if (q !== 0n) g = gcd(q, n);
        if (g === 1n) g = 1n; // no-op clarity
        if (q === 0n) { fail = true; break; }
        k += 128n;
        if (iter > 20000000n) throw new Error('brent cap n=' + n);
      }
      r <<= 1n;
      if (fail) break;
    }
    if (fail) continue;
    if (g !== n) return g;
    g = 1n;
    for (let it = 0; it < 2000000 && g === 1n; it++) {
      ys = ys * ys % n + c; if (ys >= n) ys -= n;
      const d = x > ys ? x - ys : ys - x;
      if (d === 0n) { g = n; break; }
      g = gcd(d, n);
    }
    if (g !== 1n && g !== n) return g;
  }
  throw new Error('brent exhausted n=' + n);
}
function factorInto(n, fac) { // fac: Map<BigInt prime, exp>
  if (n === 1n) return;
  const st = [n];
  while (st.length) {
    let m = st.pop();
    if (m === 1n) continue;
    for (const p of SMALL) {
      const pb = BigInt(p);
      if (pb * pb > m) break;
      if (m % pb === 0n) { let e = 0; while (m % pb === 0n) { m /= pb; e++; } fac.set(pb, (fac.get(pb) || 0) + e); }
    }
    if (m === 1n) continue;
    if (isPrime(m)) { fac.set(m, (fac.get(m) || 0) + 1); continue; }
    // perfect square / power shortcut
    let rt = iroot(m, 2n);
    if (rt * rt === m) { st.push(rt); st.push(rt); continue; }
    const f = brent(m);
    st.push(f); st.push(m / f);
  }
}
function iroot(n, k) { // floor n^(1/k)
  if (n < 2n) return n;
  let x = 1n << (BigInt(n.toString(2).length) / k + 1n);
  for (;;) {
    const y = ((k - 1n) * x + n / powbig(x, k - 1n)) / k;
    if (y >= x) break; x = y;
  }
  return x;
}
function powbig(b, e) { let r = 1n; for (let i = 0n; i < e; i++) r *= b; return r; }

// ---------- Tonelli-Shanks + Hensel ----------
function sqrtModP(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0n) return 0n;
  if (powmod(a, (p - 1n) / 2n, p) !== 1n) return null;
  if ((p % 4n) === 3n) return powmod(a, (p + 1n) / 4n, p);
  let q = p - 1n, s = 0n;
  while ((q & 1n) === 0n) { q >>= 1n; s++; }
  let z = 2n;
  while (powmod(z, (p - 1n) / 2n, p) !== p - 1n) z++;
  let m = s, c = powmod(z, q, p), t = powmod(a, q, p), r = powmod(a, (q + 1n) / 2n, p);
  while (t !== 1n) {
    let i = 0n, tt = t;
    while (tt !== 1n) { tt = tt * tt % p; i++; }
    const b = powmod(c, 1n << (m - i - 1n), p);
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r;
}
function sqrtModPe(a, p, e) { // r^2 = a mod p^e, p odd, p^e coprime a
  let r = sqrtModP(a, p);
  if (r === null) throw new Error('no root mod ' + p);
  let pk = p;
  for (let k = 1; k < e; k++) {
    const num = (a - r * r) / pk; // exact
    const inv = powmod(2n * r % p, p - 2n, p);
    const t = ((num % p) * inv) % p;
    r = r + t * pk;
    pk *= p;
  }
  return r % pk;
}

// ---------- f-vector enumeration for target M ----------
function multPartitions(D, minF, acc, out) { // partitions of D into factors >= 2, ascending
  if (D === 1) { out.push(acc.slice()); return; }
  for (let f = minF; (f + 1) <= D; f++) {
    if (D % (f + 1) === 0) { acc.push(f); multPartitions(D / (f + 1), f, acc, out); acc.pop(); }
  }
}
function fvectors(M) {
  const out = [];
  multPartitions(2 * M, 1, [], out);   // S = 0 automatic (D even)
  multPartitions(2 * M + 1, 1, [], out); // S = 1 automatic (D odd)
  return out;
}

// ---------- per-candidate check ----------
function check(s, p, target, validV) {
  const n = s * s + 8n;
  let m = n, a2v = 0n;
  while ((m & 1n) === 0n) { m >>= 1n; a2v++; }
  let v = 0, mm = m;
  while (mm % p === 0n) { mm /= p; v++; }
  if (!validV.has(v)) return null;
  const fac = new Map(); if (v > 0) fac.set(p, v);
  factorInto(mm, fac);
  let D = 1n, allEven = true, inertOdd = false;
  for (const [pr, ex] of fac) {
    const r8 = pr % 8n;
    if (r8 === 1n) { D *= BigInt(ex + 1); if (ex % 2) allEven = false; }
    else if (r8 === 3n) { if (ex % 2) inertOdd = true; }
    else return null; // 5,7 (8) impossible for s^2+8
  }
  if (inertOdd) return null;
  const S = allEven ? 1n : 0n;
  if ((D - S) % 2n !== 0n) return null;
  const mult = (D - S) / 2n;
  if (mult !== BigInt(target)) return null;
  return { s, n, a2: Number(a2v), fac: [...fac].map(([pr, ex]) => [pr.toString(), ex]), D: D.toString(), S: S.toString(), mult: Number(mult), vp: v, p: p.toString() };
}

// ---------- main scan ----------
function main() {
  const M = parseInt(process.argv[2]);
  const Scap = BigInt(process.argv[3]);
  const limitMs = (parseFloat(process.argv[4] || '240')) * 1000;
  const fvs = fvectors(M);
  const emin = Math.min(...fvs.map(fv => Math.max(...fv)));
  const validV = new Set();
  for (const fv of fvs) for (const f of fv) if (f >= emin) validV.add(f);
  console.log('M=' + M, 'f-vectors=' + JSON.stringify(fvs), 'emin=' + emin, 'validV=' + [...validV].sort((a, b) => a - b).join(','));
  const pmax = Number(iroot(Scap * Scap + 8n, BigInt(emin)));
  const split = sieve(pmax).filter(p => p % 8 === 1);
  console.log('S_cap=' + Scap.toString(), 'pmax=' + pmax, 'split primes=' + split.length);
  const statePath = STATE_DIR + '/scan_state_M' + M + '_S' + Scap.toString() + '.json';
  let state = { done: [], hits: [], cur: null };
  try { state = JSON.parse(fs.readFileSync(statePath, 'utf8')); } catch (e) {}
  const doneSet = new Set(state.done);
  const hits = state.hits;
  const t0 = Date.now();
  let checked = 0, partial = false;
  for (let pi = 0; pi < split.length; pi++) {
    const p = BigInt(split[pi]);
    for (let ci = 0; ci < 2; ci++) {
      const clsKey = split[pi] + '#' + ci;
      if (doneSet.has(clsKey)) continue;
      const pe = powbig(p, BigInt(emin));
      const a = ((-8n) % pe + pe) % pe;
      const r = sqrtModPe(a, p, emin);
      const r0 = ci === 0 ? r : pe - r;
      const startK = (state.cur && state.cur.cls === clsKey) ? state.cur.k : 0;
      for (let k = startK; ; k++) {
        const s = r0 + BigInt(k) * pe;
        if (s > Scap) break;
        if (s >= 3n) {
          const hit = check(s, p, M, validV);
          checked++;
          if (hit) { hits.push(hit); console.log('HIT s=' + s.toString() + ' mult=' + M + ' fac=' + JSON.stringify(hit.fac)); }
        }
        if ((checked & 1023) === 0 && Date.now() - t0 > limitMs) {
          state.done = [...doneSet]; state.hits = hits;
          state.cur = { cls: clsKey, k: k + 1 };
          fs.writeFileSync(statePath, JSON.stringify(state, (k, v) => typeof v === "bigint" ? v.toString() : v));
          console.log('PARTIAL at class ' + clsKey + ' k=' + (k + 1) + ' checked=' + checked + ' hits=' + hits.length);
          partial = true; break;
        }
      }
      if (partial) break;
      doneSet.add(clsKey);
      state.done = [...doneSet]; state.hits = hits; state.cur = null;
      fs.writeFileSync(statePath, JSON.stringify(state, (k, v) => typeof v === "bigint" ? v.toString() : v));
    }
    if (partial) break;
  }
  if (!partial) {
    hits.sort((x, y) => { const a = BigInt(x.s), b = BigInt(y.s); return a < b ? -1 : (a > b ? 1 : 0); });
    const seen = new Set(); const uniq = [];
    for (const h of hits) { const k = h.s.toString(); if (!seen.has(k)) { seen.add(k); uniq.push(h); } }
    console.log('DONE checked=' + checked + ' hits=' + uniq.length);
    for (const h of uniq) console.log('HIT s=' + h.s + ' n=' + h.n + ' v2=' + h.a2 + ' fac=' + JSON.stringify(h.fac) + ' D=' + h.D + ' S=' + h.S + ' mult=' + h.mult);
    fs.writeFileSync(statePath, JSON.stringify({ done: [], hits: uniq, cur: null, complete: true }, (k, v) => typeof v === "bigint" ? v.toString() : v));
  }
  process.exit(partial ? 2 : 0);
}
main();
