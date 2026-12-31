// combo_verify_big.js — constructive verification of mult(s) for BigInt s
// (beyond 2^53). Ported verbatim from the published kit
// research/experiments/three-row-q4-mult-first-occurrence-20261231/scripts/combo_verify.js
// (K8269 combo_windows lineage): element arithmetic in Z[sqrt(2)] is BigInt
// throughout there already; only factorS(s) was Number-limited, so this port
// takes the factorization as input (product- and residue-verified by the
// caller, bigint116.js) instead of calling factorS.
//
// Gate (same as the kit's G4): combos === D, hits === mult = (D-S)/2,
// selfConj === S, canonical equation a2*(s-a2) = 2*a1*(s-a1)+2 in BigInt,
// bounds a1 >= 0, a2 >= 1, 2*a2 < s, solutions pairwise distinct.
//
// Modes:
//   selftest                     — kit spans 48, 915, 63, 3 via factorS (Number path)
//   verify <cands.json> [mult]   — verify every entry of a bigint116 dump with
//                                  the given mult (default 17): parse fac string,
//                                  re-verify product + residues, run the gate.

'use strict';
const { factorS, multFromFac } = require('./first_occurrence.js');

function sqrtModPBig(a, p) {
  a = ((a % p) + p) % p;
  if (a === 0n) return 0n;
  function powmod(b, e, m) { b %= m; let r = 1n; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
  if (powmod(a, (p - 1n) / 2n, p) !== 1n) return null;
  if (p % 4n === 3n) return powmod(a, (p + 1n) / 4n, p);
  let q = p - 1n, s = 0n;
  while (q % 2n === 0n) { q /= 2n; s++; }
  let z = 2n;
  while (powmod(z, (p - 1n) / 2n, p) !== p - 1n) z++;
  let m = s, c = powmod(z, q, p), t = powmod(a, q, p), r = powmod(a, (q + 1n) / 2n, p);
  while (t !== 1n) {
    let i = 0n, tt = t;
    while (tt !== 1n) { tt = (tt * tt) % p; i++; }
    const b = powmod(c, 1n << (m - i - 1n), p);
    m = i; c = (b * b) % p; t = (t * c) % p; r = (r * b) % p;
  }
  return r;
}
function floorDiv(c, d) { let q = c / d; if ((c % d !== 0n) && ((c < 0n) !== (d < 0n))) q -= 1n; return q; }
function divRound(c, d) { return floorDiv(2n * c + d, 2n * d); }
function primeElementAbove(p) {
  const z = sqrtModPBig(2n, p);
  if (z === null) throw new Error("2 not QR mod " + p);
  let a = [p, 0n], b = [z, 1n];
  for (let it = 0; it < 500; it++) {
    const [b0, b1] = b;
    if (b0 === 0n && b1 === 0n) break;
    const Nb = b0 * b0 - 2n * b1 * b1;
    const c0 = a[0] * b0 - 2n * a[1] * b1;
    const c1 = a[1] * b0 - a[0] * b1;
    const q0 = divRound(c0, Nb), q1 = divRound(c1, Nb);
    const r = [a[0] - (q0 * b0 + 2n * q1 * b1), a[1] - (q0 * b1 + q1 * b0)];
    if (r[0] === 0n && r[1] === 0n) { a = b; break; }
    a = b; b = r;
  }
  const N = a[0] * a[0] - 2n * a[1] * a[1];
  const absN = N < 0n ? -N : N;
  if (absN !== p) throw new Error("prime element fail p=" + p + " got N=" + N);
  if (N < 0n) a = [a[0] + 2n * a[1], a[0] + a[1]];
  return a;
}
function emul(a, b) { return [a[0] * b[0] + 2n * a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function powEl(el, k) { let r = [1n, 0n]; for (let i = 0; i < k; i++) r = emul(r, el); return r; }
function windowRep(core, n) {
  let [X, W] = core;
  const seen = new Set();
  for (let it = 0; it < 500; it++) {
    if (X < 0n) { X = -X; W = -W; }
    if (X * X - 2n * W * W !== n) throw new Error("norm drift");
    if (W > 0n && 2n * W < X) return [X, W];
    const key = X.toString() + "/" + W.toString();
    if (seen.has(key)) return null;
    seen.add(key);
    if (W <= 0n) { [X, W] = [3n * X + 4n * W, 2n * X + 3n * W]; }
    else { [X, W] = [3n * X - 4n * W, -2n * X + 3n * W]; }
  }
  return null;
}
function spanCombosBig(s, n, fac) {
  let a2 = 0; const split = [], inert = [];
  for (const [p, e] of fac) {
    if (p === 2n) { a2 = e; continue; }
    const m8 = p % 8n;
    if (m8 === 1n) split.push([p, e]);
    else if (m8 === 3n) { if (e % 2 === 1) return { hits: [], combos: 0, losers: 0, selfConj: 0, inertOdd: true }; inert.push([p, e / 2]); }
    else throw new Error("impossible prime residue p=" + p);
  }
  let base;
  if (a2 % 2 === 0) base = [1n << BigInt(a2 / 2), 0n];
  else base = [0n, 1n << BigInt((a2 - 1) / 2)];
  for (const [q, f] of inert) { let qf = 1n; for (let i = 0; i < f; i++) qf *= q; base = emul(base, [qf, 0n]); }
  const pis = split.map(([p]) => primeElementAbove(p));
  const pisC = pis.map(([A, B]) => [A, -B]);
  const D = split.reduce((acc, [, e]) => acc * (e + 1), 1);
  const hits = []; let losers = 0, selfConj = 0;
  const idx = split.map(() => 0);
  for (let c = 0; c < D; c++) {
    let el = base;
    let isSelf = true;
    for (let j = 0; j < split.length; j++) {
      const e = split[j][1], i = idx[j];
      if (2 * i !== e) isSelf = false;
      el = emul(el, emul(powEl(pis[j], i), powEl(pisC[j], e - i)));
    }
    if (a2 % 2 === 1) el = emul([1n, 1n], el);
    const rep = windowRep(el, n);
    if (rep === null) { losers++; if (isSelf) selfConj++; }
    else {
      const [X, W] = rep;
      const u = (X - BigInt(s)) / 2n, a2v = W - u, a1v = (W - X + BigInt(s)) / 2n;
      hits.push({ X, W, u, a1: a1v, a2: a2v, self: isSelf });
    }
    for (let j = split.length - 1; j >= 0; j--) {
      idx[j]++;
      if (idx[j] <= split[j][1]) break;
      idx[j] = 0;
    }
  }
  return { hits, combos: D, losers, selfConj, inertOdd: false };
}

function parseFac(str) {
  return str.split('*').map(tok => {
    const i = tok.indexOf('^');
    return i < 0 ? [BigInt(tok), 1] : [BigInt(tok.slice(0, i)), parseInt(tok.slice(i + 1), 10)];
  });
}

function verifySpanBig(s, fac, opts) {
  opts = opts || {};
  const n = s * s + 8n;
  // re-verify factorization product and residues
  let prod = 1n;
  for (const [p, e] of fac) { let t = 1n; for (let i = 0; i < e; i++) t *= p; prod *= t; }
  if (prod !== n) throw new Error('fac product mismatch s=' + s.toString());
  const { mult, D, S } = multFromFac(fac);
  const r = spanCombosBig(s, n, fac);
  const sb = s;
  const seen = new Set();
  for (const h of r.hits) {
    const lhs = h.a2 * (sb - h.a2);
    const rhs = 2n * h.a1 * (sb - h.a1) + 2n;
    if (lhs !== rhs) throw new Error(`canonical equation FAIL s=${s} a1=${h.a1} a2=${h.a2}`);
    if (h.a1 < 0n || h.a2 < 1n || 2n * h.a2 >= sb) throw new Error(`bounds FAIL s=${s}`);
    const key = h.a1.toString() + '/' + h.a2.toString();
    if (seen.has(key)) throw new Error(`duplicate solution s=${s}`);
    seen.add(key);
  }
  if (r.inertOdd) {
    if (r.hits.length !== 0) throw new Error(`inertOdd but hits s=${s}`);
  } else {
    if (r.hits.length !== mult) throw new Error(`hits=${r.hits.length} != mult=${mult} s=${s}`);
    if (r.selfConj !== S) throw new Error(`selfConj=${r.selfConj} != S=${S} s=${s}`);
    if (r.combos !== D) throw new Error(`combos=${r.combos} != D=${D} s=${s}`);
  }
  if (opts.verbose) {
    console.log(`s=${s} mult=${mult} D=${D} S=${S}: combos=${r.combos} hits=${r.hits.length} losers=${r.losers} selfConj=${r.selfConj} -> VERIFIED`);
    if (opts.solutions) for (const h of r.hits) console.log(`   (a1,a2)=(${h.a1},${h.a2})  [X,W]=(${h.X},${h.W}) u=${h.u}${h.self ? ' SELF' : ''}`);
  }
  return { s, n, mult, D, S, hits: r.hits, selfConj: r.selfConj, combos: r.combos };
}

// kit-compatible selftest via the Number factorS path
function verifySpanNumber(s, opts) {
  const { n, fac } = factorS(s);
  return verifySpanBig(BigInt(s), fac, opts);
}

if (require.main === module) {
  const args = process.argv.slice(2);
  if (args[0] === 'selftest') {
    for (const s of [3, 63, 915, 48, 309, 14487, 2248083, 73923069, 63977712]) verifySpanNumber(s, { verbose: true, solutions: s === 915 });
    console.log('ALL VERIFIED (9 kit spans)');
  } else if (args[0] === 'verify') {
    const cands = JSON.parse(require('fs').readFileSync(args[1], 'utf8'));
    const wantMult = args[2] !== undefined ? parseInt(args[2], 10) : 17;
    const targets = cands.filter(c => c.mult === wantMult);
    console.log(`verifying ${targets.length} candidates with mult=${wantMult} from ${args[1]}`);
    const t0 = Date.now();
    let first = null;
    for (const c of targets) {
      const res = verifySpanBig(BigInt(c.s), parseFac(c.fac), { verbose: false });
      if (first === null) first = res;
    }
    console.log(`all ${targets.length} constructive-verified in ${((Date.now() - t0) / 1000).toFixed(1)}s; smallest s=${targets[0].s}`);
    // full solution dump for the smallest
    const r = verifySpanBig(BigInt(targets[0].s), parseFac(targets[0].fac), { verbose: true, solutions: true });
  } else console.log('usage: selftest | verify <cands.json> [mult]');
}
module.exports = { verifySpanBig, verifySpanNumber, spanCombosBig, parseFac };
