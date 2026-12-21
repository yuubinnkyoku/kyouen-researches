// analyze_d2_node.js <m> <jsonl> — streaming D2 orbit / stabilizer analysis for
// a q=6 level census list (memory-safe for the 3.6M-line m=11 s=19 list).
// Same D2 group (V: x->m-1-x, H: y->3-y) and orbit-size semantics as the
// published analyze_mu6p1.py.
'use strict';
const fs = require('fs');
const m = parseInt(process.argv[2]), fn = process.argv[3];
const key = rows => rows.map(r => r.join('.')).join('|');
const transforms = rows => {
  const S = [];
  for (let y = 0; y < 4; y++) S.push(rows[y].slice());
  const out = new Set();
  for (const fx of [false, true]) for (const fy of [false, true]) {
    const t = [[], [], [], []];
    for (let y = 0; y < 4; y++) for (const x of rows[y]) {
      t[fy ? 3 - y : y].push(fx ? m - 1 - x : x);
    }
    for (const r of t) r.sort((a, b) => a - b);
    out.add(key(t));
  }
  return out;
};
const seen = new Set();
const orbitSizes = { 1: 0, 2: 0, 4: 0 };
const stab = { 1: 0, 2: 0, 4: 0 };
let n = 0;
const prof = {};
const def = {};
let outer1 = 0, inner1 = 0, twoDef = 0;
const rl = require('readline').createInterface({ input: fs.createReadStream(fn) });
rl.on('line', line => {
  if (!line.trim()) return;
  const w = JSON.parse(line);
  n++;
  const p = w.rows.map(r => r.length);
  const pk = p.join(',');
  prof[pk] = (prof[pk] || 0) + 1;
  const d = p.map((v, i) => v < 5 ? i : -1).filter(i => i >= 0);
  const dk = d.length + ':' + d.map(i => p[i]).sort((a, b) => a - b).join(',');
  def[dk] = (def[dk] || 0) + 1;
  if (d.length === 1) { if (d[0] === 0 || d[0] === 3) outer1++; else inner1++; }
  else twoDef++;
  const k = key(w.rows);
  if (!seen.has(k)) {
    const o = transforms(w.rows);
    orbitSizes[o.size] = (orbitSizes[o.size] || 0) + 1;
    for (const t of o) seen.add(t);
  }
  // stabilizer order: count among the FOUR transforms (with multiplicity),
  // not the deduped set — a size-2 orbit has stabilizer order 2.
  const S = w.rows;
  let same = 0;
  for (const fx of [false, true]) for (const fy of [false, true]) {
    const t = [[], [], [], []];
    for (let y = 0; y < 4; y++) for (const x of S[y]) t[fy ? 3 - y : y].push(fx ? m - 1 - x : x);
    for (const r of t) r.sort((a, b) => a - b);
    if (key(t) === k) same++;
  }
  stab[same] = (stab[same] || 0) + 1;
});
rl.on('close', () => {
  console.log(JSON.stringify({ m, file: fn, solutions: n,
    profiles: prof, deficiency: def, single_deficient_outer: outer1,
    single_deficient_inner: inner1, two_deficient: twoDef,
    d2_orbits: orbitSizes, stabilizers: stab }));
});
