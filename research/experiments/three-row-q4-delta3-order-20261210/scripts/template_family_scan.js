// template_family_scan.js
// For comp2[(2,2,2)] triples (two 220 atoms + one 211 atom, union profile
// (2,2,2)): group by translation-normalized geometry and report families.
// Round-2 numerics: total = 36*C(m), C(m) = 2*sum_{templates}(m - max),
// template maxes {3,9,15,19,21,24,33,35,37}; expect 72 translation-classes
// per active template, each with (m - max) instances.
// Usage: node template_family_scan.js M
'use strict';
const fs = require('fs');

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

function enumerateAtoms(m) {
  const atoms = [];
  for (let r = 0; r < 3; r++) for (let s = r + 1; s < 3; s++) {
    const bySum = new Map();
    for (let a = 0; a < m; a++) for (let b = a + 1; b < m; b++) {
      const k = a + b;
      if (!bySum.has(k)) bySum.set(k, []);
      bySum.get(k).push([a, b]);
    }
    for (const ps of bySum.values()) {
      for (const [a, b] of ps) for (const [c, d] of ps) {
        atoms.push({ shape: 220, pts: [[r, a], [r, b], [s, c], [s, d]] });
      }
    }
  }
  for (let R = 0; R < 3; R++) {
    const others = [0, 1, 2].filter(x => x !== R);
    const [S, T] = others;
    for (let p = 0; p < m; p++) for (let q = p + 1; q < m; q++) {
      for (let x = 0; x < m; x++) for (let y = 0; y < m; y++) {
        if (det4zero([[p, R], [q, R], [x, S], [y, T]])) {
          atoms.push({ shape: 211, pts: [[R, p], [R, q], [S, x], [T, y]] });
        }
      }
    }
  }
  return atoms;
}

const key2 = (pt) => pt[0] * 100 + pt[1];

function main() {
  const m = parseInt(process.argv[2] || '10', 10);
  const doCheck = process.argv[3] === '--check';
  const atoms = enumerateAtoms(m);
  const N = atoms.length;
  const sets = atoms.map(a => new Set(a.pts.map(key2)));
  const is220 = atoms.map(a => a.shape === 220 ? 1 : 0);
  const fam = new Map(); // span -> Map(desc -> count)
  let structOK = 0, structBad = 0; const badDescs = [];
  let total = 0;
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
    const ij = new Set([...sets[i], ...sets[j]]);
    if (ij.size > 6) continue;
    for (let k = j + 1; k < N; k++) {
      if (is220[i] + is220[j] + is220[k] !== 2) continue;
      const U = new Set([...ij, ...sets[k]]);
      if (U.size !== 6) continue;
      const perRow = [0, 0, 0];
      for (const key of U) perRow[Math.floor(key / 100)]++;
      if (perRow[0] !== 2 || perRow[1] !== 2 || perRow[2] !== 2) continue;
      total++;
      const idx211 = is220[i] === 0 ? i : (is220[j] === 0 ? j : k);
      const idxA = idx211 === i ? j : i;
      const idxB = idx211 === k ? j : k;
      if (doCheck) {
        // structure check: the two 220 atoms share exactly one row, equal
        // chord sums, the same common-row pair, and the 211 covers >= 1
        // point of that pair
        const rowsA = new Set(atoms[idxA].pts.map(p => p[0]));
        const rowsB = new Set(atoms[idxB].pts.map(p => p[0]));
        const common = [...rowsA].filter(r => rowsB.has(r));
        let ok = common.length === 1;
        if (ok) {
          const cr = common[0];
          const sumOf = (idx, r) => atoms[idx].pts.filter(p => p[0] === r).reduce((s, [, c]) => s + c, 0);
          ok = sumOf(idxA, cr) === sumOf(idxB, cr);
          if (ok) {
            const pairA = atoms[idxA].pts.filter(p => p[0] === cr).map(p => p[1]).sort((x, y) => x - y);
            const pairB = atoms[idxB].pts.filter(p => p[0] === cr).map(p => p[1]).sort((x, y) => x - y);
            ok = JSON.stringify(pairA) === JSON.stringify(pairB);
            if (ok) {
              const c211 = atoms[idx211].pts.filter(p => p[0] === cr).map(p => p[1]);
              ok = c211.some(c => pairA.includes(c));
            }
          }
        }
        if (ok) structOK++; else { structBad++; if (badDescs.length < 3) badDescs.push([i, j, k]); }
        continue;
      }
      const unionRC = [[], [], []];
      for (const key of U) unionRC[Math.floor(key / 100)].push(key % 100);
      unionRC.forEach(x => x.sort((p, q) => p - q));
      const minCol = Math.min(...unionRC.flat());
      const span = Math.max(...unionRC.flat()) - minCol;
      const desc = [0, 1, 2].map(r => ({
        u: unionRC[r].map(c => c - minCol),
        a: atoms[idxA].pts.filter(([r2]) => r2 === r).map(([, c]) => c - minCol),
        b: atoms[idxB].pts.filter(([r2]) => r2 === r).map(([, c]) => c - minCol),
        c: atoms[idx211].pts.filter(([r2]) => r2 === r).map(([, c]) => c - minCol),
      }));
      const key = JSON.stringify(desc);
      if (!fam.has(span)) fam.set(span, new Map());
      const fm = fam.get(span);
      if (!fm.has(key)) fm.set(key, 0);
      fm.set(key, fm.get(key) + 1);
    }
  }
  if (doCheck) {
    console.log('m=' + m + ' structure OK=' + structOK + ' BAD=' + structBad);
    for (const b of badDescs) console.log('  bad: ' + JSON.stringify(b));
    return;
  }
  console.log('m=' + m + ' total=' + total + ' (36*C=' + 36 * (2 * [3, 9, 15, 19, 21, 24, 33, 35, 37].filter(x => x <= m - 1).reduce((s, x) => s + (m - x), 0)) + ')');
  for (const [span, fm] of [...fam.entries()].sort((a, b) => a[0] - b[0])) {
    let tot = 0; for (const v of fm.values()) tot += v;
    console.log('span ' + span + ': classes=' + fm.size + ' instances=' + tot + ' per-class=' + (tot / fm.size));
  }
  for (const [span, fm] of [...fam.entries()].sort((a, b) => a[0] - b[0])) {
    const key = fm.keys().next().value;
    const d = JSON.parse(key);
    console.log('--- span ' + span + ' representative ---');
    for (let r = 0; r < 3; r++) {
      console.log('  row ' + r + ' union ' + JSON.stringify(d[r].u) + ' A ' + JSON.stringify(d[r].a) + ' B ' + JSON.stringify(d[r].b) + ' C ' + JSON.stringify(d[r].c));
    }
  }
}
main();