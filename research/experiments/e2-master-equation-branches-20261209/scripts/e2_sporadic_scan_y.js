// e2_sporadic_scan_y.js — d2-direction fiber scan on fixed roots r (d3 = r).
// For fixed r, D(d1,d2,r)=0 is a quadratic in d1:
//   A1 = 2r - 3d2,  B1 = 3d2^2 - 2r^2 - 6,  C1 = -r*d2^2 + r^2*d2 + 6d2 - 2r
//   disc1(d2) = 9d2^4 - 12r*d2^3 + (8r^2+36)*d2^2 - (8r^3+72r)*d2 + (4r^4+40r^2+36)
// Scan d2 in [-B,B], exact BigInt. Points with span>30000 are NEW.
// Usage: node e2_sporadic_scan_y.js B r1 r2 ...
const B = parseInt(process.argv[2] || '1000000');
const ROOTS = process.argv.slice(3).map(Number);
const Dc = (d1, d2, d3) => (d1 * d1 + 1n) * (2n * d3 - 3n * d2) + (d2 * d2 + 4n) * (3n * d1 - d3) + (d3 * d3 + 9n) * (d2 - 2n * d1);
function isqrt(n) { if (n < 2n) return n; let x = BigInt(Math.floor(Math.sqrt(Number(n)))); if (x < 1n) x = 1n; while (x * x > n) x--; while ((x + 1n) * (x + 1n) <= n) x++; return x; }
function scanRootY(r) {
  const R = BigInt(r), r2 = R * R, r3 = r2 * R, r4 = r2 * r2;
  const pts = [];
  for (let d2 = -B; d2 <= B; d2++) {
    const y = BigInt(d2), y2 = y * y;
    const disc = 9n * y2 * y2 - 12n * R * y * y2 + (8n * r2 + 36n) * y2 - (8n * r3 + 72n * R) * y + (4n * r4 + 40n * r2 + 36n);
    if (disc < 0n) continue;
    const k = isqrt(disc);
    if (k * k !== disc) continue;
    const A1 = 2n * R - 3n * y, B1 = 3n * y2 - 2n * r2 - 6n;
    if (A1 === 0n) {
      const C1 = -R * y2 + r2 * y + 6n * y - 2n * R;
      if (B1 !== 0n && C1 % B1 === 0n) pts.push([-C1 / B1, d2]);
      continue;
    }
    const den = 2n * A1;
    for (const num of [-B1 + k, -B1 - k]) if (num % den === 0n) pts.push([num / den, d2]);
  }
  const out = [];
  for (const [d1, d2] of pts) {
    if (r % 3 === 0 && d2 === 2 * r / 3 && Number(d1) === r / 3) continue;
    const d1n = Number(d1), d2n = Number(d2);
    const arr = [0, d1n, d2n, r];
    const span = Math.max(...arr) - Math.min(...arr);
    if (span === 0) continue;
    const dv = Dc(BigInt(d1n), BigInt(d2n), BigInt(r));
    if (dv !== 0n) { console.log(`# SANITY FAIL (${d1n},${d2n},${r})`); continue; }
    out.push([d1n, d2n, r, span]);
  }
  return out;
}
const t0 = Date.now();
console.log(`# e2_sporadic_scan_y (d2-scan) B=${B} roots=${ROOTS.length}: ${ROOTS.join(',')}`);
for (const r of ROOTS) {
  const ts = Date.now();
  const pts = scanRootY(r);
  const known = pts.filter(p => p[3] <= 30000), news = pts.filter(p => p[3] > 30000);
  console.log(`## r=${r}: ${pts.length} pts (${known.length} known-span<=30000, ${news.length} NEW) [${((Date.now() - ts) / 1000).toFixed(1)}s]`);
  for (const p of pts) console.log(`  (${p[0]},${p[1]},${p[2]},span ${p[3]})${p[3] > 30000 ? ' NEW' : ''}`);
}
console.log(`# total ${((Date.now() - t0) / 1000).toFixed(1)}s`);
