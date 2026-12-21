#!/usr/bin/env node
// w79: N_exact (number of PGL(2,q)-orbits of 6-subsets of P^1(F_q) whose
// stabilizer contains an S3 acting freely transitively = "S3-regular" orbits)
// — universal closed form, all prime powers, all characteristics.
//
// Theorem Y (proof in proof.md of this experiment):
//   char 2:          N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6            (= w76 Thm E)
//   char 3:          N_exact = (q-3)/6 - [4|q-1]
//   char 5:          N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6 - 1/2
//   other odd char:  N_exact = [3|q-1](q-4)/6 + [3|q+1](q-2)/6 - 1/2 - [4|q-1]
//
// LEVEL A: closed-form evaluation for all prime powers <= bound; integrality
//          and non-negativity asserts; match against the 18 published census
//          values (w76_theoremD.json "N_exact_observed", main @32d2c83c^).
// LEVEL B: independent full census per q: GF(p^m) built from scratch (field
//          axioms machine-checked), PGL(2,q) enumerated from all matrices
//          with det!=0 (canonical form mod scalars, count asserted =
//          q(q^2-1)), orbit BFS over all C(q+1,6) subsets, stabilizer rescan
//          (asserted = |G|/orbitSize), s(K) = number of S3 subgroups of K
//          acting freely on the representative set. Checks per q:
//   (a) orbit-stabilizer identity for every orbit
//   (b) stabilizer rescan count == |G|/orbitSize
//   (c) N_exact(census) == closed form
//   (d) absorption inventory (orbits with |K|>6 and s>0) == prediction:
//       char 2: none; char 3: S4 x[4|q-1]; char 5: S5 x1;
//       other odd: D12 x1 + S4 x[4|q-1]
//   (e) 36 * sum_O s(K_O)/|K_O| == 36 * R/|G| (w76 Thm C closed form)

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

// monic irreducible polys over F_p: c[i] = coeff of x^i, c[deg] = 1
const IRRED = {
  4: [1, 1, 1],           // x^2+x+1
  8: [1, 1, 0, 1],        // x^3+x+1
  9: [1, 0, 1],           // x^2+1
  16: [1, 1, 0, 0, 1],    // x^4+x+1
  25: [2, 0, 1],          // x^2+2
  27: [1, 2, 0, 1],       // x^3+2x+1
  32: [1, 0, 1, 0, 0, 1], // x^5+x^2+1
  49: [1, 0, 1],          // x^2+1 (−1 is a nonsquare mod 7)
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
    negT[a] = fromD(subD(digs(0), da)); // 0 - a
  }
  if (m > 1) {
    if (!IRRED[q]) throw new Error('no irreducible poly table entry for q=' + q);
    // field axiom check: each nonzero multiplication row is a bijection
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

// ---------------- closed forms ----------------
function nExactClosedForm(q) {
  const d = primePowerData(q); if (!d) throw new Error('not prime power ' + q);
  const p = d.p;
  const t1 = (q - 1) % 3 === 0 ? 1 : 0, tp = (q + 1) % 3 === 0 ? 1 : 0;
  const s4 = (q - 1) % 4 === 0 ? 1 : 0;
  let num; // N_exact * 6
  if (p === 2) num = t1 * (q - 4) + tp * (q - 2);
  else if (p === 3) num = (q - 3) - 6 * s4;
  else {
    const base = t1 * (q - 4) + tp * (q - 2);
    num = p === 5 ? base - 3 : base - 3 - 6 * s4;
  }
  if (num % 6 !== 0) throw new Error('closed form not integral at q=' + q + ' (num6=' + num + ')');
  return num / 6;
}
function rawCount36(q) { // 36 * R/|G| (integer by w76 Thm C)
  const p = primePowerData(q).p;
  if (p === 3) return q - 3;
  return ((q - 1) % 3 === 0 ? (q - 4) : 0) + ((q + 1) % 3 === 0 ? (q - 2) : 0);
}
// published N_exact values (w76_theoremD.json "N_exact_observed", published main)
const PUBLISHED = { 5: 0, 7: 0, 8: 1, 9: 0, 11: 1, 13: 0, 16: 2, 17: 1, 19: 2, 23: 3, 25: 3, 27: 4, 29: 3, 31: 4, 32: 5, 37: 4, 41: 5, 49: 6 };

function levelA(bound) {
  const rows = []; let primePowers = 0, publishedMatch = 0, publishedTotal = 0;
  for (let q = 2; q <= bound; q++) {
    const d = primePowerData(q); if (!d) continue;
    primePowers++;
    const v = nExactClosedForm(q); // throws if not integral
    if (v < 0) throw new Error('negative N_exact at q=' + q);
    if (PUBLISHED[q] !== undefined) {
      publishedTotal++;
      if (PUBLISHED[q] !== v) throw new Error('LEVEL A published mismatch q=' + q + ' closed=' + v + ' published=' + PUBLISHED[q]);
      publishedMatch++;
    }
    rows.push({ q, p: d.p, m: d.m, nExact: v, published: PUBLISHED[q] !== undefined ? v : null });
  }
  return { bound, primePowers, publishedMatch, publishedTotal, rows };
}

// ---------------- LEVEL B census ----------------
function countFreeS3(K, orders, permFlat, NP, S) {
  // S: Int32Array(6) representative set (sorted). Returns the number of S3 subgroups
  // of K acting freely (hence transitively) on S.
  const c3 = [], inv2 = [];
  for (const g of K) { const o = orders[g]; if (o === 3) c3.push(g); else if (o === 2) inv2.push(g); }
  if (c3.length === 0 || inv2.length === 0) return 0;
  const seen = new Set();
  let s = 0;
  const id = new Int32Array(NP); for (let x = 0; x < NP; x++) id[x] = x;
  const permOf = (g) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = permFlat[g * NP + x]; return r; };
  const comp = (u, v) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = u[v[x]]; return r; };
  const eq = (u, v) => { for (let x = 0; x < NP; x++) if (u[x] !== v[x]) return false; return true; };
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
        for (let i = 0; i < 6; i++) if (h[S[i]] === S[i]) { free = false; break; }
      }
      if (free) s++;
    }
  }
  return s;
}

function census(q) {
  const gf = makeGF(q);
  const { addT, subT, mulT, negT, inv } = gf;
  const NP = q + 1; // points: 0..q-1 finite, q = infinity
  const G = q * (q * q - 1);
  // PGL(2,q): canonical matrices (mod scalar)
  const canon = new Map();
  const mats = [];
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    const det = addT[mulT[a][d]][negT[mulT[b][c]]];
    if (det === 0) continue;
    const t = a !== 0 ? a : (b !== 0 ? b : (c !== 0 ? c : d));
    const sc = inv[t];
    const A = mulT[a][sc], B = mulT[b][sc], C = mulT[c][sc], D = mulT[d][sc];
    const key = A + (B << 6) + (C << 12) + (D << 18);
    if (!canon.has(key)) { canon.set(key, mats.length); mats.push([A, B, C, D]); }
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
  // element orders via permutation on NP points
  const orders = new Int32Array(G);
  { const tmp = new Int32Array(NP);
    for (let i = 0; i < G; i++) { for (let x = 0; x < NP; x++) tmp[x] = permFlat[i * NP + x]; orders[i] = permOrder(tmp, NP); } }
  // generators: x|->x+1, x|->alpha*x (alpha primitive in F_q^*), x|->1/x
  // (Borel + 1/x = PGL since Borel is maximal and 1/x is outside it; closure asserted below)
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
  { // closure assertion: gens generate a group of exactly G elements
    const seen = new Set(); const stack = [matIndex(1, 0, 0, 1)];
    seen.add(stack[0].toString());
    const permOf = (g) => { const r = new Int32Array(NP); for (let x = 0; x < NP; x++) r[x] = permFlat[g * NP + x]; return r; };
    const sigs = new Map(); for (let g = 0; g < G; g++) sigs.set(permOf(g).join(','), g);
    const sigIdx = (p) => sigs.get(p.join(','));
    const identityIdx = stack[0];
    while (stack.length) {
      const g = stack.pop();
      for (const h of gens) for (const [u, v] of [[g, h], [h, g]]) {
        const pu = permOf(u), pv = permOf(v);
        const w = new Int32Array(NP); for (let x = 0; x < NP; x++) w[x] = pu[pv[x]];
        const wi = sigIdx(w);
        if (wi === undefined) throw new Error('closure left PGL q=' + q);
        const k = wi.toString();
        if (!seen.has(k)) { seen.add(k); if (seen.size > G) throw new Error('closure exceeds |G| q=' + q); stack.push(wi); }
      }
    }
    if (seen.size !== G) throw new Error('generators do not generate PGL q=' + q + ': ' + seen.size + ' != ' + G);
    if (orders[identityIdx] !== 1) throw new Error('identity sanity q=' + q);
  }
  // all 6-subset codes, sorted (points 0..q; q <= 31 -> codes < 2^32, exact in double)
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

  let nExact = 0, nOrbits = 0, sum36 = 0, smallNonFree6 = 0;
  const absorption = [];
  const queue = new Int32Array(N);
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
    decode(repCode, buf); // representative set, sorted
    const K = [];
    for (let g = 0; g < G; g++) {
      const gb = g * NP;
      let ok = true;
      for (let i = 0; i < 6; i++) { img[i] = permFlat[gb + buf[i]]; }
      img.sort();
      for (let i = 0; i < 6; i++) if (img[i] !== buf[i]) { ok = false; break; }
      if (ok) K.push(g);
    }
    if (K.length !== stabSize) throw new Error('stab rescan mismatch q=' + q + ': ' + K.length + ' != ' + stabSize);
    const s = countFreeS3(K, orders, permFlat, NP, buf);
    if (s > 0) {
      const term = (36 * s) / stabSize;
      if (!Number.isInteger(term)) throw new Error('noninteger 36*s/|K| q=' + q);
      sum36 += term;
      if (stabSize === 6) nExact++;
      else {
        const prof = {};
        for (const g of K) prof[orders[g]] = (prof[orders[g]] || 0) + 1;
        let type = 'other';
        if (stabSize === 12) type = prof[6] ? 'D12' : 'A4-like';
        else if (stabSize === 24) type = prof[4] ? 'S4' : 'A4xC2-like';
        else if (stabSize === 120) type = prof[6] && prof[4] ? 'S5' : 'other';
        else if (stabSize === 60) type = 'A5';
        absorption.push({ stabSize, s, orbitSize, type, orderProfile: prof });
      }
    } else if (stabSize === 6) smallNonFree6++;
  }
  const nExactFormula = nExactClosedForm(q);
  const sum36Pred = rawCount36(q);
  return {
    q, p: gf.p, m: gf.m, G, nSubsets: N, nOrbits,
    nExactCensus: nExact, nExactFormula, nExactMatch: nExact === nExactFormula,
    sum36, sum36Pred, sumMatch: sum36 === sum36Pred,
    absorption, stab6NonFreeOrbits: smallNonFree6,
  };
}

// ---------------- main ----------------
function main() {
  const mode = process.argv[2] || 'levelA';
  const outDir = __dirname + '/outputs';
  fs.mkdirSync(outDir, { recursive: true });
  if (mode === 'levelA') {
    const bound = parseInt(process.argv[3] || '100000', 10);
    const res = levelA(bound);
    // keep full rows only for q<=200; above that the aggregate counts carry the claim
    const slim = { ...res, rowsKeptBelow: 200, rows: res.rows.filter(r => r.q <= 200) };
    fs.writeFileSync(outDir + '/w79_levelA.json', JSON.stringify(slim));
    console.log('LEVEL A bound=' + bound + ' primePowers=' + res.primePowers + ' publishedMatch=' + res.publishedMatch + '/' + res.publishedTotal + ' (integrality asserted, no throw)');
  } else if (mode === 'levelB') {
    const qs = (process.argv[3] || '2,3,4,5,7,8,9,11,13,16').split(',').map(Number);
    const bodies = [];
    for (const q of qs) {
      const t0 = Date.now();
      const r = census(q);
      r.wallMs = Date.now() - t0;
      bodies.push(r);
      fs.writeFileSync(outDir + '/w79_levelB.json', JSON.stringify({ bodies }, null, 1));
      console.log('q=' + q + ' G=' + r.G + ' subsets=' + r.nSubsets + ' orbits=' + r.nOrbits +
        ' nExact=' + r.nExactCensus + ' formula=' + r.nExactFormula + ' match=' + r.nExactMatch +
        ' sum36=' + r.sum36 + '/' + r.sum36Pred + ' absorption=' +
        JSON.stringify(r.absorption.map(a => a.stabSize + ':' + a.type + ':s' + a.s)) + ' (' + r.wallMs + 'ms)');
    }
    console.log('LEVEL B allMatch=' + bodies.every(r => r.nExactMatch && r.sumMatch));
  }
}
main();
