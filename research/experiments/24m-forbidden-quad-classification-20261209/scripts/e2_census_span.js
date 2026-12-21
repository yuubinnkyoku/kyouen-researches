// e2 off-line census: enumerate all integer points on the translation-invariant
// cubic D(d1,d2,d3)=0 within span <= SPAN, excluding the trapezoid line (d,d,0)
// and the collinear line (t,2t,3t). Standalone version of the census block in
// factor_e1_e2_24m.js (no brute-force model check) for large SPAN.
//
// D(d1,d2,d3) = (d1^2+1)(2d3-3d2) + (d2^2+4)(3d1-d3) + (d3^2+9)(d2-2d1) = 0
// For fixed (d1,d2): quadratic in d3:  A d3^2 + B d3 + C = 0 with
//   A = d2 - 2d1,  B = 2(d1^2+1) - (d2^2+4),  C = 3d1(d2^2+4) - 3d2(d1^2+1) + 9(d2-2d1)
// Usage: node e2_census_span.js [SPAN=1000]

const SPAN = parseInt(process.argv[2] || '1000');
const t0 = Date.now();
const pts = [];
for (let d1 = -SPAN; d1 <= SPAN; d1++) for (let d2 = -SPAN; d2 <= SPAN; d2++) {
  const A = d2 - 2 * d1, B = 2 * (d1 * d1 + 1) - (d2 * d2 + 4);
  const C = 3 * d1 * (d2 * d2 + 4) - 3 * d2 * (d1 * d1 + 1) + 9 * (d2 - 2 * d1);
  const roots = [];
  if (A === 0) { if (B !== 0 && C % B === 0) roots.push(-C / B); }
  else {
    const disc = B * B - 4 * A * C;
    if (disc >= 0) { const sq = Math.sqrt(disc); if (sq * sq === disc) {
      const n1 = -B + sq, n2 = -B - sq;
      if (n1 % (2 * A) === 0) roots.push(n1 / (2 * A));
      if (n2 % (2 * A) === 0) roots.push(n2 / (2 * A));
    } }
  }
  for (const d3 of roots) {
    if (Math.abs(d3) > SPAN) continue;
    const span = Math.max(0, d1, d2, d3) - Math.min(0, d1, d2, d3);
    if (span > SPAN) continue;
    pts.push([d1, d2, d3, span, d1 === d2 && d3 === 0, d2 === 2 * d1 && d3 === 3 * d1]);
  }
}
const off = pts.filter(p => !p[4] && !p[5]);
console.log(`# D=0 points span<=${SPAN}: total=${pts.length} trap=${pts.filter(p => p[4]).length} collinear=${pts.filter(p => p[5]).length} off=${off.length}`);
const bySpan = new Map();
for (const [, , , sp] of off) bySpan.set(sp, (bySpan.get(sp) || 0) + 1);
const spans = [...bySpan.keys()].sort((a, b) => a - b);
console.log(`# off-line points by span (span<=${SPAN}):`);
console.log(spans.map(s => `${s}:${bySpan.get(s)}`).join(' '));
// 全 off 点リスト (span順)
off.sort((a, b) => a[3] - b[3]);
console.log(`# off-line points (d1,d2,d3,span), ${off.length} total:`);
for (const p of off) console.log(`(${p[0]},${p[1]},${p[2]},${p[3]})`);
console.log(`# elapsed ${((Date.now() - t0) / 1000).toFixed(1)}s`);
