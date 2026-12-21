// trace_witness.js — walk a known-valid witness through colprof4's DFS logic
// and report the FIRST prune that rejects its branch (bug localizer).
'use strict';
const { genQuads2d } = require('./twod_capacity3.js');

function popcount32(x) { x -= (x >> 1) & 0x55555555; x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x + (x >> 4)) & 0x0f0f0f0f; return (x * 0x01010101) >> 24; }
function minPairs(r, c) { if (r <= c) return 0; if (r <= 2 * c) return r - c; return 2 * r - 3 * c; }
const bitOf = (i) => [1 << (i & 31), i < 32 ? 0 : 1 << (i - 32)];

function trace(a, b, T, witness) {
  const { quads } = genQuads2d(a, b);
  const n = a * b;
  const trig = Array.from({ length: n }, () => []);
  for (const [i, j, k, l] of quads) {
    const bi = bitOf(i), bj = bitOf(j), bk = bitOf(k), bl = bitOf(l);
    trig[i].push([bj[0]|bk[0]|bl[0], bj[1]|bk[1]|bl[1]]);
    trig[j].push([bi[0]|bk[0]|bl[0], bi[1]|bk[1]|bl[1]]);
    trig[k].push([bi[0]|bj[0]|bl[0], bi[1]|bj[1]|bl[1]]);
    trig[l].push([bi[0]|bj[0]|bk[0], bi[1]|bj[1]|bk[1]]);
  }
  // witness per column
  const wcols = Array.from({ length: a }, () => []);
  for (const p of witness) wcols[Math.floor(p / b)].push(p % b);
  console.log('witness cols:', wcols.map((z, x) => x + ':[' + z.join(',') + ']').join(' '));
  const kmax = Math.min(3, b);
  const fullMask = b >= 2 ? ((1 << (2*b - 3)) - 1) : 0;
  let placed = 0, m0 = 0, m1 = 0, used = 0;
  for (let x = 0; x < a; x++) {
    const remCols = a - x, remPts = T - placed;
    console.log(`x=${x} placed=${placed} remPts=${remPts} remCols=${remCols}`);
    if (remPts > remCols * kmax) { console.log(' REJECT R2a'); return; }
    const avail = popcount32(fullMask & ~used);
    const mp = minPairs(remPts, remCols);
    console.log(`  availSums=${avail} minPairs=${mp}` + (avail < mp ? '  <-- REJECT LOOKAHEAD' : ''));
    if (avail < mp) return;
    const z = wcols[x];
    const s = z.length;
    // is size s in the loop range and not skipped?
    if (s > Math.min(kmax, remPts)) { console.log(`  REJECT: size ${s} > loop start`); return; }
    if (remPts - s > (remCols - 1) * kmax) { console.log(`  REJECT: size-loop skip (remPts-s=${remPts-s} > ${(remCols-1)*kmax})`); return; }
    // sum mask of this column's subset
    let sm = 0;
    for (let i = 0; i < s; i++) for (let j = i+1; j < s; j++) sm |= 1 << (z[i] + z[j] - 1);
    if (sm & used) { console.log(`  REJECT: sum collision sm=${sm.toString(2)} used=${used.toString(2)}`); return; }
    // trigger checks point by point
    for (let pi = 0; pi < s; pi++) {
      const p = x * b + z[pi];
      for (const [t0, t1] of trig[p]) if ((t0 & m0) === t0 && (t1 & m1) === t1) {
        console.log(`  REJECT: trigger fires at point ${p} (col ${x}, row ${z[pi]})`);
        return;
      }
      const bb = bitOf(p); m0 |= bb[0]; m1 |= bb[1];
    }
    used |= sm; placed += s;
  }
  console.log('witness path SURVIVES all prunes -> engine should find it. placed=' + placed);
}

trace(7, 7, 14, [0,1,5,8,9,19,20,24,26,28,38,39,41,42]);
