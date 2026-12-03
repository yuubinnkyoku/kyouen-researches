#!/usr/bin/env node
// w76.js: independent verification of w76 Theorems A-D for S3 subgroups of PGL(2,q).
// LEVEL1: enumerate all S3 subgroups from GF(p^n) scratch, classify classes,
// compute |N_G(H)| by full scan, fixfree, and raw-count R/|G|.
// TheoremD: read published w74 censuses and check the orbit-weight identity.
// usage: node w76.js
const fs = require('fs');
const path = require('path');

function buildGF(p, n) {
  const q = Math.pow(p, n);
  const deg = (a) => { for (let i = a.length - 1; i >= 0; i--) if (a[i]) return i; return -1; };
  const pmod = (a, f) => { const N = deg(f); a = a.slice(); for (let d = a.length - 1; d >= N; d--) { const lc = a[d]; if (!lc) continue; a[d] = 0; for (let i = 0; i < N; i++) a[d - N + i] = ((a[d - N + i] - lc * f[i]) % p + p) % p; } return a; };
  const pmul = (a, b) => { const r = new Array(Math.max(1, a.length + b.length - 1)).fill(0); for (let i = 0; i < a.length; i++) if (a[i]) for (let j = 0; j < b.length; j++) if (b[j]) r[i + j] = (r[i + j] + a[i] * b[j]) % p; return r; };
  const gcdp = (A, B) => { let a = A.slice(), b = B.slice(); while (deg(b) >= 0) { const db = deg(b), lb = b[db]; let ilb = 1; for (let z = 1; z < p; z++) if (z * lb % p === 1) { ilb = z; break; } let r = a.slice(); for (let d = deg(r); d >= db; d--) { const lc = r[d]; if (!lc) continue; const c = lc * ilb % p; for (let i = 0; i <= db; i++) r[d - db + i] = ((r[d - db + i] - c * b[i]) % p + p) % p; r[d] = 0; } a = b; b = r; } return a; };
  const subx = (a) => { const r = a.slice(); while (r.length < 2) r.push(0); r[1] = ((r[1] - 1) % p + p) % p; return r; };
  function isIrr(c) {
    if (n === 1) return true;
    if (c[0] === 0) return false;
    const f = c.slice(); f[n] = 1;
    const x = [0, 1];
    const xp = (k) => { let y = x.slice(); for (let t = 0; t < k; t++) { const rr = new Array(y.length * p).fill(0); for (let i = 0; i < y.length; i++) if (y[i]) rr[i * p] = y[i]; y = pmod(rr, f); } return y; };
    const d1 = subx(xp(n)); if (deg(d1) >= 0) return false;
    for (let r = 2; r <= n; r++) { if (n % r) continue; let pr = true; for (let d = 2; d * d <= r; d++) if (r % d === 0) pr = false; if (!pr) continue; if (deg(gcdp(f, subx(xp(n / r)))) > 0) return false; }
    return true;
  }
  let irr = null;
  outer: for (let c0 = 1; c0 < p; c0++) for (let cand = 0; cand < Math.pow(p, n - 1); cand++) {
    const c = new Array(n).fill(0); c[0] = c0; let cc = cand; for (let i = 1; i < n; i++) { c[i] = cc % p; cc = Math.floor(cc / p); }
    if (isIrr(c)) { irr = c; break outer; }
  }
  if (!irr) throw new Error('no irreducible polynomial');
  const f = irr.slice(); f[n] = 1;
  const addT = new Int32Array(q * q);
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) { let v = 0, x = a, y = b, w = 1; for (let i = 0; i < n; i++) { v += ((x % p) + (y % p)) % p * w; x = Math.floor(x / p); y = Math.floor(y / p); w *= p; } addT[a * q + b] = v; }
  const digitsOf = (x) => { const A = []; for (let i = 0; i < n; i++) { A.push(x % p); x = Math.floor(x / p); } return A; };
  const pack = (a) => { let v = 0; for (let i = 0; i < a.length; i++) v += a[i] * Math.pow(p, i); return v; };
  const mulT = new Int32Array(q * q);
  for (let a = 1; a < q; a++) for (let b = 1; b < q; b++) mulT[a * q + b] = pack(pmod(pmul(digitsOf(a), digitsOf(b)), f));
  const inv = new Int32Array(q); inv[1] = 1;
  for (let a = 2; a < q; a++) for (let b = 1; b < q; b++) if (mulT[a * q + b] === 1) { inv[a] = b; break; }
  const neg = new Int32Array(q);
  for (let e = 0; e < q; e++) { let v = 0, x = e, w = 1; for (let i = 0; i < n; i++) { v += ((p - (x % p)) % p) * w; x = Math.floor(x / p); w *= p; } neg[e] = v; }
  for (let a = 1; a < q; a++) if (mulT[a * q + inv[a]] !== 1) throw new Error('inv self-test failed');
  return { p, n, q, addT, neg, mulT, inv };
}

function level1(p, n) {
  const F = buildGF(p, n);
  const q = F.q, NP = q + 1;
  const A = (a, b) => F.addT[a * q + b];
  const M = (a, b) => F.mulT[a * q + b];
  const D = (a, b) => F.mulT[a * q + F.inv[b]];
  const expected = q * (q * q - 1);
  const perms = new Uint8Array(expected * NP); // flat storage
  const tmp = new Uint8Array(NP);
  let N = 0;
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    let fnz = a; if (!fnz) fnz = b; if (!fnz) fnz = c; if (!fnz) fnz = d;
    if (!fnz || fnz !== 1) continue; // projective representative
    const det = A(M(a, d), F.neg[M(c, b)]);
    if (!det) continue;
    for (let v = 0; v < q; v++) { const num = A(M(a, v), b), den = A(M(c, v), d); tmp[v] = den === 0 ? q : D(num, den); }
    tmp[q] = c === 0 ? q : D(a, c);
    let ok = true; const seen = new Uint8Array(NP);
    for (let i = 0; i < NP; i++) { if (seen[tmp[i]]) { ok = false; break; } seen[tmp[i]] = 1; }
    if (!ok) continue;
    perms.set(tmp, N * NP); N++;
  }
  if (N !== expected) throw new Error('|PGL| mismatch ' + N);
  const at = (i, x) => perms[i * NP + x];
  const fpOf = new Int16Array(N);
  for (let i = 0; i < N; i++) { let c = 0; for (let x = 0; x < NP; x++) if (at(i, x) === x) c++; fpOf[i] = c; }
  const order3 = [], inv2 = [];
  for (let i = 0; i < N; i++) {
    let le2 = true; for (let x = 0; x < NP; x++) if (at(i, at(i, x)) !== x) { le2 = false; break; }
    if (le2) { let idn = true; for (let x = 0; x < NP; x++) if (at(i, x) !== x) { idn = false; break; } if (!idn) inv2.push(i); continue; }
    let ord3 = true; for (let x = 0; x < NP; x++) if (at(i, at(i, at(i, x))) !== x) { ord3 = false; break; }
    if (ord3) order3.push(i);
  }
  const keyOf = (i) => { let s = ''; for (let x = 0; x < NP; x++) s += at(i, x) + ','; return s; };
  const sqKey = new Map();
  for (const s of order3) sqKey.set(keyOf(s), s);
  const c3map = new Map();
  for (const s of order3) {
    let ks = ''; for (let x = 0; x < NP; x++) ks += at(s, at(s, x)) + ',';
    const t = sqKey.get(ks);
    if (t === undefined) throw new Error('c3 pairing failed');
    c3map.set(s, t);
  }
  const c3s = []; const c3seen = new Set();
  for (const s of order3) { if (c3seen.has(s)) continue; c3seen.add(s); c3seen.add(c3map.get(s)); c3s.push(s); }
  const pts = [0, 1, 2];
  const classCount = new Map();
  for (const s of c3s) {
    const s2 = c3map.get(s);
    const fsig = fpOf[s];
    const invFlavor = new Map();
    for (const t of inv2) {
      let ok = true;
      for (const x of pts) { if (at(t, at(s, at(t, x))) !== at(s2, x)) { ok = false; break; } }
      if (!ok) continue;
      const ft = fpOf[t];
      invFlavor.set(ft, (invFlavor.get(ft) || 0) + 1);
    }
    for (const ft of Array.from(invFlavor.keys())) {
      const cnt = invFlavor.get(ft);
      if (cnt % 3 !== 0) throw new Error('per-C3 inverting count not divisible by 3');
      const key = fsig + ',' + ft;
      classCount.set(key, (classCount.get(key) || 0) + cnt / 3);
    }
  }
  const classes = [];
  let R = 0; let allMatch = true;
  for (const key of Array.from(classCount.keys())) {
    const cnt = classCount.get(key);
    const parts = key.split(','); const fs = Number(parts[0]), ft = Number(parts[1]);
    let sig = -1, tau = -1, sig2 = -1;
    for (const s of c3s) { if (fpOf[s] !== fs) continue; const s2 = c3map.get(s);
      for (const t of inv2) { if (fpOf[t] !== ft) continue; let ok = true; for (const x of pts) { if (at(t, at(s, at(t, x))) !== at(s2, x)) { ok = false; break; } } if (ok) { sig = s; sig2 = s2; tau = t; break; } }
      if (sig >= 0) break; }
    if (sig < 0) throw new Error('no representative');
    const S = sig, S2 = sig2, T = tau;
    const mk = (fn) => { const h = new Uint8Array(NP); for (let x = 0; x < NP; x++) h[x] = fn(x); return h; };
    const Sk = mk((x) => at(S, x)), S2k = mk((x) => at(S2, x)), Tk = mk((x) => at(T, x));
    const STk = mk((x) => at(T, at(S, x))), S2Tk = mk((x) => at(T, at(S2, x)));
    const Hperms = [Sk, S2k, Tk, STk, S2Tk];
    const hjoin = new Set(Hperms.map((h) => h.join(',') + ','));
    if (hjoin.size !== 5) throw new Error('H is not S3');
    const fixed = new Uint8Array(NP);
    for (const h of Hperms) for (let i = 0; i < NP; i++) if (h[i] === i) fixed[i] = 1;
    let fixfree = 0; for (let i = 0; i < NP; i++) if (!fixed[i]) fixfree++;
    const gi = new Uint8Array(NP);
    const buf = new Array(NP);
    let nGH = 0;
    for (let g = 0; g < N; g++) {
      for (let x = 0; x < NP; x++) gi[at(g, x)] = x;
      let ok = true;
      for (const cand of [Sk, Tk]) {
        for (let x = 0; x < NP; x++) buf[x] = at(g, cand[gi[x]]);
        if (!hjoin.has(buf.join(',') + ',')) { ok = false; break; }
      }
      if (ok) nGH++;
    }
    const classSizePred = N / nGH;
    R += cnt * fixfree / 6;
    if (Math.abs(cnt - classSizePred) > 1e-9) allMatch = false;
    classes.push({ key, classSize: cnt, nGH, fixfree });
  }
  const isChar3 = p === 3;
  const d3m = (q - 1) % 3 === 0, d3p = (q + 1) % 3 === 0;
  let pred = 0;
  if (isChar3) pred = (q - 3) / 36; else pred = (d3m ? (q - 4) / 36 : 0) + (d3p ? (q - 2) / 36 : 0);
  const RoverG = R / N;
  const matchRG = Math.abs(RoverG - pred) < 1e-12;
  return { q, N, classes, RoverG, pred, matchRG, allMatch: allMatch && matchRG };
}

function theoremD(censusDir) {
  function sOf(t) {
    if (t.part.join('-') !== '6') return 0;
    const o = t.orders; const has = (k) => o.includes(k);
    if (t.stabOrder === 6) return has(6) ? 0 : 1;
    if (t.stabOrder === 12) return has(6) ? 1 : 0;
    if (t.stabOrder === 24) return has(4) ? 4 : 0;
    if (t.stabOrder === 60) return 0;
    if (t.stabOrder === 120) return 10;
    throw new Error('unhandled stab ' + t.stabOrder);
  }
  const out = [];
  for (const q of [5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 37, 41, 49]) {
    const j = JSON.parse(fs.readFileSync(path.join(censusDir, 'w74_census_q' + q + '.json'), 'utf8'));
    let sum = 0; const six = [];
    for (const t of j.types) {
      const s = sOf(t);
      if (t.part[0] === 6) six.push({ stab: t.stabOrder, count: t.count, s: s });
      sum += s * t.count / t.stabOrder;
    }
    let pred;
    if (q === 9 || q === 27) pred = (q - 3) / 36;
    else pred = ((q - 1) % 3 === 0 ? (q - 4) / 36 : 0) + ((q + 1) % 3 === 0 ? (q - 2) / 36 : 0);
    out.push({ q: q, six: six, sum: sum, pred: pred, match: Math.abs(sum - pred) < 1e-12 });
  }
  return out;
}

function main() {
  const bodies = [[5,1],[7,1],[2,3],[3,2],[11,1],[13,1],[2,4],[17,1],[19,1],[23,1],[5,2],[3,3],[29,1],[31,1],[2,5],[37,1],[41,1],[7,2]];
  const out = [];
  for (const pair of bodies) {
    const r = level1(pair[0], pair[1]);
    console.log(JSON.stringify(r));
    if (!r.allMatch) { console.error('MISMATCH at q=' + r.q); process.exitCode = 1; }
    out.push(r);
  }
  const censusDir = path.join(__dirname, '..', 'w75-k6-primepower-census-20261202', 'outputs');
  let td = [];
  if (fs.existsSync(censusDir)) {
    td = theoremD(censusDir);
    for (const t of td) { console.log('TheoremD ' + JSON.stringify(t)); if (!t.match) process.exitCode = 1; }
  }
  fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w76_level1.json'), JSON.stringify(out, null, 1));
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w76_theoremD_run.json'), JSON.stringify(td, null, 1));
}
main();