#!/usr/bin/env node
// indep_kill_check.js — INDEPENDENT third-party engine for the K2199 locus kill kit.
// No code shared with kill_forced.js: quad generation uses an exact integer
// 4x4 determinant (Bareiss) written here; locus/profile derived by DP brute force
// over column profiles; trigger mechanism uses per-point "last-added-point" quad
// lists bucketed by max other column, checked against a placed-flag array.
// Usage: node indep_kill_check.js a b [T] -> verdict JSON on stdout
'use strict';

function det4rows(r0, r1, r2, r3) {
  // exact integer det of 4x4 via Bareiss
  const M = [r0.slice(), r1.slice(), r2.slice(), r3.slice()];
  let sign = 1, prev = 1;
  for (let i = 0; i < 4; i++) {
    if (M[i][i] === 0) {
      let sw = -1;
      for (let r = i + 1; r < 4; r++) if (M[r][i] !== 0) { sw = r; break; }
      if (sw < 0) return 0;
      const t = M[i]; M[i] = M[sw]; M[sw] = t; sign = -sign;
    }
    for (let r = i + 1; r < 4; r++) {
      for (let c = i + 1; c < 4; c++) {
        M[r][c] = (M[r][c] * M[i][i] - M[r][i] * M[i][c]) / prev;
      }
    }
    prev = M[i][i];
  }
  return sign * M[3][3];
}

function forbiddenQuad(a, b, i0, i1, i2, i3) {
  const pt = (i) => [Math.floor(i / b), i % b];
  const p = [pt(i0), pt(i1), pt(i2), pt(i3)];
  const rows = p.map(([x, y]) => [x * x + y * y, x, y, 1]);
  return det4rows(rows[0], rows[1], rows[2], rows[3]) === 0;
}

// DP brute force: min over profiles k_i in {0..3} of sum C(k,2), and min-achiever count
function minSigmaC(a, T) {
  let dp = new Map([[0, [0, 1]]]); // sum -> [minSigmaC, count]
  for (let c = 0; c < a; c++) {
    const nd = new Map();
    for (const [s, [v, cnt]] of dp) {
      for (let k = 0; k <= 3; k++) {
        const ns = s + k, nv = v + (k * (k - 1)) / 2;
        const e = nd.get(ns);
        if (!e || nv < e[0]) nd.set(ns, [nv, cnt]);
        else if (nv === e[0]) nd.set(ns, [nv, e[1] + cnt]);
      }
    }
    dp = nd;
  }
  return dp.get(T) || null;
}

function indepKill(a, b, Targ) {
  const S = 2 * b - 3;
  // locus by brute force: all T with minSigmaC(T) == S
  const locus = [];
  for (let T = a; T <= 3 * a; T++) {
    const r = minSigmaC(a, T);
    if (r && r[0] === S) locus.push(T);
  }
  const T = Targ !== undefined ? Targ : locus[0];
  if (!locus.includes(T)) throw new Error(`T=${T} not in brute-force locus ${JSON.stringify(locus)}`);
  const [minv, minCount] = minSigmaC(a, T);
  if (minv !== S) throw new Error(`minSigmaC(${T})=${minv} != S=${S}`);
  // profile: t3/t2/t1 via E
  const E = T - a;
  const t3 = Math.max(0, E - a), t2 = E - 2 * t3, t1 = a - t2 - t3;
  if (3 * t3 + t2 !== S) throw new Error('partition size mismatch');
  // points
  const n = a * b;
  // forbidden quads via own determinant
  let quadsTotal = 0;
  const trig = Array.from({ length: n }, () => []); // per point p: {maxOtherCol, others[3]}
  for (let i0 = 0; i0 < n; i0++) for (let i1 = i0 + 1; i1 < n; i1++)
    for (let i2 = i1 + 1; i2 < n; i2++) for (let i3 = i2 + 1; i3 < n; i3++) {
      if (!forbiddenQuad(a, b, i0, i1, i2, i3)) continue;
      quadsTotal++;
      // last point in column-major index order = i3; others i0,i1,i2 all have smaller
      // indices, and additions happen in globally increasing index order.
      const cols = [i0, i1, i2].map((i) => Math.floor(i / b));
      trig[i3].push({ maxOtherCol: Math.max(...cols), o: [i0, i1, i2] });
    }
  // bucket by maxOtherCol, CUMULATIVE: trigB[p][x] = all quads with p as last
  // point whose other 3 points lie in columns <= x.
  const trigB = Array.from({ length: n }, (_, p) => {
    const byCol = [];
    for (let x = 0; x <= Math.floor(p / b); x++) byCol.push([]);
    for (const e of trig[p]) byCol[e.maxOtherCol].push(e.o);
    const cum = [];
    let acc = [];
    for (let x = 0; x < byCol.length; x++) { acc = acc.concat(byCol[x]); cum.push(acc); }
    return cum;
  });
  // candidates per column
  const colOf = (i) => Math.floor(i / b);
  function combos(x, k) {
    const out = [];
    const base = x * b;
    const rec = (start, cur) => {
      if (cur.length === k) { out.push(cur.slice()); return; }
      for (let y = start; y < b; y++) { cur.push(base + y); rec(y + 1, cur); cur.pop(); }
    };
    rec(0, []);
    return out;
  }
  const sumMask = (pts) => {
    let m = 0;
    for (let u = 0; u < pts.length; u++) for (let v = u + 1; v < pts.length; v++) {
      const s = (pts[u] % b) + (pts[v] % b);
      if (s > S) return -1;
      const bit = 1 << (s - 1);
      if (m & bit) return -1; // repeated sum within column: impossible for distinct ys? keep guard
      m |= bit;
    }
    return m;
  };
  const placed = new Uint8Array(n);
  let placedCount = 0;
  const cur = [];
  let nodes = 0, realizations = 0, witness = null;
  function okPoint(x, p) {
    const list = trigB[p][x];
    for (let t = 0; t < list.length; t++) {
      const o = list[t];
      if (placed[o[0]] && placed[o[1]] && placed[o[2]]) return false;
    }
    return true;
  }
  function popc(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
  function dfs(x, r3, r2, r1, used) {
    if (witness !== null) return;
    if (x === a) { realizations++; witness = cur.slice(); return; }
    nodes++;
    if (popc(used) + 3 * r3 + r2 > S) return;
    const tryCand = (pts) => {
      const sm = sumMask(pts);
      if (sm < 0 || (sm & used)) return;
      // place points one at a time, checking each point BEFORE placing it, so a
      // quad with several points in this column fires at its max-index point.
      let placedHere = 0;
      for (; placedHere < pts.length; placedHere++) {
        if (!okPoint(x, pts[placedHere])) break;
        placed[pts[placedHere]] = 1; placedCount++; cur.push(pts[placedHere]);
      }
      if (placedHere === pts.length) {
        dfs(x + 1, r3 - (pts.length === 3 ? 1 : 0), r2 - (pts.length === 2 ? 1 : 0),
            r1 - (pts.length === 1 ? 1 : 0), used | sm);
      }
      for (let u = 0; u < placedHere; u++) { placed[pts[u]] = 0; placedCount--; cur.pop(); }
    };
    if (r3 > 0) for (const c of combos(x, 3)) { tryCand(c); if (witness !== null) return; }
    if (r2 > 0) for (const c of combos(x, 2)) { tryCand(c); if (witness !== null) return; }
    if (r1 > 0) for (const c of combos(x, 1)) { tryCand(c); if (witness !== null) return; }
  }
  const t0 = Date.now();
  dfs(0, t3, t2, t1, 0);
  const ms = Date.now() - t0;
  // verify own witness with own determinant
  let witnessVerified = null;
  if (witness) {
    witnessVerified = true;
    for (let u = 0; u < witness.length && witnessVerified; u++)
      for (let v = u + 1; v < witness.length && witnessVerified; v++)
        for (let w = v + 1; w < witness.length && witnessVerified; w++)
          for (let z = w + 1; z < witness.length && witnessVerified; z++)
            if (forbiddenQuad(a, b, witness[u], witness[v], witness[w], witness[z]))
              witnessVerified = false;
  }
  return {
    engine: 'indep_kill_check', a, b, T, S, locusBrute: locus,
    profile: { t3, t2, t1 }, minSigmaC: minv, minProfileAchievers: minCount,
    status: witness !== null ? 'SAT' : 'UNSAT', realizations, nodes,
    quadsTotalOwn: quadsTotal, witness, witnessVerified, ms,
  };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const T = process.argv[4] !== undefined ? +process.argv[4] : undefined;
  const res = indepKill(a, b, T);
  console.log(JSON.stringify(res, null, 1));
}
module.exports = { indepKill };
