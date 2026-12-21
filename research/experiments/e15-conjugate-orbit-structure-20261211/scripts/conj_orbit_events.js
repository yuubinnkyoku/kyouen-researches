#!/usr/bin/env node
// conj_orbit_events.js (v2 lean) — σ-image orbit: events structure + monodromy T relation
// v2: no full state sets (conjugacy is spot-checked via tau(sigma(tau(sigma(x))))==x on
// sampled orbit states); T accumulated mod P (Number arithmetic) to avoid BigInt blowup;
// exact-Z T only for small lam (<=5000). 11x11 remains UNKNOWN.
'use strict';
const fs = require('fs');
const path = require('path');
const HERE = path.dirname(__dirname);
const rec = JSON.parse(fs.readFileSync(path.join(HERE, 'output', 's1-conj-records.json'), 'utf8'));
const cycles = rec.cycles;

function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function tau(D, s, P, Q) { const a = Q > 0n ? floorDiv(P + s, Q) : -floorDiv(P + s, -Q) - 1n; const Pn = a * Q - P; const Qn = (D - Pn * Pn) / Q; return [Pn, Qn]; }
function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }
function branchD(m) { const P = m.p * m.q, C = m.sign === 'pos' ? m.p - m.q : m.p + m.q, eps = m.sign === 'pos' ? 1n : -1n; const aL = 9n * P + eps * 2n * C * C; return aL * P; }
function parseBranch(br) { const m = br.match(/^(pos|neg)\((\d+),(\d+)\)$/); return { sign: m[1], p: BigInt(m[2]), q: BigInt(m[3]) }; }
const bmodel = {};
for (const c of cycles) if (!bmodel[c.br]) { const D = branchD(parseBranch(c.br)); bmodel[c.br] = { D, s: isqrt(D) }; }

const P = 1000000007n;
// v3 FIX: Number-based mod-P accumulation silently corrupts products > 2^53 (~1e18 > 9.0e15);
// all modular matrix arithmetic here is BigInt now (v2's 6 "T-NONE" cases were this bug).
function mmulN(x, y) { return [(x[0]*y[0]+x[1]*y[2])%P, (x[0]*y[1]+x[1]*y[3])%P, (x[2]*y[0]+x[3]*y[2])%P, (x[2]*y[1]+x[3]*y[3])%P]; }
function minvN(x) { const d = ((x[0]*x[3]-x[1]*x[2])%P+P)%P; let di = 1n, b = P-2n, n = d; while (b > 0n) { if (b & 1n) di = di*n%P; n = n*n%P; b >>= 1n; } return [x[3]*di%P, (P-x[1])%P*di%P, (P-x[2])%P*di%P, x[0]*di%P]; }
function mmulB(x, y) { return [x[0]*y[0]+x[1]*y[2], x[0]*y[1]+x[1]*y[3], x[2]*y[0]+x[3]*y[2], x[2]*y[1]+x[3]*y[3]]; }
function minvB(x) { const d = x[0]*x[3] - x[1]*x[2]; return [x[3]/d, -x[1]/d, -x[2]/d, x[0]/d]; }

// walk orbit from (P0,Q0): events, T mod P (and exact-Z T if lam<=5000), spot conjugacy checks
function walkOrbit(br, P0, Q0, exactZ) {
  const { D, s } = bmodel[br];
  let hp = P0, hq = Q0; const eP = P0, eQ = Q0;
  const events = [];
  let T = [1n, 0n, 0n, 1n]; let TZ = exactZ ? [1n, 0n, 0n, 1n] : null;
  let conjSpot = 0, conjSpotFail = 0;
  if (hq === 1n || hq === -1n) events.push([0, Number(hq)]);
  let pos = 0;
  for (;;) {
    if (pos % 8192 === 0) { // tau(sigma(tau(sigma(x)))) == x spot check
      const t1 = sigma(D, hp, hq); if (t1) { const t2 = tau(D, s, t1[0], t1[1]); const t3 = sigma(D, t2[0], t2[1]); if (t3) { const t4 = tau(D, s, t3[0], t3[1]); if (!(t4[0] === hp && t4[1] === hq)) conjSpotFail++; else conjSpot++; } } }
    const a = hq > 0n ? floorDiv(hp + s, hq) : -floorDiv(hp + s, -hq) - 1n;
    const am = ((a % P) + P) % P;
    T = mmulN([am, 1n, 1n, 0n], T);
    if (TZ) { TZ = mmulB([a, 1n, 1n, 0n], TZ); }
    const st = tau(D, s, hp, hq); hp = st[0]; hq = st[1]; pos++;
    if (hp === eP && hq === eQ) break;
    if (hq === 1n || hq === -1n) events.push([pos, Number(hq)]);
    if (pos > 2000000000) throw new Error('runaway');
  }
  return { lam: pos, events, T, TZ, conjSpot, conjSpotFail };
}

const eventful = cycles.filter(c => c.nev > 0);
const zeroSample = cycles.filter(c => c.nev === 0 && c.lam >= 1000).slice(0, 40);
console.log('eventful cycles: ' + eventful.length + ' | zero-sample: ' + zeroSample.length);

let conjOK = 0, conjFail = 0, lamEq = 0, lamNe = 0, spotFailTotal = 0;
const evMapCount = { 'lam-j kept': 0, 'lam-j negated': 0, 'j kept': 0, 'j negated': 0, 'NONE': 0 };
const tRel = { 'T_B=T_A^-1': 0, 'T_B=T_A': 0, 'T_B=T_A^T': 0, 'T_B=(T_A^-1)^T': 0, 'NONE': 0 };
const tRelZ = { 'T_B=T_A^-1': 0, 'T_B=T_A': 0, 'T_B=T_A^T': 0, 'T_B=(T_A^-1)^T': 0, 'NONE': 0 };
let evSameCount = 0, evDiffCount = 0;
const evDiffExamples = [], evSameExamples = []; const tNoneExamples = [];

function analyzeCycle(c, wantEvents) {
  const { D } = bmodel[c.br];
  const exactZ = c.lam <= 5000;
  const A = walkOrbit(c.br, BigInt(c.entryP), BigInt(c.entryQ), exactZ);
  if (A.lam !== c.lam) throw new Error('lam mismatch ' + c.br + '#' + c.idx);
  const sig = sigma(D, BigInt(c.entryP), BigInt(c.entryQ));
  if (!sig) return;
  const B = walkOrbit(c.br, sig[0], sig[1], exactZ);
  spotFailTotal += A.conjSpotFail + B.conjSpotFail;
  if (B.lam === A.lam) lamEq++; else lamNe++;
  if (A.conjSpotFail === 0 && B.conjSpotFail === 0 && B.lam === A.lam) conjOK++; else conjFail++;
  if (!wantEvents) return;
  const evA = c.ev.slice().sort((a, b) => a[0] - b[0]);
  const evB = B.events.slice().sort((a, b) => a[0] - b[0]);
  const bJ = JSON.stringify(evB);
  let map = 'NONE';
  if (bJ === JSON.stringify(evA.map(([j, sg]) => [A.lam - j, sg]))) map = 'lam-j kept';
  else if (bJ === JSON.stringify(evA.map(([j, sg]) => [A.lam - j, -sg]))) map = 'lam-j negated';
  else if (bJ === JSON.stringify(evA)) map = 'j kept';
  else if (bJ === JSON.stringify(evA.map(([j, sg]) => [j, -sg]))) map = 'j negated';
  else if (bJ === JSON.stringify(evA.map(([j, sg]) => [A.lam - 1 - j, sg]))) map = 'lam-1-j kept';
  else if (bJ === JSON.stringify(evA.map(([j, sg]) => [A.lam - 1 - j, -sg]))) map = 'lam-1-j negated';
  evMapCount[map] = (evMapCount[map] || 0) + 1;
  if (map === 'NONE') { evDiffCount++; if (evDiffExamples.length < 8) evDiffExamples.push({ br: c.br, idx: c.idx, lam: c.lam, evA, evB }); }
  else { evSameCount++; if (evSameExamples.length < 4) evSameExamples.push({ br: c.br, idx: c.idx, lam: c.lam, map, nev: c.nev }); }
}

function tRelOf(c) {
  const { D } = bmodel[c.br];
  const exactZ = c.lam <= 5000;
  const A = walkOrbit(c.br, BigInt(c.entryP), BigInt(c.entryQ), exactZ);
  const sig = sigma(D, BigInt(c.entryP), BigInt(c.entryQ));
  if (!sig) return;
  const B = walkOrbit(c.br, sig[0], sig[1], exactZ);
  const iA = minvN(A.T);
  const rel = meqN(B.T, iA) ? 'T_B=T_A^-1' : meqN(B.T, A.T) ? 'T_B=T_A' : meqN(B.T, [A.T[0], A.T[2], A.T[1], A.T[3]]) ? 'T_B=T_A^T' : meqN(B.T, [iA[0], iA[2], iA[1], iA[3]]) ? 'T_B=(T_A^-1)^T' : 'NONE';
  tRel[rel] = (tRel[rel] || 0) + 1;
  if (rel === 'NONE' && tNoneExamples.length < 8) tNoneExamples.push({ br: c.br, idx: c.idx, lam: c.lam, nev: c.nev, TA: A.T.map(String), TB: B.T.map(String) });
  if (exactZ && A.TZ && B.TZ && A.lam === c.lam) {
    const iAZ = minvB(A.TZ);
    const relZ = meqB(B.TZ, iAZ) ? 'T_B=T_A^-1' : meqB(B.TZ, A.TZ) ? 'T_B=T_A' : meqB(B.TZ, [A.TZ[0], A.TZ[2], A.TZ[1], A.TZ[3]]) ? 'T_B=T_A^T' : meqB(B.TZ, [iAZ[0], iAZ[2], iAZ[1], iAZ[3]]) ? 'T_B=(T_A^-1)^T' : 'NONE';
    tRelZ[relZ] = (tRelZ[relZ] || 0) + 1;
  }
}
const meqN = (a, b) => ((a[0]-b[0])%P+P)%P===0n && ((a[1]-b[1])%P+P)%P===0n && ((a[2]-b[2])%P+P)%P===0n && ((a[3]-b[3])%P+P)%P===0n;
const meqB = (a, b) => a[0]===b[0]&&a[1]===b[1]&&a[2]===b[2]&&a[3]===b[3];

let n = 0;
for (const c of eventful) { analyzeCycle(c, true); tRelOf(c); n++; if (n % 10 === 0) console.log('  eventful ' + n + '/' + eventful.length); }
for (const c of zeroSample) { analyzeCycle(c, false); tRelOf(c); }
console.log('analyzed eventful=' + eventful.length + ' zero=' + zeroSample.length);
console.log('conjugacy spot-check (tsts on orbit, lamB==lamA): OK=' + conjOK + ' FAIL=' + conjFail + ' spotFails=' + spotFailTotal + ' | lamEq=' + lamEq + ' lamNe=' + lamNe);
console.log('events mapping (eventful): ' + JSON.stringify(evMapCount) + ' same=' + evSameCount + ' NONE=' + evDiffCount);
console.log('T relation mod P: ' + JSON.stringify(tRel));
console.log('T relation exact-Z (lam<=5000): ' + JSON.stringify(tRelZ));
for (const e of evSameExamples) console.log('  EV-SAME ' + e.br + '#' + e.idx + ' lam=' + e.lam + ' map=' + e.map + ' nev=' + e.nev);
for (const e of evDiffExamples) console.log('  EV-DIFF ' + e.br + '#' + e.idx + ' lam=' + e.lam + '\n    evA=' + JSON.stringify(e.evA) + '\n    evB=' + JSON.stringify(e.evB));
console.log('T-NONE examples: ' + JSON.stringify(tNoneExamples));
fs.writeFileSync(path.join(HERE, 'output', 'conj-orbit-events.json'), JSON.stringify({ eventful: eventful.length, zeroSample: zeroSample.length, conjOK, conjFail, spotFailTotal, lamEq, lamNe, evMapCount, tRel, tRelZ, evSameExamples, evDiffExamples, tNoneExamples }, null, 1));
