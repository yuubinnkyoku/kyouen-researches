#!/usr/bin/env node
// conjugacy_verify.js — σ-conjugacy of the e15 CF step map (2026-12-11)
//
// The e15 judgment walk (pinned e15_block_flat / e17_main_resume e15WalkCycleMatch)
// steps states (P,Q) with Q | D−P² by
//     a = (Q>0) ? floor((P+s)/Q) : −floor((P+s)/(−Q))−1 ,  s = isqrt(D)
//     τ(P,Q) = (aQ−P, (D−(aQ−P)²)/Q)
// and one walk "cycle" is the full τ-orbit of a reduced entry state; its length is λ.
//
// Claim (this kit): σ(P,Q) := (P, (D−P²)/Q) is an involution that conjugates τ to
// τ⁻¹ on the reduced domain, hence σ maps every walk cycle to a cycle with the SAME
// period λ. This is the mechanism behind the exact-duplicate λ values observed in
// the judgment-walk censuses (consecutive duplicate cycles are σ-paired orbits).
//
// Verification sections (all pure BigInt, no dependencies):
//   V0  branch D derivation for the 4 judgment-walk branch keys (published e11
//       formula: P=pq, C=p∓q, aL=9P±2C², D=aL·P) + divisibility audit of the
//       extracted entry states.
//   V1  τστσ = id on every extracted entry state (583 states, 2 families),
//       plus the domain condition 0 ≤ s−P < (D−P²)/Q.
//   V2  σ-image witness table: for the consecutive-λ-duplicate cycle pairs
//       (#8 vs #9 in both families) count entry states x with σ(x) in the partner
//       cycle's entry set; compare against all non-duplicate baseline pairs.
//   V3  boundary falsification: search w6g's D for a valid state OUTSIDE the domain
//       and show τστσ ≠ id there (the theorem needs the domain condition).
//   V4  small-D full cycle census: for small non-square D, enumerate ALL cycle
//       states, partition into τ-orbits, and verify orbit-by-orbit that σ maps
//       orbits to orbits with EQUAL periods; count self-paired orbits.
//
// Epistemic status: V1/V3/V4 are self-contained finite computations. V2 uses the
// data/ entry-state extracts (provenance in README). No verdicts are consumed and
// no WIN/LOSS statement is made anywhere in this kit.

'use strict';
const fs = require('fs');
const path = require('path');

function isqrt(n) { if (n < 2n) return n; let x = n, y = (n + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x; }
function floorDiv(a, b) { const q = a / b, r = a % b; return (r !== 0n && ((a < 0n) !== (b < 0n))) ? q - 1n : q; }
function tau(D, s, P, Q) {
  const a = Q > 0n ? floorDiv(P + s, Q) : -floorDiv(P + s, -Q) - 1n;
  const Pn = a * Q - P;
  const Qn = (D - Pn * Pn) / Q;
  return [Pn, Qn];
}
function sigma(D, P, Q) { const N = D - P * P; if (N % Q !== 0n) return null; const Q2 = N / Q; return Q2 > 0n ? [P, Q2] : null; }
function parseState(line) { const i = line.indexOf('/'); return [BigInt(line.slice(0, i)), BigInt(line.slice(i + 1))]; }
const key = (st) => `${st[0]}/${st[1]}`;

// published e11 branch-model formula
function branchD(sign, p, q) {
  const P = p * q, C = sign === 'pos' ? p - q : p + q, eps = sign === 'pos' ? 1n : -1n;
  const aL = 9n * P + eps * 2n * C * C;
  if (aL <= 0n) throw new Error('aL<=0');
  return aL * P;
}

const FAMILIES = [
  { name: 'w6g', sign: 'neg', p: 1338397n, q: 1020548n, cycles: ['S7', 'S8', 'S9', 'S10'] },
  { name: 'w6j', sign: 'neg', p: 2992580n, q: 1533781n, cycles: ['S7', 'S8', 'S9', 'S10'] },
];
const HERE = path.dirname(__dirname);
const DATA = path.join(HERE, 'data');

let BAD = 0;
function check(cond, msg) { if (!cond) { BAD++; console.error('FAIL: ' + msg); } }

const report = { v0: {}, v1: {}, v2: {}, v3: {}, v4: {} };

// ---- V0 + V1 + V2 ----
for (const fam of FAMILIES) {
  const D = branchD(fam.sign, fam.p, fam.q);
  const s = isqrt(D);
  const sets = {};
  for (const c of fam.cycles) {
    const lines = fs.readFileSync(path.join(DATA, `${fam.name}-${c}.txt`), 'utf8').trim().split('\n');
    sets[c] = lines.map(parseState);
  }
  // V0: divisibility audit
  let div = 0;
  for (const c of fam.cycles) for (const [P, Q] of sets[c]) { check((D - P * P) % Q === 0n, `${fam.name} ${c} divisibility`); div++; }
  report.v0[fam.name] = { D: D.toString(), s: s.toString(), states: div };
  console.log(`V0 ${fam.name}: D=${D} s=${s} entry-states=${div} divisibility=ALL-OK`);

  // V1: tau(sigma(tau(sigma(x)))) == x on every entry state + domain condition
  let pass = 0, fail = 0, domOK = 0;
  for (const c of fam.cycles) for (const [P, Q] of sets[c]) {
    const Qbar = (D - P * P) / Q;
    const cond = 0n <= s - P && s - P < Qbar;
    if (cond) domOK++;
    const t1 = tau(D, s, P, Qbar);
    const Qbar2 = (D - t1[0] * t1[0]) / t1[1];
    const t2 = tau(D, s, t1[0], Qbar2);
    if (t2[0] === P && t2[1] === Q) pass++; else { fail++; console.error(`  V1 FAIL ${fam.name} ${c} ${P}/${Q}`); }
  }
  check(fail === 0, `V1 ${fam.name} failures`);
  report.v1[fam.name] = { pass, fail, domainConditionHolds: domOK, total: pass + fail };
  console.log(`V1 ${fam.name}: tau-sigma-tau-sigma == id on ${pass}/${pass + fail} entry states; domain condition holds on ${domOK}`);

  // V2: sigma-image witness table, all ordered pairs among S7..S10
  const sig = {};
  for (const c of fam.cycles) sig[c] = sets[c].map(([P, Q]) => sigma(D, P, Q));
  const keySets = {};
  for (const c of fam.cycles) keySets[c] = new Set(sets[c].map(key));
  report.v2[fam.name] = {};
  for (const a of fam.cycles) for (const b of fam.cycles) {
    if (a === b) continue;
    let hits = 0;
    for (const im of sig[a]) if (im && keySets[b].has(key(im))) hits++;
    report.v2[fam.name][`${a}->${b}`] = hits;
  }
  console.log(`V2 ${fam.name} sigma-image hits A->B: ` + fam.cycles.map((a) => fam.cycles.filter((b) => b !== a).map((b) => `${a}->${b}:${report.v2[fam.name][`${a}->${b}`]}`).join(' ')).join(' | '));
}

// ---- V3: boundary falsification on w6g's D ----
{
  const D = branchD('neg', 1338397n, 1020548n);
  const s = isqrt(D);
  const r = D - s * s;
  let found = null;
  for (let k = 1n; k <= 3000n && !found; k++) {
    const P = s - k;
    const N = r + k * (2n * s - k);
    const target = N / k + 1n;
    const small = [];
    let M = N;
    for (let d = 2n; d < 100000n && M > 1n; d++) { while (M % d === 0n) { small.push(d); M /= d; } }
    if (M > 1n) small.push(M);
    let Q = 1n;
    for (const f of small) { if (Q < target) Q *= f; else break; }
    if (Q >= target && N % Q === 0n && Q < N) found = { k, P, Q };
  }
  check(!!found, 'V3 no failing state found');
  if (found) {
    const { P, Q } = found;
    const Qbar = (D - P * P) / Q;
    const condHolds = 0n <= s - P && s - P < Qbar;
    const t1 = tau(D, s, P, Qbar);
    const Qbar2 = (D - t1[0] * t1[0]) / t1[1];
    const t2 = tau(D, s, t1[0], Qbar2);
    const idHolds = t2[0] === P && t2[1] === Q;
    check(!condHolds && !idHolds, 'V3 expected failure outside the domain');
    report.v3 = { state: `${P}/${Q}`, Qbar: Qbar.toString(), sMinusP: (s - P).toString(), domainConditionHolds: condHolds, identityHolds: idHolds };
    console.log(`V3 w6g-D boundary witness: state=${P}/${Q} Qbar=${Qbar} s-P=${s - P} domain=${condHolds} tau-sigma-tau-sigma==id: ${idHolds} (expected false/false)`);
  }
}

// ---- V4: small-D full cycle census ----
{
  const Dlist = [2026n, 5035n, 12345n, 104729n];
  report.v4.censuses = [];
  for (const D of Dlist) {
    const s = isqrt(D);
    // candidate cycle states: 0 <= P <= s, Q >= 1, Q | D-P^2
    const cand = [];
    for (let P = 0n; P <= s; P++) {
      const N = D - P * P;
      for (let Q = 1n; Q * Q <= N; Q++) {
        if (N % Q === 0n) { cand.push([P, Q]); if (Q * Q !== N) cand.push([P, N / Q]); }
      }
    }
    // find cycle states: walk returns to entry within cap
    const CAP = 20000;
    const onCycle = new Set();
    const orbitOf = new Map(); // state -> orbit id
    const periods = [];
    let nextId = 0;
    for (const st of cand) {
      if (onCycle.has(key(st))) continue;
      let [P, Q] = st; const P0 = P, Q0 = Q; let pos = 0; let ok = false;
      while (pos < CAP) {
        const nxt = tau(D, s, P, Q);
        P = nxt[0]; Q = nxt[1]; pos++;
        if (P === P0 && Q === Q0) { ok = true; break; }
        if (Q === 0n) break;
      }
      if (!ok) continue;
      // record the whole orbit
      const id = nextId++;
      let [P2, Q2] = st;
      for (;;) {
        const k2 = key([P2, Q2]);
        onCycle.add(k2); orbitOf.set(k2, id);
        const nxt = tau(D, s, P2, Q2);
        P2 = nxt[0]; Q2 = nxt[1];
        if (P2 === st[0] && Q2 === st[1]) break;
      }
      periods.push(pos);
    }
    // sigma maps cycle states to cycle states, same orbit period
    let mapped = 0, periodMismatch = 0, outside = 0, selfPaired = 0;
    const pairOf = new Map();
    for (const k2 of onCycle) {
      const [P, Q] = parseState(k2);
      const im = sigma(D, P, Q);
      if (!im) { outside++; continue; }
      if (!onCycle.has(key(im))) { periodMismatch++; continue; }
      mapped++;
      const a = orbitOf.get(k2), b = orbitOf.get(key(im));
      if (periods[a] !== periods[b]) periodMismatch++;
      if (!pairOf.has(a)) pairOf.set(a, b);
      else check(pairOf.get(a) === b, `V4 D=${D} orbit ${a} sigma-image inconsistent`);
    }
    for (const [a, b] of pairOf) if (a === b) selfPaired++;
    const orbits = periods.length;
    check(periodMismatch === 0, `V4 D=${D} period mismatch / non-cycle sigma image`);
    report.v4.censuses.push({ D: D.toString(), cycleStates: onCycle.size, orbits, distinctPeriods: [...new Set(periods)].length, sigmaMapped: mapped, sigmaOutsideCycleSpace: outside, periodMismatches: periodMismatch, selfPairedOrbits: selfPaired });
    console.log(`V4 D=${D}: cycle-states=${onCycle.size} orbits=${orbits} sigma-mapped=${mapped} outside=${outside} period-mismatch=${periodMismatch} self-paired-orbits=${selfPaired}`);
  }
}

report.BAD = BAD;
console.log(`E15_CONJUGACY_BAD=${BAD}`);
fs.writeFileSync(path.join(HERE, 'output', 'conjugacy_verify.json'), JSON.stringify(report, null, 1));
console.log('wrote output/conjugacy_verify.json');
if (BAD > 0) process.exit(1);
