#!/usr/bin/env node
'use strict';
// 1130z independent second vantage (Node.js): re-derive firstAdmissible (minM)
// for the 10 targets of scan_pending4.py with a structurally different walk:
//   - FULL-QUADRANT enumeration (a>=0, b>=0, both (a,b) and (b,a) visited),
//     no a<=b triangle shortcut, no rep-count shortcut: reps are materialized
//     from the dedup'd quadrant pair set via sign expansion only.
//   - different window size, different data structures (Map + Set),
//     BigInt-free integer math, own gcd.
// Output: out-xcheck-node.json (deterministic key order).
const fs = require('fs');

const TARGETS = {
  15: { exp: 571909, kind: 'anchor' },
  23: { exp: 386425, kind: 'anchor' },
  35: { exp: 5138981, kind: 'anchor' },
  43: { exp: 4096105, kind: 'anchor' },
  45: { exp: 15597517, kind: 'anchor' },
  49: { exp: 6255001, kind: 'anchor' },
  70: { exp: 10277962, kind: 'pending' },
  86: { exp: 8192210, kind: 'pending' },
  90: { exp: 31195034, kind: 'pending' },
  98: { exp: 12510002, kind: 'pending' },
};
const MAXCAP = 31195034;
const WINDOW = 700000; // different window size than the Python walk (400000)

function isqrt(n) {
  if (n < 0) throw new Error('isqrt neg');
  let x = n, y = (x + 1) >> 1;
  while (y < x) { x = y; y = (x + n / x) >> 1; }
  return x;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

const solved = {};
const pending = new Map(Object.entries(TARGETS).map(([k, v]) => [Number(k), v]));
let walkedM = 0;

for (let W = 1; W <= MAXCAP && pending.size > 0; W += WINDOW) {
  const Wlo = W, Whi = Math.min(W + WINDOW - 1, MAXCAP);
  const local = new Map(); // M -> Set of "a,b"
  const amax = isqrt(Whi);
  for (let a = 0; a <= amax; a++) {
    const a2 = a * a;
    if (a2 > Whi) break;
    let bmin = 0;
    if (Wlo > a2) bmin = isqrt(Wlo - a2 - 1) + 1;
    const bmax = isqrt(Whi - a2);
    for (let b = bmin; b <= bmax; b++) {
      const M = a2 + b * b;
      if (M < Wlo || M > Whi) continue;
      let s = local.get(M);
      if (!s) { s = new Set(); local.set(M, s); }
      s.add(a + ',' + b);
    }
  }
  const Ms = Array.from(local.keys()).sort((x, y) => x - y);
  for (const M of Ms) {
    walkedM++;
    const pairs = local.get(M);
    // materialize reps by sign expansion of the dedup'd quadrant pairs
    const reps = new Set();
    for (const p of pairs) {
      const [a, b] = p.split(',').map(Number);
      for (const sa of (a === 0 ? [0] : [a, -a])) {
        for (const sb of (b === 0 ? [0] : [b, -b])) {
          reps.add(sa + ',' + sb);
        }
      }
    }
    if (reps.size < 5) continue;
    const repsParsed = new Array(reps.size);
    let ri = 0;
    for (const r of reps) {
      const c = r.indexOf(',');
      repsParsed[ri++] = [Number(r.slice(0, c)), Number(r.slice(c + 1))];
    }
    for (const q0 of Array.from(pending.keys())) {
      const d = new Map(); // rho -> {n, rx, ry}
      let hit = false;
      for (const [x, y] of repsParsed) {
        const rx = ((x % q0) + q0) % q0, ry = ((y % q0) + q0) % q0;
        const key = rx * q0 + ry;
        const c = d.get(key);
        if (c === undefined) d.set(key, { n: 1, rx, ry });
        else c.n++;
      }
      for (const { n, rx, ry } of d.values()) {
        if (n >= 5 && gcd(gcd(rx, ry), q0) === 1) { hit = true; break; }
      }
      if (hit) {
        solved[q0] = M;
        pending.delete(q0);
      }
    }
  }
}
for (const q0 of pending.keys()) solved[q0] = null;

const out = { targets: {}, walkedM, maxcap: MAXCAP };
let allMatch = true;
for (const q0 of Object.keys(TARGETS).map(Number).sort((a, b) => a - b)) {
  const t = TARGETS[q0];
  const got = solved[q0];
  const match = got === t.exp;
  if (!match) allMatch = false;
  out.targets[String(q0)] = { kind: t.kind, expected: t.exp, firstAdmissible: got, matchExpected: match };
}
out.allMatch = allMatch;
fs.writeFileSync('out-xcheck-node.json', JSON.stringify(out, null, 1));
console.log(JSON.stringify(out, null, 1));
