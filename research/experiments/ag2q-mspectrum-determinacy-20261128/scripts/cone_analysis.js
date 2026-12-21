#!/usr/bin/env node
// Cone DP over a triangle F in AG(2,q), s=2 cap game. BigInt bitmask version.
// Same algorithm/output shape as cone_analysis.py. Self-contained board build.
// Usage: node cone_analysis.js <q> <F0,F1,F2> <out.json>
"use strict";
const fs = require("fs");

function gfNew(q) {
  // returns {add, mul, neg}
  if (q === 5 || q === 7 || q === 11) {
    return {
      add: (a, b) => (a + b) % q,
      mul: (a, b) => (a * b) % q,
      neg: (a) => (q - a) % q,
    };
  } else if (q === 9) {
    const dec = (e) => [Math.floor(e / 3), e % 3];
    return {
      add: (a, b) => {
        const [a1, b1] = dec(a), [a2, b2] = dec(b);
        return ((a1 + a2) % 3) * 3 + ((b1 + b2) % 3);
      },
      mul: (a, b) => {
        const [a1, b1] = dec(a), [a2, b2] = dec(b);
        // i^2 = 2 (mod 3)
        return ((a1 * a2 + 2 * b1 * b2) % 3) * 3 + ((a1 * b2 + a2 * b1) % 3);
      },
      neg: (a) => {
        const [a1, b1] = dec(a);
        return ((3 - a1) % 3) * 3 + ((3 - b1) % 3);
      },
    };
  }
  throw new Error("unsupported q " + q);
}

function build(q) {
  const { add, mul, neg } = gfNew(q);
  const n = q * q;
  const pts = [];
  for (let x = 0; x < q; x++) for (let y = 0; y < q; y++) pts.push([x, y]);
  // pairline as array of BigInt
  const pl = Array.from({ length: n }, () => new Array(n).fill(0n));
  for (let i = 0; i < n; i++) {
    const [x1, y1] = pts[i];
    for (let j = i + 1; j < n; j++) {
      const [x2, y2] = pts[j];
      const dx = add(x2, neg(x1)), dy = add(y2, neg(y1));
      let m = 0n;
      for (let t = 0; t < q; t++) {
        const X = add(mul(t, dx), x1), Y = add(mul(t, dy), y1);
        m |= 1n << BigInt(X * q + Y);
      }
      m &= ~((1n << BigInt(i)) | (1n << BigInt(j)));
      pl[i][j] = m;
      pl[j][i] = m;
    }
  }
  return { q, n, pts, pl };
}

function mex(s) {
  let g = 0;
  while (s.has(g)) g++;
  return g;
}

function main() {
  const q = parseInt(process.argv[2], 10);
  const F = process.argv[3].split(",").map((s) => parseInt(s, 10)).sort((a, b) => a - b);
  const outpath = process.argv[4];
  const { q: _, n, pl } = build(q);
  if ((pl[F[0]][F[1]] >> BigInt(F[2])) & 1n) throw new Error("F is collinear");
  let Fmask = 0n;
  for (const p of F) Fmask |= 1n << BigInt(p);
  const FULL = (1n << BigInt(n)) - 1n;

  const memo = new Map(); // mask -> [G, Mmask, maximal]
  function solve(mask) {
    const hit = memo.get(mask);
    if (hit !== undefined) return hit;
    const pts_l = [];
    for (let p = 0; p < n; p++) if ((mask >> BigInt(p)) & 1n) pts_l.push(p);
    let cand = FULL & ~mask;
    for (let a = 0; a < pts_l.length; a++) {
      const row = pl[pts_l[a]];
      for (let b = a + 1; b < pts_l.length; b++) {
        cand &= ~row[pts_l[b]];
      }
    }
    let res;
    if (cand === 0n) {
      res = [0, 1n << BigInt(pts_l.length), true];
    } else {
      const gs = new Set();
      let Mm = 0n;
      let c = cand;
      while (c > 0n) {
        const lb = c & -c;
        c ^= lb;
        const r = solve(mask | lb);
        gs.add(r[0]);
        Mm |= r[1];
      }
      res = [mex(gs), Mm, false];
    }
    memo.set(mask, res);
    return res;
  }
  solve(Fmask);

  const byKg = new Map(); // k -> Map(g -> count)
  const sig = new Map(); // "k|M" -> Map(g -> count)
  const coneMax = new Map();
  let viol = 0, maxg = 0;
  const mixed = [];
  for (const [mask, [g, Mm, maxi]] of memo) {
    let k = 0;
    {
      let c = mask;
      while (c > 0n) { c &= c - 1n; k++; }
    }
    if (!byKg.has(k)) byKg.set(k, new Map());
    byKg.get(k).set(g, (byKg.get(k).get(g) || 0) + 1);
    const Ms = [];
    for (let t = 0; t <= n; t++) if ((Mm >> BigInt(t)) & 1n) Ms.push(t);
    const key = k + "|" + Ms.join(".");
    if (!sig.has(key)) sig.set(key, new Map());
    sig.get(key).set(g, (sig.get(key).get(g) || 0) + 1);
    if (g > maxg) maxg = g;
    if ((Mm & (Mm - 1n)) === 0n) {
      const t = Ms[0];
      if (g !== ((t - k) % 2 + 2) % 2) viol++;
    }
    if (maxi) coneMax.set(k, (coneMax.get(k) || 0) + 1);
  }
  for (const [key, m] of sig) if (m.size > 1) mixed.push(key);
  const out = {
    impl: "node",
    q,
    F,
    cone_size: memo.size,
    max_g: maxg,
    positions_by_k_g: Object.fromEntries([...byKg].sort((a, b) => a[0] - b[0]).map(([k, m]) => [String(k), Object.fromEntries([...m].sort())])),
    signature_g: Object.fromEntries([...sig].sort().map(([k2, m]) => [k2, Object.fromEntries([...m].sort())])),
    cone_maximal_counts: Object.fromEntries([...coneMax].sort((a, b) => a[0] - b[0]).map(([k, v]) => [String(k), v])),
    uniform_parity_violations: viol,
    mixed_signatures: mixed.sort(),
  };
  fs.writeFileSync(outpath, JSON.stringify(out));
  console.log(`q=${q} F=${F} cone=${out.cone_size} maxg=${maxg} mixed=${mixed.length} viol=${viol}`);
}

main();
