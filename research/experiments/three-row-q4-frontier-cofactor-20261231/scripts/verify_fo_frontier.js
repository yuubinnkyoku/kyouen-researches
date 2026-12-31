// verify_fo_frontier.js — parameterized constructive verification of a first occurrence
// found by the cofactor-filter engine (frontier takeover, kit three-row-q4-frontier-cofactor-20261231).
// Same gates as the published verify_fo.js of kit three-row-q4-cofactor-filter-20261231:
//   G1: every claimed prime factor passes BigInt Miller-Rabin (deterministic bases),
//   G2: product of p^e equals s^2+8 exactly (BigInt),
//   G3: every odd prime factor is 1 or 3 mod 8 (5,7 mod 8 impossible in s^2+8),
//   G4: inert (3 mod 8) exponents are even.
// Then the combo gates from verifySpan: hits == mult (closed form), selfConj == S,
// combos == D, canonical equation + bounds + distinctness per hit.
// Usage: node verify_fo_frontier.js <s> '<facs>' <mult>
//   e.g. node verify_fo_frontier.js 34877811059082433 '3^2*17^6*97^4*137^2*3370034386513' 105
// The mult-first-occurrence kit scripts are reused unmodified from the sibling kit
// (repo layout: research/experiments/three-row-q4-mult-first-occurrence-20261231).
'use strict';
const fs = require('fs');
const path = require('path');
const KIT_CANDIDATES = [
  path.resolve(__dirname, '../three-row-q4-mult-first-occurrence-20261231/scripts'), // local recovery layout
  path.resolve(__dirname, '../../three-row-q4-mult-first-occurrence-20261231/scripts'), // published kit layout
];
const KIT = KIT_CANDIDATES.find(d => fs.existsSync(path.join(d, 'combo_verify.js')));
if (!KIT) throw new Error('mult-first-occurrence kit scripts not found from ' + __dirname);
const { spanCombosBig } = require(path.join(KIT, 'combo_verify.js'));
const { multFromFac } = require(path.join(KIT, 'first_occurrence.js'));

function powmod(b, e, m) { b %= m; let r = 1n; while (e > 0n) { if (e & 1n) r = (r * b) % m; b = (b * b) % m; e >>= 1n; } return r; }
function isPrimeBig(n) {
  if (n < 2n) return false;
  for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n % p === 0n) return n === p;
  }
  let d = n - 1n, r = 0n;
  while (d % 2n === 0n) { d /= 2n; r++; }
  for (const a of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n]) {
    if (a % n === 0n) continue; // base not coprime (a >= n, only possible when n is a small prime)
    let x = powmod(a, d, n);
    if (x === 1n || x === n - 1n) continue;
    let ok = false;
    for (let i = 0n; i < r - 1n; i++) { x = (x * x) % n; if (x === n - 1n) { ok = true; break; } }
    if (!ok) return false;
  }
  return true;
}

function verifyFO(sStr, facStr, expectMult) {
  const s = BigInt(sStr);
  const n = s * s + 8n;
  // parse "3^2*17^6*..." (or p with no ^)
  const fac = [];
  for (const part of facStr.split('*')) {
    const m = part.match(/^(\d+)(?:\^(\d+))?$/);
    if (!m) throw new Error('bad fac token: ' + part);
    fac.push([BigInt(m[1]), m[2] ? Number(m[2]) : 1]);
  }
  // G1 primality
  for (const [p] of fac) if (!isPrimeBig(p)) throw new Error('G1 FAIL: ' + p.toString() + ' not prime (s=' + sStr + ')');
  // G2 product
  let prod = 1n;
  for (const [p, e] of fac) prod *= p ** BigInt(e);
  if (prod !== n) throw new Error('G2 FAIL: product mismatch for s=' + sStr);
  // G3 residues
  for (const [p] of fac) {
    if (p === 2n) continue;
    const m8 = p % 8n;
    if (m8 !== 1n && m8 !== 3n) throw new Error('G3 FAIL: p=' + p.toString() + ' is ' + m8.toString() + ' mod 8');
  }
  // G4 inert parity
  for (const [p, e] of fac) {
    if (p !== 2n && p % 8n === 3n && e % 2 === 1) throw new Error('G4 FAIL: inert odd exponent p=' + p.toString());
  }
  const { mult, D, S } = multFromFac(fac);
  if (mult !== expectMult) throw new Error('closed form mult=' + mult + ' != expected ' + expectMult + ' for s=' + sStr);
  const r = spanCombosBig(s, n, fac);
  // per-hit gates (same as verifySpan)
  const seen = new Set();
  for (const h of r.hits) {
    const lhs = h.a2 * (s - h.a2);
    const rhs = 2n * h.a1 * (s - h.a1) + 2n;
    if (lhs !== rhs) throw new Error('canonical equation FAIL s=' + sStr + ' a1=' + h.a1 + ' a2=' + h.a2);
    if (h.a1 < 0n || h.a2 < 1n || 2n * h.a2 >= s) throw new Error('bounds FAIL s=' + sStr);
    const key = h.a1.toString() + '/' + h.a2.toString();
    if (seen.has(key)) throw new Error('duplicate solution s=' + sStr);
    seen.add(key);
  }
  if (r.inertOdd) throw new Error('inertOdd unexpectedly s=' + sStr);
  if (r.hits.length !== mult) throw new Error('hits=' + r.hits.length + ' != mult=' + mult + ' s=' + sStr);
  if (r.selfConj !== S) throw new Error('selfConj=' + r.selfConj + ' != S=' + S + ' s=' + sStr);
  if (r.combos !== D) throw new Error('combos=' + r.combos + ' != D=' + D + ' s=' + sStr);
  console.log(`s=${sStr}  s^2+8 = ${facStr}`);
  console.log(`  closed form: D=${D} S=${S} mult=${mult} (expected ${expectMult})`);
  console.log(`  constructive: combos=${r.combos} hits=${r.hits.length} losers=${r.losers} selfConj=${r.selfConj}`);
  console.log(`  -> CONSTRUCTIVELY VERIFIED mult(${sStr}) = ${mult}`);
  for (const h of r.hits.slice(0, 4)) console.log(`     (a1,a2)=(${h.a1},${h.a2})${h.self ? ' SELF' : ''}`);
  if (r.hits.length > 4) console.log(`     ... (${r.hits.length - 4} more)`);
  return { s, mult, hits: r.hits.length };
}

if (require.main === module) {
  const [sStr, facStr, multStr] = process.argv.slice(2);
  if (!sStr || !facStr || !multStr) {
    console.log("usage: node verify_fo_frontier.js <s> '<facs>' <mult>");
    console.log("  e.g. node verify_fo_frontier.js 34877811059082433 '3^2*17^6*97^4*137^2*3370034386513' 105");
    process.exit(2);
  }
  verifyFO(sStr, facStr, parseInt(multStr));
  console.log('VERIFIED');
}
module.exports = { verifyFO };