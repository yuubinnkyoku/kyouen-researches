// rule_check.mjs — machine consistency check of the PAPER reduction for the
// budget-0 second-moment integrality:
//   integrality SURVIVES only if D = k^2-5k+8 = 2^a * 23^b with
//     (b = 0 and k in {5, 93} [Nagell: x^2+7=2^c]) or
//     (b = 1 and k ≡ 16 (mod 23) and v2(2n(n+1)(2n+1)) >= a).
//   Every other k ≡ 1 (mod 4) is killed by:
//     an odd prime p ∤ 23 dividing D (paper witness rule), or
//     23 | D with k ≡ 12 (mod 23) (23 witnesses), or
//     v23(D) >= 2 (23 witnesses: f/g Hensel chains disjoint mod 529), or
//     D = 2^a with 2-adic failure (k = 93 case).
// This script verifies, for all k ≡ 1 (mod 4), 9 <= k <= KMAX:
//   (1) the rule's kill/survive PREDICTION matches the DIRECT integrality
//       computation (BigInt), and
//   (2) whenever the rule says "odd prime p != 23 witnesses", that p indeed
//       divides D and does not divide 2n(n+1)(2n+1).
// Usage: node rule_check.mjs [KMAX]
const KMAX = parseInt(process.argv[2] || '20000', 10);
const big = (x) => BigInt(x);
const C3 = (k) => k * (k - 1n) * (k - 2n) / 6n;
const vp = (x, p) => { let e = 0n; while (x % p === 0n) { x /= p; e++; } return e; };
function smallestFactor(x) { // trial division (x ~ k^2, cheap for k <= 20000)
  if (x % 2n === 0n) return 2n;
  if (x % 3n === 0n) return 3n;
  for (let d = 5n; d * d <= x; d += 2n) if (x % d === 0n) return d;
  return x; // prime
}
let nChecked = 0, nKilled = 0, mismatches = 0, witnessFails = 0;
for (let kj = 9; kj <= KMAX; kj += 4) {
  const k = big(kj);
  const n = (C3(k) + k - 1n) / 2n;
  const D = k * k - 5n * k + 8n;
  const numer = 2n * n * (n + 1n) * (2n * n + 1n);
  const directSurvive = numer % (3n * D) === 0n;
  // rule prediction
  let ruleSurvive = false, ruleNote = '';
  let odd = D / 2n ** vp(D, 2n); // odd part
  let odd23 = odd / 23n ** vp(odd, 23n); // odd part without 23s
  const b = vp(odd, 23n);
  if (odd23 === 1n) {
    if (b === 0n) {
      ruleSurvive = kj === 5 || kj === 93; // Nagell; 93 fails 2-adic below
      ruleNote = `D=2^${vp(D, 2n)} (Nagell case)`;
      if (kj === 93) ruleSurvive = false; // 2-adic failure (v2(numer)=2 < 13)
    } else if (b === 1n) {
      if (kj % 23 === 16) {
        const a = vp(D, 2n);
        ruleSurvive = vp(numer, 2n) >= a;
        ruleNote = `D=2^${a}*23, k≡16(23), 2-adic ${ruleSurvive ? 'OK' : 'fail'}`;
      } else { ruleSurvive = false; ruleNote = 'D=2^a*23 but k≡12(23): 23 witnesses'; }
    } else { ruleSurvive = false; ruleNote = `v23(D)=${b}>=2: 23 witnesses`; }
  } else {
    ruleSurvive = false;
    const p = smallestFactor(odd23);
    ruleNote = `odd prime ${p} != 23 witnesses`;
    // verify (2): p | D and p ∤ numer
    if (D % p !== 0n || numer % p === 0n) { witnessFails++; console.log(`k=${kj}: WITNESS RULE FAIL p=${p}`); }
  }
  nChecked++;
  if (!directSurvive) nKilled++;
  if (directSurvive !== ruleSurvive) {
    mismatches++;
    console.log(`k=${kj} MISMATCH: direct=${directSurvive} rule=${ruleSurvive} (${ruleNote})`);
  }
}
console.log(`# rule_check: k ≡ 1 (mod 4), 9 <= k <= ${KMAX}: checked=${nChecked}, direct-killed=${nKilled}`);
console.log(`# prediction mismatches: ${mismatches}, witness-rule failures: ${witnessFails}`);
