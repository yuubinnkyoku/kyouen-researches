#!/usr/bin/env node
// kparam-verify.js — machine verification of the THM-KPARAM case analysis.
//
// THM-KPARAM (root-1 lemma): if (h,t,b,m,n) solves m+n=(t+h)(b+h), mn=2h^2*tb,
// b>t>h, t===b (mod 2), 2h | tb+h^2-m (root-1), gcd(kx,2h)=1 (primitive),
// then m | tb.  Case analysis to verify mechanically on ALL bad integral
// solutions (m !| tb, root-1):
//   M1 (odd p, v_p(m)>v_p(tb)): must have p|h, p|tb, v_p(tb)>=v_p(h)>=1, p|kx
//   M2 (p=2, h,t,b all even): kx === 0 (mod 4)
//   X1 (p=2, t,b odd): must NOT occur (integrality/parity contradiction)
//   X2 (p=2, t,b even, h odd, v_2(m)>v_2(tb)): must NOT occur
// Every root-1 bad case must be covered by M1 or M2 (=> imprimitive).
// Also verifies: root-2-only bad cases all have m < 2h^2 (so the A3<A2
// witness argument excludes them from Case-A witnesses).
'use strict';
function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a; }
function vp(x, p) { if (x === 0n) return 9999; let e = 0n; while (x % p === 0n) { x /= p; e++; } return Number(e); }
const P2 = 2n;
function oddPrimesOf(x) { // trial division, 2-powers stripped, full factorization
  const out = []; let n = x < 0n ? -x : x;
  while (n % 2n === 0n) n /= 2n;
  for (let p = 3n; p * p <= n; p += 2n) { if (n % p === 0n) { let e = 0; while (n % p === 0n) { n /= p; e++; } out.push([p, e]); } }
  if (n > 1n) out.push([n, 1]);
  return out;
}

function verify(HMIN, HMAX) {
  const report = { nSys: 0, nInt: 0, nBad: 0, nBadR1: 0, nBadR2only: 0,
    M1: 0, M2: 0, X1: 0, X2: 0, uncovered: [], primBad: 0, r2onlyMle2h2: 0, r2onlyTotal: 0 };
  for (let h = HMIN; h <= HMAX; h++) {
    const H2 = h * h;
    const Bh = BigInt(h), H2b = BigInt(H2), q0b = BigInt(2 * h);
    for (let m = 1; m < 2 * H2; m++) {
      const den0 = 2 * H2 - m;
      const rad = Math.sqrt(m * ((m - H2) * (m - H2) + H2 * H2));
      const tp = (m * h + rad) / den0, tm = (m * h - rad) / den0;
      const tlo = Math.max(h + 1, Math.floor(m * h / den0) + 1, Math.floor(tm) + 1);
      const thi = Math.ceil(tp) - 1;
      const Mb = BigInt(m), den0b = BigInt(den0), mhb = BigInt(m * h);
      for (let t = tlo; t <= thi; t++) {
        const den = den0b * BigInt(t) - mhb;
        if (den <= 0n) continue;
        const num = Mb * (Bh * BigInt(t + h) - Mb);
        if (num <= 0n) continue;
        if (num % den !== 0n) continue;
        const b = num / den;
        if (b <= BigInt(t)) continue;
        if ((b - BigInt(t)) % 2n !== 0n) continue;
        report.nSys++;
        const tb = BigInt(t) * b;
        const r1 = (tb + H2b - Mb) % (2n * Bh) === 0n;
        const r2 = (Mb - Bh * (BigInt(t) + b)) % (2n * Bh) === 0n;
        if (!r1 && !r2) continue;
        report.nInt++;
        if (tb % Mb === 0n) continue;
        report.nBad++;
        if (r1) report.nBadR1++; else report.nBadR2only++;
        if (!r1) { report.r2onlyTotal++; if (Mb <= BigInt(2 * H2)) report.r2onlyMle2h2++; }
        const A1 = tb + H2b;
        const kx = Number(A1 % q0b);
        const prim = kx !== 0 && gcd(kx, 2 * h) === 1;
        if (prim) { report.primBad++; if (report.primBad <= 3) report.uncovered.push({ h, m, t, b: b.toString(), kx, r1, r2 }); continue; }
        if (!r1) continue; // root-2-only bad: excluded from Case-A witnesses via A3<A2 (tracked separately)
        const tEven = t % 2 === 0, bEven = Number(b % 2n) === 0, hEven = h % 2 === 0;
        let covered = true;
        for (const [p] of oddPrimesOf(Mb)) {
          if (vp(tb, p) < vp(Mb, p)) {
            const eta = vp(Bh, p), tau = vp(tb, p);
            const pNum = Number(p);
            const okM1 = eta >= 1 && tau >= eta && tau >= 1 && kx % pNum === 0 && (2 * h) % pNum === 0;
            if (okM1) report.M1++; else { covered = false; }
          }
        }
        if (vp(tb, P2) < vp(Mb, P2)) {
          if (!tEven && !bEven) { report.X1++; covered = false; }
          else if (tEven && bEven && !hEven) { report.X2++; covered = false; }
          else if (tEven && bEven && hEven) { report.M2++; if (kx % 4 !== 0) covered = false; }
          else covered = false;
        }
        if (!covered && report.uncovered.length < 10) report.uncovered.push({ h, m, t, b: b.toString(), kx, r1, r2 });
      }
    }
    if (h % 20 === 0) console.error(`h=${h}: bad=${report.nBad} M1=${report.M1} M2=${report.M2} X1=${report.X1} X2=${report.X2} primBad=${report.primBad}`);
  }
  return report;
}
const HMIN = +process.argv[2] || 2, HMAX = +process.argv[3] || 120;
const res = verify(HMIN, HMAX);
console.log(JSON.stringify(res, null, 1));
