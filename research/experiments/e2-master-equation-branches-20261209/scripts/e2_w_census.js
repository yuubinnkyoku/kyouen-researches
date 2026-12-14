// e2_w_census.js: complete census of off-line classes in the (w,r) parametrization.
// For each w with |w| <= W: factor c = w^2+1; enumerate divisor pairs (M,N), MN = 16c^2 (both signs),
// M <= |N|; r^2 = (M+N)/2 + 5w^2 - 4 must be a perfect square with |r| <= R;
// fibers d2 = [(r-w)(r-3w) +- s]/(2(r-3w)), s = (N-M)/2; verify D=0 exactly (BigInt); exclude the two lines.
// This finds ALL classes with |w| <= W and |r| <= R (any d2) - independent of span.
// Usage: node e2_w_census.js W R > wcensus.log
const W = BigInt(process.argv[2] || '20000');
const R = BigInt(process.argv[3] || '2000000');
const Wn = Number(W), Rn = Number(R);
// --- sieve primes <= 2W ---
const LIM = 2 * Wn + 10;
const comp = new Uint8Array(LIM); const primes = [];
for (let i = 2; i < LIM; i++) { if (!comp[i]) { primes.push(i); for (let j = 2*i; j < LIM; j += i) comp[j] = 1; } }
// --- sqrt(-1) mod p for p = 2 (special) or p % 4 == 1 ---
function sqrtm1(p) { // returns [roots] of x^2 = -1 mod p
  if (p === 2) return [1];
  if (p % 4 !== 1) return [];
  // Tonelli-Shanks for a = p-1
  let q = p - 1, s = 0; while (q % 2 === 0) { q /= 2; s++; }
  let z = 2; while (powmod(z, (p-1)/2, p) !== p-1) z++;
  let m = s, c = powmod(z, q, p), t = powmod(p-1, q, p), r = powmod(p-1, (q+1)/2, p);
  while (t !== 1) { let i = 0, t2 = t; while (t2 !== 1) { t2 = t2*t2 % p; i++; } let b = c; for (let k = 0; k < m-i-1; k++) b = b*b % p; m = i; c = b*b % p; t = t*c % p; r = r*b % p; }
  return [r, p - r];
}
function powmod(a, e, m) { a %= m; let r = 1; while (e) { if (e & 1) r = r*a % m; a = a*a % m; e >>= 1; } return r; }
// --- per-w factorization of c = w^2+1 via sieve marks ---
// facs[w] = array of primes p (p=2 or p%4==1) dividing w^2+1
const facs = new Array(2*Wn + 1); for (let i = 0; i <= 2*Wn; i++) facs[i] = null;
for (const p of primes) {
  const roots = sqrtm1(p); if (!roots.length) continue;
  for (const root of roots) {
    // w in [-W, W], w = root (mod p)
    let start = ((root + Wn) % p + p) % p; // w = wi - Wn, so w = root (mod p) iff wi = root + Wn (mod p)
    for (let w = start; w <= 2*Wn; w += p) { if (!facs[w]) facs[w] = []; facs[w].push(p); }
  }
}
// --- helpers ---
const isqrtN = n => { if (n < 2) return n; let x = Math.floor(Math.sqrt(n)); while (x*x > n) x--; while ((x+1)*(x+1) <= n) x++; return x; };
const isSquare = n => { if (n < 0) return null; const s = isqrtN(n); return s*s === n ? s : null; };
const D = (a, b, c) => (a*a + 1n) * (2n*c - 3n*b) + (b*b + 4n) * (3n*a - c) + (c*c + 9n) * (b - 2n*a);
const found = [];
let nDivTests = 0;
// --- main loop over w ---
for (let wi = 0; wi <= 2*Wn; wi++) {
  const w = wi - Wn; if (w === 0 && true) { /* w=0 valid (d1=d2, r!=0 allowed) */ }
  const c = w*w + 1; // Number, exact (<= 1e10+1 for W=1e5)
  // factorize c: small primes from sieve + leftover
  const plist = facs[wi] || [];
  let cof = c; const f = []; // [prime, exponent]
  for (const p of plist) { let e = 0; while (cof % p === 0) { cof /= p; e++; } if (e) f.push([p, e]); }
  if (cof > 1) { // single large prime (or prime power? cof <= c <= W^2+1; all prime factors > 2W >= 2|w| >= sqrt(c) -> cof is prime)
    f.push([cof, 1]);
  }
  // divisors of 16c^2 = 2^(4+2e2) * prod p^(2e): enumerate small divisors N <= Nmax = 2*R^2 (Number-safe bound)
  const Nmax = 2 * Rn * Rn;
  // build divisor list with bound
  const divs = [];
  (function gen(idx, cur) {
    if (idx === f.length) { if (cur <= Nmax) divs.push(cur); return; }
    const [p, e] = f[idx]; let v = cur;
    for (let k = 0; k <= 2*e; k++) { if (v > Nmax) break; gen(idx+1, v); v *= p; }
  })(0, 1);
  // include 2^a for a up to 4+2e2 handled by pushing p=2 with exponent e2+... simpler: prepend [2, e2+2] if 2 | c else [2,2]
  // (we redo: the factor list f may or may not contain 2; ensure full 2-power is 4+2e2)
  // --- recompute divisors with the 2-part corrected ---
  const f2 = []; let e2 = 0; for (const [p, e] of f) if (p === 2) e2 = e; else f2.push([p, e]);
  const divs2 = [];
  (function gen2(idx, cur) {
    if (idx === f2.length) { let v = cur; for (let a = 0; a <= 4 + 2*e2; a++) { if (v > Nmax) break; divs2.push(v); v *= 2; } return; }
    const [p, e] = f2[idx]; let v = cur;
    for (let k = 0; k <= 2*e; k++) { if (v > Nmax) break; gen2(idx+1, v); v *= p; }
  })(0, 1);
  const c16sq = 16n * BigInt(c) * BigInt(c); // 16c^2 as BigInt
  const w2n = w*w, wB = BigInt(w);
  for (const Nn of divs2) {
    const NB = BigInt(Nn);
    const Mbig = c16sq / NB; // M = 16c^2/N >= 4c >= N (since N <= 4c... not always: N <= Nmax may exceed 4c; then M < N, skip)
    if (Mbig < NB) continue; // enforce M >= N
    for (const sgn of [1n, -1n]) {
      const MB = sgn * Mbig, NBs = sgn * NB;
      const MNB = MB + NBs; if (MNB % 2n !== 0n) continue;
      const r2 = MNB / 2n + 5n * wB * wB - 4n;
      if (r2 < 0n || r2 > BigInt(Rn) * BigInt(Rn)) continue;
      const r2n = Number(r2); const rn = isSquare(r2n); if (rn === null) continue;
      nDivTests++;
      const sAbs = (Mbig - NB) / 2n; // (|M|-|N|)/2
      for (const rsgn of (rn === 0 ? [1n] : [1n, -1n])) {
        const r = BigInt(rsgn * BigInt(rn));
        const A = r - 3n*wB;
        if (A === 0n) {
          // linear: B d2 + C = 0
          const Bq = 4n*wB*r - 3n*wB*wB - r*r, Cq = 2n*(r*wB*wB - wB*r*r - 3n*wB - r);
          if (Bq === 0n) continue;
          if (Cq % Bq !== 0n) continue;
          const d2 = -Cq / Bq, d1 = d2 + wB;
          if (d1 === d2 && r === 0n) continue; if (d2 === 2n*d1 && r === 3n*d1) continue;
          if (D(d1, d2, r) === 0n) found.push([d1, d2, r]);
        } else {
          for (const ss of [sAbs, -sAbs]) {
            const num = (r - wB) * A + ss;
            if (num % (2n*A) !== 0n) continue;
            const d2 = num / (2n*A), d1 = d2 + wB;
            if (d1 === d2 && r === 0n) continue; if (d2 === 2n*d1 && r === 3n*d1) continue;
            if (D(d1, d2, r) === 0n) found.push([d1, d2, r]);
          }
        }
      }
    }
  }
}
// dedupe
const seen = new Set(); const out = [];
for (const p of found) { const k = p.join(','); if (!seen.has(k)) { seen.add(k); out.push(p); } }
const span = p => Math.max(0, Number(p[0]), Number(p[1]), Number(p[2])) - Math.min(0, Number(p[0]), Number(p[1]), Number(p[2]));
out.sort((a, b) => span(a) - span(b));
console.log(`# e2_w_census: W=${Wn} R=${Rn}; points found: ${out.length}; divisor-square tests: ${nDivTests}`);
for (const p of out) console.log(`(${p[0]},${p[1]},${p[2]},${span(p)})`);
