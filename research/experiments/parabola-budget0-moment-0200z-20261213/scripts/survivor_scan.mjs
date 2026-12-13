// survivor_scan.mjs — complete scan of the SURVIVOR CANDIDATES of the
// second-moment integrality condition at budget-0 boards.
//
// Paper reduction (see moment_scan.mjs header + session notes):
//  * budget-0 boards exist iff k ≡ 1 (mod 4); n0(k) = (C(k,3)+k-1)/2.
//  * integrality of sum(t^2) = 2n(n+1)(2n+1)/(3D), D = k^2-5k+8, requires
//    every odd prime p | D to divide 2n(n+1)(2n+1).
//  * Paper prop: for odd p | D:  p | n   => k ≡ 1 or 2/3 (mod p) => p|46 (p=23)
//                p | n+1 => k ≡ 1 (mod p) => p | 4;  p | 2n+1 => 5k ≡ 8 => p|64.
//    Also 5 ∤ D always (2 is a non-residue mod 5), 3 ∤ D always.
//    So any odd p | D with p ≠ 23 is an automatic WITNESS (non-integrality).
//  * p = 23: 23 | D iff k ≡ 12 or 16 (mod 23). k ≡ 12 => 23 ∤ n(n+1)(2n+1)
//    => witness. k ≡ 16 => v23(n) = v23(D) = 1 exactly (simple roots, both
//    Taylor-dominated) => balanced, never a witness.
//  * D a pure 2-power: (2k-5)^2 + 7 = 2^(a+2) => by Nagell's theorem the only
//    k ≡ 1 (mod 4) solutions are k = 5 (survivor, sumsq=70) and k = 93
//    (killed by 2-adics: v2(2n(n+1)(2n+1)) = 2 < 13).
//  * HENCE: for k ≡ 1 (mod 4), k >= 9, integrality SURVIVES only if
//    k ≡ 85 (mod 92) (i.e. k ≡ 16 mod 23, k ≡ 1 mod 4) AND D = 2^a * 23
//    (exactly one factor 23) AND v2(2n(n+1)(2n+1)) >= a.
// This scan enumerates ALL k ≡ 85 (mod 92) up to KMAX and checks those three
// conditions exactly (BigInt). Survivors = budget-0 boards the paper moment
// argument alone does NOT kill.
// Usage: node survivor_scan.mjs [KMAX]
const KMAX = BigInt(process.argv[2] || '100000000');
const v2 = (x) => { let e = 0n; while (x % 2n === 0n) { x /= 2n; e++; } return e; };
const v23 = (x) => { let e = 0n; while (x % 23n === 0n) { x /= 23n; e++; } return e; };
const C3 = (k) => k * (k - 1n) * (k - 2n) / 6n;

let candidates = 0, dIs23x2power = 0;
const survivors = [];
for (let k = 85n; k <= KMAX; k += 92n) {
  candidates++;
  const D = k * k - 5n * k + 8n;
  // strip 2s and the single 23
  let r = D;
  const a = v2(r); r /= 2n ** a;
  const b = v23(r); r /= 23n ** b;
  if (b > 1n) continue; // v23(D) must be exactly 1 (else 23 itself witnesses)
  if (r !== 1n) continue; // odd prime != 23 present => witness => killed
  dIs23x2power++;
  // candidate: check 2-adic integrality condition
  const n = (C3(k) + k - 1n) / 2n;
  const numer = 2n * n * (n + 1n) * (2n * n + 1n);
  const ok2 = v2(numer) >= a;
  if (ok2) survivors.push({ k, n, D, a });
}
console.log(`# survivor scan: k ≡ 85 (mod 92), 85 <= k <= ${KMAX}`);
console.log(`# candidates scanned: ${candidates}`);
console.log(`# with D = 2^a * 23 exactly: ${dIs23x2power}`);
console.log(`# full survivors (integrality holds, moment argument does not kill): ${survivors.length}`);
for (const s of survivors.slice(0, 20)) console.log(`  k=${s.k} n=${s.n} D=2^${s.a}*23`);
