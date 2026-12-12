// verify_a7witness.js - re-verify published greedy witnesses (SAT side) with both ablib predicates
// usage: node verify_a7witness.js <published_greedy_txt>
'use strict';
const fs = require('fs');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function verifyBoard(cols, rows, pts) {
  // pts: array of [x,y]
  const seen = new Set();
  for (const [x, y] of pts) {
    if (x < 0 || x >= cols || y < 0 || y >= rows) return { ok: false, reason: `out of board (${x},${y})` };
    const k = x + ',' + y;
    if (seen.has(k)) return { ok: false, reason: `dup (${x},${y})` };
    seen.add(k);
  }
  const W = pts.map(([x, y]) => [x, y, 0]);
  const n = W.length;
  let bad = 0, badRat = 0;
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) for (let l = k + 1; l < n; l++) {
    if (forbidden4(W[i], W[j], W[k], W[l])) bad++;
    if (forbidden4_rat(W[i], W[j], W[k], W[l])) badRat++;
  }
  return { ok: bad === 0 && badRat === 0, quads: n * (n - 1) * (n - 2) * (n - 3) / 24, bad, badRat };
}

const txt = fs.readFileSync(process.argv[2], 'utf8');
const lines = txt.split('\n');
let cur = null;
const results = [];
for (const line of lines) {
  const m = line.match(/^\((\d+),(\d+)\) fresh greedy best T=(\d+)/);
  if (m) cur = { a: +m[1], b: +m[2], T: +m[3] };
  const w = line.match(/^witnessXY: (\[\[.*\]\])/);
  if (w && cur) {
    const pts = JSON.parse(w[1]);
    const r = verifyBoard(cur.a, cur.b, pts);
    results.push({ board: `(${cur.a},${cur.b})`, T: cur.T, npts: pts.length, ...r });
    cur = null;
  }
}
for (const r of results) console.log(`${r.board} T=${r.T} n=${r.npts} ok=${r.ok} quads=${r.quads} bad=${r.bad} badRat=${r.badRat}`);
const allOk = results.every(r => r.ok && r.npts === r.T);
console.log(`A7WITNESS_VERIFY ${allOk ? 'OK' : 'BAD'} ${results.length} witnesses`);
