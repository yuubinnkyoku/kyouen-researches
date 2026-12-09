// e2_w_census_big.js: blocked-memory complete census of off-line classes for large W.
// Same mathematics as K1944's e2_w_census.js (divisor-pair parametrization MN=16(w^2+1)^2,
// r^2=(M+N)/2+5w^2-4, d2=[(r-w)(r-3w)+-s]/(2(r-3w)), BigInt D=0 verification, exclusion lines).
// Scale-up changes (each proven not to lose solutions; validated at W=1e6,R=2e6 against the
// published K1944 census: 420/420 points identical, divisor-square test count identical):
//   (1) BLOCKED sieve marking: primes and sqrt(-1) roots computed once; per-w factor lists
//       built block by block, memory O(BLOCK).
//   (2) THREE-STAGE candidate filter before exact BigInt work:
//       Stage 1 (float): M0 = (16*c*c)/N with relative error <= ~5e-16. A solution needs
//         sgn=+1 (M,N>0): M <= 2R^2        (from r^2=(M+N)/2+5w^2-4 <= R^2)
//         sgn=-1 (M,N<0): |M| <= 10w^2-8   (from r^2=5w^2-4-(|M|+N)/2 >= 0)
//       Skip when M0 exceeds the bound by (1+1e-9) relative + 1e6 absolute (float error
//       of the bounds themselves is <= ~100 at this scale, covered by the slack).
//       Stage 2 (float): r2f = +-(M0+N)/2 + (5w^2-4) with margin = M0*1e-15 + 1e6;
//       skip when r2f outside [-margin, R^2+margin]. In-band M0 <= ~1.1e16, so the float
//       error of r2f is <= ~3, far below the margin.
//       Stage 3 (exact BigInt): M = 16c^2/N exactly, M >= N, parity, exact
//       0 <= r^2 <= R^2, integer sqrt, then the reconstruction + D=0 BigInt check.
//   (3) Divisor enumeration break bound NmaxHi = 2R^2 + 1e10: the float break comparison
//       in the divisor generator can be off by <= ~4e6 at this scale; 1e10 > 4e6, so no
//       divisor <= 2R^2 is ever missed. Extras above 2R^2 are harmless (stage-1/3 filter).
//   (4) Box completeness criterion (for choosing R given W): every solution in the box
//       |w|<=W, |r|<=R has N <= (10w^2-8)/3 <= (10W^2-8)/3 (N<=|M| and r^2>=0), so the
//       enumeration is complete for the box iff 2R^2 >= (10W^2-8)/3, i.e. R >= 1.291*W.
//       Span completeness: a point with span <= S has |w| <= 2S, |r| <= S (K1945 T9), so
//       W=2S, R>=2.583*S makes the census complete for span <= S.
// Usage: node e2_w_census_big.js W R [BLOCK] > census.log 2> progress.log
'use strict';
const W = BigInt(process.argv[2] || '1000000');
const R = BigInt(process.argv[3] || '2000000');
const BLOCK = Number(process.argv[4] || '2000000');
const Wn = Number(W), Rn = Number(R);
const R2max = Rn * Rn;                 // exact (R <= 1e8 -> R^2 <= 1e16... require < 2^53)
if (R2max >= 9e15) throw new Error('R too large for float-exact R^2');
const Nmax = 2 * R2max;                // exact
const NmaxHi = Nmax + 1e10;            // break bound with provable slack
// box completeness check
if (Nmax < (10 * Wn * Wn - 8) / 3) process.stderr.write('WARNING: box incomplete (need R >= 1.291*W)\n');

// --- sieve primes <= 2W (computed once) ---
const LIM = 2 * Wn + 10;
if (LIM > 1.4e8) throw new Error('W too large for this script');
const comp = new Uint8Array(LIM);
const primes = [];
for (let i = 2; i < LIM; i++) { if (!comp[i]) { primes.push(i); for (let j = 2*i; j < LIM; j += i) comp[j] = 1; } }
const NP = primes.length;

// --- sqrt(-1) mod p, computed once per prime (p = 2 or p % 4 == 1) ---
function powmod(a, e, m) { a %= m; let r = 1; while (e) { if (e & 1) r = r*a % m; a = a*a % m; e >>= 1; } return r; }
const root1 = new Int32Array(NP), root2 = new Int32Array(NP);
for (let pi = 0; pi < NP; pi++) {
  const p = primes[pi];
  if (p === 2) { root1[pi] = 1; continue; }
  if (p % 4 !== 1) continue;
  let q = p - 1, s = 0; while (q % 2 === 0) { q /= 2; s++; }
  let z = 2; while (powmod(z, (p-1)/2, p) !== p-1) z++;
  let m = s, c = powmod(z, q, p), t = powmod(p-1, q, p), r = powmod(p-1, (q+1)/2, p);
  while (t !== 1) { let i = 0, t2 = t; while (t2 !== 1) { t2 = t2*t2 % p; i++; } let b = c; for (let k = 0; k < m-i-1; k++) b = b*b % p; m = i; c = b*b % p; t = t*c % p; r = r*b % p; }
  root1[pi] = r; root2[pi] = p - r;
}

// --- helpers ---
const isqrtN = n => { if (n < 2) return n; let x = Math.floor(Math.sqrt(n)); while (x*x > n) x--; while ((x+1)*(x+1) <= n) x++; return x; };
const isSquare = n => { if (n < 0) return null; const s = isqrtN(n); return s*s === n ? s : null; };
const Dfun = (a, b, c) => (a*a + 1n) * (2n*c - 3n*b) + (b*b + 4n) * (3n*a - c) + (c*c + 9n) * (b - 2n*a);

const found = [];
let nDivTests = 0;      // exact BigInt r^2 square tests (same semantics as K1944 script)
let nStage3 = 0;
const total = 2 * Wn + 1;
const WnOff = Wn; // idx -> w = idx - Wn

for (let lo = 0; lo < total; lo += BLOCK) {
  const hi = Math.min(lo + BLOCK, total) - 1;
  const bsize = hi - lo + 1;
  const facs = new Array(bsize).fill(null);
  for (let pi = 0; pi < NP; pi++) {
    const r1 = root1[pi]; if (r1 === 0) continue;
    const p = primes[pi];
    const r2 = root2[pi];
    for (let ri = 0; ri < 2; ri++) {
      const rt = ri === 0 ? r1 : r2;
      if (rt === 0) continue;
      const t = (rt + WnOff) % p;
      let off = (t - lo) % p; if (off < 0) off += p;
      for (let idx = lo + off; idx <= hi; idx += p) {
        const fi = idx - lo;
        const fl = facs[fi]; if (fl) fl.push(p); else facs[fi] = [p];
      }
    }
  }
  for (let idx = lo; idx <= hi; idx++) {
    const w = idx - WnOff;
    const c = w*w + 1; // exact (W <= 3e8 -> c <= 9e16... require < 2^53)
    if (c >= 9e15) throw new Error('c not float-exact');
    const c16f = 16 * c * c; // float, rel err <= ~3e-16
    const plist = facs[idx - lo] || [];
    let cof = c; const f = [];
    for (const p of plist) { let e = 0; while (cof % p === 0) { cof /= p; e++; } if (e) f.push([p, e]); }
    if (cof > 1) f.push([cof, 1]); // cofactor is prime (all prime factors of c are 2 or 1 mod 4;
    // those <= 2W are in plist; cof < (2W)^2 would need two >2W prime factors, impossible since cof <= c <= W^2+1 < 4W^2... a single >2W prime factor means cof is prime)
    const f2 = []; let e2 = 0; for (const [p, e] of f) if (p === 2) e2 = e; else f2.push([p, e]);
    const divs2 = [];
    (function gen2(idx2, cur) {
      if (idx2 === f2.length) { let v = cur; for (let a = 0; a <= 4 + 2*e2; a++) { if (v > NmaxHi) break; divs2.push(v); v *= 2; } return; }
      const [p, e] = f2[idx2]; let v = cur;
      for (let k = 0; k <= 2*e; k++) { if (v > NmaxHi) break; gen2(idx2+1, v); v *= p; }
    })(0, 1);
    const cB = BigInt(c);
    const c16sq = 16n * cB * cB;
    const wB = BigInt(w);
    const w2n5 = 5*w*w - 4; // exact (<= 4.5e15 for W=3e7)
    const boundPos = 2 * R2max * (1 + 1e-9) + 1e6;   // sgn=+1: M <= 2R^2
    const boundNeg = (10*w*w - 8) * (1 + 1e-9) + 1e6; // sgn=-1: |M| <= 10w^2-8
    for (const Nn of divs2) {
      const Mf0 = c16f / Nn; // rel err <= ~5e-16
      // stage 1 per sign
      for (let sgn = 0; sgn < 2; sgn++) {
        const bnd = sgn === 0 ? boundPos : boundNeg;
        if (Mf0 > bnd) continue;
        // stage 2: fine float filter
        const margin = Mf0 * 1e-15 + 1e6;
        const half = (Mf0 + Nn) * 0.5;
        let r2f = sgn === 0 ? half + w2n5 : w2n5 - half;
        if (r2f > R2max + margin) continue;
        if (r2f < -margin) continue;
        // stage 3: exact BigInt
        nStage3++;
        const NB = BigInt(Nn);
        const Mbig = c16sq / NB;
        if (Mbig < NB) continue; // enforce |M| >= |N|
        const MB = sgn === 0 ? Mbig : -Mbig;
        const NBs = sgn === 0 ? NB : -NB;
        const MNB = MB + NBs; if (MNB % 2n !== 0n) continue;
        const r2 = MNB / 2n + 5n * wB * wB - 4n;
        if (r2 < 0n || r2 > BigInt(Rn) * BigInt(Rn)) continue;
        const r2n = Number(r2); const rn = isSquare(r2n); if (rn === null) continue;
        nDivTests++;
        const sAbs = (Mbig - NB) / 2n;
        for (const rsgn of (rn === 0 ? [1] : [1, -1])) {
          const r = BigInt(rsgn * rn);
          const A = r - 3n*wB;
          if (A === 0n) {
            const Bq = 4n*wB*r - 3n*wB*wB - r*r, Cq = 2n*(r*wB*wB - wB*r*r - 3n*wB - r);
            if (Bq === 0n) continue;
            if (Cq % Bq !== 0n) continue;
            const d2 = -Cq / Bq, d1 = d2 + wB;
            if (d1 === d2 && r === 0n) continue; if (d2 === 2n*d1 && r === 3n*d1) continue;
            if (Dfun(d1, d2, r) === 0n) found.push([d1, d2, r]);
          } else {
            for (const ss of [sAbs, -sAbs]) {
              const num = (r - wB) * A + ss;
              if (num % (2n*A) !== 0n) continue;
              const d2 = num / (2n*A), d1 = d2 + wB;
              if (d1 === d2 && r === 0n) continue; if (d2 === 2n*d1 && r === 3n*d1) continue;
              if (Dfun(d1, d2, r) === 0n) found.push([d1, d2, r]);
            }
          }
        }
      }
    }
  }
  process.stderr.write(`block ${lo}-${hi} of ${total}: found=${found.length} stage3=${nStage3} divTests=${nDivTests}\n`);
}

// dedupe
const seen = new Set(); const out = [];
for (const p of found) { const k = p.join(','); if (!seen.has(k)) { seen.add(k); out.push(p); } }
const span = p => Math.max(0, Number(p[0]), Number(p[1]), Number(p[2])) - Math.min(0, Number(p[0]), Number(p[1]), Number(p[2]));
out.sort((a, b) => span(a) - span(b) || (a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0));
console.log(`# e2_w_census_big: W=${Wn} R=${Rn} BLOCK=${BLOCK}; points found: ${out.length}; divisor-square tests: ${nDivTests}; stage3: ${nStage3}`);
for (const p of out) console.log(`(${p[0]},${p[1]},${p[2]},${span(p)})`);
