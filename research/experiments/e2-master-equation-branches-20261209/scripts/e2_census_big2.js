// Exact e2 census for large SPAN: double pass + BigInt exact verification.
// disc(d1,d2) = B^2 - 4AC can exceed 2^53 for SPAN > ~3500, so:
//   pass 1 (double): find candidate (d1,d2) where disc is within TOL of a square
//   pass 2 (BigInt): exact disc, exact square test, exact roots
// Usage: node e2_census_big.js SPAN
const SPAN = parseInt(process.argv[2] || '10000');
const TOL = Math.ceil(Math.pow(SPAN, 4) * 1e-14) + 8192; // covers double ulp of disc ~ O(S^4)
const t0 = Date.now();
const cands = [];
for (let d1 = -SPAN; d1 <= SPAN; d1++) {
  const d1sq = d1 * d1;
  for (let d2 = -SPAN; d2 <= SPAN; d2++) {
    const A = d2 - 2 * d1, B = 2 * (d1sq + 1) - (d2 * d2 + 4);
    if (A === 0) {
      // linear: d3 = -C/B must be integer; C can be large but < 2^53 for SPAN=1e5? C ~ 3*d1*d2^2 ~ 3e15 at 1e5. exact in double up to ~1e6 span. handle directly
      const C = 3 * d1 * (d2 * d2 + 4) - 3 * d2 * (d1sq + 1) + 9 * (d2 - 2 * d1);
      if (B !== 0 && C % B === 0) cands.push([d1, d2, -C / B, 0]); // 4th = root already known
      continue;
    }
    const C = 3 * d1 * (d2 * d2 + 4) - 3 * d2 * (d1sq + 1) + 9 * (d2 - 2 * d1);
    const disc = B * B - 4 * A * C;
    if (disc < -TOL) continue; // guard: float disc can round below 0 when true disc is a tiny perfect square
    const sq = Math.sqrt(disc);
    const k = Math.round(sq);
    if (Math.abs(k * k - disc) < TOL) cands.push([d1, d2, 0, disc]);
  }
}
console.log(`# pass1 candidates: ${cands.length} (${((Date.now()-t0)/1000).toFixed(1)}s)`);
// pass 2: exact BigInt verification
const pts = [];
for (const [d1, d2, d3known, discD] of cands) {
  if (d3known !== 0 || discD === 0) { // A==0 linear case (discD===0 marker)
    if (d3known !== 0) { const d3 = d3known; push(d1, d2, d3); }
    continue;
  }
  const A = BigInt(d2 - 2 * d1), B = BigInt(2 * (d1 * d1 + 1) - (d2 * d2 + 4));
  const C = BigInt(3 * d1 * (d2 * d2 + 4) - 3 * d2 * (d1 * d1 + 1) + 9 * (d2 - 2 * d1));
  const disc = B * B - 4n * A * C;
  if (disc < 0n) continue;
  // integer sqrt
  let x = BigInt(Math.floor(Math.sqrt(Number(disc))));
  if (x * x < disc) { while (x * x < disc) x++; } else { while (x > 0n && (x - 1n) * (x - 1n) >= disc) x--; }
  if (x * x !== disc) continue;
  const n1 = -B + x, n2 = -B - x, dnm = 2n * A;
  for (const n of [n1, n2]) if (n % dnm === 0n) push(d1, d2, Number(n / dnm));
}
function push(d1, d2, d3) {
  if (Math.abs(d3) > SPAN) return;
  const span = Math.max(0, d1, d2, d3) - Math.min(0, d1, d2, d3);
  if (span > SPAN || span === 0) return;
  if ((d1 === d2 && d3 === 0) || (d2 === 2 * d1 && d3 === 3 * d1)) return;
  pts.push([d1, d2, d3, span]);
}
// dedupe (both roots may coincide when disc=0)
const seen = new Set(); const off = [];
for (const p of pts) { const k = p.join(','); if (!seen.has(k)) { seen.add(k); off.push(p); } }
off.sort((a, b) => a[3] - b[3]);
console.log(`# D=0 off-line points span<=${SPAN}: ${off.length} (elapsed ${((Date.now()-t0)/1000).toFixed(1)}s)`);
const bySpan = new Map();
for (const [, , , sp] of off) bySpan.set(sp, (bySpan.get(sp) || 0) + 1);
console.log(`# by span: ${[...bySpan.keys()].sort((a,b)=>a-b).map(s => `${s}:${bySpan.get(s)}`).join(' ')}`);
// fibers: group by (d1,d2)
const fib = new Map();
for (const p of off) { const k = p[0] + ',' + p[1]; if (!fib.has(k)) fib.set(k, []); fib.get(k).push(p[2]); }
// root pair multiset
const rp = new Map();
for (const [, v] of fib) { const k = v.sort((a, b) => a - b).join('|'); rp.set(k, (rp.get(k) || 0) + 1); }
console.log(`# root pairs (d3 roots per fiber): ${[...rp.keys()].length} distinct`);
for (const [k, c] of [...rp.entries()].sort((a, b) => parseInt(a[0].split('|')[0]) - parseInt(b[0].split('|')[0]))) console.log(`  roots (${k}): ${c} fibers`);
for (const p of off) console.log(`(${p[0]},${p[1]},${p[2]},${p[3]})`);
