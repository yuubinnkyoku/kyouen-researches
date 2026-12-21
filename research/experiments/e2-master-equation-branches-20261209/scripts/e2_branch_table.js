// e2_branch_table.js: for every census class (w,r), compute (M,N), reduce M:N, extract square-ratio (p,q),
// derive the branch generalized-Pell equation, and group classes by branch.
// Usage: node e2_branch_table.js <census.log> > branch_table.txt
const fs = require('fs');
const raw = fs.readFileSync(process.argv[2] || '/tmp/census60.log', 'utf8').split('\n').filter(l => l.startsWith('('));
const pts = raw.map(l => { const a = l.replace(/[() ]/g, '').split(',').map(Number); return [a[0], a[1], a[2], a[3]]; });
const isqrt = n => { if (n < 2n) return n; let x = BigInt(Math.floor(Math.sqrt(Number(n)))); if (x < 1n) x = 1n; while (x*x > n) x--; while ((x+1n)*(x+1n) <= n) x++; return x; };
const gcd = (a, b) => { a = a<0n?-a:a; b = b<0n?-b:b; while (b) { [a, b] = [b, a % b]; } return a; };
const classes = new Map();
for (const p of pts) {
  const [d1, d2, r] = p, w = d1 - d2;
  const key = `${w},${r}`;
  if (!classes.has(key)) classes.set(key, { w, r, pts: [] });
  classes.get(key).pts.push(p);
}
const isSq = n => { if (n < 0n) return null; const s = isqrt(n); return s*s === n ? s : null; };
const rows = [];
for (const cl of classes.values()) {
  const { w, r } = cl, W = BigInt(w), R = BigInt(r);
  const disc = (R*R - 9n*W*W) * (R*R - W*W + 8n);
  const s = isqrt(disc);
  const c = W*W + 1n, X = R*R - 9n*W*W;
  const M = X + 4n*c - s, N = X + 4n*c + s;
  const g = gcd(M, N);
  const m = M/g, n = N/g;
  const pm = isSq(m < 0n ? -m : m), qn = isSq(n < 0n ? -n : n);
  let branch = null, pell = null;
  if (pm && qn) {
    const p = pm, q = qn, PQ = p*q;
    // negative ratio: (9pq-2(p+q)^2) w^2 - pq r^2 = 2(p+q)^2 ; positive: (9pq+2(p-q)^2) w^2 - pq r^2 = -2(p-q)^2
    if (M < 0n) { const A = 9n*PQ - 2n*(p+q)*(p+q), B = PQ, C = 2n*(p+q)*(p+q); branch = `neg(${p},${q})`; pell = `${A}w^2 - ${B}r^2 = ${C}`; }
    else { const A = 9n*PQ + 2n*(p-q)*(p-q), B = PQ, C = 2n*(p-q)*(p-q); branch = `pos(${p},${q})`; pell = `${A}w^2 - ${B}r^2 = -${C}`; }
  } else {
    branch = `nonsquare(${m<0n?'-':''}${m<0n?-m:m}:${n<0n?'-':''}${n<0n?-n:n})`;
  }
  const span = cl.pts[0][3];
  rows.push({ w, r, span, M: M.toString(), N: N.toString(), branch, pell, npts: cl.pts.length });
}
rows.sort((a, b) => a.span - b.span || a.w - b.w);
console.log(`# branch table: ${rows.length} classes from ${pts.length} points`);
console.log(`# columns: span | (w,r) | M:N reduced | branch (p,q) | Pell equation | #pts`);
const byBranch = new Map();
for (const row of rows) {
  console.log(`${row.span} | (${row.w},${row.r}) | ${row.M}:${row.N} | ${row.branch} | ${row.pell} | ${row.npts}`);
  if (!byBranch.has(row.pell || row.branch)) byBranch.set(row.pell || row.branch, []);
  byBranch.get(row.pell || row.branch).push(row);
}
console.log(`\n# branch summary (${byBranch.size} distinct branch equations):`);
for (const [pell, list] of [...byBranch.entries()].sort((a, b) => b[1].length - a[1].length)) {
  console.log(`[${list.length} classes] ${pell}: spans ${list.map(x => x.span).join(',')}`);
}
