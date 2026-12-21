'use strict';
// compare44.js — recompute the atlas-style universe classification (always/
// sometimes/never below by exact BigInt value comparison over all window spots)
// and diff against famatlas k=23 lists. Also cross-check achieved forms.
const fs = require('fs');
const K = 23;
const pre = JSON.parse(fs.readFileSync('outputs/prescan44.json', 'utf8'));
const atlas = JSON.parse(fs.readFileSync('famatlas-k23.json', 'utf8'))['23'];
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const z = [BigInt(A), BigInt(B)]; let x = 1n, y = 0n;
    for (let i = 0; i < 2 * r; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; }
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (y - x));
    names.push('g' + (2 * r)); vals.push(np * (y + x));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}
function atomName(i) { return i === 2 * K ? '1' : (i % 2 === 0 ? 'f' : 'g') + (2 * (Math.floor(i / 2) + 1)); }
const singles = [], pairs = [];
for (let i = 0; i <= 2 * K; i++) for (const c of [1, 2, -1, -2]) singles.push({ name: (c === 1 ? '+' : c === -1 ? '-' : (c > 0 ? '+' : '') + c) + atomName(i), terms: [[i, c]] });
for (let i = 0; i <= 2 * K; i++) for (let j = i + 1; j <= 2 * K; j++) for (const [c1, c2] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) pairs.push({ name: (c1 > 0 ? '+' : '-') + atomName(i) + (c2 > 0 ? '+' : '-') + atomName(j), terms: [[i, c1], [j, c2]] });
const all = singles.concat(pairs);
console.error('universe size:', all.length);
let allOK = true;
const report = { script: 'compare44.js', universe: all.length, windows: {} };
for (const [wname, awn] of [['epminus', 'ep-'], ['epplus', 'ep+']]) {
  const w = pre.windows[wname];
  const spots = w.perSpot.map(s => [s.A, s.B]);
  const boxIdx = wname === 'epminus' ? [1, 45] : [44, 45];
  const belowCount = new Map();
  for (const [A, B] of spots) {
    const at = atoms(A, B);
    const pin = at.vals[boxIdx[0]] + at.vals[boxIdx[1]];
    for (const f of all) {
      let v = 0n; for (const [i, c] of f.terms) v += at.vals[i] * BigInt(c);
      if (v < pin) belowCount.set(f.name, (belowCount.get(f.name) || 0) + 1);
    }
  }
  const mine = { always: [], conditional: [], never: [] };
  for (const f of all) {
    const c = belowCount.get(f.name) || 0;
    if (c === spots.length) mine.always.push(f.name);
    else if (c === 0) mine.never.push(f.name);
    else mine.conditional.push({ form: f.name, below: c, above: spots.length - c });
  }
  const a = atlas[awn];
  const aAlways = new Set(a.always), aCond = new Map(a.conditional.map(c => [c.form, c]));
  const mAlways = new Set(mine.always);
  const onlyAtlasAlways = a.always.filter(x => !mAlways.has(x));
  const onlyMineAlways = mine.always.filter(x => !aAlways.has(x));
  const mCond = new Map(mine.conditional.map(c => [c.form, c]));
  const condDiff = [];
  for (const [form, c] of mCond) { const ac = aCond.get(form); if (!ac || ac.below !== c.below) condDiff.push([form, 'mine', c.below, 'atlas', ac && ac.below]); }
  for (const [form, c] of aCond) if (!mCond.has(form)) condDiff.push([form, 'atlas-only', c.below]);
  const ok = onlyAtlasAlways.length === 0 && onlyMineAlways.length === 0 && condDiff.length === 0 &&
    mine.never.length === a.neverCount && mine.always.length === a.always.length && mine.conditional.length === a.conditional.length;
  if (!ok) allOK = false;
  report.windows[wname] = {
    spots: spots.length,
    mine: { always: mine.always.length, conditional: mine.conditional.length, never: mine.never.length },
    atlas: { always: a.always.length, conditional: a.conditional.length, never: a.neverCount },
    onlyAtlasAlways, onlyMineAlways, conditionalDiffs: condDiff,
    match: ok,
  };
  console.error('=== ' + wname + ' ===');
  console.error('mine: always', mine.always.length, 'cond', mine.conditional.length, 'never', mine.never.length);
  console.error('atlas: always', a.always.length, 'cond', a.conditional.length, 'never', a.neverCount);
  console.error('in atlas always but not mine (' + onlyAtlasAlways.length + '):', JSON.stringify(onlyAtlasAlways.slice(0, 30)));
  console.error('in mine always but not atlas (' + onlyMineAlways.length + '):', JSON.stringify(onlyMineAlways.slice(0, 30)));
  console.error('conditional diffs:', JSON.stringify(condDiff));
}
report.allOK = allOK;
console.log(JSON.stringify(report));
