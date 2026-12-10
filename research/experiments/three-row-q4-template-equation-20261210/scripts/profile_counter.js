// profile_counter.js
// Structural per-union counter for the 3xm q=4 row-full model.
// Computes EXACT comp splits for union profiles (2,2,2) and the (1,2,2)
// family WITHOUT the O(N^2) pair scan of verify_q4_delta3_fast.js.
//
// Facts used (published atom enumeration, K2057/K2066/K2068 kits):
//   - atoms are 220 = chord-aligned 2+2 (concyclic iff chord sums equal,
//     because the rows are parallel) and 211 = det4=0 with 2+1+1
//     (unique 2-point row).
//   - a triple {A,B,C} of distinct atoms with union U has every atom a
//     subset of U; conversely 3 distinct valid atoms with union exactly U
//     form one triple with profile = per-row counts of U.
//   - comp0 (three 211s), comp1 (one 220 + two 211s), comp2 (two 220s +
//     one 211) triples all contain >= 1 211 atom, so enumerating unions U
//     containing >= 1 valid 211 atom is COMPLETE for comp0/1/2 of every
//     profile, and for the whole (1,2,2) family (whose comp2/comp3 are
//     structurally 0: only one 220 candidate fits in a (1,2,2) union).
//   - (2,2,2) comp3 (three 220s) is NOT complete here: unions without any
//     valid 211 are never visited. Reported as c3p (partial, <= true).
//
// Enumeration: for each valid 211 atom a (2-point row R, pair p<q,
// single x in row S, single y in row T, S<T the other rows), the unions
// containing a are:
//   (2,2,2): U = a + one more point in S + one more point in T  [(m-1)^2]
//   (1,2,2) family: U = a + one more point in T (1-point row S) or
//                   U = a + one more point in S (1-point row T)  [2(m-1)]
// Each U is processed once: only when the discovering atom is the
// minimum-key valid 211 atom inside U (canonical representative).
//
// Per U: derive all candidate atoms (<=3 220s by chord-sum equality,
// <=12 211s by hash lookup into the precomputed valid-211 set), then
// count 3-subsets with union exactly U, grouped by #220s (comp).
//
// Validation: VAL=1 compares against published perProfile data
// (valdata.json, m=4..30, from the K2066/K2068 kit outputs).
// Identity checks (all m): comp2 = 36*C(m) with the template
// decomposition C(m) = 2*sum_{k in K, k<=m-1}(m-k), K = {3,9,15,19,21,24,
// 33,35,37}; comp0 = 196C+2(m-2); comp1 = 162C+f'(m); f'(m) = 58m-858
// (m>=26); T(1,2,2) = 250(m-14) with split 100/150 (m>=24);
// T(2,1,2) = 240m-3640 with split 96m-1456 / 144m-2184 (m>=24);
// (2,2,1) == (1,2,2) (mirror symmetry).
//
// Usage:
//   MMIN=4 MMAX=30 VAL=1 node profile_counter.js    # validation vs published
//   MMIN=31 MMAX=60 node profile_counter.js         # extension
//   MMIN=34 MMAX=34 DUMP=1 node profile_counter.js # per-class dump
'use strict';
const fs = require('fs');

const K = [3, 9, 15, 19, 21, 24, 33, 35, 37];
const Cof = (m) => 2 * K.filter((k) => k <= m - 1).reduce((s, k) => s + (m - k), 0);

function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}

const OTHERS = [[1, 2], [0, 2], [0, 1]];
function key211(m, r, p, q, x, y) {
  return r * m * m * m * m + p * m * m * m + q * m * m + x * m + y;
}

function enumerate211(m) {
  const atoms = [];
  for (let R = 0; R < 3; R++) {
    const S = OTHERS[R][0], T = OTHERS[R][1];
    for (let p = 0; p < m; p++) for (let q = p + 1; q < m; q++) {
      for (let x = 0; x < m; x++) for (let y = 0; y < m; y++) {
        if (det4zero([[p, R], [q, R], [x, S], [y, T]])) {
          atoms.push({ R, p, q, S, T, x, y, key: key211(m, R, p, q, x, y) });
        }
      }
    }
  }
  return atoms;
}

// ---- per-m counting (module-scope scratch buffers, single-threaded) ----
let M = 0, VSET = null, PROFILES = null, CLASSMAP = null;
const uPts = new Int32Array(6);      // packed r*4096+col
const aMask = new Int32Array(16);
const aW = new Uint8Array(16);
const vKey = new Float64Array(12);

function processU(rows, dk) {
  // rows: [c0[], c1[], c2[]] sorted cols per row; dk: discoverer key
  let nU = 0;
  for (let r = 0; r < 3; r++) { const rr = rows[r]; for (let i = 0; i < rr.length; i++) uPts[nU++] = r * 4096 + rr[i]; }
  // valid 211s inside U
  let nv = 0;
  let mn = Infinity;
  for (let r = 0; r < 3; r++) {
    const rr = rows[r];
    if (rr.length !== 2) continue;
    const s = OTHERS[r][0], t = OTHERS[r][1];
    const rs = rows[s], rt = rows[t];
    for (let ii = 0; ii < rs.length; ii++) {
      const xs = rs[ii];
      for (let jj = 0; jj < rt.length; jj++) {
        const yt = rt[jj];
        const key = key211(M, r, rr[0], rr[1], xs, yt);
        if (VSET.has(key)) {
          // mask
          let mask = 0;
          const p0 = r * 4096 + rr[0], p1 = r * 4096 + rr[1], p2 = s * 4096 + xs, p3 = t * 4096 + yt;
          for (let i = 0; i < nU; i++) {
            const v = uPts[i];
            if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i);
          }
          if (nv < 12) { vKey[nv] = key; aMask[nv] = mask; aW[nv] = 0; nv++; }
          if (key < mn) mn = key;
        }
      }
    }
  }
  if (mn !== dk) return; // not canonical: a smaller-key valid 211 lives in U
  // valid 220s inside U
  let na = nv;
  for (let r = 0; r < 3; r++) for (let s = r + 1; s < 3; s++) {
    const rr = rows[r], rs = rows[s];
    if (rr.length === 2 && rs.length === 2 && rr[0] + rr[1] === rs[0] + rs[1]) {
      let mask = 0;
      const p0 = r * 4096 + rr[0], p1 = r * 4096 + rr[1], p2 = s * 4096 + rs[0], p3 = s * 4096 + rs[1];
      for (let i = 0; i < nU; i++) {
        const v = uPts[i];
        if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i);
      }
      if (na < 16) { aMask[na] = mask; aW[na] = 1; na++; }
    }
  }
  if (na < 3) return;
  const full = (1 << nU) - 1;
  const comps = [0, 0, 0, 0];
  let any = false;
  for (let i = 0; i < na; i++) for (let j = i + 1; j < na; j++) {
    const mij = aMask[i] | aMask[j];
    for (let k = j + 1; k < na; k++) {
      if ((mij | aMask[k]) === full) { comps[aW[i] + aW[j] + aW[k]]++; any = true; }
    }
  }
  if (!any) return;
  const pk = rows[0].length + ',' + rows[1].length + ',' + rows[2].length;
  const cell = PROFILES[pk] || (PROFILES[pk] = [0, 0, 0, 0]);
  for (let c = 0; c < 4; c++) cell[c] += comps[c];
  if (CLASSMAP) {
    let mnC = Infinity, mxC = -Infinity;
    for (let r = 0; r < 3; r++) for (const c of rows[r]) { if (c < mnC) mnC = c; if (c > mxC) mxC = c; }
    const nk = rows[0].map(c => c - mnC).join(',') + '|' + rows[1].map(c => c - mnC).join(',') + '|' + rows[2].map(c => c - mnC).join(',');
    let e = CLASSMAP.get(nk);
    if (!e) { e = { span: mxC - mnC, n: 0, c: [0, 0, 0, 0] }; CLASSMAP.set(nk, e); }
    e.n++;
    for (let c = 0; c < 4; c++) e.c[c] += comps[c];
  }
}

function countM(m, atoms, validSet, dump) {
  M = m; VSET = validSet; PROFILES = {}; CLASSMAP = dump ? new Map() : null;
  const rows = [[], [], []];
  for (const a of atoms) {
    const R = a.R, p = a.p, q = a.q, S = a.S, T = a.T, x = a.x, y = a.y, key = a.key;
    rows[R] = [p, q];
    // (2,2,2) completions: one more point in S and in T
    for (let s2 = 0; s2 < m; s2++) {
      if (s2 === x) continue;
      rows[S] = x < s2 ? [x, s2] : [s2, x];
      for (let t2 = 0; t2 < m; t2++) {
        if (t2 === y) continue;
        rows[T] = y < t2 ? [y, t2] : [t2, y];
        processU(rows, key);
      }
    }
    // (1,2,2) family: 1-point row = S
    rows[S] = [x];
    for (let t2 = 0; t2 < m; t2++) {
      if (t2 === y) continue;
      rows[T] = y < t2 ? [y, t2] : [t2, y];
      processU(rows, key);
    }
    // (1,2,2) family: 1-point row = T
    rows[T] = [y];
    for (let s2 = 0; s2 < m; s2++) {
      if (s2 === x) continue;
      rows[S] = x < s2 ? [x, s2] : [s2, x];
      processU(rows, key);
    }
  }
  return { profiles: PROFILES, classMap: CLASSMAP };
}

function checkIdentities(m, P) {
  const g = (k) => P[k] || [0, 0, 0, 0];
  const c222 = g('2,2,2');
  const res = { m };
  const c2 = c222[2];
  res.comp2_tpl = c2 === 36 * Cof(m);
  if (!res.comp2_tpl) {
    const D = c2 - 72 * K.filter(k => k <= m - 1).reduce((s, k) => s + (m - k), 0);
    res.comp2_deficit = D;
    if (D > 0 && D % 72 === 0) { const ks = m - D / 72; if (ks >= 1 && !K.includes(ks)) res.suggested_new_k = ks; }
  }
  if (c2 % 36 === 0) {
    const C = c2 / 36;
    res.C = C;
    res.comp0_law = c222[0] === 196 * C + 2 * (m - 2);
    const fp = c222[1] - 162 * C;
    res.fp = fp;
    res.fp_law = fp === 58 * m - 858;
  } else { res.C = null; }
  for (const key of ['1,2,2', '2,1,2', '2,2,1']) {
    const v = g(key);
    res[key] = { t: v[0] + v[1] + v[2] + v[3], c0: v[0], c1: v[1] };
  }
  res.mirror = JSON.stringify(g('1,2,2')) === JSON.stringify(g('2,2,1'));
  if (m >= 24) {
    const v = g('1,2,2'), w = g('2,1,2');
    res.T122_law = v[0] + v[1] === 250 * (m - 14) && v[0] === 100 * (m - 14) && v[1] === 150 * (m - 14) && v[2] === 0 && v[3] === 0;
    res.T212_law = w[0] + w[1] === 240 * m - 3640 && w[0] === 96 * m - 1456 && w[1] === 144 * m - 2184 && w[2] === 0 && w[3] === 0;
  }
  return res;
}

function main() {
  const MMIN = parseInt(process.env.MMIN || '4', 10);
  const MMAX = parseInt(process.env.MMAX || '30', 10);
  const VAL = process.env.VAL === '1';
  const DUMP = process.env.DUMP === '1';
  let valdata = null;
  if (VAL) valdata = JSON.parse(fs.readFileSync(__dirname + '/valdata.json', 'utf8'));
  const valByM = new Map((valdata || []).map(r => [r.m, r.P]));
  let allOK = true;
  for (let m = MMIN; m <= MMAX; m++) {
    const t0 = Date.now();
    const atoms = enumerate211(m);
    const validSet = new Set(atoms.map(a => a.key));
    const { profiles, classMap } = countM(m, atoms, validSet, DUMP);
    const elapsed = Date.now() - t0;
    let val = null;
    if (VAL && valByM.has(m)) {
      const pub = valByM.get(m);
      val = { ok: true, bad: [] };
      const g = (k) => profiles[k] || [0, 0, 0, 0];
      for (const key of ['1,2,2', '2,1,2', '2,2,1']) {
        const p = pub[key], mine = g(key);
        if (BigInt(mine[0]) !== BigInt(p.comp[0])) { val.ok = false; val.bad.push(key + ' c0 ' + mine[0] + ' vs pub ' + p.comp[0]); }
        if (BigInt(mine[1]) !== BigInt(p.comp[1])) { val.ok = false; val.bad.push(key + ' c1 ' + mine[1] + ' vs pub ' + p.comp[1]); }
        if (mine[2] !== 0 || mine[3] !== 0) { val.ok = false; val.bad.push(key + ' c2p/c3p nonzero'); }
        if (BigInt(mine[0] + mine[1]) !== BigInt(p.t)) { val.ok = false; val.bad.push(key + ' t ' + (mine[0] + mine[1]) + ' vs pub ' + p.t); }
      }
      const p22 = pub['2,2,2'], mine22 = g('2,2,2');
      for (let c = 0; c < 3; c++) {
        if (BigInt(mine22[c]) !== BigInt(p22.comp[c])) { val.ok = false; val.bad.push('2,2,2 c' + c + ' ' + mine22[c] + ' vs pub ' + p22.comp[c]); }
      }
      if (BigInt(mine22[3]) > BigInt(p22.comp[3])) { val.ok = false; val.bad.push('2,2,2 c3p ' + mine22[3] + ' > pub comp3 ' + p22.comp[3]); }
      if (!val.ok) allOK = false;
    }
    const id = checkIdentities(m, profiles);
    const rec = { m, n211: atoms.length, elapsed_ms: elapsed, profiles, identities: id, val };
    console.log(JSON.stringify(rec));
    if (DUMP && classMap) {
      const arr = Array.from(classMap.entries()).map(([k, v]) => ({ cls: k, span: v.span, n: v.n, c: v.c }));
      arr.sort((a, b) => b.n - a.n || (a.cls < b.cls ? -1 : 1));
      fs.writeFileSync(__dirname + '/output/classes_' + m + '.json', JSON.stringify(arr, null, 1));
      console.log('DUMP classes_' + m + '.json entries=' + arr.length);
    }
  }
  console.log('VALIDATION ' + (VAL ? (allOK ? 'ALL PASS' : 'FAIL (see per-m val.bad)') : 'not requested'));
}
main();
