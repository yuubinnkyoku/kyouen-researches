#!/usr/bin/env node
// w75: S3-subgroup conjugacy-class accounting of S3-regular 6-subset orbits,
// prime-power extension of w74/K1547 (formula per class:
//   total S3-regular G-orbits = sum_c |class_c| * nExact(rep_c) / (|G|/6)
// where nExact(rep) = #size-6 H-orbits with |Stab_G| == 6).

const fs = require('fs');
let src = fs.readFileSync(__dirname + '/w74.js', 'utf8');
const cut = src.indexOf('// ---------- census');
eval(src.slice(0, cut).replace(/const fs = require\('fs'\);/,'').replace(/'use strict';/,''));

function analyze(p, n) {
  const F = buildGF(p, n);
  const G = buildGroup(F);
  const NP = G.NP;
  const els = G.els, orders = G.orders;
  const N = els.length;
  const compose = (a, b) => { const R = new Int32Array(NP); for (let i = 0; i < NP; i++) R[i] = els[b].perm[els[a].perm[i]]; return R; };
  // index of a permutation
  const permIndex = new Map();
  for (let i = 0; i < N; i++) permIndex.set(Array.prototype.join.call(els[i].perm, ','), i);
  const indexOfPerm = P => permIndex.get(Array.prototype.join.call(P, ','));
  const conjugateIdx = (i, g) => { // g * els[i] * g^-1
    const P = els[g].perm;
    // (g σ g^-1)(x): apply g^-1, sigma, g. Precompute g^-1 perm
    return null; // unused
  };
  // inverse perm index
  const invPerm = new Int32Array(N);
  for (let i = 0; i < N; i++) { const P = els[i].perm; let inv = new Int32Array(NP); for (let x = 0; x < NP; x++) inv[P[x]] = x; invPerm[i] = indexOfPerm(inv); }
  const identityIdx = (() => { const I = new Int32Array(NP); for (let x = 0; x < NP; x++) I[x] = x; return indexOfPerm(I); })();
  // find all S3 subgroups: pick order-3 element sigma; tau order 2 with tau sigma tau = sigma^2
  const subKey = list => list.slice().sort((a,b)=>a-b).join(',');
  const subs = new Map(); // key -> sorted element index list
  const sigmas = [];
  let pairCount = 0;
  for (let i = 0; i < N; i++) if (orders[i] === 3) sigmas.push(i);
  for (const s of sigmas) {
    const s2 = // sigma^2
      (() => { const P = els[s].perm; const x2 = new Int32Array(NP); for (let i2 = 0; i2 < NP; i2++) x2[i2] = P[P[i2]]; return indexOfPerm(x2); })();
    for (let t = 0; t < N; t++) {
      if (orders[t] !== 2) continue;
      // check tau sigma tau = sigma^2  (permutation conjugation)
      const Pt = els[t].perm, Ps = els[s].perm;
      let ok = true;
      for (let x = 0; x < NP; x++) {
        // tau sigma tau (x) = Pt[Ps[Pt[x]]]
        if (Pt[Ps[Pt[x]]] !== els[s2].perm[x]) { ok = false; break; }
      }
      if (!ok) continue;
      pairCount++;
      // subgroup <sigma, tau>
      const members = new Set([s, s2, t, identityIdx]);
      // products: sigma*tau, sigma^2*tau
      for (const a of [s, s2]) for (const b of [t]) {
        members.add(indexOfPerm(compose2(els[a].perm, els[b].perm)));
      }
      if (members.size !== 6) continue; // degenerate (tau in <sigma>? no) — should be 6
      const list = [...members];
      const key = subKey(list);
      if (!subs.has(key)) subs.set(key, list);
    }
  }
  console.error("pairs", pairCount, "subs", subs.size);
  // conjugacy classes of subgroups
  const keys = [...subs.keys()];
  const subOf = new Map(subs);
  const assigned = new Map(); // subKey -> classId
  const classes = [];
  for (const k of keys) {
    if (assigned.has(k)) continue;
    const rep = subOf.get(k);
    const cls = [];
    for (let g = 0; g < N; g++) {
      // conjugate subgroup: g H g^-1 = { g h g^-1 }
      const conj = rep.map(h => {
        const Pg = els[g].perm, Ph = els[h].perm, Pgi = els[invPerm[g]].perm;
        // (g h g^-1)(x) = Pg[ Ph[ Pgi[x] ] ]
        const R = new Int32Array(NP);
        for (let x = 0; x < NP; x++) R[x] = Pg[Ph[Pgi[x]]];
        return indexOfPerm(R);
      });
      const kk = subKey(conj);
      if (!assigned.has(kk)) { assigned.set(kk, classes.length); cls.push(kk); }
    }
    classes.push(cls);
  }
  // per-class analysis on representative
  const out = { q: F.q, p: F.p, n: F.n, N, classes: [] };
  let orbitTotal = 0;
  for (let c = 0; c < classes.length; c++) {
    const repKey = classes[c][0];
    const H = subOf.get(repKey);
    const Hset = new Set(H);
    // fp counts of the order-3 elements and involutions (flavor)
    let f3 = -1, f2 = -1;
    for (const h of H) {
      if (orders[h] === 3) { const P = els[h].perm; let cnt = 0; for (let x = 0; x < NP; x++) if (P[x] === x) cnt++; f3 = cnt; }
      if (orders[h] === 2) { const P = els[h].perm; let cnt = 0; for (let x = 0; x < NP; x++) if (P[x] === x) cnt++; f2 = cnt; }
    }
    // size-6 H-orbits on points
    const seen = new Uint8Array(NP); const orbits6 = [];
    for (let x = 0; x < NP; x++) {
      if (seen[x]) continue;
      const o = []; let y = x;
      while (!seen[y]) { seen[y] = 1; o.push(y); y = els[H[0]].perm[y]; let moved = false; for (const h of H) {} }
      // orbit under whole H:
    }
    // redo: orbit under all H elements
    seen.fill(0);
    for (let x = 0; x < NP; x++) {
      if (seen[x]) continue;
      const o = [x]; seen[x] = 1;
      for (let qi = 0; qi < o.length; qi++) {
        for (const h of H) { const y = els[h].perm[o[qi]]; if (!seen[y]) { seen[y] = 1; o.push(y); } }
      }
      if (o.length === 6) orbits6.push(o.slice().sort((a,b)=>a-b));
    }
    // stab of each 6-orbit
    const mask = new Uint8Array(NP);
    let nExact = 0, absorbed = [];
    for (const O of orbits6) {
      for (const s of O) mask[s] = 1;
      let cnt = 0;
      for (let i = 0; i < N; i++) { const P = els[i].perm; let ok = true; for (const s of O) if (!mask[P[s]]) { ok = false; break; } if (ok) cnt++; }
      for (const s of O) mask[s] = 0;
      if (cnt === 6) nExact++; else absorbed.push(cnt);
    }
    const classSize = classes[c].length;
    const contrib = classSize * nExact / (N / 6);
    orbitTotal += contrib;
    out.classes.push({ classSize, f3, f2, nOrbits6: orbits6.length, nExact, absorbedStabs: absorbed, contribution: contrib });
  }
  out.orbitTotal = orbitTotal;
  return out;
}
function compose2(A, B) { const R = new Int32Array(A.length); for (let i = 0; i < A.length; i++) R[i] = B[A[i]]; return R; }

const args = process.argv.slice(2);
const flat = args.flatMap(a => a.split(",")).map(Number);
const specs = flat.length >= 2 ? [] : [[3,2],[2,3],[2,4],[5,2],[3,3],[2,5],[7,2]];
for (let i = 0; i + 1 < flat.length; i += 2) specs.push([flat[i], flat[i+1]]);
for (const [p, n] of specs) {
  const r = analyze(p, n);
  console.log(JSON.stringify(r));
}