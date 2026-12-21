'use strict';
const { genQuads2d } = require('./twod_capacity3.js');
const a = +process.argv[2], b = +process.argv[3];
const t0 = Date.now();
const { quads, nCol, nCirc } = genQuads2d(a, b);
const cnt = { '1111': 0, '211': 0, '22': 0, '31': 0, '4': 0 };
const cntCol = { '1111': 0, '211': 0, '22': 0, '31': 0, '4': 0 }; // lines only
for (const [i, j, k, l] of quads) {
  const cols = [Math.floor(i/b), Math.floor(j/b), Math.floor(k/b), Math.floor(l/b)];
  const m = new Map();
  for (const c of cols) m.set(c, (m.get(c)||0)+1);
  const pat = [...m.values()].sort((x,y)=>y-x).join('');
  cnt[pat]++;
}
// per-point trigger list sizes for 1111-only vs all
const n = a*b;
const trigAll = new Array(n).fill(0), trig1111 = new Array(n).fill(0);
for (const [i, j, k, l] of quads) {
  const cols = [Math.floor(i/b), Math.floor(j/b), Math.floor(k/b), Math.floor(l/b)];
  const m = new Map();
  for (const c of cols) m.set(c, (m.get(c)||0)+1);
  const pat = [...m.values()].sort((x,y)=>y-x).join('');
  for (const p of [i,j,k,l]) { trigAll[p]++; if (pat === '1111') trig1111[p]++; }
}
const sum = arr => arr.reduce((x,y)=>x+y,0);
console.log(`(${a},${b}) n=${n} quads=${quads.length} (col=${nCol} circ=${nCirc})`);
console.log('patterns:', JSON.stringify(cnt));
console.log(`trig entries: all=${sum(trigAll)} 1111only=${sum(trig1111)} ratio=${(sum(trig1111)/sum(trigAll)).toFixed(3)}`);
console.log(`ms=${Date.now()-t0}`);
