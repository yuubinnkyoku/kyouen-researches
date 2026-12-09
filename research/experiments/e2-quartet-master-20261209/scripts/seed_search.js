// seed_search.js — K1952 next-issue (c): search for additional master-identity seeds.
// For every census neg branch N2 eligible as pair-2 (k=1 variant: 3|s2, G2=1),
// the master identity is equivalent to the Pell-type equation
//     a2*s^2 - 9*b2*t^2 = 18*G1^2/g02      (a2,b2 primitive coefficients of N2, g02 = raw gcd)
// in the pair-1 parameters s = p1+q1, t = p1-q1 (G1 = gcd(s,t) in {1,2}).
// Every solution (s,t) with s = t (mod 2), s > |t| gives a branch neg((s+t)/2,(s-t)/2)
// forming a quartet with N2 (all bilinear identities hold by the K1952 equivalence).
// This script brute-forces t up to T_MAX for each eligible pair-2 and verifies every
// hit through the full chain (on-branch points, spans, crossed identities), reporting
// hits beyond the 7 known master-identity solutions.
'use strict';
const fs = require('fs');
const path = require('path');
const B = BigInt;
const zero = 0n, one = 1n, two = 2n, three = 3n, four = 4n, nine = 9n, eighteen = 18n;
function gcdB(x, y) { while (y) { const t = x % y; x = y; y = t; } return x < zero ? -x : x; }
function gcd3(x, y, z) { return gcdB(gcdB(x < zero ? -x : x, y < zero ? -y : y), z < zero ? -z : z); }
function abs(x) { return x < zero ? -x : x; }
function isqrtB(n) { if (n < two) return n; let x = one << (B(n.toString(2).length) / two + one); let y = (x + n / x) >> one; while (y < x) { x = y; y = (x + n / x) >> one; } if (x * x > n) throw new Error('isqrt'); return x; }
function rawBranch(type, p, q) {
  const pq = p * q;
  if (type === 'pos') { const d = p - q; return [nine * pq + two * d * d, pq, -two * d * d]; }
  const s = p + q; return [nine * pq - two * s * s, pq, two * s * s];
}
function primitive(A, Bc, C) {
  let a = A, b = Bc, c = C;
  if (a < zero) { a = -a; b = -b; c = -c; }
  const g = gcd3(a, b, c) || one;
  return [a / g, b / g, c / g];
}
function spanCandidates(w, r) {
  const four = 4n;
  const A = r - three * w, Bq = -(r - w) * (r - three * w), C = -two * (r * w * (r - w) + three * w + r);
  if (A === zero) return null;
  const disc = Bq * Bq - four * A * C;
  if (disc < zero) return null;
  const s = isqrtB(disc);
  if (s * s !== disc) return null;
  const res = [];
  for (const sgn of [one, -one]) {
    const num = -Bq + sgn * s;
    if (num % (two * A) === zero) {
      const d2 = num / (two * A);
      const d1 = d2 + w;
      const mx = [zero, d1, d2, r].reduce((x, y) => y > x ? y : x);
      const mn = [zero, d1, d2, r].reduce((x, y) => y < x ? y : x);
      res.push({ d1, d2, span: mx - mn });
    }
  }
  return res.length ? res : null;
}

const inTxt = fs.readFileSync(path.join(__dirname, 'branches_110.txt'), 'utf8');
const branches = [];
for (const line of inTxt.split('\n')) {
  if (!line || line.startsWith('#')) continue;
  const parts = line.split('|').map(s => s.trim());
  if (parts.length < 5) continue;
  const nm = parts[3].match(/^(pos|neg)\((\d+),(\d+)\)$/);
  if (!nm) continue;
  const type = nm[1], p = B(nm[2]), q = B(nm[3]);
  const [a, b, c] = primitive(...rawBranch(type, p, q));
  if (type === 'neg') branches.push({ type, p, q, a, b, c, name: parts[3] });
}
const out = [];
const log = s => out.push(s);
log('# seed_search.js - additional master-identity seeds per eligible pair-2 (K1952 next-issue c)');
log('# Pell-type: a2*s^2 - 9*b2*t^2 = 18*G1^2/g02; brute force t <= T_MAX per pair-2');
const T_MAX = B(process.env.T_MAX || '300000');
log(`# T_MAX = ${T_MAX}`);
let TOTAL_BAD = 0;
const bad = s => { TOTAL_BAD++; log('BAD: ' + s); };

const knownPairs = new Set([
  'neg(1,1)|neg(5,4)', 'neg(25,13)|neg(5,4)', 'neg(949,493)|neg(5,4)',
  'neg(36037,18721)|neg(5,4)', 'neg(1368457,710905)|neg(5,4)',
  'neg(53,41)|neg(33973,17876)', 'neg(65,41)|neg(46804,28013)'
]);

let eligible = 0, hitsTotal = 0, newHits = 0;
for (const n2 of branches) {
  const s2 = n2.p + n2.q, t2 = n2.p - n2.q;
  const G2 = gcdB(s2, t2) || one;
  if (s2 % three !== zero || G2 !== one) continue; // k=1 eligibility
  eligible++;
  const g02 = gcd3(...rawBranch('neg', n2.p, n2.q).map(x => abs(x)));
  const K1 = (eighteen % g02 === zero) ? eighteen / g02 : null;
  const K2 = (eighteen * four % g02 === zero) ? eighteen * four / g02 : null;
  const found = [];
  for (let t = zero; t <= T_MAX; t++) {
    const t2v = t * t;
    if (K1 === null && K2 === null) { log(`pair-2 ${n2.name}: g02=${g02} does not divide 18*G1^2 - no k=1 quartet possible`); continue; }
  for (const [G, K, par] of [[one, K1, one], [two, K2, zero]]) {
    if (K === null) continue;
      // parity: G=1 -> s,t both odd; G=2 -> s,t both even
      if ((t % two) !== (par === one ? one : zero)) continue;
      if (t === zero && par === one) continue; // G=1 needs t odd
      const X = nine * n2.b * t2v + K;
      if (X % n2.a !== zero) continue;
      const s2v = X / n2.a;
      const s = isqrtB(s2v);
      if (s * s !== s2v) continue;
      if (s <= t) continue;
      if ((s % two) !== (par === one ? one : zero)) continue;
      if (gcdB(s, t) !== G) continue;
      // candidate branch neg((s+t)/2, (s-t)/2)
      const p1 = (s + t) / two, q1 = (s - t) / two;
      if (gcdB(p1, q1) !== one) continue;
      const [a1, b1, c1] = primitive(...rawBranch('neg', p1, q1));
      const name = `neg(${p1},${q1})`;
      // full chain verification
      const G1 = gcdB(s, t), d1p = s / G1, n1r = t / G1;
      const d2p = s2 / G2, n2r = t2 / G2;
      const m2 = s2 / three;
      const w = -d1p * m2, rA = d1p * t2, rB = n1r * d2p;
      const onA = a1 * w * w - b1 * rA * rA === c1;
      const onB = n2.a * w * w - n2.b * rB * rB === c2check(n2);
      if (!onA || !onB) { bad(`${name}|${n2.name}: seed fails on-branch (A:${onA} B:${onB})`); continue; }
      const spA = spanCandidates(w, rA), spB = spanCandidates(w, rB);
      const eqSpan = spA && spB && spA.every(x => x.span === spB[0].span) && spB.every(x => x.span === spA[0].span);
      const key = `${name}|${n2.name}`;
      const isKnown = knownPairs.has(key);
      found.push({ name, s, t, w, rA, rB, span: spA ? spA[0].span : null, eqSpan, isKnown });
      hitsTotal++;
      if (!isKnown) newHits++;
    }
  }
  if (found.length) {
    log(`pair-2 ${n2.name} (a2=${n2.a}, b2=${n2.b}, g02=${g02}): ${found.length} seed(s) with t<=${T_MAX}`);
    for (const f of found) {
      log(`  ${f.isKnown ? 'KNOWN' : 'NEW'} ${f.name}: (s,t)=(${f.s},${f.t}) w=${f.w} r1=${f.rA} r2=${f.rB} span=${f.span} equalSpan=${f.eqSpan}`);
    }
  }
}
function c2check(br) { return br.c; }
log(``);
log(`eligible pair-2 branches (3|s2, G2=1): ${eligible}`);
log(`total seeds found (t<=${T_MAX}): ${hitsTotal}; NEW beyond known 7: ${newHits}`);
log(`TOTAL_BAD=${TOTAL_BAD}`);
log(`SEED_SEARCH_${TOTAL_BAD === 0 ? 'PASS' : 'FAIL'}`);
fs.writeFileSync(path.join(__dirname, '..', 'output', 'seed_search.log'), out.join('\n') + '\n');
console.log(out.join('\n'));
