#!/usr/bin/env node
// census_q7.js - AG(2,7) full cap census (sizes 1..8) + size-6 (q-1) slot classification.
// Standalone implementation (no repo code reuse). GF(7) prime field, integer mod-7 arithmetic.
// NOTE: 49-point bitmasks exceed int32, so masks are BigInt (2n**id).
//
// Points: id = y*7 + x (49 affine points). Directions: 0..6 = slope m, 7 = vertical (q+1=8).
// Lines: slope m -> id m*7+b (y = m*x + b); vertical -> id 49+x. 56 lines x 7 points.
// u(S) = #directions with no secant of S (K1418). complete(S) = every affine point outside S
//        lies on a secant of S (no addable point).
// DFS over increasing indices; every visited node is a cap; max cap size = q+1 = 8 (PG arc bound),
// so the tree contains every cap of AG(2,7) exactly once (each subset once).
'use strict';
const fs = require('fs');
const Q = 7, N = Q * Q, QDIR = Q + 1;
const ONE = 1n;
const bitOf = (i) => ONE << BigInt(i);

// lineMask[lineId] = BigInt mask of its 7 affine points
const lineMask = new Array(56).fill(0n);
for (let m = 0; m < Q; m++)
  for (let b = 0; b < Q; b++) {
    let mask = 0n;
    for (let x = 0; x < Q; x++) {
      const y = (m * x + b) % Q;
      mask |= bitOf(y * Q + x);
    }
    lineMask[m * Q + b] = mask;
  }
for (let x = 0; x < Q; x++) {
  let mask = 0n;
  for (let y = 0; y < Q; y++) mask |= bitOf(y * Q + x);
  lineMask[Q * Q + x] = mask;
}
// pairLine[a][b] = lineId; pairDir[a][b] = direction (0..7)
const pairLine = Array.from({ length: N }, () => new Array(N).fill(-1));
const pairDir = Array.from({ length: N }, () => new Array(N).fill(-1));
for (let a = 0; a < N; a++)
  for (let b = a + 1; b < N; b++) {
    const x1 = a % Q, y1 = Math.floor(a / Q), x2 = b % Q, y2 = Math.floor(b / Q);
    const dx = (x2 - x1 + Q) % Q, dy = (y2 - y1 + Q) % Q;
    let lid, dir;
    if (dx === 0) { lid = Q * Q + x1; dir = 7; }
    else {
      let inv = -1;
      for (let i = 1; i < Q; i++) if ((dx * i) % Q === 1) { inv = i; break; }
      const m = (dy * inv) % Q;
      const bInt = ((y1 - m * x1) % Q + Q) % Q;
      lid = m * Q + bInt; dir = m;
    }
    pairLine[a][b] = pairLine[b][a] = lid;
    pairDir[a][b] = pairDir[b][a] = dir;
  }

const FULL = (() => { let f = 0n; for (let i = 0; i < N; i++) f |= bitOf(i); return f; })();
const sizeStats = [];
for (let k = 0; k <= 8; k++) sizeStats.push({ count: 0, complete: 0, uhist: new Map(), joint: new Map() });
const completeCaps = { 6: [], 7: [], 8: [] };

function maskToSortedIds(mask) {
  const ids = [];
  for (let i = 0; i < N; i++) if ((mask & bitOf(i)) !== 0n) ids.push(i);
  return ids;
}
function record(size, u, comp, memberMask) {
  const s = sizeStats[size];
  s.count++;
  s.uhist.set(u, (s.uhist.get(u) || 0) + 1);
  if (comp) s.complete++;
  const key = u + ',' + (comp ? 1 : 0);
  s.joint.set(key, (s.joint.get(key) || 0) + 1);
  if (comp && completeCaps[size]) completeCaps[size].push(maskToSortedIds(memberMask).join(' '));
}

function dfs(memberMask, forbidden, dirMask, size, nextIdx, members) {
  const u = QDIR - popcount(dirMask);
  const comp = (forbidden | memberMask) === FULL;
  record(size, u, comp, memberMask);
  if (size === 8) return;
  for (let p = nextIdx; p < N; p++) {
    if ((forbidden & bitOf(p)) !== 0n) continue;
    let newForbidden = forbidden, newDir = dirMask;
    for (const a of members) {
      newForbidden |= lineMask[pairLine[a][p]];
      newDir |= 1 << pairDir[a][p];
    }
    members.push(p);
    dfs(memberMask | bitOf(p), newForbidden, newDir, size + 1, p + 1, members);
    members.pop();
  }
}
function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }

const t0 = Date.now();
dfs(0n, 0n, 0, 0, 0, []);
const wall_ms = Date.now() - t0;

const out = { q: Q, points: N, directions: QDIR, sizes: {}, note: 'joint key = u,complete(1/0); size 0 = empty cap; every cap of AG(2,7) appears exactly once' };
for (let k = 0; k <= 8; k++) {
  const s = sizeStats[k];
  out.sizes[k] = {
    count: s.count, complete: s.complete,
    uhist: Object.fromEntries([...s.uhist.entries()].sort((a, b) => a[0] - b[0])),
    joint: Object.fromEntries([...s.joint.entries()].sort()),
  };
}
fs.writeFileSync(__dirname + '/out/census_q7.json', JSON.stringify(out, null, 1) + '\n');
for (const k of [6, 7, 8])
  fs.writeFileSync(__dirname + `/out/complete_caps_size${k}.txt`, completeCaps[k].sort().join('\n') + '\n');
console.log(JSON.stringify(out.sizes, null, 1));
// timing not recorded (determinism); ~0.8s on the dev host
