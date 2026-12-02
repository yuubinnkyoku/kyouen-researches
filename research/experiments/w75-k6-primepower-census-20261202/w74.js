#!/usr/bin/env node
// w74: PGL(2,q) P^1 6-subset stabilizer census — prime power legs.
// q in {4,5,7,8,9,16,25,27,32,49} (5,7 = regression vs w73).
// For each q: full orbit decomposition of 6-subsets of P^1(F_q),
// per-orbit stabilizer order / element-order profile / orbit partition /
// PSL containment, Burnside cross-check, subline identification for q=25,49.
'use strict';
const fs = require('fs');

// ---------- GF(p^n) ----------
function buildGF(p, n) {
  // element encoding: integer e = sum_i coeff_i * p^i, coeffs in 0..p-1
  const q = Math.pow(p, n);
  // find irreducible monic poly of degree n over F_p: coeffs irr[0..n-1] (poly x^n + irr[n-1] x^{n-1} + ... + irr[0])
  function polyEvalMod(coeffs, x) { // evaluate at x in F_p
    let v = 0, xp = 1;
    for (let i = 0; i < coeffs.length; i++) { v = (v + coeffs[i] * xp) % p; xp = (xp * x) % p; }
    return v;
  }
  function isIrreducible(c) { // c: array len n, monic degree n poly = x^n + c[n-1]x^{n-1}+...+c[0]
    if (polyEvalMod(c, 0) === 0 && n > 1) return false;
    // trial division by monic polys of degree 1..floor(n/2)
    const maxd = Math.floor(n / 2);
    for (let d = 1; d <= maxd; d++) {
      const cnt = Math.pow(p, d);
      for (let m = 0; m < cnt; m++) {
        // divisor: x^d + m_{d-1} x^{d-1} + ... + m_0
        const div = new Array(d).fill(0);
        let mm = m; for (let i = 0; i < d; i++) { div[i] = mm % p; mm = Math.floor(mm / p); }
        if (div[0] === 0 && d === 1) { if (polyEvalMod(c, 0) === 0) return false; continue; }
        // polynomial division of x^n + c by divisor
        let rem = new Array(n + 1).fill(0);
        rem[n] = 1; for (let i = 0; i < n; i++) rem[i] = c[i];
        const dvec = new Array(d + 1).fill(0); dvec[d] = 1; for (let i = 0; i < d; i++) dvec[i] = div[i];
        for (let i = n; i >= d; i--) {
          const lead = rem[i]; if (lead === 0) continue;
          for (let j = 0; j <= d; j++) rem[i - d + j] = (rem[i - d + j] - lead * dvec[j] % p + p) % p;
          // careful: mod
        }
        // re-normalize mods
        for (let i = 0; i <= n; i++) rem[i] = ((rem[i] % p) + p) % p;
        let zero = true;
        for (let i = 0; i < d; i++) if (rem[i] !== 0) { zero = false; break; }
        if (zero) return false;
      }
    }
    return true;
  }
  let irr = null;
  outer: for (let c0 = 0; c0 < p; c0++) {
    for (let cand = 0; cand < Math.pow(p, n - 1); cand++) {
      const c = new Array(n).fill(0); c[0] = c0;
      let cc = cand; for (let i = 1; i < n; i++) { c[i] = cc % p; cc = Math.floor(cc / p); }
      if (isIrreducible(c)) { irr = c; break outer; }
    }
  }
  if (!irr) throw new Error('no irreducible found');
  // addition table (digit-wise mod p, no carry)
  const addT = new Uint8Array(q * q);
  for (let e1 = 0; e1 < q; e1++) for (let e2 = 0; e2 < q; e2++) {
    let v = 0, a = e1, b = e2, pw = 1;
    for (let i = 0; i < n; i++) { v += ((a % p) + (b % p)) % p * pw; a = Math.floor(a / p); b = Math.floor(b / p); pw *= p; }
    addT[e1 * q + e2] = v;
  }
  // negation
  const neg = new Uint16Array(q);
  for (let e = 0; e < q; e++) neg[e] = addT[0 * q + e] === 0 ? 0 : addT.findIndex ? 0 : 0;
  for (let e = 0; e < q; e++) { let v = 0, a = e, pw = 1; for (let i = 0; i < n; i++) { v += ((p - (a % p)) % p) * pw; a = Math.floor(a / p); pw *= p; } neg[e] = v; }
  // multiplication via polynomial arithmetic mod irr
  function pmul(a, b) {
    if (a === 0 || b === 0) return 0;
    const A = [], B = [];
    let x = a; for (let i = 0; i < n; i++) { A.push(x % p); x = Math.floor(x / p); }
    x = b; for (let i = 0; i < n; i++) { B.push(x % p); x = Math.floor(x / p); }
    const C = new Array(2 * n - 1).fill(0);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) C[i + j] = (C[i + j] + A[i] * B[j]) % p;
    // reduce mod x^n + irr[n-1] x^{n-1} + ... + irr[0]  (x^n = -irr)
    const negIrr = irr.map(v => (p - v) % p);
    for (let i = 2 * n - 2; i >= n; i--) {
      const lead = C[i]; if (lead === 0) continue;
      C[i] = 0;
      for (let j = 0; j < n; j++) C[i - n + j] = (C[i - n + j] + lead * negIrr[j]) % p;
    }
    let v = 0, pw = 1;
    for (let i = 0; i < n; i++) { v += C[i] * pw; pw *= p; }
    return v;
  }
  const mulT = new Uint16Array(q * q);
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a * q + b] = pmul(a, b);
  // generator of F_q^*
  let gen = -1;
  for (let g = 1; g < q; g++) {
    let x = g, ord = 1;
    while (x !== 1) { x = mulT[x * q + g]; ord++; if (ord > q) break; }
    if (ord === q - 1) { gen = g; break; }
  }
  if (gen < 0) throw new Error('no generator');
  // inverse via mulT scan (q <= 49, fine)
  const inv = new Uint16Array(q);
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a * q + b] === 1) { inv[a] = b; break; } }
  // quadratic character (odd q): chi[x] = x^((q-1)/2)
  let chi = null;
  if (p !== 2) {
    chi = new Int8Array(q);
    for (let a = 1; a < q; a++) { let x = a, r = 1; const e = (q - 1) / 2; for (let i = 0; i < e; i++) r = mulT[r * q + a]; chi[a] = r === 1 ? 1 : -1; }
  }
  return { p, n, q, irr, addT, mulT, neg, inv, gen, chi };
}

// ---------- PGL(2,q) ----------
function buildGroup(F) {
  const q = F.q, NP = q + 1; // points: 0..q-1 value, q = infinity
  const A = (a, b) => F.addT[a * q + b];
  const M = (a, b) => F.mulT[a * q + b];
  const D = (a, b) => F.mulT[a * q + F.inv[b]];
  // enumerate canonical matrices: first nonzero of (a,b,c,d) == 1
  const els = []; // {perm, det}
  const perm = new Int32Array(NP);
  function act(a, b, c, d) {
    // point v in 0..q-1: [v:1] -> [a v + b : c v + d]
    for (let v = 0; v < q; v++) {
      const num = A(M(a, v), b), den = A(M(c, v), d);
      perm[v] = den === 0 ? q : D(num, den);
    }
    // infinity: [1:0] -> [a : c]
    perm[q] = c === 0 ? q : D(a, c);
    return perm;
  }
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    // first nonzero of (a,b,c,d)
    let fn = a; if (fn === 0) fn = b; if (fn === 0) fn = c; if (fn === 0) fn = d;
    if (fn === 0) continue;
    if (fn !== 1) continue;
    const det = A(M(a, d), F.neg[M(c, b)]);
    if (det === 0) continue;
    const P = act(a, b, c, d);
    // verify bijection
    const seen = new Uint8Array(NP); let ok = true;
    for (let i = 0; i < NP; i++) { if (seen[P[i]]) { ok = false; break; } seen[P[i]] = 1; }
    if (!ok) continue;
    els.push({ perm: Int32Array.from(P), det });
  }
  const expected = q * (q * q - 1);
  if (els.length !== expected) throw new Error(`|PGL| mismatch: ${els.length} vs ${expected}`);
  // element orders via cycle lcm
  const orders = new Int32Array(els.length);
  for (let i = 0; i < els.length; i++) {
    const P = els[i].perm; const done = new Uint8Array(NP); let lcm = 1;
    for (let s = 0; s < NP; s++) {
      if (done[s]) continue;
      let len = 0, x = s;
      while (!done[x]) { done[x] = 1; x = P[x]; len++; }
      lcm = lcm * (len / gcd(lcm, len));
    }
    orders[i] = lcm;
  }
  // PSL membership: det is square (odd q); q even: PGL=PSL
  const inPSL = new Uint8Array(els.length);
  if (F.p !== 2) { for (let i = 0; i < els.length; i++) inPSL[i] = F.chi[els[i].det] === 1 ? 1 : 0; }
  else { for (let i = 0; i < els.length; i++) inPSL[i] = 1; }
  // generators: x->x+1, x->1/x, x->g*x
  const gens = [];
  {
    const g1 = act(1, 1, 0, 1); gens.push(Int32Array.from(g1));
    const g2 = act(0, 1, 1, 0); gens.push(Int32Array.from(g2));
    const g3 = act(F.gen, 0, 0, 1); gens.push(Int32Array.from(g3));
  }
  // verify generators generate whole group: closure BFS; greedily extend if needed
  {
    const key = P => Array.prototype.join.call(P, ',');
    const comp = (P, Q) => { const R = new Int32Array(NP); for (let i = 0; i < NP; i++) R[i] = Q[P[i]]; return R; };
    const closureCount = gl => {
      const start = identityPerm(NP);
      const seen = new Set([key(start)]);
      const queue = [start];
      while (queue.length) {
        const cur = queue.pop();
        for (const g of gl) {
          const R1 = comp(cur, g.perm), R2 = comp(g.perm, cur);
          for (const R of [R1, R2]) {
            const k = key(R);
            if (!seen.has(k)) { seen.add(k); queue.push(R); }
          }
        }
      }
      return seen.size;
    };
    const wrap = P => ({ perm: P });
    let gl = gens.map(wrap);
    let cnt = closureCount(gl);
    if (cnt !== expected) {
      for (let i = 0; i < els.length && cnt !== expected; i++) {
        const trial = gl.concat([els[i]]);
        const c2 = closureCount(trial);
        if (c2 > cnt) { gl = trial; cnt = c2; }
      }
    }
    if (cnt !== expected) throw new Error(`generator closure ${cnt} != ${expected}`);
    if (gl.length !== gens.length) {
      // replace gens with the extended list (as plain perms)
      gens.length = 0;
      for (const g of gl) gens.push(g.perm);
    }
  }
  return { els, orders, inPSL, gens, expected, NP };
}
function isPrime(x) { if (x < 2) return false; for (let d = 2; d * d <= x; d++) if (x % d === 0) return false; return true; }
function gcd(a, b) { while (b) { [a, b] = [b, a % b]; } return a; }
function identityPerm(n) { const P = new Int32Array(n); for (let i = 0; i < n; i++) P[i] = i; return P; }

// ---------- combinatorics ----------
function buildBinom(nMax) {
  const C = [];
  for (let n = 0; n <= nMax; n++) { C[n] = new Array(7).fill(0); C[n][0] = 1; C[n][1] = n; for (let k = 2; k <= Math.min(n, 6); k++) C[n][k] = C[n - 1][k - 1] + C[n - 1][k]; }
  return C;
}

// ---------- census for one q ----------
function census(p, n, opts = {}) {
  const F = buildGF(p, n);
  const G = buildGroup(F);
  const NP = G.NP, q = F.q;
  const C = buildBinom(NP + 1);
  const total = C[NP][6];
  const visited = new Uint8Array(total);
  const rankOf = c => C[c[0]][1] + C[c[1]][2] + C[c[2]][3] + C[c[3]][4] + C[c[4]][5] + C[c[5]][6];
  const gens = G.gens;
  const els = G.els, orders = G.orders, inPSL = G.inPSL;
  const mask = new Uint8Array(NP);
  const results = [];
  // odometer over colex order
  const c = [0, 1, 2, 3, 4, 5];
  let r = 0; // rank increments by 1 in colex odometer order
  const queue = [];
  while (true) {
    if (!visited[r]) {
      // new orbit: BFS
      const S0 = c.slice();
      visited[r] = 1;
      queue.length = 0; queue.push(S0);
      let size = 1;
      while (queue.length) {
        const S = queue.pop();
        for (const g of gens) {
          const img = new Array(6);
          // apply and insertion-sort
          for (let i = 0; i < 6; i++) img[i] = g[S[i]];
          img.sort((x, y) => x - y);
          const rr = rankOf(img);
          if (!visited[rr]) { visited[rr] = 1; size++; queue.push(img); }
        }
      }
      // stabilizer scan
      for (let i = 0; i < 6; i++) mask[S0[i]] = 1;
      const stabIdx = [];
      for (let i = 0; i < els.length; i++) {
        const P = els[i].perm; let ok = true;
        for (let j = 0; j < 6; j++) if (!mask[P[S0[j]]]) { ok = false; break; }
        if (ok) stabIdx.push(i);
      }
      for (let i = 0; i < 6; i++) mask[S0[i]] = 0;
      // orbit partition of S under stab (union-find)
      const parent = [0, 1, 2, 3, 4, 5];
      const find = x => { while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; };
      const posOf = new Int32Array(NP).fill(-1);
      for (let i = 0; i < 6; i++) posOf[S0[i]] = i;
      for (const i of stabIdx) {
        const P = els[i].perm;
        for (let j = 0; j < 6; j++) {
          const a = find(j), b = find(posOf[P[S0[j]]]);
          if (a !== b) parent[a] = b;
        }
      }
      const cnts = new Map();
      for (let j = 0; j < 6; j++) { const root = find(j); cnts.set(root, (cnts.get(root) || 0) + 1); }
      const part = [...cnts.values()].sort((x, y) => y - x);
      const stabOrders = stabIdx.map(i => orders[i]).sort((x, y) => x - y);
      let pslAll = 1;
      for (const i of stabIdx) if (!inPSL[i]) { pslAll = 0; break; }
      results.push({ size, stabOrder: stabIdx.length, orders: stabOrders, part, pslAll, rep: S0.slice() });
    }    // odometer increment (colex)
    let i = 0;
    while (i < 5 && c[i] + 1 >= c[i + 1]) { c[i] = i; i++; }
    if (i < 5) { c[i]++; } else { c[5]++; if (c[5] >= NP) break; }
    r++;
  }
  // Burnside over PGL and PSL
  let sumG = 0, sumS = 0, nPSL = 0;
  for (let i = 0; i < els.length; i++) {
    const fx = fixCount(els[i].perm, NP);
    sumG += fx;
    if (inPSL[i]) { sumS += fx; nPSL++; }
  }
  const N_PGL = sumG / els.length;
  const N_PSL = nPSL > 0 ? sumS / nPSL : N_PGL;
  const nOrbits = results.length;
  const splitOrbits = results.filter(o => o.pslAll).length;
  const burnsideCheck = N_PGL === nOrbits ? 'OK' : 'FAIL';
  // subfield subline analysis (unique subline through rep[0..2]; test rep inside)
  let sublineInfo = null;
  if (opts.subfieldP0) {
    sublineInfo = [];
    for (const o of results) {
      const inside = sublineCheck(F, G, o.rep, opts.subfieldP0);
      sublineInfo.push({ stabOrder: o.stabOrder, part: o.part, inside,
        repF: o.rep.map(v => v === q ? 'inf' : v) });
    }
  }
  return {
    p, n, q, NP, total, groupOrder: els.length, pslOrder: nPSL,
    nOrbits, N_PGL, N_PSL, splitOrbits,
    burnsideCheck,
    sublineInfo,
    pslPredict: N_PGL + (F.p !== 2 ? splitOrbits : 0),
    pslCheck: F.p === 2 ? 'trivial(PGL=PSL)' : (N_PGL + splitOrbits === N_PSL ? 'OK' : 'FAIL'),
    orbits: results,
  };
}
function fixCount(P, NP) {
  // cycle lengths; invariant 6-subsets = unions of cycles summing to 6
  const done = new Uint8Array(NP);
  const cyc = [];
  for (let s = 0; s < NP; s++) {
    if (done[s]) continue;
    let len = 0, x = s;
    while (!done[x]) { done[x] = 1; x = P[x]; len++; }
    cyc.push(len);
  }
  const dp = new Array(7).fill(0); dp[0] = 1;
  for (const l of cyc) {
    for (let s = 6; s >= 0; s--) {
      if (s + l <= 6) dp[s + l] += dp[s];
    }
  }
  return dp[6];
}

// subline test: does orbit rep lie in a subfield subline P^1(F_{p0})?
function sublineCheck(F, G, rep, p0) {
  // find g mapping rep[0]->0, rep[1]->NP-1(infty), rep[2]->1
  const NP = G.NP;
  for (const e of G.els) {
    const P = e.perm;
    if (P[rep[0]] !== 0 || P[rep[1]] !== NP - 1 || P[rep[2]] !== 1) continue;
    // check all images in P^1(F_{p0}) = {0..p0-1} u {infty}
    let inside = true;
    for (const s of rep) { const t = P[s]; if (t !== NP - 1 && t >= p0) { inside = false; break; } }
    return inside;
  }
  return null;
}

// ---------- main ----------
const args = process.argv.slice(2);
const qs = (args[0] || '5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,49').split(',').map(Number);
const out = [];
for (const q of qs) {
  let p, n;
  if (q === 4) { p = 2; n = 2; } else if (q === 8) { p = 2; n = 3; } else if (q === 16) { p = 2; n = 4; }
  else if (q === 32) { p = 2; n = 5; } else if (q === 9) { p = 3; n = 2; } else if (q === 27) { p = 3; n = 3; }
  else if (q === 25) { p = 5; n = 2; } else if (q === 49) { p = 7; n = 2; }
  else if (q === 5) { p = 5; n = 1; } else if (q === 7) { p = 7; n = 1; }
  else { // prime or unsupported: try n=1
    if (Number.isInteger(q) && q > 3 && isPrime(q)) { p = q; n = 1; }
    else { console.error(`skip q=${q}`); continue; }
  }
  const t0 = Date.now();
  const res = census(p, n, { subfieldP0: (q === 25 ? 5 : (q === 49 ? 7 : null)) });
  res.elapsed_ms = Date.now() - t0;
  // sanity: sum of orbit sizes == total
  let sumSizes = 0;
  for (const o of res.orbits) sumSizes += o.size;
  res.sumOrbitSizes = sumSizes;
  res.sumCheck = sumSizes === res.total ? 'OK' : 'FAIL';
  // aggregate types
  const types = new Map();
  for (const o of res.orbits) {
    const key = `${o.stabOrder}|${o.orders.join(',')}|${o.part.join('+')}`;
    if (!types.has(key)) types.set(key, { stabOrder: o.stabOrder, orders: o.orders, part: o.part, count: 0, split: 0, reps: [] });
    const t = types.get(key); t.count++; if (o.pslAll) t.split++;
    if (t.reps.length < 2) t.reps.push(o.rep.map(v => v === res.q ? 'inf' : v));
  }
  res.types = [...types.values()].sort((a, b) => b.stabOrder - a.stabOrder || a.count - b.count);
  delete res.orbits; // keep aggregate + reps only
  // sanity: sum of orbit sizes
  res.sumOrbitSizes = 'not-stored';
  out.push(res);
  console.error(`q=${q}: orbits=${res.nOrbits} N_PGL=${res.N_PGL} N_PSL=${res.N_PSL} split=${res.splitOrbits} pslCheck=${res.pslCheck} ${res.elapsed_ms}ms`);
  fs.writeFileSync(`/home/user/w74/outputs/w74_census_q${q}.json`, JSON.stringify(res, null, 1));
}
fs.writeFileSync('/home/user/w74/outputs/w74_census.json', JSON.stringify(out, null, 1));
console.log('done');