#!/usr/bin/env node
'use strict';
// 1130z independent second vantage (Node.js) for the loophole-doubling walk:
// full-quadrant enumeration, window 700000, own gcd/isqrt, Set-dedup'd reps.
// Targets: 5 new (53, 63, 92, 106, 126) + 7 published-minM anchors.
// Walk stops when all targets found (max needed: minM(126)).
const fs = require('fs');

const TARGETS = {
  21: { exp: 929305, kind: 'anchor' },
  25: { exp: 1623449, kind: 'anchor' },
  41: { exp: 3788705, kind: 'anchor' },
  46: { exp: 772850, kind: 'anchor' },
  47: { exp: 5784025, kind: 'anchor' },
  78: { exp: 16492010, kind: 'anchor' },
  82: { exp: 7577410, kind: 'anchor' },
  53: { exp: null, kind: 'source' },
  63: { exp: null, kind: 'source' },
  92: { exp: null, kind: 'image' },
  106: { exp: null, kind: 'image' },
  126: { exp: null, kind: 'image' },
};
const MAXCAP = 114203450; // published witness of 126 (admissible => walk complete)
const WINDOW = 700000;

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

outer:
for (let W = 1; W <= MAXCAP && pending.size > 0; W += WINDOW) {
  const Wlo = W, Whi = Math.min(W + WINDOW - 1, MAXCAP);
  const local = new Map();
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
    const reps = new Set();
    for (const p of pairs) {
      const c = p.indexOf(',');
      const a = Number(p.slice(0, c)), b = Number(p.slice(c + 1));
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
      const d = new Map();
      let hit = false;
      for (const [x, y] of repsParsed) {
        const rx = ((x % q0) + q0) % q0, ry = ((y % q0) + q0) % q0;
        const key = rx * q0 + ry;
        const e = d.get(key);
        if (e === undefined) d.set(key, { n: 1, rx, ry });
        else e.n++;
      }
      for (const { n, rx, ry } of d.values()) {
        if (n >= 5 && gcd(gcd(rx, ry), q0) === 1) { hit = true; break; }
      }
      if (hit) {
        solved[q0] = M;
        pending.delete(q0);
        console.log(`  q0=${q0}: first admissible M = ${M}`);
        if (pending.size === 0) break outer;
      }
    }
  }
}
for (const q0 of pending.keys()) solved[q0] = null;

// cross-check vs the Python walk results (out-scan2.json firstAdmissible)
const py = JSON.parse(fs.readFileSync('out-scan2.json', 'utf8')).firstAdmissible;
const out = { targets: {}, walkedM, maxcap: MAXCAP };
let allMatch = true;
for (const q0 of Object.keys(TARGETS).map(Number).sort((a, b) => a - b)) {
  const got = solved[q0];
  const exp = TARGETS[q0].exp;
  const pyv = py[String(q0)];
  const matchExp = exp === null ? true : got === exp;
  const matchPy = got === pyv;
  if (!matchExp || !matchPy) allMatch = false;
  out.targets[String(q0)] = { kind: TARGETS[q0].kind, expected: exp,
    pythonWalk: pyv, nodeWalk: got, matchExpected: matchExp, matchPython: matchPy };
}
out.allMatch = allMatch;
fs.writeFileSync('out-xcheck2-node.json', JSON.stringify(out, null, 1));
console.log('allMatch:', allMatch, 'walkedM:', walkedM);
