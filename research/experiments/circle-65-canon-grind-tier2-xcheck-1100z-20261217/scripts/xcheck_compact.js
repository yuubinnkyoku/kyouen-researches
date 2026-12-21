// xcheck_compact.js — 1130z公刊compact2（grindcompact2-part-00..03）と
// 1100zセッションの独立grind結果（0930z compact part-00..03 + 自セッションdelta 506行）の
// 全行照合。両者のcompact行集合が {i,c,m,l} 4タプルで完全一致することを機械検証する。
// 使い方: node scripts/xcheck_compact.js --theirs p00,p01,p02,p03 --mine q00,q01,q02,q03,q04
'use strict';
const fs = require('fs');
const args = process.argv.slice(2);
function opt(name) { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : null; }
function load(list) {
  const m = new Map();
  for (const p of list.split(',')) {
    for (const l of fs.readFileSync(p, 'utf8').split('\n')) {
      const t = l.trim(); if (!t) continue;
      const r = JSON.parse(t);
      if (m.has(r.i)) throw new Error('duplicate rep ' + r.i + ' in ' + p);
      m.set(r.i, r);
    }
  }
  return m;
}
const theirs = load(opt('--theirs'));
const mine = load(opt('--mine'));
let both = 0, onlyT = 0, onlyM = 0, valDiff = 0;
const sample = [];
for (const [i, r] of theirs) {
  const m = mine.get(i);
  if (!m) { onlyT++; if (sample.length < 10) sample.push({ i, side: 'only-theirs' }); continue; }
  both++;
  if (r.c !== m.c || r.m !== m.m || r.l !== m.l) { valDiff++; if (sample.length < 10) sample.push({ i, side: 'value', theirs: r, mine: m }); }
}
for (const [i] of mine) if (!theirs.has(i)) { onlyM++; if (sample.length < 10) sample.push({ i, side: 'only-mine' }); }
let sc = 0, sm = 0; for (const [, r] of theirs) { sc += r.c; sm += r.m; }
const out = { mode: 'xcheck-compact2-vs-1100z', theirsRows: theirs.size, mineRows: mine.size,
  both, onlyTheirs: onlyT, onlyMine: onlyM, valueDiffs: valDiff,
  allIdentical: both === theirs.size && theirs.size === mine.size && valDiff === 0 && onlyT === 0 && onlyM === 0,
  theirsSumClosed: sc, theirsSumClosedMultSum: sm, sample };
console.log(JSON.stringify(out, null, 1));
