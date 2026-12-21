// verify_b.js — Implementation B (independent): same claims as verify_a.js but
// WITHOUT any modular inverse computation. Every orbit element is represented as
// a PGL(2,Z_n) fraction (a*x+b)/(c*x+d) applied to the seed x, deduplicated by
// cross-multiplication (p/q = r/s  iff  p*s = r*q mod n). The orbit is the closure
// of the seed's identity fraction under right composition with the two generator
// matrices T = [[0,1],[1,0]] (x -> 1/x) and U = [[-1,1],[0,1]] (x -> 1-x),
// enumerated breadth-first over matrix words up to length 12 (S3 has order 6,
// so 12 is far past saturation). "Is a 2-power" is tested as
// a*seed+b = 2^k*(c*seed+d) mod n for some k in [0,h).
// Different algorithm, same checks; output format matches verify_a.js.

'use strict';

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function eulerPhi(h) {
  let result = h;
  for (let p = 2; p * p <= h; p++) {
    if (h % p === 0) { while (h % p === 0) h /= p; result -= result / p; }
  }
  if (h > 1) result -= result / h;
  return result;
}

// fraction: [p, q] meaning value = p/q mod n (q assumed invertible)
function mul(M, F, n) {
  // M = [[a,b],[c,d]] acting on fraction [p,q]: (a*p+b*q)/(c*p+d*q)
  const [a, b, c, d] = M;
  const [p, q] = F;
  return [(a * p + b * q) % n, (c * p + d * q) % n];
}

function fracEq(f1, f2, n) {
  const [p, q] = f1, [r, s] = f2;
  return (p * s - r * q) % n === 0n;
}

function orbitFracs(seed, n) {
  const T = [0n, 1n, 1n, 0n];
  const U = [-1n, 1n, 0n, 1n];
  const fracs = [[seed % n, 1n]];
  const frontier = [[seed % n, 1n]];
  for (let depth = 0; depth < 12 && frontier.length; depth++) {
    const next = [];
    for (const f of frontier) {
      for (const M of [T, U]) {
        const g = mul(M, f, n);
        if (!fracs.some((e) => fracEq(e, g, n))) { fracs.push(g); next.push(g); }
      }
    }
    frontier.length = 0;
    for (const x of next) frontier.push(x);
  }
  return fracs;
}

function powHits(fracs, seed, n, h) {
  const hits = [];
  for (let k = 0; k < h; k++) {
    const P = 1n << BigInt(k);
    for (const [p, q] of fracs) {
      // p/q = P  <=>  p = P*q mod n
      if ((p - P * q) % n === 0n) { hits.push(P); break; }
    }
  }
  return hits;
}

function interCount(f1, f2, n) {
  let c = 0;
  for (const a of f1) { for (const b of f2) { if (fracEq(a, b, n)) { c++; break; } } }
  return c;
}

function sortedNumStr(arr) { return arr.map(Number).sort((x, y) => x - y).join(','); }

const KNOWN_CENSUS = { 5: 11, 7: 23, 9: 27, 11: 45, 13: 51, 15: 39 };

const lines = [];
function log(s) { lines.push(s); }
let allOk = true;
function check(label, cond) { if (!cond) { allOk = false; log(`FAIL ${label}`); } }

for (let h = 5; h <= 61; h += 2) {
  const n = (1n << BigInt(h)) - 1n;
  const s = (h + 1) / 2;
  const g = (((s * ((h + 1) / 2)) % h) + h) % h;
  const S = 1n << BigInt(s), G = 1n << BigInt(g);
  const A = (S + G) % n;
  const B = (3n * S + 4n) % n;

  const o6 = orbitFracs(6n, n);
  const oA = orbitFracs(A, n);
  const oB = orbitFracs(B, n);

  check(`h=${h} |o6|`, o6.length === (h === 5 ? 2 : 6));
  check(`h=${h} |oA|`, oA.length === (h === 7 ? 2 : 6));
  check(`h=${h} |oB|`, oB.length === 6);

  const i6 = powHits(o6, 6n, n, h);
  const iA = powHits(oA, A, n, h);
  const iB = powHits(oB, B, n, h);
  check(`h=${h} T1 o6-pow-empty`, i6.length === 0);
  if (h >= 7) {
    check(`h=${h} T2 oA-pow-empty`, iA.length === 0);
    check(`h=${h} T3 oB-pow-empty`, iB.length === 0);
  } else {
    check(`h=5 T2 oA-pow={4,8}`, sortedNumStr(iA) === '4,8');
    check(`h=5 T3 oB-pow={4,8}`, sortedNumStr(iB) === '4,8');
  }

  const AB = interCount(oA, oB, n);
  const A6 = interCount(oA, o6, n);
  const B6 = interCount(oB, o6, n);
  if (h >= 11) check(`h=${h} cross-disjoint`, AB === 0 && A6 === 0 && B6 === 0);
  if (h === 5) check(`h=5 A~B`, AB === 6 && A6 === 0 && B6 === 0);
  if (h === 7) check(`h=7 B~seg`, B6 === 6 && AB === 0 && A6 === 0);
  if (h === 9) check(`h=9 A~B`, AB === 6 && A6 === 0 && B6 === 0);

  // translation part
  const tpartFracs = [];
  for (let i = 1; i < h; i++) {
    if (gcd(i, h) !== 1) continue;
    for (const f of orbitFracs(1n << BigInt(i), n)) {
      if (!tpartFracs.some((e) => fracEq(e, f, n))) tpartFracs.push(f);
    }
  }
  const N_h = 3 + 6 * (eulerPhi(h) / 2 - 1);
  check(`h=${h} N(h)`, tpartFracs.length === N_h);

  const inTrans = (f) => tpartFracs.some((e) => fracEq(e, f, n));
  const cls = [...o6, ...oA, ...oB];
  const clsUnique = cls.filter((f, idx) => !cls.slice(0, idx).some((e) => fracEq(e, f, n)));
  const clsT = clsUnique.filter(inTrans);
  if (h >= 7) check(`h=${h} classical-cap-translation-empty`, clsT.length === 0);
  else {
    check(`h=5 A-subset-trans`, oA.every(inTrans) && oB.every(inTrans));
    check(`h=5 seg-outside-trans`, o6.every((f) => !inTrans(f)));
    check(`h=5 clsT=6`, clsT.length === 6);
  }
  const U = clsUnique.length - clsT.length;
  const Uexp = h === 5 ? 2 : h === 7 ? 8 : h === 9 ? 12 : 18;
  check(`h=${h} U(h)`, U === Uexp);
  const censusSize = tpartFracs.length + U;
  if (KNOWN_CENSUS[h] !== undefined) check(`h=${h} census=${KNOWN_CENSUS[h]}`, censusSize === KNOWN_CENSUS[h]);

  log(`h=${h} s=${s} g=${g} |6|=${o6.length} |A|=${oA.length} |B|=${oB.length} 6^pow={${sortedNumStr(i6)}} A^pow={${sortedNumStr(iA)}} B^pow={${sortedNumStr(iB)}} AB=${AB} A6=${A6} B6=${B6} N(h)=${tpartFracs.length} U=${U} union_known=${censusSize}`);
}

log(`RESULT ${allOk ? 'ALL_OK' : 'FAILED'} checks_h5_61`);
log(`meta impl=B method=pgl2-fraction-no-inverse h=5..61 odd n=2^h-1 deterministic=yes`);
console.log(lines.join('\n'));
if (!allOk) process.exit(1);
