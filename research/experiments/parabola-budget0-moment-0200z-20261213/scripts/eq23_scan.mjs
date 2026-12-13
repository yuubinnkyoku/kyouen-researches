// eq23_scan.mjs — direct search over the generalized Ramanujan-Nagell equation
// x^2 + 7 = 23 * 2^c  (survivor candidates of the budget-0 moment kill reduce
// exactly to this: D = k^2-5k+8 = 2^a*23, x = 2k-5, c = a+2, k ≡ 1 (mod 4)).
// Reports ALL solutions with x ≡ 1 (mod 4) (i.e. k ≡ 1 (mod 4), budget-0
// family) up to CMAX, and checks the 2-adic integrality condition for each.
// Usage: node eq23_scan.mjs [CMAX]
const CMAX = parseInt(process.argv[2] || '400', 10);
function isqrtBig(m) {
  if (m < 0n) return null;
  let x = 1n << (BigInt(m.toString(2).length) / 2n + 1n);
  while (true) {
    const y = (x + m / x) / 2n;
    if (y >= x) break; x = y;
  }
  return x * x === m ? x : null;
}
const C3 = (k) => k * (k - 1n) * (k - 2n) / 6n;
const v2 = (x) => { let e = 0n; while (x % 2n === 0n) { x /= 2n; e++; } return e; };
let found = 0;
for (let c = 3; c <= CMAX; c++) {
  const m = 23n * 2n ** BigInt(c) - 7n;
  const x = isqrtBig(m);
  if (x === null) continue;
  const k = (x + 5n) / 2n;
  for (const cand of [k]) {
    if (cand < 5n || cand % 4n !== 1n) { console.log(`c=${c}: x=±${x} -> k=${cand} (not ≡1 mod 4 or <5)`); continue; }
    const D = cand * cand - 5n * cand + 8n;
    const a = c - 2;
    const n = (C3(cand) + cand - 1n) / 2n;
    const numer = 2n * n * (n + 1n) * (2n * n + 1n);
    const ok2 = v2(numer) >= BigInt(a);
    found++;
    console.log(`c=${c}: x=${x} k=${cand} n=${n} D=2^${a}*23 -> 2-adic ${ok2 ? 'OK (SURVIVOR!)' : 'FAILS (killed)'}`);
  }
}
console.log(`# eq x^2+7=23*2^c scanned c=3..${CMAX}: k≡1(4) solutions: ${found}`);
