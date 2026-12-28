'use strict';
// Tabulate mu2R3 (and mu2ab) by structural key: min(R), j, r -> value distribution
const fs = require('fs');
const file = process.argv[2] || 'off0d10_census.txt';
const which = process.argv[3] || 'mu2R3';
const lines = fs.readFileSync(file, 'utf8').trim().split('\n');
const groups = new Map();
for (const ln of lines) {
  const [ss, Xs, v] = ln.split(' ');
  const X = Xs.replace(/^\[|\]$/g, '').split(',').map(Number);
  const r = X.filter(x => x === 1).length;
  const Y = X.filter(x => x !== 1);
  if (Y.length === 0) continue;
  const mu = Y[Y.length - 1];
  if (mu !== 2) continue;
  const n2 = Y.filter(y => y === 2).length;
  const R = Y.filter(y => y !== 2);
  const isAb = R.length === 2;
  if (which === 'mu2ab' ? !isAb : isAb) continue;
  const minR = Math.min(...R);
  const maxR = Math.max(...R);
  const nRsmall = R.filter(y => y === 3).length;
  const key = 'j' + n2 + '|minR' + minR + '|r' + r;
  if (!groups.has(key)) groups.set(key, new Map());
  const g = groups.get(key);
  g.set(v, (g.get(v) || 0) + 1);
}
for (const k of [...groups.keys()].sort()) {
  const d = [...groups.get(k).entries()].sort((a, b) => a[0] - b[0]).map(([v, c]) => v + ':' + c).join(' ');
  console.log(k.padEnd(14), d);
}
