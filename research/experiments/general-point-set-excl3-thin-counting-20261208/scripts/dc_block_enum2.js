#!/usr/bin/env node
'use strict';
//
// dc_block_enum2.js --- independent JS reimplementation of the DC-block enumeration
// (K1836 spec), for calibration on T=8..10 and extension to T=11 (full verify),
// T=12 (count + sample verify).
//
// Spec (research/experiments/general-point-set-excl3-thin-20261208/README.md):
//  DC block = R x S 0/1 matrix, R,S in [max(3, 2+max(1,ceil((T-6)/3))), T-4],
//   row sums: row0 = row(R-1) = 3, interior in [1,3]
//   col sums: col0 = col(S-1) = 3, interior in [1,3]
//   total sum = T.
//  Full matrix: (R+2) x (S+2); block at rows 1..R, cols 1..S; plus two corner
//   1s, main diagonal (0,0),(r-1,s-1) or anti-diagonal (0,s-1),(r-1,0).
//  N(m) = 2 * #blocks(T=m-2) (T3 + T2 + corner-recovery bijection).
//  Full-matrix verification: thin (row/col sums in [1,3]), CE
//   ((m-1) in spectrum, (m-3) not), missing == [m-3], m == T+2.
//  Spectrum = all contiguous sub-block sums via 2D prefix sums (0 included).
//
// Usage: node dc_block_enum2.js T MODE   (MODE: full | sample | count)
// Calibration (published, must match exactly):
//   T=8 : blocks 9,     matrices 18,    m=10 by_rs {5,5:2,5,6:4,6,5:4,6,6:8}
//   T=9 : blocks 269,   matrices 538,  m=11 r,s<=6 count 130
//   T=10: blocks 7212, matrices 14424

const T = parseInt(process.argv[2], 10);
const MODE = process.argv[3] || 'full';
const SAMPLE_MOD = 500;

// ---------- helpers ----------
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
function compositions(n, p) { // n into p parts, each in [1,3]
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

// ---------- verification ----------
function checkFull(M, r, s) {
  // thin + CE + missing
  let m = 0;
  for (let i = 0; i < r; i++) {
    let c = 0;
    for (let j = 0; j < s; j++) c += M[i * s + j];
    if (c < 1 || c > 3) return { ok: false, why: 'row' };
    m += c;
  }
  for (let j = 0; j < s; j++) {
    let c = 0;
    for (let i = 0; i < r; i++) c += M[i * s + j];
    if (c < 1 || c > 3) return { ok: false, why: 'col' };
  }
  if (m !== T + 2) return { ok: false, why: 'm', m };
  const P = new Int32Array((r + 1) * (s + 1));
  for (let i = 0; i < r; i++)
    for (let j = 0; j < s; j++)
      P[(i + 1) * (s + 1) + (j + 1)] = P[i * (s + 1) + (j + 1)] + P[(i + 1) * (s + 1) + j] - P[i * (s + 1) + j] + M[i * s + j];
  const spec = new Uint8Array(m + 1);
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
  let missing = [];
  for (let k = 1; k <= m; k++) if (!spec[k]) missing.push(k);
  if (missing.length !== 1 || missing[0] !== m - 3) return { ok: false, why: 'missing', missing };
  return { ok: true, m };
}

// dihedral canonical key (8 elements: id, Fr, Fc, FrFc, T, TFr, TFc, TFrFc).
// NOTE: transpose variants have shape s x r; they are part of the same orbit even
// when r != s, so they must ALWAYS be generated (shape-agnostic serialization).
function canonKey(M, r, s) {
  let best = null;
  const mk = (fn, rr, ss) => {
    const v = new Uint8Array(rr * ss);
    for (let i = 0; i < rr; i++) for (let j = 0; j < ss; j++) v[i * ss + j] = fn(i, j);
    const key = Buffer.from(v).toString('latin1');
    if (best === null || key < best) best = key;
  };
  mk((i, j) => M[i * s + j], r, s);
  mk((i, j) => M[(r - 1 - i) * s + j], r, s);
  mk((i, j) => M[i * s + (s - 1 - j)], r, s);
  mk((i, j) => M[(r - 1 - i) * s + (s - 1 - j)], r, s);
  mk((i, j) => M[j * s + i], s, r);
  mk((i, j) => M[(r - 1 - j) * s + i], s, r);
  mk((i, j) => M[j * s + (s - 1 - i)], s, r);
  mk((i, j) => M[(r - 1 - j) * s + (s - 1 - i)], s, r);
  return best;
}

// ---------- DFS enumeration ----------
function run() {
  const t0 = Date.now();
  const m = T + 2;
  const res = { T, m, MODE, blocks: 0, matrices: 0, verified: 0, verifyFails: 0, distinctExact: 0, dihedralTypes: 0, byRS: {}, byRSmat: {}, verifyFailExamples: [], nodes: 0, ms: 0 };
  const rng = [];
  const lo = Math.max(3, 2 + Math.max(1, Math.ceil((T - 6) / 3)));
  const hi = T - 4;
  for (let R = lo; R <= hi; R++) rng.push(R);
  const exactKeys = MODE === 'full' ? new Set() : null;
  const typeMap = MODE === 'full' ? new Map() : null; // canon key -> count (orbit-size histogram)
  const typeMap6 = MODE === 'full' ? new Map() : null; // types among matrices with r,s <= 6 (calibration for T=9: 22)
  let matIdx = 0;

  for (const R of rng) {
    for (const rc of compositions(T - 6, R - 2)) {
      const rowSums = [3, ...rc, 3];
      for (const S of rng) {
        const cand = rowSums.map(k => masks(S, k));
        const rows = new Array(R);
        const colCnt = new Int32Array(S);
        let nodes = 0;
        const dfs = (i) => {
          nodes++;
          if (i === R) {
            if (colCnt[0] !== 3 || colCnt[S - 1] !== 3) return;
            for (let j = 1; j < S - 1; j++) { const c = colCnt[j]; if (c < 1 || c > 3) return; }
            res.blocks++;
            const kk = (R + 2) + ',' + (S + 2);
            res.byRS[kk] = (res.byRS[kk] || 0) + 1;
            for (const anti of [0, 1]) {
              matIdx++;
              res.matrices++;
              res.byRSmat[kk] = (res.byRSmat[kk] || 0) + 1;
              const r = R + 2, s = S + 2;
              const M = new Uint8Array(r * s);
              for (let a = 0; a < R; a++) {
                const mk = rows[a];
                for (let j = 0; j < S; j++) if (mk & (1 << j)) M[(a + 1) * s + (j + 1)] = 1;
              }
              if (anti) { M[s - 1] = 1; M[(r - 1) * s] = 1; } else { M[0] = 1; M[(r - 1) * s + s - 1] = 1; }
              const doVerify = MODE === 'full' || (MODE === 'sample' && matIdx % SAMPLE_MOD === 0);
              if (doVerify) {
                res.verified++;
                const chk = checkFull(M, r, s);
                if (!chk.ok) { res.verifyFails++; if (res.verifyFailExamples.length < 3) res.verifyFailExamples.push(chk); }
              }
              if (exactKeys) {
                const k = Buffer.from(M).toString('latin1');
                if (!exactKeys.has(k)) { exactKeys.add(k); res.distinctExact++; }
              }
              if (typeMap) {
                const ck = canonKey(M, r, s);
                typeMap.set(ck, (typeMap.get(ck) || 0) + 1);
                if (r <= 6 && s <= 6) typeMap6.set(ck, (typeMap6.get(ck) || 0) + 1);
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
  if (typeMap) {
    res.dihedralTypes = typeMap.size;
    const hist = {};
    for (const c of typeMap.values()) hist[c] = (hist[c] || 0) + 1;
    res.orbitSizeHist = hist;
    res.dihedralTypesMaxDim6 = typeMap6.size;
  }
  res.ms = Date.now() - t0;
  res.m = m;
  res.N = 2 * res.blocks;
  console.log(JSON.stringify(res, null, 1));
}
run();
