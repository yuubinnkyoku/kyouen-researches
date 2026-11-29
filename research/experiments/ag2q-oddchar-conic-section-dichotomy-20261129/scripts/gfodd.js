// gfodd.js — AG(2,q)/PG(2,q), q ODD (prime or prime power): affine conic sections
// and the odd-characteristic size-q cap direction dichotomy. Primary implementation
// of the experiment `ag2q-oddchar-conic-section-dichotomy-20261129` (K1422 lane).
// Node >= 18. Deterministic (seeded mulberry32 where random).
//
// Conventions identical to K1418/K1421: AG point id = y*q + x; directions:
// d = 0 vertical (x = a), d = s+1 slope s; q+1 directions; PG(2,q) = AG + l_inf
// (Z = 0): slope-m point (1,m,0) -> id q^2 + m, vertical point (0,1,0) -> id q^2 + q.
//
// Field: digit-wise GF(p^e) with uniform code for e = 1 (prime fields).
// GF(9): t^2 + 1 over F_3. GF(25): t^2 + 2 over F_5. Reduction uses t^e = -(low part).
//
// Modes (all write JSON into out/ and print a one-line summary):
//   exh3        exhaustive AG(2,3): all 512 subsets, per-size cap census + size-3 joint (u,complete)
//   exh5        exhaustive AG(2,5): all C(25,5) size-5 subsets: joint + PG(2,5) Segre checks
//   dfs7        exhaustive DFS over AG(2,7) size-7 caps: joint, conic membership, perT cross-check
//               + full cap list (dfs7_caps.json) for independent verification
//   conics q    conic census of PG(2,q) (q<=7): #conics, per-t counts, double-counting identities
//   sections q  the three affine conic-section charts with point lists + full verification
//   sample q N seed [parabola|extminus]  seeded MCMC swap walk on size-q caps
//   all         the full deterministic pipeline (writes every out/ file)

'use strict';
const fs = require('fs');
const path = require('path');

const FIELD_TABLE = {
  3:  { p: 3,  e: 1, poly: null },
  5:  { p: 5,  e: 1, poly: null },
  7:  { p: 7,  e: 1, poly: null },
  9:  { p: 3,  e: 2, poly: [1, 0] },   // modulus t^2 + 1: t^2 = -1 (low coeffs of non-leading part)
  11: { p: 11, e: 1, poly: null },
  13: { p: 13, e: 1, poly: null },
  25: { p: 5,  e: 2, poly: [2, 0] },   // modulus t^2 + 2: t^2 = -2
};

function makeField(q) {
  const t = FIELD_TABLE[q];
  if (!t) throw new Error('unsupported q ' + q);
  const { p, e, poly } = t;
  const digits = (a) => { const d = []; for (let i = 0; i < e; i++) d.push(Math.floor(a / Math.pow(p, i)) % p); return d; };
  const fromDigits = (d) => d.reduce((s, di, i) => s + di * Math.pow(p, i), 0);
  const add = (a, b) => { const da = digits(a), db = digits(b); return fromDigits(da.map((x, i) => (x + db[i]) % p)); };
  const neg = (a) => { const da = digits(a); return fromDigits(da.map((x) => (x ? p - x : 0))); };
  const sub = (a, b) => add(a, neg(b));
  function polymul(A, B) {
    const C = new Array(2 * e - 1).fill(0);
    for (let i = 0; i < e; i++) for (let j = 0; j < e; j++) C[i + j] = (C[i + j] + A[i] * B[j]) % p;
    if (e === 1) return [C[0] % p];
    for (let d = C.length - 1; d >= e; d--) {
      const c = C[d]; if (!c) continue;
      for (let i = 0; i < e; i++) {
        const mi = poly[i] ? (p - poly[i]) % p : 0;   // t^e = -(low part)
        C[d - e + i] = (C[d - e + i] + c * mi) % p;
      }
      C[d] = 0;
    }
    return C.slice(0, e);
  }
  const mulT = new Array(q);
  for (let a = 0; a < q; a++) { mulT[a] = new Array(q).fill(0); for (let b = 0; b < q; b++) mulT[a][b] = fromDigits(polymul(digits(a), digits(b))); }
  const mul = (a, b) => mulT[a][b];
  const invT = new Array(q).fill(-1);
  for (let a = 1; a < q; a++) for (let b = 1; b < q; b++) if (mulT[a][b] === 1) { invT[a] = b; break; }
  for (let a = 1; a < q; a++) if (invT[a] < 0) throw new Error('field inversion failed a=' + a);
  const inv = (a) => { if (invT[a] < 0) throw new Error('inv(0)'); return invT[a]; };
  const div = (a, b) => mul(a, inv(b));
  const sqSet = new Set(); for (let a = 0; a < q; a++) sqSet.add(mulT[a][a]);
  return { q, p, e, add, sub, neg, mul, div, inv, sq: (a) => mulT[a][a], isSquare: (a) => sqSet.has(a) };
}

function makePG(F) {
  const q = F.q, N = q * q + q + 1;
  const pts = new Array(N);
  for (let y = 0; y < q; y++) for (let x = 0; x < q; x++) pts[y * q + x] = [x, y, 1];
  for (let m = 0; m < q; m++) pts[q * q + m] = [1, m, 0];
  pts[q * q + q] = [0, 1, 0];
  const onLine = (L, id) => F.add(F.add(F.mul(L[0], pts[id][0]), F.mul(L[1], pts[id][1])), F.mul(L[2], pts[id][2])) === 0;
  function normLine(L) {
    for (let i = 0; i < 3; i++) if (L[i] !== 0) { const iv = F.inv(L[i]); return [F.mul(L[0], iv), F.mul(L[1], iv), F.mul(L[2], iv)]; }
    throw new Error('zero line');
  }
  const cache = new Map();
  function lineOf(a, b) {
    const k = a + ',' + b;
    if (!cache.has(k)) {
      const A = pts[a], B = pts[b];
      const L = normLine([
        F.sub(F.mul(A[1], B[2]), F.mul(A[2], B[1])),
        F.sub(F.mul(A[2], B[0]), F.mul(A[0], B[2])),
        F.sub(F.mul(A[0], B[1]), F.mul(A[1], B[0])),
      ]);
      const pl = []; for (let i = 0; i < N; i++) if (onLine(L, i)) pl.push(i);
      if (pl.length !== q + 1) throw new Error('line size ' + pl.length);
      cache.set(k, pl);
    }
    return cache.get(k);
  }
  return { q, N, pts, lineOf };
}

function makeAG(F) {
  const q = F.q;
  const dirLines = [];
  for (let d = 0; d <= q; d++) {
    const arr = [];
    for (let c = 0; c < q; c++) {
      const pts = [];
      if (d === 0) { for (let y = 0; y < q; y++) pts.push(y * q + c); }
      else { const s = d - 1; for (let x = 0; x < q; x++) pts.push(F.add(F.mul(s, x), c) * q + x); }
      arr.push(pts);
    }
    dirLines.push(arr);
  }
  function isCap(S) {
    for (let d = 0; d <= q; d++) for (let c = 0; c < q; c++) {
      let n = 0; const L = dirLines[d][c];
      for (let i = 0; i < L.length; i++) { if (S.has(L[i])) { n++; if (n >= 3) return false; } }
    }
    return true;
  }
  function uOf(S) { // K1418 definition: direction decided iff some line of the direction is a secant
    let u = 0;
    for (let d = 0; d <= q; d++) {
      let decided = false;
      for (let c = 0; c < q && !decided; c++) {
        let n = 0; const L = dirLines[d][c];
        for (let i = 0; i < L.length; i++) { if (S.has(L[i])) { n++; if (n >= 2) { decided = true; break; } } }
      }
      if (!decided) u++;
    }
    return u;
  }
  const Dof = (S) => q + 1 - uOf(S);
  function isComplete(S) {
    const secantLines = new Set();
    const arr = [...S];
    for (let i = 0; i < arr.length; i++) for (let j = i + 1; j < arr.length; j++) {
      const p = arr[i], r = arr[j];
      const x1 = p % q, y1 = Math.floor(p / q), x2 = r % q, y2 = Math.floor(r / q);
      let id;
      if (x1 === x2) id = x1;
      else { const s = F.div(F.sub(y2, y1), F.sub(x2, x1)); const b = F.sub(y1, F.mul(s, x1)); id = (s + 1) * q + b; }
      secantLines.add(id);
    }
    for (let pt = 0; pt < q * q; pt++) {
      if (S.has(pt)) continue;
      const x = pt % q, y = Math.floor(pt / q);
      let blocked = false;
      for (let d = 0; d <= q && !blocked; d++) {
        let c;
        if (d === 0) c = x; else { const s = d - 1; c = F.sub(y, F.mul(s, x)); }
        if (secantLines.has(d * q + c)) blocked = true;
      }
      if (!blocked) return false;
    }
    return true;
  }
  return { q, dirLines, isCap, uOf, Dof, isComplete };
}

function mulberry32(seed) { let a = seed >>> 0; return function () { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// ---------- conic census (q <= 7) ----------
function conicCensus(F, PG) {
  const q = F.q, N = PG.N;
  const forms = Math.pow(F.p, 6 * F.e);
  const conics = new Map();
  let nFormNonzero = 0, nFormQ1 = 0;
  for (let f = 0; f < forms; f++) {
    const C = [0, 0, 0, 0, 0, 0].map((_, i) => Math.floor(f / Math.pow(q, i)) % q);
    if (C.every((c) => c === 0)) continue;
    nFormNonzero++;
    const ids = [];
    for (let i = 0; i < N; i++) {
      const [X, Y, Z] = PG.pts[i];
      const v = [F.mul(C[0], F.mul(X, X)), F.mul(C[1], F.mul(Y, Y)), F.mul(C[2], F.mul(Z, Z)),
        F.mul(C[3], F.mul(X, Y)), F.mul(C[4], F.mul(X, Z)), F.mul(C[5], F.mul(Y, Z))].reduce((x, y) => F.add(x, y), 0);
      if (v === 0) ids.push(i);
    }
    if (ids.length !== q + 1) continue;
    nFormQ1++;
    const st = new Set(ids);
    let arc = true;
    for (let i = 0; i < ids.length && arc; i++) for (let j = i + 1; j < ids.length && arc; j++) {
      let n = 0; for (const w of PG.lineOf(ids[i], ids[j])) { if (st.has(w)) n++; if (n >= 3) { arc = false; break; } }
    }
    if (!arc) continue;
    let mask = 0n; for (const id of ids) mask |= 1n << BigInt(id);
    const key = ids.join(',');
    if (!conics.has(key)) conics.set(key, { ids, mask });
  }
  const perT = [0, 0, 0];
  for (const { ids } of conics.values()) { let t = 0; for (const id of ids) if (id >= q * q) t++; perT[t]++; }
  // double-counting identities (machine-checked): sumT = (q+1)*conics*(q+1)/N;
  // n2 = C(q+1,2)*conics*C(q+1,2)/C(N,2); uniform through-point / through-pair counts
  const nConics = conics.size;
  const sumT = perT[1] + 2 * perT[2];
  const idSumT = (q + 1) * nConics * (q + 1) / N;
  const idN2 = (q + 1) * q / 2 * (nConics * (q + 1) * q / 2 / (N * (N - 1) / 2));
  const list = [...conics.values()];
  const throughP = (pid) => list.filter((c) => c.ids.includes(pid)).length;
  const throughPair = (i, j) => list.filter((c) => c.ids.includes(i) && c.ids.includes(j)).length;
  return {
    q, nFormNonzero, nFormQ1, nConics, perT,
    identities: {
      sumT, idSumT, sumT_ok: sumT === idSumT,
      n2: perT[2], idN2, n2_ok: perT[2] === idN2,
      throughPoint0: throughP(0), throughInfFirst: throughP(q * q),
      throughPair0_1: throughPair(0, 1), throughInfPair: throughPair(q * q, q * q + 1),
    },
    conics: list,
  };
}

// ---------- section witnesses ----------
function sectionWitnesses(F, PG) {
  const q = F.q, AG = makeAG(F);
  const out = [];
  const check = (name, Sids) => {
    const S = new Set(Sids);
    if (S.size !== Sids.length) throw new Error('duplicate points in ' + name);
    const r = { name, pts: [...S].sort((a, b) => a - b), size: S.size, isCap: AG.isCap(S), u: AG.uOf(S), D: AG.Dof(S), complete: AG.isComplete(S) };
    out.push(r);
    return r;
  };
  // C0 = {(t^2, t, 1)} ∪ {(1,0,0)} (form XZ - Y^2)
  // (a) tangent chart: l_inf tangent at (1,0,0): S = {(t, t^2)} (y = t^2, x = t)
  {
    const S = []; for (let t = 0; t < q; t++) S.push(F.mul(t, t) * q + t);
    const r = check('tangent(parabola)', S);
    r.expected = { size: q, cap: true, u: 1, D: q, complete: q >= 5 };
  }
  // (b) external chart: Z' = aX + bY + cZ, disc nonsquare, a,c != 0
  {
    let found = null;
    const two = F.add(1, 1), four = F.add(two, two);
    for (let a = 1; a < q && !found; a++) for (let b = 0; b < q && !found; b++) for (let c = 1; c < q; c++) {
      const disc = F.sub(F.mul(b, b), F.mul(four, F.mul(a, c)));
      if (disc !== 0 && !F.isSquare(disc)) { found = [a, b, c]; break; }
    }
    if (!found) throw new Error('no external line found q=' + q);
    const [a, b, c] = found;
    const S = [];
    for (let t = 0; t < q; t++) {
      const Zp = F.add(F.add(F.mul(a, F.mul(t, t)), F.mul(b, t)), c);
      S.push(F.div(t, Zp) * q + F.div(F.mul(t, t), Zp));
    }
    S.push(0 * q + F.div(1, a)); // image of (1,0,0)
    const r = check('external', S);
    r.expected = { size: q + 1, cap: true, u: 0, D: q + 1, complete: true };
    r.line = [a, b, c];
  }
  // (c) secant chart: Z' = Y, X' = X, Y' = Z: affine image of (t^2,t,1) is (t, 1/t), t != 0
  {
    const S = [];
    for (let t = 1; t < q; t++) S.push(F.div(1, t) * q + t);
    const r = check('secant(hyperbola)', S);
    r.expected = q >= 5
      ? { size: q - 1, cap: true, u: 2, D: q - 1, complete: q >= 7 }
      : { size: q - 1, cap: true, u: 3, D: 1, complete: false };
  }
  return out;
}

// ---------- exhaustive AG(2,3) ----------
function exh3() {
  const F = makeField(3), AG = makeAG(F), q = 3;
  const perSize = {}; const size3 = [];
  for (let m = 0; m < 512; m++) {
    const S = new Set(); for (let i = 0; i < 9; i++) if (m & (1 << i)) S.add(i);
    if (!AG.isCap(S)) continue;
    const k = S.size;
    if (!perSize[k]) perSize[k] = { caps: 0, complete: 0, uHist: {} };
    perSize[k].caps++;
    const u = AG.uOf(S); perSize[k].uHist[u] = (perSize[k].uHist[u] || 0) + 1;
    const comp = AG.isComplete(S);
    if (comp) perSize[k].complete++;
    if (k === q) size3.push({ u, complete: comp });
  }
  const joint = {}; for (const r of size3) { const key = r.u + ',' + (r.complete ? 1 : 0); joint[key] = (joint[key] || 0) + 1; }
  return { q, perSize, size3Count: size3.length, joint };
}

// ---------- exhaustive AG(2,5) + PG(2,5) Segre checks ----------
function exh5() {
  const F = makeField(5), AG = makeAG(F), PG = makePG(F), q = 5;
  const idx = Array.from({ length: 25 }, (_, i) => i);
  let caps = 0; const joint = {}; const witnesses = [];
  const combos = (arr, k, cb) => { const rec = (start, cur) => { if (cur.length === k) { cb(cur.slice()); return; } for (let i = start; i <= arr.length - (k - cur.length); i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); } }; rec(0, []); };
  combos(idx, 5, (c) => {
    const S = new Set(c);
    if (!AG.isCap(S)) return;
    caps++;
    const u = AG.uOf(S), comp = AG.isComplete(S);
    const key = u + ',' + (comp ? 1 : 0); joint[key] = (joint[key] || 0) + 1;
    if (witnesses.length < 40) witnesses.push({ pts: c, u, complete: comp });
  });
  const cen = conicCensus(F, PG);
  const conicMasks = cen.conics.map((c) => c.mask);
  const N = PG.N;
  let sixArcs = 0, sixArcsConic = 0, fiveArcs = 0, fiveArcsInConic = 0;
  const ids = Array.from({ length: N }, (_, i) => i);
  const isArc = (c) => {
    const S = new Set(c);
    for (let i = 0; i < c.length; i++) for (let j = i + 1; j < c.length; j++) {
      let n = 0; for (const w of PG.lineOf(c[i], c[j])) { if (S.has(w)) n++; if (n >= 3) return false; }
    }
    return true;
  };
  combos(ids, 6, (c) => {
    if (!isArc(c)) return;
    sixArcs++;
    let m = 0n; for (const id of c) m |= 1n << BigInt(id);
    if (conicMasks.some((cm) => (cm & m) === m)) sixArcsConic++;
  });
  combos(ids, 5, (c) => {
    if (!isArc(c)) return;
    fiveArcs++;
    let m = 0n; for (const id of c) m |= 1n << BigInt(id);
    if (conicMasks.some((cm) => (cm & m) === m)) fiveArcsInConic++;
  });
  return {
    q, size5Caps: caps, joint, witnesses,
    pgConics: { nConics: cen.nConics, perT: cen.perT, identities: cen.identities },
    sixArcs, sixArcsConic, fiveArcs, fiveArcsInConic,
  };
}

// ---------- exhaustive DFS over AG(2,7) size-7 caps ----------
function dfs7() {
  const F = makeField(7), AG = makeAG(F), PG = makePG(F), q = 7;
  const nPts = q * q;
  const lineMask = [];
  for (let u = 0; u < nPts; u++) {
    lineMask.push(new Array(nPts).fill(0n));
    for (let v = 0; v < nPts; v++) {
      if (u === v) continue;
      let m = 0n; for (const w of PG.lineOf(u, v)) if (w < nPts) m |= 1n << BigInt(w);
      lineMask[u][v] = m;
    }
  }
  const cen = conicCensus(F, PG);
  const conics = cen.conics;
  const joint = {}; let total = 0, inConic = 0, completeCount = 0;
  const capsList = [];
  const S = [];
  function record() {
    total++;
    const set = new Set(S);
    const u = AG.uOf(set); const comp = AG.isComplete(set);
    const key = u + ',' + (comp ? 1 : 0); joint[key] = (joint[key] || 0) + 1;
    let m = 0n; for (const id of S) m |= 1n << BigInt(id);
    let found = -1;
    for (let i = 0; i < conics.length; i++) if ((conics[i].mask & m) === m) { found = i; break; }
    if (found >= 0) inConic++;
    if (comp) completeCount++;
    capsList.push([...S].sort((a, b) => a - b));
  }
  function dfs(last, blocked, depth) {
    if (depth === q) { record(); return; }
    for (let w = last + 1; w < nPts; w++) {
      const bit = 1n << BigInt(w);
      if (blocked & bit) continue;
      let nb = blocked;
      for (const p of S) nb |= lineMask[p][w];
      S.push(w);
      dfs(w, nb, depth + 1);
      S.pop();
    }
  }
  for (let w0 = 0; w0 <= nPts - q; w0++) { S.push(w0); dfs(w0, 1n << BigInt(w0), 1); S.pop(); }
  return {
    q, totalSize7Caps: total, joint, inConic, completeCount,
    predictedFromConicCensus: { caps: (q + 1) * cen.perT[0] + cen.perT[1], complete: cen.perT[1] },
    pgConics: { nConics: cen.nConics, perT: cen.perT, identities: cen.identities },
    caps: capsList,
  };
}

// ---------- MCMC sampling on size-q caps ----------
function sample(q, nSwaps, seed, initMode) {
  const F = makeField(q), AG = makeAG(F);
  const rnd = mulberry32(seed);
  const nPts = q * q;
  const init = new Set();
  if (!initMode || initMode === 'parabola') { for (let t = 0; t < q; t++) init.add(F.mul(t, t) * q + t); }
  else { // extminus: external conic section minus one point (expected u=0, incomplete)
    let found = null;
    const two = F.add(1, 1), four = F.add(two, two);
    for (let a = 1; a < q && !found; a++) for (let b = 0; b < q && !found; b++) for (let c = 1; c < q; c++) {
      const disc = F.sub(F.mul(b, b), F.mul(four, F.mul(a, c)));
      if (disc !== 0 && !F.isSquare(disc)) { found = [a, b, c]; break; }
    }
    const [a, b, c] = found;
    for (let t = 0; t < q; t++) {
      const Zp = F.add(F.add(F.mul(a, F.mul(t, t)), F.mul(b, t)), c);
      init.add(F.div(t, Zp) * q + F.div(F.mul(t, t), Zp));
    }
    init.add(0 * q + F.div(1, a));
    init.delete([...init][0]);
    if (!AG.isCap(init) || init.size !== q) throw new Error('bad extminus init ' + init.size);
  }
  const arr = [...init];
  const collides = (pt) => {
    for (let i = 0; i < arr.length; i++) for (let j = i + 1; j < arr.length; j++) {
      const A = arr[i], B = arr[j];
      const x1 = A % q, y1 = (A / q) | 0, x2 = B % q, y2 = (B / q) | 0, x3 = pt % q, y3 = (pt / q) | 0;
      if (F.mul(F.sub(x2, x1), F.sub(y3, y1)) === F.mul(F.sub(y2, y1), F.sub(x3, x1))) return true;
    }
    return false;
  };
  let maxU = 0, violations = 0, accepted = 0;
  const hist = {}; const samples = [];
  for (let it = 0; it < nSwaps; it++) {
    const k = 1 + ((rnd() * 3) | 0);
    const rem = [];
    for (let s = 0; s < k; s++) rem.push(arr.splice((rnd() * arr.length) | 0, 1)[0]);
    let added = 0;
    for (let tries = 0; tries < 6 * q && added < k; tries++) {
      const pt = (rnd() * nPts) | 0;
      if (arr.includes(pt)) continue; // re-adding a removed point is allowed
      if (!collides(pt)) { arr.push(pt); added++; }
    }
    if (added < k) { arr.length = arr.length - added; for (const p of rem) arr.push(p); }
    else accepted++;
    if (it % 50 === 0) {
      const set = new Set(arr);
      if (!AG.isCap(set)) throw new Error('MCMC broke cap at it=' + it);
      const u = AG.uOf(set);
      if (u > maxU) maxU = u;
      if (u > 1) violations++;
      const comp = AG.isComplete(set);
      const key = u + ',' + (comp ? 1 : 0); hist[key] = (hist[key] || 0) + 1;
      if (samples.length < 30) samples.push({ pts: [...arr].sort((a, b) => a - b), u, complete: comp });
    }
  }
  return { q, seed, initMode: initMode || 'parabola', nIters: nSwaps, accepted, maxU, violations, hist, samples };
}

// ---------- conic census mode ----------
function conicsMode(q) {
  const F = makeField(q), PG = makePG(F);
  const cen = conicCensus(F, PG);
  return { q, nFormNonzero: cen.nFormNonzero, nFormQ1: cen.nFormQ1, nConics: cen.nConics, perT: cen.perT, identities: cen.identities };
}

// ---------- driver ----------
function writeText(name, text) {
  const dir = path.join(__dirname, '..', 'out');
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, name), text);
  console.log('wrote out/' + name);
}

function writeOut(name, obj) {
  const dir = path.join(__dirname, '..', 'out');
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, name), JSON.stringify(obj, null, 1) + '\n');
  console.log('wrote out/' + name);
}

function main() {
  const mode = process.argv[2];
  const args = process.argv.slice(3);
  if (mode === 'exh3') { writeOut('exh3.json', exh3()); }
  else if (mode === 'exh5') { writeOut('exh5.json', exh5()); }
  else if (mode === 'dfs7') { const r = dfs7(); writeOut('dfs7.json', r); writeText('dfs7_caps.txt', r.caps.map((c) => c.join(' ')).join('\n') + '\n'); }
  else if (mode === 'conics') { const q = +args[0]; const r = conicsMode(q); writeOut('conics_q' + q + '.json', r); console.log(JSON.stringify(r)); }
  else if (mode === 'sections') {
    const q = +args[0]; const F = makeField(q), PG = makePG(F);
    const r = { q, sections: sectionWitnesses(F, PG) };
    writeOut('sections_q' + q + '.json', r);
    for (const s of r.sections) console.log(q, s.name, JSON.stringify({ size: s.size, cap: s.isCap, u: s.u, D: s.D, complete: s.complete }));
  }
  else if (mode === 'sample') { const q = +args[0], n = +args[1], seed = +args[2], im = args[3]; const r = sample(q, n, seed, im); const tag = (im ? '_' + im : ''); writeOut('sample_q' + q + '_s' + seed + tag + '.json', r); console.log(JSON.stringify({ maxU: r.maxU, violations: r.violations, accepted: r.accepted, hist: r.hist })); }
  else if (mode === 'all') {
    writeOut('exh3.json', exh3());
    writeOut('exh5.json', exh5());
    const d7 = dfs7();
    writeOut('dfs7.json', { ...d7, caps: undefined });
    writeText('dfs7_caps.txt', d7.caps.map((c) => c.join(' ')).join('\n') + '\n');
    for (const q of [3, 5, 7, 9, 11, 13, 25]) { const F = makeField(q), PG = makePG(F); writeOut('sections_q' + q + '.json', { q, sections: sectionWitnesses(F, PG) }); }
    for (const q of [3, 5, 7]) writeOut('conics_q' + q + '.json', conicsMode(q));
    writeOut('sample_q11_s2.json', sample(11, 30000, 2));
    writeOut('sample_q11_s5_extminus.json', sample(11, 30000, 5, 'extminus'));
    writeOut('sample_q13_s3.json', sample(13, 30000, 3));
    writeOut('sample_q13_s7_extminus.json', sample(13, 30000, 7, 'extminus'));
  }
  else throw new Error('unknown mode ' + mode);
}

if (require.main === module) main();
module.exports = { makeField, makePG, makeAG, conicCensus, sectionWitnesses, exh3, exh5, dfs7, sample, FIELD_TABLE };
