'use strict';
// analyze44.js — (4,4)@8 technique-extension probe (K2188 未解決①).
// Same 4-step machinery at the first 4-column gap cell cap(4,4)=7=B−1.
// Profiles of 8 points in 4 columns (<=3 each): {3,3,2,0} (SC=7>5 pigeonhole
// kill), {3,3,1,1} (6>5 kill), {3,2,2,1} (SC=5=2b-3 forced partition),
// {2,2,2,2} (SC=4<5 slack 1).  Records survivors and kill-quad types.
const { forbidden4, forbidden4_rat } = require('./ablib.js');
function quadsBad(S) {
  const n = S.length, out = [];
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let k = j+1; k < n; k++) for (let l = k+1; l < n; l++) {
    const q = [S[i], S[j], S[k], S[l]];
    const qz = q.map(p => [p[0], p[1], 0]);
    if (forbidden4(qz[0], qz[1], qz[2], qz[3])) { out.push({ q, kind: 'forbidden4' }); continue; }
    if (forbidden4_rat(qz[0], qz[1], qz[2], qz[3])) out.push({ q, kind: 'forbidden4_rat' });
  }
  return out;
}
function colType(q) { const c = {}; for (const p of q) c[p[0]] = (c[p[0]]||0)+1; return Object.values(c).sort((a,b)=>b-a).join('+'); }
function* subs(arr, k) { if (k===0) { yield []; return; } for (let i=0;i<=arr.length-k;i++) for (const t of subs(arr.slice(i+1),k-1)) yield [arr[i],...t]; }
const a = 4, b = 4, T = 8;
const cells = []; for (let x = 0; x < a; x++) for (let y = 0; y < b; y++) cells.push([x, y]);
let total = 0, profOk = 0, survivors = 0, allInv = 0;
const profileCount = {}, killTypes = {}; const only1111 = [];
for (const sub of subs(cells.map((_, i) => i), T)) {
  total++;
  const S = sub.map(i => cells[i]);
  const cnt = Array(a).fill(0); for (const p of S) cnt[p[0]]++;
  if (cnt.some(c => c > 3)) continue;
  profOk++;
  const sums = Array.from({ length: a }, () => []);
  for (let x = 0; x < a; x++) { const ys = S.filter(p => p[0] === x).map(p => p[1]);
    for (let i = 0; i < ys.length; i++) for (let j = i + 1; j < ys.length; j++) sums[x].push(ys[i] + ys[j]); }
  if (sums.reduce((s, v) => s + v.length, 0) > 2 * b - 3) continue;
  let dis = true;
  for (let x = 0; x < a; x++) for (let y = x + 1; y < a; y++) if (sums[x].some(s => sums[y].includes(s))) dis = false;
  if (!dis) continue;
  survivors++;
  const prof = cnt.slice().sort((p, q) => q - p).join('+');
  profileCount[prof] = (profileCount[prof] || 0) + 1;
  const bad = quadsBad(S);
  if (bad.length === 0) throw new Error('VALID 8-SET FOUND — contradicts cap(4,4)=7');
  allInv++;
  for (const t of new Set(bad.map(e => colType(e.q)))) killTypes[t] = (killTypes[t] || 0) + 1;
  if (!bad.some(e => colType(e.q) === '2+1+1')) {
    only1111.push({ config: S.map(p => p.join(',')), kills: [...new Set(bad.map(e => e.q.map(p => p.join(',')).join(';')))] });
  }
}
const out = { a, b, T, total, profOk, survivors, allInv, profileCount, killTypes, only1111count: only1111.length, only1111 };
console.log(JSON.stringify({ total, profOk, survivors, allInv, profileCount, killTypes, only1111count: only1111.length }, null, 1));
require('fs').writeFileSync(__dirname + '/../output/output_44.json', JSON.stringify(out, null, 1));
