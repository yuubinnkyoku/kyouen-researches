// extract_witnesses.js — enumerate full-row maximal safe configs and dump witnesses.
// 4xm q=8: rows 0,3 hit circles via cells {s+1,s+2}; rows 1,2 via {s,s+3}; |E_r| = m-7.
// 3xm q in {4,5,6}: per-circle empty-count condition |C ∩ E| >= n_C-(q-1); |E_r| = m-(q-1).
// Usage: node extract_witnesses.js <4|3> <q> <m> <maxCount> [all]
//   'all' dumps every witness (only sensible for small counts).
'use strict';
const fs = require('fs');
const CAT = JSON.parse(fs.readFileSync(__dirname + '/../output/catalogs_exact.json', 'utf8'));

function subsetsOfSize(m, k) {
  const res = [];
  const rec = (start, left, cur) => {
    if (left === 0) { res.push(cur.slice()); return; }
    for (let x = start; x <= m - left; x++) { cur.push(x); rec(x + 1, left - 1, cur); cur.pop(); }
  };
  rec(0, k, []);
  return res;
}

function witnesses4(m, maxCount, wantAll) {
  const L = m - 3, k = m - 7;
  const subsets = subsetsOfSize(m, k);
  const hitX = subsets.map(A => {
    let hm = 0;
    for (let s = 0; s < L; s++) if (((A.includes(s + 1)) || (A.includes(s + 2)))) hm |= (1 << s);
    return hm;
  });
  const hitY = subsets.map(B => {
    let hm = 0;
    for (let s = 0; s < L; s++) if ((B.includes(s)) || (B.includes(s + 3))) hm |= (1 << s);
    return hm;
  });
  const full = (1 << L) - 1;
  const out = [];
  for (let i = 0; i < subsets.length && (wantAll || out.length < maxCount); i++)
    for (let j = 0; j < subsets.length && (wantAll || out.length < maxCount); j++) {
      const h01 = hitX[i] | hitY[j];
      for (let jj = 0; jj < subsets.length && (wantAll || out.length < maxCount); jj++) {
        const h012 = h01 | hitY[jj];
        for (let kk = 0; kk < subsets.length; kk++) {
          if (((h012 | hitX[kk]) & full) === full) {
            out.push([subsets[i], subsets[j], subsets[jj], subsets[kk]]);
            if (!wantAll && out.length >= maxCount) break;
          }
        }
      }
    }
  return out;
}

function witnesses3(q, m, maxCount, wantAll) {
  const circles = CAT[q === 4 ? 'three_row_q4' : q === 5 ? 'three_row_q5' : 'three_row_q6'][String(m)].circles;
  const t = circles.map(C => C.flat().length - (q - 1));
  const k = m - (q - 1);
  const subs = subsetsOfSize(m, k);
  const out = [];
  const cnt = (E, row, ci) => { let c = 0; for (const x of circles[ci][row]) if (E.includes(x)) c++; return c; };
  for (const E0 of subs) {
    for (const E1 of subs) {
      for (const E2 of subs) {
        let ok = true;
        for (let ci = 0; ci < circles.length && ok; ci++) {
          if (cnt(E0, 0, ci) + cnt(E1, 1, ci) + cnt(E2, 2, ci) < t[ci]) ok = false;
        }
        if (ok) { out.push([E0, E1, E2]); if (!wantAll && out.length >= maxCount) return out; }
      }
    }
  }
  return out;
}

const dim = parseInt(process.argv[2]);
const q = parseInt(process.argv[3]);
const m = parseInt(process.argv[4]);
const maxCount = parseInt(process.argv[5]);
const wantAll = process.argv[6] === 'all';
const w = dim === 4 ? witnesses4(m, maxCount, wantAll) : witnesses3(q, m, maxCount, wantAll);
console.log(JSON.stringify({ dim, q, m, count: w.length, witnesses: w }));
