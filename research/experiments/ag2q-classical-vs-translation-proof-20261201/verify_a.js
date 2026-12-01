// verify_a.js — Implementation A: classical-family (Segre x^6, Glynn sigma+gamma,
// Glynn 3sigma+4) six-transform orbits vs the 2-powers mod n = 2^h - 1, odd h = 5..61.
// Method: modular BFS orbit closure using extended-Euclid inverses, generators
// x -> 1/x and x -> 1-x. Checks the universal claims of K1496 (PROOF.md):
//   T1: orbit(6)    cap {2^k : 0<=k<h}  = empty          (all odd h >= 5)
//   T2: orbit(A)    cap powers = empty except h=5 ({2^s, 2^(s-1)} = {8,4})
//   T3: orbit(B)    cap powers = empty except h=5 ({2^2, 2^3} = {4,8})
//   T4: |orbit(A)|  = 2 iff h=7 else 6
//   T5: |orbit(B)|  = 6 for all odd h >= 5 ; |orbit(6)| = 2 iff h=5 else 6
//   CROSS (computed, not proved): pairwise disjoint for h >= 11;
//        h=5: orbit(A)=orbit(B) subset of translation; h=7: orbit(B)=orbit(6);
//        h=9: orbit(A)=orbit(B).
//   Census: |translation part| = N(h) = 3 + 6(phi(h)/2 - 1) (K1494);
//        |census(h)| = N(h) + U(h) matches published censuses h=5..15.
// Deterministic: no randomness. Two runs must be byte-identical.

'use strict';

function egcdInv(a, m) {
  let old_r = ((a % m) + m) % m, r = m;
  let old_s = 1n, s = 0n;
  while (r !== 0n) {
    const q = old_r / r;
    let t;
    t = r; r = old_r - q * r; old_r = t;
    t = s; s = old_s - q * s; old_s = t;
  }
  if (old_r !== 1n) return null;
  return ((old_s % m) + m) % m;
}

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function eulerPhi(h) {
  let result = h;
  for (let p = 2; p * p <= h; p++) {
    if (h % p === 0) {
      while (h % p === 0) h /= p;
      result -= result / p;
    }
  }
  if (h > 1) result -= result / h;
  return result;
}

function orbitOf(seed, n) {
  // BFS closure under x -> 1/x, x -> 1-x. Requires all reached elements to be
  // admissible (x and x-1 invertible mod n); null marks an inadmissible state.
  const seen = new Map(); // value -> transform depth (bookkeeping only)
  const gens = [
    (x) => egcdInv(x, n),
    (x) => (1n - x + n) % n,
  ];
  const stack = [seed];
  seen.set(seed, 0);
  let inadmissible = 0;
  while (stack.length) {
    const x = stack.pop();
    for (const g of gens) {
      const y = g(x);
      if (y === null) { inadmissible++; continue; }
      if (!seen.has(y)) { seen.set(y, seen.get(x) + 1); stack.push(y); }
    }
  }
  return { elems: [...seen.keys()].sort((a, b) => (a < b ? -1 : a > b ? 1 : 0)), inadmissible };
}

function sortedStr(arr) { return arr.map(String).sort((a, b) => Number(BigInt(a) - BigInt(b)) || (a < b ? -1 : 1)).join(','); }

const KNOWN_CENSUS = { 5: 11, 7: 23, 9: 27, 11: 45, 13: 51, 15: 39 };

const lines = [];
function log(s) { lines.push(s); }

let allOk = true;
function check(label, cond) {
  if (!cond) { allOk = false; log(`FAIL ${label}`); }
}

for (let h = 5; h <= 61; h += 2) {
  const n = (1n << BigInt(h)) - 1n;
  const s = (h + 1) / 2;
  const g = (((s * ((h + 1) / 2)) % h) + h) % h; // 2g = s (mod h), g in [1,h-1]
  const S = 1n << BigInt(s), G = 1n << BigInt(g);
  const A = (S + G) % n;           // sigma + gamma, sigma = 2^s, gamma = 2^g
  const B = (3n * S + 4n) % n;     // 3 sigma + 4
  const powers = [];
  for (let k = 0; k < h; k++) powers.push(1n << BigInt(k));
  const powSet = new Set(powers);

  // sanity: s in [3, h-2], g in [1, h-1], g != s, 2s = h+1, 2g = s mod h
  check(`h=${h} s-range`, s >= 3 && s <= h - 2);
  check(`h=${h} g-range`, g >= 1 && g <= h - 1 && g !== s);
  check(`h=${h} 2g=s`, (2 * g) % h === s % h);
  check(`h=${h} 2s=h+1`, 2 * s === h + 1);

  const o6 = orbitOf(6n, n);
  const oA = orbitOf(A, n);
  const oB = orbitOf(B, n);
  check(`h=${h} admissible-6`, o6.inadmissible === 0);
  check(`h=${h} admissible-A`, oA.inadmissible === 0);
  check(`h=${h} admissible-B`, oB.inadmissible === 0);

  // sizes (T4, T5, and K1495 Th1 for seg)
  check(`h=${h} |o6|`, o6.elems.length === (h === 5 ? 2 : 6));
  check(`h=${h} |oA|`, oA.elems.length === (h === 7 ? 2 : 6));
  check(`h=${h} |oB|`, oB.elems.length === 6);

  // 2-power intersections (T1, T2, T3)
  const i6 = o6.elems.filter((x) => powSet.has(x));
  const iA = oA.elems.filter((x) => powSet.has(x));
  const iB = oB.elems.filter((x) => powSet.has(x));
  if (h >= 7) {
    check(`h=${h} T2 oA-pow-empty`, iA.length === 0);
    check(`h=${h} T3 oB-pow-empty`, iB.length === 0);
  } else {
    // h = 5: A = 24, 1-A = 8 = 2^3 = 2^s, (1-A)^-1 = 4 = 2^2
    check(`h=5 T2 oA-pow={4,8}`, sortedStr(iA) === '4,8');
    // B = 28, 1-B = 4 = 2^2, (1-B)^-1 = 8 = 2^3
    check(`h=5 T3 oB-pow={4,8}`, sortedStr(iB) === '4,8');
  }
  check(`h=${h} T1 o6-pow-empty`, i6.length === 0);

  // cross-family (computed claim, universal proof open)
  const setA = new Set(oA.elems), setB = new Set(oB.elems), set6 = new Set(o6.elems);
  const AB = oA.elems.filter((x) => setB.has(x)).length;
  const A6 = oA.elems.filter((x) => set6.has(x)).length;
  const B6 = oB.elems.filter((x) => set6.has(x)).length;
  if (h >= 11) check(`h=${h} cross-disjoint`, AB === 0 && A6 === 0 && B6 === 0);
  if (h === 5) check(`h=5 A~B`, AB === 6 && A6 === 0 && B6 === 0);
  if (h === 7) check(`h=7 B~seg`, B6 === 6 && AB === 0 && A6 === 0);
  if (h === 9) check(`h=9 A~B`, AB === 6 && A6 === 0 && B6 === 0);

  // translation part of the census: union of orbit(2^i), gcd(i,h)=1
  const tpart = new Set();
  for (let i = 1; i < h; i++) {
    if (gcd(i, h) !== 1) continue;
    const oi = orbitOf(1n << BigInt(i), n);
    check(`h=${h} trans-admissible-i=${i}`, oi.inadmissible === 0);
    for (const x of oi.elems) tpart.add(x);
  }
  const N_h = 3 + 6 * (eulerPhi(h) / 2 - 1);
  check(`h=${h} N(h)`, tpart.size === N_h);

  // classical orbits vs translation part (the universal claim of the item)
  const cls = new Set([...o6.elems, ...oA.elems, ...oB.elems]);
  const clsT = [...cls].filter((x) => tpart.has(x));
  if (h >= 7) check(`h=${h} classical-cap-translation-empty`, clsT.length === 0);
  else {
    // h = 5: orbit(A)=orbit(B) is fully inside the translation part;
    // orbit(6)={6,26} is fully outside it.
    check(`h=5 A-subset-trans`, oA.elems.every((x) => tpart.has(x)) && oB.elems.every((x) => tpart.has(x)));
    check(`h=5 seg-outside-trans`, o6.elems.every((x) => !tpart.has(x)));
    check(`h=5 clsT=6`, clsT.length === 6);
  }

  // U(h) and census size formula
  const U = cls.size - clsT.length;
  const Uexp = h === 5 ? 2 : h === 7 ? 8 : h === 9 ? 12 : 18;
  check(`h=${h} U(h)`, U === Uexp);
  const censusSize = tpart.size + U;
  if (KNOWN_CENSUS[h] !== undefined) check(`h=${h} census=${KNOWN_CENSUS[h]}`, censusSize === KNOWN_CENSUS[h]);

  log(`h=${h} s=${s} g=${g} |6|=${o6.elems.length} |A|=${oA.elems.length} |B|=${oB.elems.length} 6^pow={${sortedStr(i6)}} A^pow={${sortedStr(iA)}} B^pow={${sortedStr(iB)}} AB=${AB} A6=${A6} B6=${B6} N(h)=${tpart.size} U=${U} union_known=${censusSize}`);
}

log(`RESULT ${allOk ? 'ALL_OK' : 'FAILED'} checks_h5_61`);
log(`meta impl=A method=egcd-bfs-orbit h=5..61 odd n=2^h-1 deterministic=yes`);
console.log(lines.join('\n'));
if (!allOk) process.exit(1);
