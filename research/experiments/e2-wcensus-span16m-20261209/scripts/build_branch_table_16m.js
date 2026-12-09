// build_branch_table_16m.js: build a 110-branch table (same format as e2_branch_table_1m.log)
// from the big census log, for the extended same-field scan.
'use strict';
const fs = require('fs');
const B = BigInt;
function isqrtB(n) { if (n < 2n) return n; const bits = BigInt(n.toString(2).length); let x = 1n << (bits/2n + 1n); let y = (x + n/x) >> 1n; while (y < x) { x = y; y = (x + n/x) >> 1n; } return x; }
const gcdB = (x, y) => { x = x < 0n ? -x : x; y = y < 0n ? -y : y; while (y) { [x, y] = [y, x % y]; } return x; };
const census = fs.readFileSync(process.argv[2] || 'output/e2_w_census_span16m.log', 'utf8').split('\n');
const rows = new Map(); // branchKey -> {span, w, r, M, N, n}
for (const ln of census) {
  const m = ln.match(/^\((-?\d+),(-?\d+),(-?\d+),(\d+)\)$/);
  if (!m) continue;
  const d1 = B(m[1]), d2 = B(m[2]), r = B(m[3]), span = B(m[4]);
  const w = d1 - d2;
  const disc = (r*r - 9n*w*w) * (r*r - w*w + 8n);
  const s = isqrtB(disc);
  if (s*s !== disc) { console.log('disc not square!', ln); continue; }
  let M = r*r - 5n*w*w + 4n - s, N = r*r - 5n*w*w + 4n + s;
  const sgn = M < 0n ? 'neg' : 'pos';
  const aM = M < 0n ? -M : M, aN = N < 0n ? -N : N;
  const g0 = gcdB(aM, aN) || 1n;
  const Mr = aM/g0, Nr = aN/g0;
  const pm = isqrtB(Mr), qn = isqrtB(Nr);
  if (pm*pm !== Mr || qn*qn !== Nr) { console.log('non-square ratio!', ln); continue; }
  // order: p >= q (consistent labeling)
  const [p, q] = pm >= qn ? [pm, qn] : [qn, pm];
  const key = `${sgn}(${p},${q})`;
  if (!rows.has(key)) rows.set(key, { span, w, r, M: aM, N: aN, n: 0 });
  rows.get(key).n++;
}
const out = [`# branch table: ${rows.size} branches from big census (span<=16536848 box)`];
out.push('# columns: span | (w,r) | M:N reduced | branch (p,q) | #pts');
const sorted = [...rows.entries()].sort((a, b) => a[1].span < b[1].span ? -1 : a[1].span > b[1].span ? 1 : a[0] < b[0] ? -1 : 1);
for (const [k, v] of sorted) out.push(`${v.span} | (${v.w},${v.r}) | ${v.M}:${v.N} | ${k} | ${v.n}`);
fs.writeFileSync(process.argv[3] || 'output/e2_branch_table_16m.log', out.join('\n') + '\n');
console.log(`wrote ${rows.size} branches, ${sorted.reduce((s, [, v]) => s + v.n, 0)} point rows`);
