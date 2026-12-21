#!/usr/bin/env node
// w80: N_exact^PSL — universal closed form for the number of PSL(2,q)-orbits of
// 6-subsets of P^1(F_q) whose PSL-stabilizer contains an S3 acting freely
// transitively ("S3-regular" PSL orbits), all prime powers, all characteristics.
//
// Builds on w76 (K1549: S3 class accounting, R_c closed forms / Thm B "free points
// per class rep") and w79 (K1552: N_exact^PGL universal closed form, absorption
// inventory S4/D12/S5).
//
// THEORY (proof.md):
//  L1: every order-3 element of PGL(2,q), q odd, lies in PSL(2,q).
//      (split: omega is a square since 6 | q-1; nonsplit: (q+1)/3 is even since
//       q = 5 mod 6 when 3 | q+1; char 3: unipotent x->x+1 has det 1.)
//  L2: an involution (projective order 2, q odd) lies in PSL iff
//      (split and q = 1 mod 4) or (nonsplit and q = 3 mod 4).
//      (canonical trace-0 form [[0,B],[C,0]]: det = -BC, fixed points x^2=B/C;
//       chi(det) = chi(-1)*chi(B/C).)
//  L3: in a regular S3 <= PGL(2,q) all three involutions share the same flavor
//      and the same PSL membership.
//  Hence H (regular S3) <= PSL iff its involution flavor matches L2; the class
//  condition depends only on (class key) x (q mod 4).
//  Absorption orbits: D12 free S3 always <= PSL (chi(-lambda^odd) = chi(lambda^(odd+3)) = 1);
//      K=D12 <= PSL iff 12 | q-(+/-)1; S4 <= PSL iff 8 | q-1 (det classes <2,i>),
//      else K^PSL = A4 which has no S3 -> s^+ = 0; S5 (char 5) <= PSL iff 8 | q-1
//      (F_5^* inside squares iff 8 | q-1); its free S3s are the 10 outside A5,
//      so s^+ = 0 unless K <= PSL.
//
// MODES:
//  levelB  <qs>   : full PGL census per q with PSL split analysis + per-orbit
//                   PSL-BFS split verification; odd q <= 31 additionally get an
//                   INDEPENDENT direct PSL census (orbit BFS under PSL generators
//                   over all C(q+1,6) subsets, s^+ recounted from scratch).
//  levelA  <bound>: closed-form integrality/non-negativity for all prime powers
//                   <= bound + match against published w79 N_exact (PGL) and the
//                   PSL identity N^PSL >= N^PGL-orbit-refinement invariants.
'use strict';
const fs = require('fs');

function isPrime(n) { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; }
function primePowerData(n) {
  for (let p = 2; p * p <= n; p++) {
    if (n % p !== 0) continue;
    let m = 0, t = n;
    while (t % p === 0) { t /= p; m++; }
    return t === 1 ? { p, m } : null;
  }
  return isPrime(n) ? { p: n, m: 1 } : null;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function lcm(a, b) { return a / gcd(a, b) * b; }

const IRRED = {
  4: [1, 1, 1], 8: [1, 1, 0, 1], 9: [1, 0, 1], 16: [1, 1, 0, 0, 1],
  25: [2, 0, 1], 27: [1, 2, 0, 1], 32: [1, 0, 1, 0, 0, 1], 49: [1, 0, 1],
};

function makeGF(q) {
  const d = primePowerData(q); if (!d) throw new Error('not a prime power: ' + q);
  const { p, m } = d;
  const addT = [], subT = [], mulT = [], negT = new Int32Array(q), inv = new Int32Array(q);
  const fromD = (ds) => { let v = 0; for (let i = 0; i < m; i++) v += ds[i] * Math.pow(p, i); return v; };
  const digs = (x) => { const r = new Int32Array(m); for (let i = 0; i < m; i++) r[i] = Math.floor(x / Math.pow(p, i)) % p; return r; };
  const addD = (a, b) => { const r = new Int32Array(m); for (let i = 0; i < m; i++) r[i] = (a[i] + b[i]) % p; return r; };
  const subD = (a, b) => { const r = new Int32Array(m); for (let i = 0; i < m; i++) r[i] = (a[i] - b[i] + p) % p; return r; };
  for (let a = 0; a < q; a++) {
    addT[a] = new Int32Array(q); subT[a] = new Int32Array(q); mulT[a] = new Int32Array(q);
    const da = digs(a);
    for (let b = 0; b < q; b++) {
      const db = digs(b);
      if (m === 1) { addT[a][b] = (a + b) % p; subT[a][b] = (a - b + p) % p; mulT[a][b] = (a * b) % p; }
      else {
        addT[a][b] = fromD(addD(da, db)); subT[a][b] = fromD(subD(da, db));
        const c = new Int32Array(2 * m - 1);
        for (let i = 0; i < m; i++) if (da[i]) for (let j = 0; j < m; j++) if (db[j]) c[i + j] = (c[i + j] + da[i] * db[j]) % p;
        const irr = IRRED[q];
        for (let k = 2 * m - 2; k >= m; k--) {
          const ck = c[k]; if (!ck) continue;
          for (let i = 0; i <= m; i++) { const kk = k - m + i; c[kk] = ((c[kk] - ck * irr[i]) % p + p) % p; }
        }
        mulT[a][b] = fromD(c.slice(0, m));
      }
    }
    negT[a] = fromD(subD(digs(0), da));
  }
  if (m > 1) {
    if (!IRRED[q]) throw new Error('no irreducible poly table entry for q=' + q);
    for (let a = 1; a < q; a++) {
      const seen = new Uint8Array(q);
      for (let b = 0; b < q; b++) { if (seen[mulT[a][b]]) throw new Error('GF(' + q + ') not a field'); seen[mulT[a][b]] = 1; }
    }
  }
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) { inv[a] = b; break; } }
  return { q, p, m, addT, subT, mulT, negT, inv };
}

function permOrder(perm, n) {
  const seen = new Uint8Array(n); let ord = 1;
  for (let i = 0; i < n; i++) {
    if (seen[i]) continue;
    let len = 0, j = i;
    while (!seen[j]) { seen[j] = 1; j = perm[j]; len++; }
    ord = lcm(ord, len);
  }
  return ord;
}

// ---------------- PGL census with PSL split analysis ----------------
function census(q) {
  const gf = makeGF(q);
  const { addT, subT, mulT, negT, inv } = gf;
  const NP = q + 1;
  const G = q * (q * q - 1);
  const canon = new Map();
  const mats = []; const dets = [];
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    const det = addT[mulT[a][d]][negT[mulT[b][c]]];
    if (det === 0) continue;
    const t = a !== 0 ? a : (b !== 0 ? b : (c !== 0 ? c : d));
    const sc = inv[t];
    const A = mulT[a][sc], B = mulT[b][sc], C = mulT[c][sc], D = mulT[d][sc];
    const key = A + (B << 6) + (C << 12) + (D << 18);
    if (!canon.has(key)) { canon.set(key, mats.length); mats.push([A, B, C, D]); dets.push(det); }
  }
  if (mats.length !== G) throw new Error('PGL count mismatch q=' + q + ': ' + mats.length + ' != ' + G);
  const permFlat = new Uint8Array(G * NP);
  for (let i = 0; i < G; i++) {
    const [A, B, C, D] = mats[i];
    const base = i * NP;
    for (let x = 0; x < q; x++) {
      const den = addT[mulT[C][x]][D], num = addT[mulT[A][x]][B];
      permFlat[base + x] = den === 0 ? q : mulT[num][inv[den]];
    }
    permFlat[base + q] = C === 0 ? q : mulT[A][inv[C]];
  }
  const orders = new Int32Array(G);
  { const tmp = new Int32Array(NP);
    for (let i = 0; i < G; i++) { for (let x = 0; x < NP; x++) tmp[x] = permFlat[i * NP + x]; orders[i] = permOrder(tmp, NP); } }
  const fps = new Int32Array(G);
  for (let g = 0; g < G; g++) { let c = 0; for (let x = 0; x < NP; x++) if (permFlat[g * NP + x] === x) c++; fps[g] = c; }
  // PSL membership: q even -> PGL=PSL (all 1). q odd -> chi(det) of canonical rep.
  const even = (gf.p === 2);
  const psl = new Uint8Array(even ? 0 : G);
  let pslCount = 0;
  if (!even) {
    const sq = new Uint8Array(q);
    for (let a = 1; a < q; a++) sq[mulT[a][a]] = 1;
    for (let g = 0; g < G; g++) { psl[g] = sq[dets[g]] ? 1 : 0; pslCount += psl[g]; }
    if (2 * pslCount !== G) throw new Error('|PSL| mismatch q=' + q + ': ' + pslCount);
    // L1 machine check: every order-3 element is in PSL
    for (let g = 0; g < G; g++) if (orders[g] === 3 && !psl[g]) throw new Error('L1 violated q=' + q);
    // L2 machine check: involution PSL membership pattern
    for (let g = 0; g < G; g++) {
      if (orders[g] !== 2) continue;
      const split = fps[g] === 2, nonsplit = fps[g] === 0;
      const want = (split && q % 4 === 1) || (nonsplit && q % 4 === 3);
      if (!!psl[g] !== want) throw new Error('L2 violated q=' + q + ' fp=' + fps[g] + ' psl=' + psl[g]);
    }
  }
  // generators of PGL (for orbit BFS)
  const matIndex = (A0, B0, C0, D0) => {
    const t = A0 !== 0 ? A0 : (B0 !== 0 ? B0 : (C0 !== 0 ? C0 : D0));
    const sc = inv[t];
    return canon.get(mulT[A0][sc] + (mulT[B0][sc] << 6) + (mulT[C0][sc] << 12) + (mulT[D0][sc] << 18));
  };
  let alpha = -1;
  for (let e = 1; e < q; e++) { let o = 1, t = e; while (t !== 1) { t = mulT[t][e]; o++; if (o > q) break; } if (o === q - 1) { alpha = e; break; } }
  if (alpha < 0) throw new Error('no primitive element found q=' + q);
  const gens = [matIndex(1, 1, 0, 1), matIndex(alpha, 0, 0, 1), matIndex(0, 1, 1, 0)];
  for (const gi of gens) if (gi === undefined) throw new Error('generator matrix not found q=' + q);
  // PSL generators (q odd): x->x+1 (det 1), x->a^2 x (det a^2), x->-1/x (det 1)
  let pslGens = [];
  if (!even) {
    pslGens = [matIndex(1, 1, 0, 1), matIndex(mulT[alpha][alpha], 0, 0, 1), matIndex(0, negT[1], 1, 0)];
    for (const gi of pslGens) if (gi === undefined || !psl[gi]) throw new Error('PSL generator not in PSL q=' + q);
    // closure assertion of PSL gens
    { const sigs = new Map(); for (let g = 0; g < G; g++) { if (!psl[g]) continue; const a2 = []; for (let x = 0; x < NP; x++) a2.push(permFlat[g * NP + x]); sigs.set(a2.join(','), g); }
      const permOf = (g) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = permFlat[g * NP + x]; return r; };
      const seen = new Set([matIndex(1, 0, 0, 1).toString()]);
      const stack = [matIndex(1, 0, 0, 1)];
      while (stack.length) {
        const g = stack.pop();
        for (const h of pslGens) for (const [u, v] of [[g, h], [h, g]]) {
          const pu = permOf(u), pv = permOf(v);
          const w = new Int32Array(NP); for (let x = 0; x < NP; x++) w[x] = pu[pv[x]];
          const wi = sigs.get(w.join(','));
          if (wi === undefined) throw new Error('PSL closure left PSL q=' + q);
          const k = wi.toString();
          if (!seen.has(k)) { seen.add(k); stack.push(wi); }
        }
      }
      if (seen.size !== G / 2) throw new Error('PSL gens generate ' + seen.size + ' != ' + G / 2 + ' q=' + q);
    }
  }
  // all 6-subset codes
  const codes = [];
  { const rec = (start, k, acc) => {
      if (k === 6) { codes.push(acc); return; }
      for (let x = start; x <= NP - (6 - k); x++) rec(x + 1, k + 1, acc + Math.pow(2, x));
    };
    rec(0, 0, 0);
    codes.sort((x, y) => x - y); }
  const N = codes.length;
  const visited = new Uint8Array(N);
  const rankOf = (code) => { let lo = 0, hi = N - 1; while (lo <= hi) { const mid = (lo + hi) >> 1, v = codes[mid]; if (v === code) return mid; if (v < code) lo = mid + 1; else hi = mid - 1; } return -1; };
  const POW2 = new Float64Array(NP); for (let x = 0; x < NP; x++) POW2[x] = Math.pow(2, x);
  const buf = new Int32Array(6), img = new Int32Array(6);
  const decode = (code, out) => { let k = 0; for (let x = 0; x < NP; x++) if (code >= POW2[x] && (code / POW2[x]) % 2 >= 1) { out[k++] = x; if (k === 6) break; } if (k !== 6) throw new Error('decode failed'); };
  const imageCode = (gb, pts) => { for (let i = 0; i < 6; i++) img[i] = permFlat[gb + pts[i]]; img.sort(); let acc = 0; for (let i = 0; i < 6; i++) acc += POW2[img[i]]; return acc; };

  // free-S3 analysis with PSL data
  function freeS3s(K) {
    const c3 = [], inv2 = [];
    for (const g of K) { const o = orders[g]; if (o === 3) c3.push(g); else if (o === 2) inv2.push(g); }
    if (c3.length === 0 || inv2.length === 0) return [];
    const seen = new Set();
    const out = [];
    const permOf = (g) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = permFlat[g * NP + x]; return r; };
    const comp = (u, v) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = u[v[x]]; return r; };
    const eq = (u, v) => { for (let x = 0; x < NP; x++) if (u[x] !== v[x]) return false; return true; };
    const id = new Int32Array(NP); for (let x = 0; x < NP; x++) id[x] = x;
    for (const g of c3) {
      const gp = permOf(g);
      const g2 = comp(gp, gp);
      for (const n of inv2) {
        const np = permOf(n);
        const ngn = comp(np, comp(gp, np));
        if (!eq(ngn, g2)) continue;
        const H = [id, gp, g2, np, comp(np, gp), comp(np, g2)];
        const sig = H.map(u => u.join(',')).sort().join('|');
        if (seen.has(sig)) continue;
        seen.add(sig);
        let free = true;
        for (let hi = 1; hi < H.length && free; hi++) {
          const h = H[hi];
          for (let i = 0; i < 6; i++) if (h[Sset[i]] === Sset[i]) { free = false; break; }
        }
        if (!free) continue;
        // class + PSL analysis of H
        const hidx = [g, K.find(kk => orders[kk] === 3 && eq(permOf(kk), g2))].filter(x => x !== undefined);
        const invEls = [n, H ? undefined : undefined]; // placeholder; recompute below
        // elements of H as group-element indices: g, g2 (order 3), n, ng, ng2 (involutions)
        const ng = comp(np, gp), ng2 = comp(np, g2);
        // map perms back to element indices via sigs
        const invPermIdx = (p) => permSigIdx.get(p.join(','));
        const e3a = invPermIdx(gp), e3b = invPermIdx(g2);
        const einv = [invPermIdx(np), invPermIdx(ng), invPermIdx(ng2)];
        if (e3a === undefined || e3b === undefined || einv.some(x => x === undefined)) throw new Error('element index lookup failed q=' + q);
        if (fps[e3a] !== fps[e3b]) throw new Error('order-3 flavor mismatch within S3 q=' + q);
        const ifps = einv.map(x => fps[x]);
        if (!(ifps[0] === ifps[1] && ifps[1] === ifps[2])) throw new Error('L3 involution flavor mismatch within S3 q=' + q);
        const ipsl = einv.map(x => even ? 1 : psl[x]);
        if (!(ipsl[0] === ipsl[1] && ipsl[1] === ipsl[2])) throw new Error('L3 involution psl mismatch within S3 q=' + q);
        let allPsl = true;
        for (const e of [e3a, e3b, ...einv]) if (!even && !psl[e]) allPsl = false;
        out.push({ key: fps[e3a] + ',' + ifps[0], allPsl, c3fp: fps[e3a], invfp: ifps[0] });
      }
    }
    return out;
  }
  // perm signature index (built once)
  const permSigIdx = new Map();
  { const a = []; for (let x = 0; x < NP; x++) a.push(0);
    for (let g = 0; g < G; g++) { for (let x = 0; x < NP; x++) a[x] = permFlat[g * NP + x]; permSigIdx.set(a.join(','), g); } }
  let Sset = new Int32Array(6); // set by caller before freeS3s

  let nExact = 0, nOrbits = 0, nExactPSL = 0;
  const absorption = [];
  const stab6Class = new Map(); // classKey -> count of |K|=6 regular orbits
  const queue = new Int32Array(N);
  const pslQueue = new Int32Array(N);
  for (let seed = 0; seed < N; seed++) {
    if (visited[seed]) continue;
    visited[seed] = 1; queue[0] = seed;
    let head = 0, tail = 1;
    const repCode = codes[seed];
    while (head < tail) {
      const r = queue[head++];
      decode(codes[r], buf);
      for (const g of gens) {
        const ic = imageCode(g * NP, buf);
        const rr = rankOf(ic);
        if (rr < 0) throw new Error('image outside subset space q=' + q);
        if (!visited[rr]) { visited[rr] = 1; queue[tail++] = rr; }
      }
    }
    const orbitSize = tail;
    nOrbits++;
    const stabSize = G / orbitSize;
    if (!Number.isInteger(stabSize) || orbitSize * stabSize !== G) throw new Error('orbit-stabilizer failure q=' + q);
    decode(repCode, buf);
    Sset = Int32Array.from(buf);
    const K = [];
    for (let g = 0; g < G; g++) {
      const gb = g * NP;
      for (let i = 0; i < 6; i++) { img[i] = permFlat[gb + buf[i]]; }
      img.sort();
      let ok = true;
      for (let i = 0; i < 6; i++) if (img[i] !== buf[i]) { ok = false; break; }
      if (ok) K.push(g);
    }
    if (K.length !== stabSize) throw new Error('stab rescan mismatch q=' + q + ': ' + K.length + ' != ' + stabSize);
    const freeList = freeS3s(K);
    const s = freeList.length;
    if (s > 0) {
      const sPlus = freeList.filter(h => h.allPsl).length;
      const kAllPsl = even ? true : K.every(g => psl[g] === 1);
      // verify PSL split of this PGL orbit by direct BFS under pslGens
      let pslOrbit = 0;
      if (even) pslOrbit = orbitSize;
      else {
        const seenLocal = new Set([seed]);
        pslQueue[0] = seed; let ph = 0, pt = 1;
        while (ph < pt) {
          const r = pslQueue[ph++];
          decode(codes[r], buf);
          for (const g of pslGens) {
            const ic = imageCode(g * NP, buf);
            const rr = rankOf(ic);
            if (rr < 0) throw new Error('psl image outside subset space q=' + q);
            if (!seenLocal.has(rr)) { seenLocal.add(rr); pslQueue[pt++] = rr; }
          }
        }
        pslOrbit = pt;
        const want = kAllPsl ? orbitSize / 2 : orbitSize;
        if (pslOrbit !== want) throw new Error('PSL split verification failed q=' + q + ': pslOrbit=' + pslOrbit + ' want=' + want + ' kAllPsl=' + kAllPsl);
      }
      const contrib = even ? 1 : (kAllPsl ? 2 : (sPlus > 0 ? 1 : 0));
      nExactPSL += contrib;
      if (stabSize === 6) {
        nExact++;
        const ck = freeList[0].key;
        if (!freeList.every(h => h.key === ck)) throw new Error('class ambiguity in stab-6 orbit q=' + q);
        if (even ? (sPlus !== s) : ((sPlus === 1) !== kAllPsl)) throw new Error('stab-6 PSL consistency q=' + q + ' s=' + s + ' sPlus=' + sPlus + ' kAllPsl=' + kAllPsl);
        stab6Class.set(ck, (stab6Class.get(ck) || 0) + 1);
      } else {
        const prof = {};
        for (const g of K) prof[orders[g]] = (prof[orders[g]] || 0) + 1;
        let type = 'other';
        if (stabSize === 12) type = prof[6] ? 'D12' : 'A4-like';
        else if (stabSize === 24) type = prof[4] ? 'S4' : 'A4xC2-like';
        else if (stabSize === 120) type = prof[6] && prof[4] ? 'S5' : 'other';
        const byClass = {};
        for (const h of freeList) byClass[h.key] = (byClass[h.key] || 0) + 1;
        absorption.push({ stabSize, type, s, sPlus, kAllPsl, contrib, byClass });
      }
    }
  }
  return {
    q, p: gf.p, m: gf.m, G, nSubsets: N, nOrbits, nExactCensus: nExact, nExactPSL,
    stab6ByClass: Array.from(stab6Class.entries()).sort(),
    absorption,
  };
}

// ---------------- independent direct PSL census (odd q) ----------------
function censusPSL(q) {
  // Same GF/PGL construction; orbits under PSL generators only; stabilizer K' = K cap PSL
  // rescanned directly; s^+ recounted from scratch on K'.
  const gf = makeGF(q);
  const { addT, subT, mulT, negT, inv } = gf;
  const NP = q + 1;
  const G = q * (q * q - 1);
  const canon = new Map(); const mats = [];
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    const det = addT[mulT[a][d]][negT[mulT[b][c]]];
    if (det === 0) continue;
    const t = a !== 0 ? a : (b !== 0 ? b : (c !== 0 ? c : d));
    const sc = inv[t];
    const key = mulT[a][sc] + (mulT[b][sc] << 6) + (mulT[c][sc] << 12) + (mulT[d][sc] << 18);
    if (!canon.has(key)) { canon.set(key, mats.length); mats.push([mulT[a][sc], mulT[b][sc], mulT[c][sc], mulT[d][sc]]); }
  }
  const permFlat = new Uint8Array(G * NP);
  for (let i = 0; i < G; i++) {
    const [A, B, C, D] = mats[i];
    const base = i * NP;
    for (let x = 0; x < q; x++) {
      const den = addT[mulT[C][x]][D], num = addT[mulT[A][x]][B];
      permFlat[base + x] = den === 0 ? q : mulT[num][inv[den]];
    }
    permFlat[base + q] = C === 0 ? q : mulT[A][inv[C]];
  }
  const matIndex = (A0, B0, C0, D0) => {
    const t = A0 !== 0 ? A0 : (B0 !== 0 ? B0 : (C0 !== 0 ? C0 : D0));
    const sc = inv[t];
    return canon.get(mulT[A0][sc] + (mulT[B0][sc] << 6) + (mulT[C0][sc] << 12) + (mulT[D0][sc] << 18));
  };
  let alpha = -1;
  for (let e = 1; e < q; e++) { let o = 1, t = e; while (t !== 1) { t = mulT[t][e]; o++; if (o > q) break; } if (o === q - 1) { alpha = e; break; } }
  const pslGens = [matIndex(1, 1, 0, 1), matIndex(mulT[alpha][alpha], 0, 0, 1), matIndex(0, negT[1], 1, 0)];
  // PSL element index set (via closure BFS with sig map)
  const permSigIdx = new Map();
  { const a = []; for (let x = 0; x < NP; x++) a.push(0);
    for (let g = 0; g < G; g++) { for (let x = 0; x < NP; x++) a[x] = permFlat[g * NP + x]; permSigIdx.set(a.join(','), g); } }
  const pslSet = new Set();
  { const stack = [matIndex(1, 0, 0, 1)]; pslSet.add(stack[0]);
    const permOf = (g) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = permFlat[g * NP + x]; return r; };
    while (stack.length) {
      const g = stack.pop();
      for (const h of pslGens) for (const [u, v] of [[g, h], [h, g]]) {
        const pu = permOf(u), pv = permOf(v);
        const w = new Int32Array(NP); for (let x = 0; x < NP; x++) w[x] = pu[pv[x]];
        const wi = permSigIdx.get(w.join(','));
        if (wi === undefined) throw new Error('psl closure fail');
        if (!pslSet.has(wi)) { pslSet.add(wi); stack.push(wi); }
      }
    }
    if (pslSet.size !== G / 2) throw new Error('direct PSL size mismatch q=' + q);
  }
  const orders = new Int32Array(G);
  { const tmp = new Int32Array(NP);
    const lo = (perm, n) => { const seen = new Uint8Array(n); let ord = 1; for (let i = 0; i < n; i++) { if (seen[i]) continue; let len = 0, j = i; while (!seen[j]) { seen[j] = 1; j = perm[j]; len++; } ord = lcm(ord, len); } return ord; };
    for (let i = 0; i < G; i++) { for (let x = 0; x < NP; x++) tmp[x] = permFlat[i * NP + x]; orders[i] = lo(tmp, NP); } }
  const codes = [];
  { const rec = (start, k, acc) => { if (k === 6) { codes.push(acc); return; } for (let x = start; x <= NP - (6 - k); x++) rec(x + 1, k + 1, acc + Math.pow(2, x)); }; rec(0, 0, 0); codes.sort((x, y) => x - y); }
  const N = codes.length;
  const visited = new Uint8Array(N);
  const rankOf = (code) => { let lo = 0, hi = N - 1; while (lo <= hi) { const mid = (lo + hi) >> 1, v = codes[mid]; if (v === code) return mid; if (v < code) lo = mid + 1; else hi = mid - 1; } return -1; };
  const POW2 = new Float64Array(NP); for (let x = 0; x < NP; x++) POW2[x] = Math.pow(2, x);
  const buf = new Int32Array(6), img = new Int32Array(6);
  const decode = (code, out) => { let k = 0; for (let x = 0; x < NP; x++) if (code >= POW2[x] && (code / POW2[x]) % 2 >= 1) { out[k++] = x; if (k === 6) break; } if (k !== 6) throw new Error('decode failed'); };
  const imageCode = (gb, pts) => { for (let i = 0; i < 6; i++) img[i] = permFlat[gb + pts[i]]; img.sort(); let acc = 0; for (let i = 0; i < 6; i++) acc += POW2[img[i]]; return acc; };
  let nExactPSLDirect = 0, nOrbits = 0;
  const queue = new Int32Array(N);
  for (let seed = 0; seed < N; seed++) {
    if (visited[seed]) continue;
    visited[seed] = 1; queue[0] = seed; let head = 0, tail = 1;
    while (head < tail) {
      const r = queue[head++];
      decode(codes[r], buf);
      for (const g of pslGens) {
        const ic = imageCode(g * NP, buf);
        const rr = rankOf(ic);
        if (rr < 0) throw new Error('image outside subset space (psl) q=' + q);
        if (!visited[rr]) { visited[rr] = 1; queue[tail++] = rr; }
      }
    }
    nOrbits++;
    const orbitSize = tail;
    const repCode = codes[seed];
    decode(repCode, buf);
    // K' = elements of PSL stabilizing the set
    const Kp = [];
    for (const g of pslSet) {
      const gb = g * NP;
      for (let i = 0; i < 6; i++) { img[i] = permFlat[gb + buf[i]]; }
      img.sort();
      let ok = true;
      for (let i = 0; i < 6; i++) if (img[i] !== buf[i]) { ok = false; break; }
      if (ok) Kp.push(g);
    }
    if (orbitSize * Kp.length !== G / 2) throw new Error('PSL orbit-stabilizer failure q=' + q);
    if (Kp.length < 6) continue;
    // count free S3s inside K' (independent recount)
    const c3 = [], inv2 = [];
    for (const g of Kp) { const o = orders[g]; if (o === 3) c3.push(g); else if (o === 2) inv2.push(g); }
    if (!c3.length || !inv2.length) continue;
    const permOf = (g) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = permFlat[g * NP + x]; return r; };
    const comp = (u, v) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = u[v[x]]; return r; };
    const eq = (u, v) => { for (let x = 0; x < NP; x++) if (u[x] !== v[x]) return false; return true; };
    const id = new Int32Array(NP); for (let x = 0; x < NP; x++) id[x] = x;
    const seenH = new Set(); let sPlus = 0;
    for (const g of c3) {
      const gp = permOf(g); const g2 = comp(gp, gp);
      for (const n of inv2) {
        const np = permOf(n);
        if (!eq(comp(np, comp(gp, np)), g2)) continue;
        const H = [id, gp, g2, np, comp(np, gp), comp(np, g2)];
        const sig = H.map(u => u.join(',')).sort().join('|');
        if (seenH.has(sig)) continue;
        seenH.add(sig);
        let free = true;
        for (let hi = 1; hi < H.length && free; hi++) { const h = H[hi]; for (let i = 0; i < 6; i++) if (h[buf[i]] === buf[i]) { free = false; break; } }
        if (free) sPlus++;
      }
    }
    if (sPlus > 0) nExactPSLDirect++;
  }
  return { q, nSubsets: N, nOrbitsPSL: nOrbits, nExactPSLDirect };
}

// ---------------- closed forms ----------------
function nExactPGL(q) { // w79 Theorem Y (for cross-check)
  const p = primePowerData(q).p;
  const t1 = (q - 1) % 3 === 0 ? 1 : 0, tp = (q + 1) % 3 === 0 ? 1 : 0;
  const s4 = (q - 1) % 4 === 0 ? 1 : 0;
  let num;
  if (p === 2) num = t1 * (q - 4) + tp * (q - 2);
  else if (p === 3) num = (q - 3) - 6 * s4;
  else { const base = t1 * (q - 4) + tp * (q - 2); num = p === 5 ? base - 3 : base - 3 - 6 * s4; }
  if (num % 6 !== 0) throw new Error('closed form not integral at q=' + q);
  return num / 6;
}
// N_exact^PSL universal closed form (Theorem Z; proof.md).
//   N^PSL(q) = 2 * sum_c [cond_c] * nExact_c + contrib_D12 + contrib_S4 + contrib_S5
// where classes c = (fp of order-3, fp of involution), ff_c = free points of a rep
// (w76 Thm B: (2,2): q-7, (2,0): q-1 when 3|q-1; (0,2): q-5, (0,0): q+1 when
//  3|q+1; char 3: (1,2): q-3; nGH = 12 (odd, char != 3) / 6 (char 3)),
//   nExact_c = 6*R_c/|G| - 6*sum_abs s_c/|K| = ff_c/12 - abs_c  (char != 3)
//            = ff_c/6 - abs_c                                        (char 3)
//   cond_c = [inv flavor split and q = 1 mod 4] or [inv flavor nonsplit
//            and q = 3 mod 4]   (L2; L1 puts all order-3 elements in PSL)
//   abs_c: D12 orbit (odd char != 3,5; free-S3 class = (c3flavor, 2 iff
//          12|q-(+/-)1 else 0)) -> 1/2 on that class;
//          S4 orbit (char != 5, 4|q-1; free-S3 class = (c3flavor, 2 iff
//          8|q-1 else 0), 4 free S3s, |K|=24) -> 1 on that class;
//          S5 orbit (char 5; free-S3 class = (c3flavor, 2 iff m even else 0),
//          10 free S3s, |K|=120) -> 1/2 on that class.
//   contrib_D12 = [6|q-1] + [12|q-1]   (split-6 free S3 always in PSL;
//                                     nonsplit-6 free S3 never: the flavor
//                                     bit (12|q+1) is locked against q mod 4)
//   contrib_S4  = 2*[8|q-1][4|q-1][char != 5]   (K <= PSL iff 8|q-1; else
//                     K^PSL = A4 which contains no S3 -> s^+ = 0)
//   contrib_S5  = 2*[8|q-1][char 5]  (K <= PSL iff 8|q-1; the 10 free S3s
//                     are the ones outside A5 = K^PSL)
// char 2: PGL = PSL -> N^PSL = N^PGL (w79 Theorem Y).
function nExactPSLClosed(q) {
  const d = primePowerData(q); if (!d) throw new Error('not prime power ' + q);
  const p = d.p;
  if (p === 2) return nExactPGL(q);
  const t1 = (q - 1) % 3 === 0, tp = (q + 1) % 3 === 0;
  if (t1 && tp) throw new Error('3 divides both q-1 and q+1?? q=' + q);
  if (p !== 3 && !t1 && !tp) throw new Error('char != 3 but 3 divides neither q-1 nor q+1 q=' + q);
  const qm4 = q % 4 === 1, q3m4 = q % 4 === 3;
  const e8 = (q - 1) % 8 === 0, e4 = (q - 1) % 4 === 0;
  const c6m = (q - 1) % 6 === 0, e12m = (q - 1) % 12 === 0, e12p = (q + 1) % 12 === 0;
  // class list: [key, ff, cond]
  let classes;
  if (p === 3) classes = [['1,2', q - 3, qm4]];
  else classes = t1
    ? [['2,2', q - 7, qm4], ['2,0', q - 1, q3m4]]
    : [['0,2', q - 5, qm4], ['0,0', q + 1, q3m4]];
  const c3f = p === 3 ? '1' : (t1 ? '2' : '0'); // order-3 flavor fp
  // absorption class targets
  const cDKey = (p === 3 || p === 5) ? null : (c6m ? (c3f + ',' + (e12m ? '2' : '0')) : (c3f + ',' + (e12p ? '2' : '0')));
  const cSKey = (p === 5 || !e4) ? null : (c3f + ',' + (e8 ? '2' : '0'));
  const cS5Key = p !== 5 ? null : (c3f + ',' + (e8 ? '2' : '0'));
  const div12 = p === 3 ? 6 : 12; // 6*R_c/|G| = ff/div12
  let N = 0;
  for (const [key, ff, cond] of classes) {
    let ne = ff / div12;
    if (cDKey === key) ne -= 1 / 2;
    if (cSKey === key) ne -= 1;
    if (cS5Key === key) ne -= 1 / 2;
    if (!Number.isInteger(ne) || ne < 0) throw new Error('nExact_c not integral/nonneg q=' + q + ' class=' + key + ' ne=' + ne);
    if (cond) N += 2 * ne;
  }
  if (p !== 3 && p !== 5) N += (c6m ? 1 : 0) + (e12m ? 1 : 0);
  if (p !== 5 && e4) N += e8 ? 2 : 0;
  if (p === 5) N += e8 ? 2 : 0;
  if (!Number.isInteger(N) || N < 0) throw new Error('N^PSL closed form bad q=' + q + ' N=' + N);
  return N;
}

function levelA(bound) {
  const rows = []; let pp = 0;
  for (let q = 2; q <= bound; q++) {
    const d = primePowerData(q); if (!d) continue;
    pp++;
    const vPGL = nExactPGL(q);
    const vPSL = nExactPSLClosed(q);
    // invariant: N^PSL >= N^PGL? NOT generally (different group) — skip.
    rows.push({ q, p: d.p, m: d.m, nPGL: vPGL, nPSL: vPSL });
  }
  return { bound, primePowers: pp, rowsKeptBelow: 300, rows: rows.filter(r => r.q <= 300) };
}

// ---------------- main ----------------
function main() {
  const mode = process.argv[2] || 'levelA';
  const outDir = __dirname + '/outputs';
  fs.mkdirSync(outDir, { recursive: true });
  if (mode === 'levelA') {
    const bound = parseInt(process.argv[3] || '100000', 10);
    const res = levelA(bound);
    // cross-check against saved LEVEL B census bodies (if present)
    let bMatch = null, bTot = 0, bOk = 0;
    try {
      const lb = JSON.parse(fs.readFileSync(outDir + '/w80_levelB.json', 'utf8'));
      for (const b of lb.bodies) {
        bTot++;
        if (nExactPSLClosed(b.q) === b.nExactPSL && nExactPGL(b.q) === b.nExactCensus) bOk++;
      }
      bMatch = (bOk === bTot);
    } catch (e) { bMatch = 'no levelB file'; }
    fs.writeFileSync(outDir + '/w80_levelA.json', JSON.stringify(res));
    console.log('LEVEL A bound=' + bound + ' primePowers=' + res.primePowers +
      ' (integrality+nonneg asserted, no throw) levelBcrosscheck=' + bOk + '/' + bTot + ' match=' + bMatch);
  } else if (mode === 'levelB') {
    const qs = (process.argv[3] || '2,3,4,5,7,8,9,11,13,16').split(',').map(Number);
    const bodies = [];
    for (const q of qs) {
      const t0 = Date.now();
      const r = census(q);
      r.closedPSL = nExactPSLClosed(q);
      r.pslMatch = r.nExactPSL === r.closedPSL;
      r.closedPGL = nExactPGL(q);
      r.pglMatch = r.nExactCensus === r.closedPGL;
      if (q % 2 === 1 && q <= 31) {
        const d = censusPSL(q);
        r.pslDirect = d.nExactPSLDirect;
        r.pslDirectMatch = d.nExactPSLDirect === r.nExactPSL;
      }
      r.wallMs = Date.now() - t0;
      bodies.push(r);
      fs.writeFileSync(outDir + '/w80_levelB.json', JSON.stringify({ bodies }, null, 1));
      console.log('q=' + q + ' orbits=' + r.nOrbits + ' nExactPGL=' + r.nExactCensus + ' nExactPSL=' + r.nExactPSL +
        ' closed=' + r.closedPSL + ' match=' + r.pslMatch + (r.pslDirect !== undefined ? ' direct=' + r.pslDirect + '/' + r.pslDirectMatch : '') +
        ' stab6=' + JSON.stringify(r.stab6ByClass) + ' abs=' + JSON.stringify(r.absorption) + ' (' + r.wallMs + 'ms)');
    }
    console.log('LEVEL B allMatch=' + bodies.every(r => r.pslMatch && (r.pslDirectMatch !== false)));
  }
}
main();
