#!/usr/bin/env node
'use strict';
//
// dc_block_fullverify.js --- FULL verification census of DC blocks (K1836 spec).
//
// Same DFS enumeration as dc_block_enum2.js (identical pruning and order),
// but EVERY matrix is verified with checkFull (thin + m + CE + missing==[m-3]),
// and every failure is recorded as a full witness (r, s, anti, matrix rows,
// missing list, why). Subjob support: `node dc_block_fullverify.js T R S`
// runs only the (R,S) pair; without R S it runs all pairs (like 'full').
//
// Differences vs dc_block_enum2.js full mode (deliberate, documented):
//  - no exactKeys duplicate census and no dihedral type maps (too expensive
//    at T=13; those were fully done for T<=11 and are orthogonal to CE).
//  - checkFull uses preallocated per-(r,s) buffers (semantics identical).
//  - witnesses recorded with full matrix (cap WITNESS_CAP for storage).
//
// Usage: node dc_block_fullverify.js T [R S]
// Output: JSON on stdout.
//
const T = parseInt(process.argv[2], 10);
const R_ARG = process.argv[3] !== undefined ? parseInt(process.argv[3], 10) : null;
const S_ARG = process.argv[4] !== undefined ? parseInt(process.argv[4], 10) : null;
const WITNESS_CAP = 2000;

// ---------- helpers (identical to dc_block_enum2.js) ----------
function masksOf(S, k) {
  const out = [];
  const rec = (start, left, cur) => {
    if (left === 0) { out.push(cur); return; }
    for (let j = start; j <= S - left; j++) rec(j + 1, left - 1, cur | (1 << j));
  };
  rec(0, k, 0);
  return out;
}
const masksCache = new Map();
function masks(S, k) {
  const key = S * 16 + k;
  let v = masksCache.get(key);
  if (!v) { v = masksOf(S, k); masksCache.set(key, v); }
  return v;
}
function compositions(n, p) {
  const out = [];
  if (p === 0) { if (n === 0) out.push([]); return out; }
  const cur = new Array(p);
  const rec = (i, rem) => {
    if (i === p - 1) { if (rem >= 1 && rem <= 3) { cur[i] = rem; out.push(cur.slice()); } return; }
    const maxv = Math.min(3, rem - (p - 1 - i));
    for (let v = 1; v <= maxv; v++) { cur[i] = v; rec(i + 1, rem - v); }
  };
  rec(0, n);
  return out;
}

// ---------- verification (preallocated buffers; semantics identical) ----------
const m = T + 2;
function makeChecker(r, s) {
  const P = new Int32Array((r + 1) * (s + 1));
  const spec = new Uint8Array(m + 1);
  return function check(M) {
    for (let i = 0; i < r; i++) {
      let c = 0;
      for (let j = 0; j < s; j++) c += M[i * s + j];
      if (c < 1 || c > 3) return { ok: false, why: 'row' };
    }
    for (let j = 0; j < s; j++) {
      let c = 0;
      for (let i = 0; i < r; i++) c += M[i * s + j];
      if (c < 1 || c > 3) return { ok: false, why: 'col' };
    }
    let tot = 0;
    for (let i = 0; i < r; i++) for (let j = 0; j < s; j++) tot += M[i * s + j];
    if (tot !== m) return { ok: false, why: 'm', tot };
    P.fill(0);
    for (let i = 0; i < r; i++)
      for (let j = 0; j < s; j++)
        P[(i + 1) * (s + 1) + (j + 1)] = P[i * (s + 1) + (j + 1)] + P[(i + 1) * (s + 1) + j] - P[i * (s + 1) + j] + M[i * s + j];
    spec.fill(0);
    spec[0] = 1;
    for (let i1 = 0; i1 < r; i1++)
      for (let i2 = i1 + 1; i2 <= r; i2++) {
        const base1 = i1 * (s + 1), base2 = i2 * (s + 1);
        for (let j1 = 0; j1 < s; j1++)
          for (let j2 = j1 + 1; j2 <= s; j2++) {
            const v = P[base2 + j2] - P[base1 + j2] - P[base2 + j1] + P[base1 + j1];
            if (v >= 0 && v <= m) spec[v] = 1;
          }
      }
    if (!spec[m - 1]) return { ok: false, why: 'no-m-1' };
    if (spec[m - 3]) return { ok: false, why: 'has-m-3' };
    const missing = [];
    for (let k = 1; k <= m; k++) if (!spec[k]) missing.push(k);
    if (missing.length !== 1 || missing[0] !== m - 3) return { ok: false, why: 'missing', missing };
    return { ok: true };
  };
}

// ---------- DFS enumeration (identical structure to dc_block_enum2.js) ----------
function run() {
  const t0 = Date.now();
  const res = { T, m, R: R_ARG, S: S_ARG, blocks: 0, matrices: 0, verified: 0,
    failByWhy: {}, witnesses: [], witnessCount: 0, witnessCap: WITNESS_CAP, nodes: 0, ms: 0 };
  const rng = [];
  const lo = Math.max(3, 2 + Math.max(1, Math.ceil((T - 6) / 3)));
  const hi = T - 4;
  const Rlist = R_ARG !== null ? [R_ARG] : (() => { const a = []; for (let R = lo; R <= hi; R++) a.push(R); return a; })();
  if (R_ARG !== null && (R_ARG < lo || R_ARG > hi)) { res.error = 'R out of range'; console.log(JSON.stringify(res)); return; }

  for (const R of Rlist) {
    for (const rc of compositions(T - 6, R - 2)) {
      const rowSums = [3, ...rc, 3];
      const Slist = S_ARG !== null ? [S_ARG] : Rlist;
      for (const S of Slist) {
        if (S < lo || S > hi) continue;
        const cand = rowSums.map(k => masks(S, k));
        const rows = new Array(R);
        const colCnt = new Int32Array(S);
        const r = R + 2, s = S + 2;
        const check = makeChecker(r, s);
        const M = new Uint8Array(r * s);
        let nodes = 0;
        let localIdx = 0;
        const dfs = (i) => {
          nodes++;
          if (i === R) {
            if (colCnt[0] !== 3 || colCnt[S - 1] !== 3) return;
            for (let j = 1; j < S - 1; j++) { const c = colCnt[j]; if (c < 1 || c > 3) return; }
            res.blocks++;
            for (const anti of [0, 1]) {
              localIdx++;
              res.matrices++;
              M.fill(0);
              for (let a = 0; a < R; a++) {
                const mk = rows[a];
                for (let j = 0; j < S; j++) if (mk & (1 << j)) M[(a + 1) * s + (j + 1)] = 1;
              }
              if (anti) { M[s - 1] = 1; M[(r - 1) * s] = 1; } else { M[0] = 1; M[(r - 1) * s + s - 1] = 1; }
              res.verified++;
              const chk = check(M);
              if (!chk.ok) {
                res.failByWhy[chk.why] = (res.failByWhy[chk.why] || 0) + 1;
                res.witnessCount++;
                if (res.witnesses.length < WITNESS_CAP) {
                  const rowsStr = [];
                  for (let i2 = 0; i2 < r; i2++) {
                    let rs2 = '';
                    for (let j2 = 0; j2 < s; j2++) rs2 += M[i2 * s + j2];
                    rowsStr.push(rs2);
                  }
                  res.witnesses.push({ r, s, R, S, anti, localIdx, why: chk.why, missing: chk.missing || null, rows: rowsStr });
                }
              }
            }
            return;
          }
          const remRows = R - 1 - i;
          for (const mk of cand[i]) {
            let ok = true;
            for (let j = 0; j < S; j++) {
              if (mk & (1 << j)) { if (colCnt[j] === 3) { ok = false; break; } }
              else {
                const need = (j === 0 || j === S - 1) ? 3 : 1;
                if (colCnt[j] + remRows < need) { ok = false; break; }
              }
            }
            if (!ok) continue;
            rows[i] = mk;
            for (let j = 0; j < S; j++) if (mk & (1 << j)) colCnt[j]++;
            dfs(i + 1);
            for (let j = 0; j < S; j++) if (mk & (1 << j)) colCnt[j]--;
          }
        };
        dfs(0);
        res.nodes += nodes;
      }
    }
  }
  res.ms = Date.now() - t0;
  res.N = 2 * res.blocks;
  console.log(JSON.stringify(res, null, 1));
}
run();
