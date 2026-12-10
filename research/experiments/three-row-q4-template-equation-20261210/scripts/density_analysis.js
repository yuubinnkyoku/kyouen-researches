// density_analysis.js: exact count of template-equation solutions
// D(X) = #{(x,y,u): 1 <= y < x, x+y <= X, x^2+y^2+4 = u^2}
// (x=y diagonal excluded: w=0 degenerate; verified D(20000)=4949 = published file)
//
// Divisor parametrization:
//   y odd : (u-x)(u+x) = y^2+4, d=u-x odd, e=u+x odd, x=(e-d)/2
//           window: y > d+sqrt(2d^2-4)     (x > y)
//                   y <= -d+sqrt(2d^2+2dX-4)  (x+y <= X)
//           count y ODD with y^2 = -4 (mod d)
//   y=2z  : d=2d', e=2e', d'e' = z^2+1, x = e'-d'
//           window: z > d'+sqrt(2d'^2-1)
//                   z <= -d'+sqrt(2d'^2+d'X-1)
//           count z with z^2 = -1 (mod d')
// Also computes the heuristic sum H(X) = sum_d rho(d)*len/(2d) + sum_d' rho(d')*len'/d'
// for the analytic constant evaluation.
'use strict';

function spfSieve(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i <= n; i++) {
    if (!spf[i]) { for (let j = i; j <= n; j += i) if (!spf[j]) spf[j] = i; }
  }
  return spf;
}
function powMod(b, e, m) { let r = 1; b %= m; while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
function invMod(a, m) { let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }
function sqrtModP(a, p) { // a root of t^2 = a mod p (odd p); returns [] or [r]
  a = ((a % p) + p) % p;
  if (a === 0) return [0];
  if (powMod(a, (p - 1) / 2, p) !== 1) return [];
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = t2 * t2 % p; i++; }
    const b = powMod(c, 1 << (m - i - 1), p);
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r * r % p === a ? [r] : [];
}
function hensel(r, a, pk, p) { // lift root of t^2=a mod pk to mod p*pk
  const fr = ((r * r - a) % (pk * p) + pk * p) % (pk * p);
  const inv2r = invMod((2 * r) % p, p);
  const j = ((p - ((fr / pk) * inv2r) % p) % p + p) % p;
  return (r + pk * j) % (pk * p);
}
function rootsModN(a, n, spf) { // ALL roots of t^2 = a mod n (n odd); a = -1 or -4
  if (n === 1) return [0];
  const fac = [];
  let m = n;
  while (m > 1) { const p = spf[m]; let pk = 1; while (m % p === 0) { m /= p; pk *= p; } fac.push([p, pk]); }
  const per = [];
  for (const [p, pk] of fac) {
    if (p % 4 !== 1) return [];
    const r0 = sqrtModP(a, p);
    if (r0.length === 0) return [];
    let r = r0[0];
    let cur = p;
    while (cur < pk) { r = hensel(r, a, cur, p); cur *= p; }
    r %= pk;
    per.push(r === 0 ? [[0], pk] : [[r, pk - r], pk]);
  }
  let roots = [0];
  let mod = 1;
  for (const [rlist, pk] of per) {
    const nr = [];
    for (const c of roots) {
      for (const r of rlist) {
        const t = ((r - c) % pk + pk) % pk * invMod(mod % pk, pk) % pk;
        nr.push(c + t * mod);
      }
    }
    roots = nr;
    mod *= pk;
  }
  return roots;
}

function countSolutions(X, spf, wantHeuristic) {
  const DmaxOdd = Math.floor((Math.SQRT2 - 1) * X / 2) + 2;
  let count = 0, H = 0;
  for (let d = 1; d <= DmaxOdd; d += 2) {
    const yMin = (2 * d * d - 4 > 0) ? Math.floor(d + Math.sqrt(2 * d * d - 4)) + 1 : 1;
    const yMax = Math.floor(-d + Math.sqrt(2 * d * d + 2 * d * X - 4));
    if (yMax < yMin) continue;
    if (d === 1) {
      let c = 0; for (let y = (yMin % 2 === 1 ? yMin : yMin + 1); y <= yMax; y += 2) c++;
      count += c; H += (yMax - yMin + 1) / 2; continue;
    }
    const roots = rootsModN(-4, d, spf);
    if (wantHeuristic) H += roots.length * (yMax - yMin + 1) / (2 * d);
    let c = 0;
    for (const r of roots) {
      let y = ((r % d) + d) % d; if (y === 0) y = d;
      while (y < yMin) y += d;
      if (y % 2 === 0) y += d;
      for (; y <= yMax; y += 2 * d) c++;
    }
    count += c;
  }
  const oddCount = count, Hodd = H;
  const DmaxE = Math.floor((Math.SQRT2 - 1) * X / 4) + 2;
  let ecount = 0, Hex = 0;
  for (let d = 1; d <= DmaxE; d++) {
    const zMin = Math.floor(d + Math.sqrt(2 * d * d - 1)) + 1;
    const zMax = Math.floor(-d + Math.sqrt(2 * d * d + d * X - 1));
    if (zMax < zMin) continue;
    if (d === 1) { ecount += Math.max(0, zMax - zMin + 1); Hex += (zMax - zMin + 1); continue; }
    let roots;
    if (d % 2 === 0) {
      const dd = d / 2;
      if (dd === 1) { roots = [1]; }
      else {
        const r2 = rootsModN(-1, dd, spf);
        if (r2.length === 0) continue;
        roots = [];
        for (const r of r2) { const cand = (r % 2 === 1) ? r : r + dd; roots.push(cand % 2 === 1 ? cand : cand + dd); }
      }
      if (wantHeuristic) Hex += roots.length * (zMax - zMin + 1) / d;
      let c = 0;
      for (const r0 of roots) {
        let z = ((r0 % d) + d) % d; if (z === 0) z = d;
        while (z < zMin) z += d;
        for (; z <= zMax; z += d) c++;
      }
      ecount += c; continue;
    }
    roots = rootsModN(-1, d, spf);
    if (wantHeuristic) Hex += roots.length * (zMax - zMin + 1) / d;
    let c = 0;
    for (const r of roots) {
      let z = ((r % d) + d) % d; if (z === 0) z = d;
      while (z < zMin) z += d;
      for (; z <= zMax; z += d) c++;
    }
    ecount += c;
  }
  return { odd: oddCount, even: ecount, total: oddCount + ecount, H: Hodd + Hex, Hodd, Hex };
}

// Analytic constant (K2072): c = (C_odd + C_all) * J'
//   C_odd = 1/pi        (Euler product residue, odd d, y^2 = -4 mod d)
//   C_all = 3/(2pi)     (all d', z^2 = -1 mod d', incl. the 2-part 1+2^{-s})
//   J'    = asinh(1)/(2*sqrt(2)) = ln(1+sqrt(2))/(2*sqrt(2))
//         = int_0^{(sqrt(2)-1)/4} [sqrt(2+1/eps) - (2+sqrt(2))] deps
//   c     = 5*asinh(1)/(4*sqrt(2)*pi) ~= 0.2479734
// Odd part window integral = 2*J' (substitution delta = 2*eps unifies both).
const C_ODD = 1 / Math.PI;
const C_ALL = 3 / (2 * Math.PI);
const J_PRIME = Math.asinh(1) / (2 * Math.SQRT2);
const C_AN = (C_ODD + C_ALL) * J_PRIME; // = 5*asinh(1)/(4*sqrt(2)*pi)

const xs = (process.env.XS || '1000,20000,100000,1000000').split(',').map(Number);
console.log(`# density_analysis.js: D(X) = #{(x,y,u): 1<=y<x, x+y<=X, x^2+y^2+4=u^2} (exact)`);
console.log(`# analytic c = (1/pi + 3/(2pi)) * asinh(1)/(2sqrt2) = 5*asinh(1)/(4*sqrt(2)*pi) = ${C_AN.toFixed(7)}`);
console.log(`#   c_odd = ${((C_ODD / 2) * 2 * J_PRIME).toFixed(7)} (odd y), c_even = ${(C_ALL * J_PRIME).toFixed(7)} (y=2z)`);
console.log(`# X=20000 must give D=4949 (published template file, reform_check.js byte-exact)`);
for (const X of xs) {
  const t0 = Date.now();
  const Dmax = Math.floor((Math.SQRT2 - 1) * X / 2) + 2;
  const spf = spfSieve(Dmax + 1);
  const r = countSolutions(X, spf, true);
  console.log(`X=${X}: D=${r.total} (odd=${r.odd} even=${r.even}) D/X=${(r.total / X).toFixed(6)} H/X=${(r.H / X).toFixed(6)} Hodd/X=${(r.Hodd / X).toFixed(7)} Hex/X=${(r.Hex / X).toFixed(7)} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
}
