'use strict';
const fs = require('fs');
function classOf(X) {
  const r = X.filter(x => x === 1).length;
  if (r === X.length) return 'ones';
  const Y = X.filter(x => x !== 1);
  const mu = Y[Y.length - 1];
  if (Y.length === 1) return 'm';
  if (Y.every(y => y === 2)) return '2j';
  if (Y.every(y => y === 3)) return '3j';
  if (mu >= 5) return 'mu5+';
  if (mu === 4) return 'mu4';
  if (mu === 3) return Y.filter(y => y === 3).length === 1 ? 'mu3n1' : 'mu3R';
  const Rr = Y.filter(y => y !== 2);
  return Rr.length === 1 ? 'mu2a' : (Rr.length === 2 ? 'mu2ab' : 'mu2R3');
}
const file = process.argv[2];
const cls = process.argv[3];
const rr = parseInt(process.argv[4]);
const lines = fs.readFileSync(file, 'utf8').trim().split('\n');
const rows = [];
for (const ln of lines) {
  const [ss, Xs, v] = ln.split(' ');
  const X = Xs.replace(/^\[|\]$/g, '').split(',').map(Number);
  if (classOf(X) !== cls) continue;
  if (X.filter(x => x === 1).length !== rr) continue;
  rows.push({ s: parseInt(ss), X: Xs, v: parseInt(v) });
}
rows.sort((a, b) => a.s - b.s || (a.X < b.X ? -1 : 1));
for (const row of rows) console.log('s' + row.s + ' ' + row.X + ' v' + row.v);
console.log('n=' + rows.length);
