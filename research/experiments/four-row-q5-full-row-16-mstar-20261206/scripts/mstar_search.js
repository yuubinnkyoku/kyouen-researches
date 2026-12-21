#!/usr/bin/env node
// mstar_search.js — exhaustive search / count for SAFE full-row (4,4,4,4)
// 16-stone configurations on the 4 x m board, q=5
// (forbidden: 5 concyclic or 5 collinear points).
//
// Safety reduction (exact):
//   - each row has exactly 4 stones -> no horizontal 5-line; a non-horizontal
//     line meets each of the 4 rows in <= 1 point -> <= 4 points. Lines are
//     automatically safe for full-row configs.
//   - circles: only catalog circles (>= 5 grid points) can carry 5 stones
//     (a violation circle passes through 5 stones = 5 grid points).
//   So a full-row config is safe  <=>  every catalog circle C satisfies
//   sum_y |R_y intersect S_y(C)| <= 4.
//
// Modes:
//   node mstar_search.js catalog.json 7 8 9        -> witness mode (early exit)
//   node mstar_search.js catalog.json 7 8 9 COUNT  -> count mode (exact count)
//
// Witness mode halves level 0 by column reflection (sound for existence).
// Count mode enumerates labeled configurations (rows y=0..3 are distinct).
'use strict';

const fs = require('fs');

function popcount4(x) { let n = 0; while (x) { x &= x - 1; n++; } return n; }

function search(m, circles, countMode) {
  const NC = circles.length;
  const colMask = [];
  for (let y = 0; y < 4; y++) {
    colMask.push(circles.map(c => {
      let mk = 0;
      for (const c0 of c[y]) mk |= (1 << c0);
      return mk;
    }));
  }
  const subsets = [];
  for (let mask = 0; mask < (1 << m); mask++) {
    if (popcount4(mask) === 4) subsets.push(mask);
  }
  const NS = subsets.length;
  const delta = [];
  const touched = [];
  for (let y = 0; y < 4; y++) {
    const dt = new Array(NS);
    const tt = new Array(NS);
    for (let s = 0; s < NS; s++) {
      const row = new Int8Array(NC);
      const t = [];
      for (let C = 0; C < NC; C++) {
        const d = popcount4(subsets[s] & colMask[y][C]);
        row[C] = d;
        if (d > 0) t.push(C, d);
      }
      dt[s] = row;
      tt[s] = t;
    }
    delta.push(dt);
    touched.push(tt);
  }
  const reflect = (mask) => {
    let r = 0;
    for (let c = 0; c < m; c++) if (mask & (1 << c)) r |= (1 << (m - 1 - c));
    return r;
  };

  const cnt = new Int8Array(NC);
  const rows = new Array(4);
  let witness = null;
  let nodes = 0;
  let total = 0;

  // level 3: number of R3 choices that keep all circles <= 4
  function level3(hot) {
    if (hot.length === 0) return NS;
    let n = 0;
    for (let s = 0; s < NS; s++) {
      let ok = true;
      const d3 = delta[3][s];
      for (let i = 0; i < hot.length; i++) {
        if (d3[hot[i][0]] + hot[i][1] >= 5) { ok = false; break; }
      }
      if (ok) n++;
    }
    return n;
  }

  function level2(hot1) {
    let tot = 0;
    for (let s = 0; s < NS; s++) {
      nodes++;
      let ok = true;
      const d2 = delta[2][s];
      for (let i = 0; i < hot1.length; i++) {
        if (d2[hot1[i][0]] + hot1[i][1] >= 5) { ok = false; break; }
      }
      if (!ok) continue;
      const hot2 = [];
      for (let i = 0; i < hot1.length; i++) {
        hot2.push([hot1[i][0], hot1[i][1] + d2[hot1[i][0]]]);
      }
      const t = touched[2][s];
      for (let i = 0; i < t.length; i += 2) {
        const C = t[i], d = t[i + 1];
        const c01 = cnt[C];
        if (c01 + d >= 3) {
          let dup = false;
          for (let j = 0; j < hot1.length; j++) if (hot1[j][0] === C) { dup = true; break; }
          if (!dup) hot2.push([C, c01 + d]);
        }
      }
      const n3 = level3(hot2);
      tot += n3;
      if (!countMode && tot > 0) {
        rows[2] = s;
        for (let s3 = 0; s3 < NS; s3++) {
          let ok3 = true;
          const d3 = delta[3][s3];
          for (let i = 0; i < hot2.length; i++) {
            if (d3[hot2[i][0]] + hot2[i][1] >= 5) { ok3 = false; break; }
          }
          if (ok3) { rows[3] = s3; break; }
        }
        return tot;
      }
    }
    return tot;
  }

  outer:
  for (let s0 = 0; s0 < NS; s0++) {
    if (!countMode && subsets[s0] > reflect(subsets[s0])) continue;
    const t0 = touched[0][s0];
    for (let i = 0; i < t0.length; i += 2) cnt[t0[i]] = t0[i + 1];
    rows[0] = s0;
    for (let s1 = 0; s1 < NS; s1++) {
      nodes++;
      const t1 = touched[1][s1];
      let ok = true;
      for (let i = 0; i < t1.length; i += 2) {
        const C = t1[i], d = t1[i + 1];
        if (cnt[C] + d >= 5) { ok = false; break; } // guard (cannot trigger: <=4)
      }
      if (!ok) continue;
      rows[1] = s1;
      for (let i = 0; i < t1.length; i += 2) cnt[t1[i]] += t1[i + 1];
      const hot1 = [];
      for (let C = 0; C < NC; C++) if (cnt[C] >= 3) hot1.push([C, cnt[C]]);
      const got = level2(hot1);
      if (countMode) total += got;
      else if (got > 0) {
        witness = [s0, rows[1], rows[2], rows[3]];
        break outer;
      }
      for (let i = 0; i < t1.length; i += 2) cnt[t1[i]] -= t1[i + 1];
    }
    for (let i = 0; i < t0.length; i += 2) cnt[t0[i]] = 0;
  }

  if (witness) {
    const rr = witness.map(s => {
      const cols = [];
      for (let c = 0; c < m; c++) if (subsets[s] & (1 << c)) cols.push(c);
      return cols;
    });
    return { status: 'WITNESS', rows: rr, nodes };
  }
  if (countMode) return { status: 'COUNT', count: total, nodes };
  return { status: 'NONE', nodes };
}

const catalog = JSON.parse(fs.readFileSync(process.argv[2] || 'catalog.json', 'utf8'));
const args = process.argv.slice(3);
const countMode = args[args.length - 1] === 'COUNT';
const ms = (countMode ? args.slice(0, -1) : args).map(Number);
const t0 = Date.now();
for (const m of ms) {
  const cat = catalog[String(m)];
  if (!cat) { console.log(`m=${m}: no catalog`); continue; }
  const res = search(m, cat.circles, countMode);
  const dt = (Date.now() - t0) / 1000;
  if (res.status === 'COUNT') {
    console.log(`m=${m}: COUNT ${res.count} nodes=${res.nodes} time=${dt.toFixed(1)}s`);
  } else {
    console.log(`m=${m}: ${res.status} nodes=${res.nodes} time=${dt.toFixed(1)}s`);
    if (res.status === 'WITNESS') console.log('  rows=' + JSON.stringify(res.rows));
  }
}
