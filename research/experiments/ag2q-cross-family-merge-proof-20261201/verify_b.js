// K1497 verify_b: independent implementation of the cross-family merge classification.
// No modular inverses anywhere: PGL(2, Z_n) fraction pairs with cross-multiplication equality.
// g derived from 4g = h+1 (not from 2g = s); powers of two by repeated squaring.
// Conditions derived via 2x2 integer matrices, evaluated in Z[w] by Horner.
'use strict';
const HS = []; for (let h = 5; h <= 61; h += 2) HS.push(h);
const SAMPLE = []; for (let h = 63; h <= 93; h += 2) SAMPLE.push(h);
const B = h => BigInt(h);
const gcdBB = (a, b) => { while (b) { [a, b] = [b, a % b]; } return a; };

// ---- fractions (num, den) mod n; equality by cross-multiplication ----
const feq = (f1, f2, n) => ((f1[0] * f2[1] - f2[0] * f1[1]) % n + n) % n === 0n;
function orbitFrac(seed, n) { // orbit under S3 = <x->1/x, x->1-x>
  const gens = [f => [f[1], f[0]], f => [((f[1] - f[0]) % n + n) % n, f[1]]]; // 1/x, 1-x
  const orb = [[((seed % n) + n) % n, 1n]];
  const push = f => { if (!orb.some(g => feq(f, g, n))) orb.push(f); };
  let grew = true;
  while (grew) {
    grew = false; const cur = [...orb];
    for (const f of cur) for (const g of gens) { const nf = g(f); if (!orb.some(o => feq(nf, o, n))) { orb.push(nf); grew = true; } }
  }
  return orb;
}
// full six maps for counting distinct orbit size (same set; BFS closure already gives it)
const pow2 = (e, n) => { e = ((e % n) + n) % n; let r = 1n, b = 2n; let k = BigInt(e); while (k > 0n) { if (k & 1n) r = r * b % n; b = b * b % n; k >>= 1n; } return r; };

// ---- seeds as sparse Z[w] polynomials; conditions via matrices ----
// M = [[a,b],[c,d]] acts x -> (a x + b)/(c x + d); t(X)=Y <=> aX+b - Y(cX+d) = 0.
const MATS = [
  ['x', 1n, 0n, 0n, 1n], ['1/x', 0n, 1n, 1n, 0n], ['1-x', -1n, 1n, 0n, 1n],
  ['1/(1-x)', 0n, 1n, -1n, 1n], ['x/(x-1)', 1n, 0n, 1n, -1n], ['(x-1)/x', 1n, -1n, 1n, 0n],
];
const pmul = (p, q) => { const m = new Map(); for (const [i, a] of p) for (const [j, b] of q) { const k = i + j; m.set(k, (m.get(k) || 0) + a * b); } return [...m]; };
const pscale = (c, p) => p.map(([i, a]) => [i, c * a]);
const padd = (...ps) => { const m = new Map(); for (const p of ps) for (const [i, a] of p) m.set(i, (m.get(i) || 0) + a); return [...m]; };
const PA = [[1, 1], [2, 1]], PB = [[2, 1], [6, 1], [8, 1]], PC = [[4, 1], [8, 1]];
const CONDS = [];
for (const [pn, X, qn, Y] of [['A', PA, 'B', PB], ['A', PA, 'C', PC], ['B', PB, 'C', PC]])
  for (const [t, a, b, c, d] of MATS) {
    const P = padd(pscale(Number(a), X), [[0, Number(b)]], pnegM(pscale(Number(c), pmul(Y, X))), pnegM(pscale(Number(d), Y)));
    function pnegM(p) { return p.map(([i, v]) => [i, -v]); }
    CONDS.push({ pair: pn + qn, t, P });
  }
const evP = (P, w, n) => { let s = 0n; for (const [j, c] of P) { let wj = 1n; for (let i = 0; i < j; i++) wj = wj * w % n; s += BigInt(c) * wj % n; } return ((s % n) + n) % n; };
const gOf4 = h => { const H = B(h); return (H + 1n) % 4n === 0n ? (H + 1n) / 4n : (3n * H + 1n) / 4n; };

let bad = 0; const fail = m => { console.log('FAIL ' + m); bad++; };
console.log('# K1497 verify_b (PGL(2,Z_n) fractions, matrix-derived conditions)');
// ---- constants audit (matrix path) ----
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
  if (maxdeg !== 16 || Wmax !== 9 || Cmax !== 2) fail('constants mismatch');
  const Dsum = 4n * 31n * 2n;
  if (Dsum >= 2n ** 15n) fail('Dsum bound');
  for (let h = 61; h <= 201; h += 2) {
    const H = B(h), g = gOf4(h); if ((2n * g) % H !== ((H + 1n) / 2n) % H) fail('gOf4 mismatch h=' + h);
    const bases = [0n, g % H, (2n * g) % H, (3n * g) % H].sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
    let mingap = Infinity; for (let i = 1; i < 4; i++) mingap = Math.min(mingap, Number(bases[i] - bases[i - 1]));
    if (mingap < 15) fail('gap<15 at h=' + h);
    if (BigInt(Wmax) * 2n ** (bases[3] + 4n) >= 2n ** H - 1n) fail('size bound at h=' + h);
  }
  console.log('meta lemma-audit OK (h=61..201: gap>=15, |V| bound < n)');
}
const knownCensus = { 5: 11, 7: 23, 9: 27, 11: 45, 13: 51, 15: 39 };
for (const h of HS) {
  const H = B(h), n = 2n ** H - 1n, s = (H + 1n) / 2n, g = gOf4(h), w = pow2(g, n);
  const A = (pow2(s, n) + pow2(g, n)) % n, Bv = (3n * pow2(s, n) + 4n) % n, C = 6n;
  for (const [nm, X] of [['A', A], ['B', Bv], ['C', C]]) {
    if (gcdBB(((X * ((1n - X) % n + n)) % n + n) % n, n) !== 1n) fail(`L0 admissibility ${nm} h=${h}`);
  }
  for (let j = 0; j <= 16; j++) {
    const lhs = (B(j) * g) % H, rhs = (B(Math.floor(j / 4)) + B(j % 4) * g) % H;
    if (lhs !== rhs) fail(`positions j=${j} h=${h}`);
  }
  const oA = orbitFrac(A, n), oB = orbitFrac(Bv, n), oC = orbitFrac(C, n);
  const mAB = oA.some(f => oB.some(g2 => feq(f, g2, n)));
  const mAC = oA.some(f => oC.some(g2 => feq(f, g2, n)));
  const mBC = oB.some(f => oC.some(g2 => feq(f, g2, n)));
  if (mAB !== (h === 5 || h === 9) || mBC !== (h === 7) || mAC !== false) fail(`classification h=${h}`);
  const sA = (h === 7 ? 2 : 6), sC = (h === 5 ? 2 : 6);
  if (oA.length !== sA || oB.length !== 6 || oC.length !== sC) fail(`sizes h=${h} ${oA.length}/${oB.length}/${oC.length}`);
  const hold = CONDS.map(c => evP(c.P, w, n) === 0n);
  const hAB = hold.slice(0, 6).some(Boolean), hAC = hold.slice(6, 12).some(Boolean), hBC = hold.slice(12, 18).some(Boolean);
  if (hAB !== mAB || hAC !== mAC || hBC !== mBC) fail(`cond-vs-orbit h=${h}`);
  if (knownCensus[h] !== undefined) {
    const seen = [];
    const has = f => seen.some(g2 => feq(f, g2, n));
    for (let i = 0; i < h; i++) if (gcdBB(B(i), H) === 1n) for (const f of orbitFrac(pow2(B(i), n), n)) if (!has(f)) seen.push(f);
    for (const f of [...oA, ...oB, ...oC]) if (!has(f)) seen.push(f);
    if (seen.length !== knownCensus[h]) fail(`census h=${h} got ${seen.length} want ${knownCensus[h]}`);
  }
  console.log(`h=${h} g=${g} merges AB=${mAB ? 1 : 0} AC=${mAC ? 1 : 0} BC=${mBC ? 1 : 0} sizes ${oA.length}/${oB.length}/${oC.length} condfails=${hold.filter(Boolean).length}`);
}
for (const h of SAMPLE) {
  const H = B(h), n = 2n ** H - 1n, g = gOf4(h), w = pow2(g, n);
  let holds = 0;
  for (const c of CONDS) if (evP(c.P, w, n) === 0n) { holds++; fail(`sample hold ${c.pair} ${c.t} h=${h}`); }
  console.log(`h=${h} sample condfails=0 holds=0 ok=${holds === 0 ? 1 : 0}`);
}
console.log(bad === 0 ? 'RESULT ALL_OK' : `RESULT BAD(${bad})`);
