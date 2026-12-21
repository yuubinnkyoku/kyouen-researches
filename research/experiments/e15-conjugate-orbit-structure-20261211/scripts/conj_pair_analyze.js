#!/usr/bin/env node
// conj_pair_analyze.js — σ-conjugate cycle pairs vs judgment outcomes (S1 57-branch probe)
// Pure BigInt, no deps. Reads output/s1-conj-records.json produced by e17s1_conj_probe.js
// (instrumented copy of the pinned e17w6g bundle; S1 checks 57/57 + neither=412 + boundD3=5032
// gate the record extraction).
'use strict';
const fs = require('fs');
const path = require('path');
const HERE = path.dirname(__dirname);
const rec = JSON.parse(fs.readFileSync(path.join(HERE, 'output', 's1-conj-records.json'), 'utf8'));
const cycles = rec.cycles, judged = rec.judged;

function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function tau(D, s, P, Q) {
  const a = Q > 0n ? floorDiv(P + s, Q) : -floorDiv(P + s, -Q) - 1n;
  const Pn = a * Q - P;
  const Qn = (D - Pn * Pn) / Q;
  return [Pn, Qn];
}
function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }
function branchD(m) {
  const P = m.p * m.q, C = m.sign === 'pos' ? m.p - m.q : m.p + m.q, eps = m.sign === 'pos' ? 1n : -1n;
  const aL = 9n * P + eps * 2n * C * C;
  return aL * P;
}
function parseBranch(br) { const m = br.match(/^(pos|neg)\((\d+),(\d+)\)$/); return { sign: m[1], p: BigInt(m[2]), q: BigInt(m[3]) }; }

// per-branch D/s cache
const bmodel = {};
for (const c of cycles) if (!bmodel[c.br]) { const D = branchD(parseBranch(c.br)); bmodel[c.br] = { D, s: isqrt(D) }; }

// walk full orbit of a cycle (state strings), starting at its entry
function orbit(c) {
  const { D, s } = bmodel[c.br];
  let P = BigInt(c.entryP), Q = BigInt(c.entryQ);
  const eP = P, eQ = Q, lam = c.lam;
  const set = new Set(); const arr = [];
  for (let i = 0; i < lam; i++) {
    set.add(P.toString() + '/' + Q.toString());
    const st = tau(D, s, P, Q); P = st[0]; Q = st[1];
  }
  if (P !== eP || Q !== eQ) throw new Error('orbit did not close: ' + c.br + ' idx ' + c.idx);
  return set;
}

// group cycles per branch (attach global index gi = position in cycles[])
const byBranch = new Map();
cycles.forEach((c, gi) => { c.gi = gi; if (!byBranch.has(c.br)) byBranch.set(c.br, []); byBranch.get(c.br).push(c); });

// candidate pairs: equal lam within a branch
const candidates = [];
for (const [br, cs] of byBranch) {
  const byLam = new Map();
  for (const c of cs) { if (!byLam.has(c.lam)) byLam.set(c.lam, []); byLam.get(c.lam).push(c); }
  for (const [lam, list] of byLam) if (list.length > 1) {
    for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) candidates.push([list[i], list[j]]);
  }
}
console.log('branches=' + byBranch.size + ' cycles=' + cycles.length + ' equal-lam candidate pairs=' + candidates.length);

// conjugacy verification for candidates (orbit set equality under sigma), with memo
const orbitCache = new Map();
function getOrbit(c) { const k = c.br + '#' + c.idx; if (!orbitCache.has(k)) orbitCache.set(k, orbit(c)); return orbitCache.get(k); }
function sigmaImage(set, br) { const { D } = bmodel[br]; const out = new Set(); for (const k of set) { const i = k.indexOf('/'); const P = BigInt(k.slice(0, i)), Q = BigInt(k.slice(i + 1)); const st = sigma(D, P, Q); if (!st) return null; out.add(st[0].toString() + '/' + st[1].toString()); } return out; }

const conjugatePairs = [], nonConjPairs = [];
for (const [A, B] of candidates) {
  const oA = getOrbit(A), oB = getOrbit(B);
  const sA = sigmaImage(oA, A.br);
  const conj = sA !== null && sA.size === oB.size && [...sA].every(k => oB.has(k));
  (conj ? conjugatePairs : nonConjPairs).push([A, B]);
}
console.log('verified sigma-conjugate pairs=' + conjugatePairs.length + ' equal-lam-but-NOT-conjugate=' + nonConjPairs.length);

// judgment records per cycle
const judByCycle = new Map();
for (const j of judged) { const k = j.br + '#' + j.ci; if (!judByCycle.has(k)) judByCycle.set(k, []); judByCycle.get(k).push(j); }
function cycleKey(c) { return c.br + '#' + c.gi; }
function counts(c) {
  const js = judByCycle.get(cycleKey(c)) || [];
  const r = { n: js.length, prin: 0, prinLive: 0, unreal: 0, main: 0, flip: 0, both: 0, neither: 0, unres: 0, dead: 0, fh: [] };
  for (const j of js) {
    if (j.unres) r.unres++;
    if (j.prin) { r.prin++; if (j.live) { r.prinLive++; if (j.cat === 'main') r.main++; else if (j.cat === 'flip') r.flip++; else if (j.cat === 'both') r.both++; else r.neither++; } else r.dead++; }
    else if (j.live) r.unreal++;
    if (j.fh >= 0) r.fh.push(j.fh);
  }
  return r;
}

// report per conjugate pair
let sameCounts = 0, diffCounts = 0, evRevSame = 0, evRevDiff = 0, sigmaMatchedWitness = 0, classCorrAgree = 0, classCorrDisagree = 0;
const pairRows = [];
for (const [A, B] of conjugatePairs) {
  const cA = counts(A), cB = counts(B);
  const same = JSON.stringify([cA.n, cA.prin, cA.prinLive, cA.unreal, cA.main, cA.flip, cA.both, cA.neither, cA.unres, cA.dead]) ===
               JSON.stringify([cB.n, cB.prin, cB.prinLive, cB.unreal, cB.main, cB.flip, cB.both, cB.neither, cB.unres, cB.dead]);
  if (same) sameCounts++; else diffCounts++;
  // events reversal test: B events == reverse-mapped A events?
  const rev1 = A.ev.map(([j, sg]) => [A.lam - j, sg]).sort((a, b) => a[0] - b[0]);
  const rev2 = A.ev.map(([j, sg]) => [A.lam - j, -sg]).sort((a, b) => a[0] - b[0]);
  const bev = B.ev.map(([j, sg]) => [j, sg]).sort((a, b) => a[0] - b[0]);
  const evSame = JSON.stringify(rev1) === JSON.stringify(bev) || JSON.stringify(rev2) === JSON.stringify(bev);
  if (evSame) evRevSame++; else evRevDiff++;
  const evMap = JSON.stringify(rev1) === JSON.stringify(bev) ? 'j->lam-j (sigma kept)' : (JSON.stringify(rev2) === JSON.stringify(bev) ? 'j->lam-j (sigma negated)' : 'NONE');
  // matched-set sigma correspondence
  const SA = new Set(A.matched.map(m => m[0])); const SB = new Set(B.matched.map(m => m[0]));
  const { D } = bmodel[A.br]; let wit = 0;
  for (const k of SA) { const i = k.indexOf('/'); const st = sigma(D, BigInt(k.slice(0, i)), BigInt(k.slice(i + 1))); if (st && SB.has(st[0].toString() + '/' + st[1].toString())) wit++; }
  sigmaMatchedWitness += wit;
  // per-class outcome correspondence on witnessed sigma-pairs
  const jA = judByCycle.get(cycleKey(A)) || [], jB = judByCycle.get(cycleKey(B)) || [];
  const jBByKey = new Map(); for (const j of jB) { if (!jBByKey.has(j.gk)) jBByKey.set(j.gk, []); jBByKey.get(j.gk).push(j); }
  for (const j of jA) {
    const i = j.gk.indexOf('/'); const st = sigma(D, BigInt(j.gk.slice(0, i)), BigInt(j.gk.slice(i + 1)));
    if (!st) continue; const kk = st[0].toString() + '/' + st[1].toString();
    for (const jb of (jBByKey.get(kk) || [])) {
      const agree = (j.prin === jb.prin) && (j.hits === jb.hits) && (j.ph === jb.ph);
      if (agree) classCorrAgree++; else classCorrDisagree++;
    }
  }
  pairRows.push({ br: A.br, a: A.idx, b: B.idx, lam: A.lam, evA: A.nev, evB: B.nev, gA: A.matched.length, gB: B.matched.length, same, evSame, evMap, wit, cA, cB });
}
fs.writeFileSync(path.join(HERE, 'output', 'conj-pairs.json'), JSON.stringify({ conjugatePairs: pairRows, nonConjCount: nonConjPairs.length }, null, 1));
console.log('conjugate pairs: same judgment counts=' + sameCounts + ' DIFFERENT=' + diffCounts);
console.log('events reversal test: same=' + evRevSame + ' diff=' + evRevDiff);
console.log('matched-set sigma witnesses total=' + sigmaMatchedWitness);
console.log('per-class outcome correspondence on sigma-witnessed pairs: agree=' + classCorrAgree + ' disagree=' + classCorrDisagree);
// sample rows
for (const r of pairRows.slice(0, 12)) console.log('  ' + r.br + ' #' + r.a + '/#' + r.b + ' lam=' + r.lam + ' ev=' + r.evA + '/' + r.evB + ' g=' + r.gA + '/' + r.gB + ' sameCounts=' + r.same + ' evRev=' + r.evSame + ' wit=' + r.wit);
// stratified summaries
function strat(pairs, label) {
  let inf = 0, infSame = 0, zero = 0, gEq = 0;
  const evMaps = {};
  for (const [A, B] of pairs) {
    const cA = counts(A), cB = counts(B);
    const tup = c => JSON.stringify([c.n, c.prin, c.prinLive, c.unreal, c.main, c.flip, c.both, c.neither, c.unres, c.dead]);
    const same = tup(cA) === tup(cB);
    if (cA.prin > 0 || cB.prin > 0) { inf++; if (same) infSame++; } else zero++;
    if (A.matched.length === B.matched.length) gEq++;
  }
  console.log(label + ': pairs=' + pairs.length + ' informative(prin>0 either side)=' + inf + ' sameCounts=' + infSame + ' zero-prin pairs=' + zero + ' groupsEqual=' + gEq + '/' + pairs.length);
}
strat(conjugatePairs, 'CONJUGATE');
strat(nonConjPairs, 'CONTROL (equal lam, not conjugate)');
// events sign mapping census over conjugate pairs
const evm = {};
for (const r of pairRows) evm[r.evMap] = (evm[r.evMap] || 0) + 1;
console.log('events mapping census over conjugate pairs: ' + JSON.stringify(evm));
// eventful conjugate pairs (ev>0): how many, and do they exist at all?
const evPairs = pairRows.filter(r => r.evA > 0);
console.log('eventful conjugate pairs=' + evPairs.length + ' (of ' + pairRows.length + ')');
for (const r of evPairs.slice(0, 8)) console.log('  evful ' + r.br + ' #' + r.a + '/#' + r.b + ' lam=' + r.lam + ' ev=' + r.evA + '/' + r.evB + ' map=' + r.evMap + ' same=' + r.same + ' prinLive=' + r.cA.prinLive + '/' + r.cB.prinLive);
// non-conjugate equal-lam control: counts comparison
let ncSame = 0, ncDiff = 0;
for (const [A, B] of nonConjPairs) {
  const cA = counts(A), cB = counts(B);
  const same = JSON.stringify([cA.n, cA.prin, cA.prinLive, cA.unreal, cA.main, cA.flip, cA.both, cA.neither, cA.unres, cA.dead]) ===
               JSON.stringify([cB.n, cB.prin, cB.prinLive, cB.unreal, cB.main, cB.flip, cB.both, cB.neither, cB.unres, cB.dead]);
  if (same) ncSame++; else ncDiff++;
}
console.log('control (equal lam, NOT conjugate): same counts=' + ncSame + ' diff=' + ncDiff);
