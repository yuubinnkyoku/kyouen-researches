'use strict';
// Exhaustive r-hand surgery enumeration for a fixed-stone-count config.
// r-hand surgery = remove r stones, add r empty cells (total preserved).
// Reports whether any surgery reaches E=0 (safety + maximality), i.e. a witness.
// Eval via 32-bit word bitsets: N cells -> ceil(N/32) words. Popcount by 16-bit table.
const { census } = require('./engine.js');

const POP = new Uint8Array(65536);
for (let i = 1; i < 65536; i++) POP[i] = POP[i >> 1] + (i & 1);

function build(w, m, q) {
  const N = w * m;
  const W = Math.ceil(N / 32);
  const { curves } = census(w, m, q, {});
  const cmask = curves.map(c => {
    const mask = new Uint32Array(W);
    for (const p of c.pts) mask[p >> 5] |= 1 << (p & 31);
    return { mask, pts: c.pts, key: c.key };
  });
  const valid = new Uint32Array(W);
  for (let p = 0; p < N; p++) valid[p >> 5] |= 1 << (p & 31);
  return { N, W, cmask, valid, nCurves: curves.length };
}

function fullEval(B, q, stones) {
  const W = B.W;
  const blocked = new Uint32Array(W);
  let maxOn = 0;
  for (const c of B.cmask) {
    let cnt = 0;
    for (let i = 0; i < W; i++) { const t = stones[i] & c.mask[i]; cnt += POP[t & 65535] + POP[t >>> 16]; }
    if (cnt > maxOn) maxOn = cnt;
    if (cnt >= q) return { E: Infinity, unsafe: true };
    if (cnt === q - 1) for (let i = 0; i < W; i++) blocked[i] |= c.mask[i];
  }
  let E = 0;
  for (let i = 0; i < W; i++) {
    const emp = ~stones[i] & ~blocked[i] & B.valid[i];
    E += POP[emp & 65535] + POP[emp >>> 16];
  }
  return { E, maxOn };
}

function setBits(B, cellSet) {
  const s = new Uint32Array(B.W);
  for (const p of cellSet) s[p >> 5] |= 1 << (p & 31);
  return s;
}

function surgery(B, q, stoneArr, r, onFound) {
  const N = B.N, k = stoneArr.length;
  const empty = [];
  const isStone = new Uint8Array(N);
  for (const p of stoneArr) isStone[p] = 1;
  for (let p = 0; p < N; p++) if (!isStone[p]) empty.push(p);
  let count = 0, bestE = Infinity;
  const cur = new Uint32Array(B.W);
  const apply = (rems, adds) => {
    cur.fill(0);
    for (let i = 0; i < k; i++) if (!rems.includes(i)) cur[stoneArr[i] >> 5] |= 1 << (stoneArr[i] & 31);
    for (const a of adds) cur[a >> 5] |= 1 << (a & 31);
    return cur;
  };
  const combos = (arr, r) => { const out = []; const rec = (start, acc) => { if (acc.length === r) { out.push(acc.slice()); return; } for (let i = start; i < arr.length; i++) { acc.push(arr[i]); rec(i + 1, acc); acc.pop(); } }; rec(0, []); return out; };
  const remCombos = combos([...Array(k).keys()], r);
  const addCombos = combos(empty, r);
  for (const rems of remCombos) {
    for (const adds of addCombos) {
      count++;
      const st = apply(rems, adds);
      const res = fullEval(B, q, st);
      if (res.E < bestE) bestE = res.E;
      if (res.E === 0) { onFound(rems.map(i => stoneArr[i]), adds); return { found: true, bestE: 0, count }; }
    }
  }
  return { found: false, bestE, count };
}

module.exports = { build, fullEval, setBits, surgery };

if (require.main === module) {
  const fs = require('fs');
  const d = JSON.parse(fs.readFileSync(process.argv[2] || 'w6x23_transplant.json', 'utf8'));
  const B = build(d.w, d.m, d.q);
  console.log(`board ${d.w}x${d.m} q=${d.q} curves=${B.nCurves}`);
  const stones = d.stones.map(([x, y]) => x + y * d.m);
  const base = fullEval(B, d.q, setBits(B, stones));
  console.log(`base config: k=${stones.length} E=${base.E} maxOn=${base.maxOn}`);
  const t0 = Date.now();
  const rlist = (process.argv[3] || '1,2').split(',').map(Number);
  for (const r of rlist) {
    const res = surgery(B, d.q, stones, r, (rem, add) => {
      const xy = add.map(p => [p % d.m, Math.floor(p / d.m)]);
      fs.writeFileSync(`witness_surgery_r${r}.json`, JSON.stringify({ w: d.w, m: d.m, q: d.q, stones: xy, removed: rem.map(p => [p % d.m, Math.floor(p / d.m)]) }, null, 1));
      console.log(`WITNESS via r=${r} surgery: removed ${JSON.stringify(rem)} added ${JSON.stringify(add)}`);
    });
    console.log(`r=${r}: enumerated ${res.count} surgeries in ${((Date.now() - t0) / 1000).toFixed(1)}s, bestE=${res.bestE === Infinity ? 'inf' : res.bestE}${res.found ? ' FOUND' : ' none'}`);
    if (res.found) break;
  }
}

