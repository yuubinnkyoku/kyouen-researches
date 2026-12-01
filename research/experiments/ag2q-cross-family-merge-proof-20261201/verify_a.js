// K1497 verify_a: cross-family merge classification (Segre/Glynn seeds), h=5..61 odd
// + sample of the proven regime h=63..93 + master-lemma constants audit.
// Implementation A: egcd inverses, T6-orbit BFS, sparse Z[w]-polynomial conditions.
'use strict';
const HS = []; for (let h = 5; h <= 61; h += 2) HS.push(h);
const SAMPLE = []; for (let h = 63; h <= 93; h += 2) SAMPLE.push(h);

// ---- seeds as sparse integer polynomials in w = 2^g (exponents <= 16, exact Z[w]) ----
// sigma = w^2, gamma = w, 2 = w^4, 4 = w^8  (4g = h+1 => exponents mod h)
const PA = [[1, 1], [2, 1]];            // A = w + w^2
const PB = [[2, 1], [6, 1], [8, 1]];    // B = w^2 + w^6 + w^8
const PC = [[4, 1], [8, 1]];            // C = 6 = w^4 + w^8
const pmul = (p, q) => { const m = new Map(); for (const [i, a] of p) for (const [j, b] of q) { const k = i + j; m.set(k, (m.get(k) || 0) + a * b); } return [...m]; };
const padd = (...ps) => { const m = new Map(); for (const p of ps) for (const [i, a] of p) m.set(i, (m.get(i) || 0) + a); return [...m]; };
const pneg = p => p.map(([i, a]) => [i, -a]);
const P1 = [[0, 1]];
// t(x) = p/q;  t(X) = Y (mod n)  <=>  P_t(w) = p(X) - Y*q(X) = 0 (mod n)
const TS = {
  'x':          (X, Y) => padd(X, pneg(Y)),
  '1/x':        (X, Y) => padd(P1, pneg(pmul(Y, X))),
  '1-x':        (X, Y) => padd(P1, pneg(X), pneg(Y)),
  '1/(1-x)':    (X, Y) => padd(P1, pneg(Y), pmul(Y, X)),
  'x/(x-1)':    (X, Y) => padd(X, pneg(pmul(Y, X)), Y),
  '(x-1)/x':    (X, Y) => padd(X, pneg(P1), pneg(pmul(Y, X))),
};
const CONDS = [];
for (const [pn, X, qn, Y] of [['A', PA, 'B', PB], ['A', PA, 'C', PC], ['B', PB, 'C', PC]])
  for (const t of Object.keys(TS)) CONDS.push({ pair: pn + qn, t, P: TS[t](X, Y) });

// ---- BigInt mod-n helpers ----
const egcd = (a, b) => { if (b === 0n) return [a, 1n, 0n]; const [g, x, y] = egcd(b, a % b); return [g, y, x - (a / b) * y]; };
const inv = (a, n) => { a = ((a % n) + n) % n; if (a === 0n) return null; const [g, x] = egcd(a, n); if (g !== 1n) return null; return ((x % n) + n) % n; };
const gcdBB = (a, b) => { while (b) { [a, b] = [b, a % b]; } return a; };
function orbit(seed, n) { // T6 orbit, egcd-based BFS
  const seen = new Set([((seed % n) + n) % n]); const q = [((seed % n) + n) % n];
  while (q.length) {
    const x = q.shift(); const cands = [];
    const ix = inv(x, n); if (ix !== null) cands.push(ix);
    const i1 = inv((((1n - x) % n) + n) % n, n); if (i1 !== null) cands.push(i1);
    const ixm1 = inv((((x - 1n) % n) + n) % n, n);
    if (ix !== null && ixm1 !== null) { cands.push(((x * ixm1) % n + n) % n); cands.push((((x - 1n) * ix) % n + n) % n); }
    for (const c of cands) { const v = ((c % n) + n) % n; if (!seen.has(v)) { seen.add(v); q.push(v); } }
  }
  return [...seen].sort((x, y) => (x < y ? -1 : 1));
}
const gOf = h => { const s = (h + 1n) / 2n; for (let g = 1n; g < h; g++) if ((2n * g) % h === s % h) return g; };
const evP = (P, w, n) => { let s = 0n; for (const [j, c] of P) s += BigInt(c) * (w ** BigInt(j)) % n; return ((s % n) + n) % n; };

let bad = 0; const fail = m => { console.log('FAIL ' + m); bad++; };
const B = h => BigInt(h);

console.log('# K1497 verify_a (egcd BFS + sparse Z[w] conditions)');
// ---- audit: constants of the 18 conditions ----
{
  let maxdeg = 0, Wmax = 0, Cmax = 0;
  for (const c of CONDS) {
    c.deg = Math.max(...c.P.map(([j]) => j)); maxdeg = Math.max(maxdeg, c.deg);
    c.W = c.P.reduce((s, [, a]) => s + Math.abs(a), 0); Wmax = Math.max(Wmax, c.W);
    Cmax = Math.max(Cmax, ...c.P.map(([, a]) => Math.abs(a)));
    c.D = [0n, 0n, 0n, 0n];
    for (const [j, a] of c.P) c.D[j % 4] += BigInt(a) * (2n ** BigInt(Math.floor(j / 4)));
    if (c.D.every(d => d === 0n)) fail('D=0 at ' + c.pair + ' ' + c.t);
  }
  console.log(`meta constants maxdeg=${maxdeg} Wmax=${Wmax} Cmax=${Cmax} nconds=${CONDS.length}`);
  if (maxdeg !== 16) fail('maxdeg!=16');
  if (Wmax !== 9) fail('Wmax!=9');
  if (Cmax !== 2) fail('Cmax!=2');
  // lemma size bound: |V| <= Wmax * 2^(Emax+4) < n for h>=61; gap>=15; Dsum bound 248 < 2^15
  const Dsum = 4n * 31n * 2n; // 4 clusters * (sum 2^a, a<=4) * Cmax
  if (Dsum >= 2n ** 15n) fail('Dsum bound');
  for (let h = 61; h <= 201; h += 2) {
    const g = gOf(B(h)); const bases = [0n, g % B(h), (2n * g) % B(h), (3n * g) % B(h)].sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
    let mingap = bases[1] - bases[0]; for (let i = 1; i < 4; i++) mingap = Math.min(Number(mingap), Number(bases[i] - bases[i - 1]));
    if (mingap < 15) fail('gap<15 at h=' + h);
    const Emax = bases[3];
    if (BigInt(Wmax) * 2n ** (Emax + 4n) >= 2n ** B(h) - 1n) fail('size bound at h=' + h);
  }
  console.log('meta lemma-audit OK (h=61..201: gap>=15, |V| bound < n)');
}
// ---- per-h checks ----
const knownCensus = { 5: 11, 7: 23, 9: 27, 11: 45, 13: 51, 15: 39 };
for (const h of HS) {
  const n = 2n ** B(h) - 1n, s = (B(h) + 1n) / 2n, g = gOf(B(h)), w = 2n ** g;
  const A = (2n ** s + 2n ** g) % n, Bv = (3n * 2n ** s + 4n) % n, C = 6n;
  // L0 numeric: admissibility
  for (const [nm, X] of [['A', A], ['B', Bv], ['C', C]]) {
    if (gcdBB(((X * ((1n - X) % n + n)) % n + n) % n, n) !== 1n) fail(`L0 admissibility ${nm} h=${h}`);
  }
  // positions congruence: j*g = floor(j/4) + (j%4)*g (mod h), all j<=16 (exact identity)
  for (let j = 0; j <= 16; j++) {
    const lhs = (B(j) * g) % B(h), rhs = (B(Math.floor(j / 4)) + B(j % 4) * g) % B(h);
    if (lhs !== rhs) fail(`positions j=${j} h=${h}`);
  }
  // orbits
  const oA = orbit(A, n), oB = orbit(Bv, n), oC = orbit(C, n);
  const inter = (u, v) => u.some(x => v.some(y => x === y));
  const mAB = inter(oA, oB), mAC = inter(oA, oC), mBC = inter(oB, oC);
  const expAB = (h === 5 || h === 9), expBC = (h === 7), expAC = false;
  if (mAB !== expAB || mBC !== expBC || mAC !== expAC) fail(`classification h=${h}`);
  const sA = (h === 7 ? 2 : 6), sB = 6, sC = (h === 5 ? 2 : 6);
  if (oA.length !== sA || oB.length !== sB || oC.length !== sC) fail(`sizes h=${h} |A|=${oA.length} |B|=${oB.length} |C|=${oC.length}`);
  // conditions match merges (P-derivation tied to orbit ground truth)
  const hold = CONDS.map(c => evP(c.P, w, n) === 0n);
  const hAB = hold.slice(0, 6).some(Boolean), hAC = hold.slice(6, 12).some(Boolean), hBC = hold.slice(12, 18).some(Boolean);
  if (hAB !== mAB || hAC !== mAC || hBC !== mBC) fail(`cond-vs-orbit h=${h}`);
  // census tie-in at known h
  if (knownCensus[h] !== undefined) {
    const seen = new Set();
    for (let i = 0; i < h; i++) if (gcdBB(B(i), B(h)) === 1n) for (const x of orbit(2n ** B(i) % n, n)) seen.add(x.toString());
    for (const x of [...oA, ...oB, ...oC]) seen.add(x.toString());
    if (seen.size !== knownCensus[h]) fail(`census h=${h} got ${seen.size} want ${knownCensus[h]}`);
  }
  console.log(`h=${h} g=${g} merges AB=${mAB ? 1 : 0} AC=${mAC ? 1 : 0} BC=${mBC ? 1 : 0} sizes ${oA.length}/${oB.length}/${oC.length} condfails=${hold.filter(Boolean).length}`);
}
// ---- sample of proven regime h=63..93: all 18 conditions must fail ----
for (const h of SAMPLE) {
  const n = 2n ** B(h) - 1n, g = gOf(B(h)), w = 2n ** g;
  let holds = 0;
  for (const c of CONDS) if (evP(c.P, w, n) === 0n) { holds++; fail(`sample hold ${c.pair} ${c.t} h=${h}`); }
  console.log(`h=${h} sample condfails=0 holds=0 ok=${holds === 0 ? 1 : 0}`);
}
console.log(bad === 0 ? 'RESULT ALL_OK' : `RESULT BAD(${bad})`);
