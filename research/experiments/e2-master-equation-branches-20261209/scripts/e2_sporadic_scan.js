// e2_sporadic_scan.js — targeted fiber scans on fixed roots r (d3 = r).
// For fixed r, D(d1,d2,r)=0 is a quadratic in d2:
//   A2*d2^2 + B2*d2 + C2 = 0
//   A2 = 3d1 - r,  B2 = r^2 + 6 - 3d1^2,  C2 = 2(r*d1^2 - d1*r^2 - 3d1 - r)
//   disc(d1) = 9d1^4 - 24r*d1^3 + (26r^2+36)*d1^2 - 8r^3*d1 + (r^4+4r^2+36)
// Scan d1 in [-B,B], exact BigInt perfect-square test, integer roots.
// Points with span > 30000 are NEW (beyond the published span<=30000 census).
// Usage: node e2_sporadic_scan.js B r1 r2 ...   (B default 1000000)
const B = parseInt(process.argv[2] || '1000000');
const ROOTS = process.argv.slice(3).map(Number);

const Dc = (d1, d2, d3) => (d1 * d1 + 1n) * (2n * d3 - 3n * d2) + (d2 * d2 + 4n) * (3n * d1 - d3) + (d3 * d3 + 9n) * (d2 - 2n * d1);

function isqrt(n) { // n >= 0 BigInt
  if (n < 2n) return n;
  let x = BigInt(Math.floor(Math.sqrt(Number(n))));
  if (x < 1n) x = 1n;
  while (x * x > n) x--;
  while ((x + 1n) * (x + 1n) <= n) x++;
  return x;
}

function scanRoot(r) {
  const R = BigInt(r);
  const r2 = R * R, r3 = r2 * R, r4 = r2 * r2;
  const pts = [];
  for (let d1 = -B; d1 <= B; d1++) {
    const x = BigInt(d1), x2 = x * x;
    const disc = 9n * x2 * x2 - 24n * R * x * x2 + (26n * r2 + 36n) * x2 - 8n * r3 * x + (r4 + 4n * r2 + 36n);
    if (disc < 0n) continue;
    const k = isqrt(disc);
    if (k * k !== disc) continue;
    const A2 = 3n * x - R, B2 = r2 + 6n - 3n * x2;
    if (A2 === 0n) {
      // linear: B2*d2 + C2 = 0, C2 = 2(r*d1^2 - d1*r^2 - 3d1 - r)
      const C2 = 2n * (R * x2 - x * r2 - 3n * x - R);
      if (B2 !== 0n && C2 % B2 === 0n) pts.push([d1, -C2 / B2]);
      continue;
    }
    const den = 2n * A2;
    for (const num of [-B2 + k, -B2 - k]) if (num % den === 0n) pts.push([d1, num / den]);
  }
  // filter excluded collinear line (t,2t,3t): d3=r=3t -> (r/3, 2r/3); trapezoid line needs d3=0
  const out = [];
  for (const [d1, d2] of pts) {
    if (r % 3 === 0 && d1 === r / 3 && Number(d2) === 2 * r / 3) continue;
    const d1n = Number(d1), d2n = Number(d2);
    const arr = [0, d1n, d2n, r];
    const span = Math.max(...arr) - Math.min(...arr);
    if (span === 0) continue;
    // exact D check (sanity)
    const dv = Dc(BigInt(d1n), BigInt(d2n), BigInt(r));
    if (dv !== 0n) { console.log(`# SANITY FAIL (${d1n},${d2n},${r})`); continue; }
    out.push([d1n, d2n, r, span]);
  }
  return out;
}

const t0 = Date.now();
console.log(`# e2_sporadic_scan B=${B} roots=${ROOTS.length}: ${ROOTS.join(',')}`);
for (const r of ROOTS) {
  const ts = Date.now();
  const pts = scanRoot(r);
  const known = pts.filter(p => p[3] <= 30000), news = pts.filter(p => p[3] > 30000);
  console.log(`## r=${r}: ${pts.length} pts (${known.length} known-span<=30000, ${news.length} NEW) [${((Date.now() - ts) / 1000).toFixed(1)}s]`);
  for (const p of pts) console.log(`  (${p[0]},${p[1]},${p[2]},span ${p[3]})${p[3] > 30000 ? ' NEW' : ''}`);
}
console.log(`# total ${((Date.now() - t0) / 1000).toFixed(1)}s`);
