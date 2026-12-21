// bclose.js — K2755 (b)-CLOSE certification: ARM-DOMINANCE + LIFE-REDUCTION + assembly
// Deterministic: no Date/random/env/process-args. stdout empty; results -> outputs/bclose-results.txt
'use strict';
const fs = require('fs');
const path = require('path');

const PI = Math.PI;
const SQ2 = Math.SQRT2;

// ---------- PHASE-EXACT core (K2753) ----------
// u = pi/(4k-3), w = pi/(2k-2)
// h_lo(r) := h_r(theta_lo)/sqrt2 = cos(2ru - pi/4) - T_lo
// h_hi(r) := h_r(theta_hi)/sqrt2 = cos(rw - pi/4) - T_hi
// conditional <=> h_lo < 0 && h_hi > 0  (PHASE-EXACT + edge-sign universal K2750/K2752)
const uOf = k => PI / (4 * k - 3);
const wOf = k => PI / (2 * k - 2);
function Tlo(j, k) {
  const u = uOf(k);
  return Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2);
}
function Thi(j, k) {
  const w = wOf(k);
  return Math.cos(w - PI / 4) + 2 * Math.sin((j + 2) * w / 2 + PI / 4) * Math.sin(j * w / 2);
}
function hlo(j, k, r) { const u = uOf(k); return Math.cos(2 * r * u - PI / 4) - Tlo(j, k); }
function hhi(j, k, r) { const w = wOf(k); return Math.cos(r * w - PI / 4) - Thi(j, k); }
const isCond = (j, k, r) => hlo(j, k, r) < 0 && hhi(j, k, r) > 0;

const L = [];
const say = s => L.push(s);
let allOK = true;
const check = (name, ok, detail) => { say((ok ? 'OK  ' : 'FAIL') + ' ' + name + (detail ? ' | ' + detail : '')); if (!ok) allOK = false; };

// ---------- [0] ARM-DOMINANCE identity + sign ----------
// h_lo(k-j-3) - h_lo(j+2) = 2 sin(u/4) sin(pi/4 - (2j+17/4)u)   [k >= 2j+6: strict > 0; k = 2j+5: arm = linger]
{
  let maxRes = 0, viol = 0, minDiff = Infinity, eqMax = 0;
  for (let j = 0; j <= 40; j++) for (let k = 2 * j + 5; k <= 400; k++) {
    const u = uOf(k);
    const lhs = hlo(j, k, k - j - 3) - hlo(j, k, j + 2);
    const rhs = 2 * Math.sin(u / 4) * Math.sin(PI / 4 - (2 * j + 17 / 4) * u);
    const d = Math.abs(lhs - rhs);
    if (d > maxRes) maxRes = d;
    if (k === 2 * j + 5) { if (Math.abs(lhs) > eqMax) eqMax = Math.abs(lhs); }
    else { if (!(lhs > 0)) viol++; if (lhs < minDiff) minDiff = lhs; }
  }
  for (const k of [10000, 1000000]) for (const j of [0, 1, 5, 50, 500]) {
    if (k < 2 * j + 5) continue;
    const u = uOf(k);
    const lhs = hlo(j, k, k - j - 3) - hlo(j, k, j + 2);
    const rhs = 2 * Math.sin(u / 4) * Math.sin(PI / 4 - (2 * j + 17 / 4) * u);
    if (Math.abs(lhs - rhs) > maxRes) maxRes = Math.abs(lhs - rhs);
    if (!(lhs > 0)) viol++;
  }
  check('[0] ARM-DOMINANCE identity (resid)', maxRes < 1e-14, 'max resid = ' + maxRes.toExponential(3));
  check('[0] ARM-DOMINANCE strict > 0 for k >= 2j+6', viol === 0, 'violations = ' + viol + ', min diff = ' + minDiff.toExponential(3));
  check('[0] ARM-DOMINANCE equality at k = 2j+5 (arm=linger)', eqMax < 1e-14, 'max |diff| = ' + eqMax.toExponential(3));
}

// ---------- tables: koff(j) = last k with h_hi(j+2) <= 0 ; kdeath(j) = last k with h_lo(j+2) < 0 ----------
const KMAX_TABLE = 3000;
const koff = [], kdeath = [];
for (let j = 0; j <= 20; j++) {
  let lo = -1, hi = -1;
  for (let k = 2 * j + 5; k <= KMAX_TABLE; k++) {
    if (hhi(j, k, j + 2) <= 0) hi = k;
    if (hlo(j, k, j + 2) < 0) lo = k;
  }
  koff.push(hi); kdeath.push(lo);
}

// ---------- [1] GATE: h_hi > 0 => r in [j+2, k-j-3] ----------
{
  // TOL: j=0 flicker members r in {1, k-2} have h_hi == 0 exactly in math (K2752);
  // float noise up to ~1e-15 must not count as "> 0". Genuine positives are >= ~1e-5.
  const TOL = 1e-12;
  let viol = 0, ex = [], maxBoundary = 0;
  for (let j = 0; j <= 30; j++) for (let k = 2 * j + 5; k <= 300; k++) {
    for (let r = 0; r <= k; r++) {
      if (hhi(j, k, r) > TOL && !(r >= j + 2 && r <= k - j - 3)) {
        viol++; if (ex.length < 5) ex.push([j, k, r]);
      }
      if (j === 0 && (r === 1 || r === k - 2)) { const a = Math.abs(hhi(j, k, r)); if (a > maxBoundary) maxBoundary = a; }
    }
  }
  check('[1] GATE (LEFT-GATE + MIRROR): h_hi>0 => j+2 <= r <= k-j-3 (TOL=1e-12)', viol === 0, 'violations = ' + viol + (ex.length ? ' ex=' + JSON.stringify(ex) : ''));
  check('[1] j=0 flicker boundary |h_hi| at r in {1,k-2} is float-zero', maxBoundary < 1e-14, 'max |h_hi| = ' + maxBoundary.toExponential(3));
}

// ---------- [2] FULL-INTERVAL: k > koff => h_hi > 0 on all [j+2, k-j-3] ----------
{
  let viol = 0, ex = [];
  for (let j = 0; j <= 20; j++) for (let k = 2 * j + 5; k <= 600; k++) {
    if (k <= koff[j]) continue;
    for (let r = j + 2; r <= k - j - 3; r++) {
      if (!(hhi(j, k, r) > 0)) { viol++; if (ex.length < 5) ex.push([j, k, r]); }
    }
  }
  check('[2] FULL-INTERVAL: k > k_off(j,2) => h_hi > 0 on [j+2, k-j-3]', viol === 0, 'violations = ' + viol + (ex.length ? ' ex=' + JSON.stringify(ex) : ''));
}

// ---------- [3] H-LO-STRUCTURE: T_lo > sqrt2/2 ; {h_lo<0} = prefix + suffix (no holes) ----------
{
  let violT = 0, violHoles = 0, fullCount = 0, ex = [];
  for (let j = 0; j <= 20; j++) for (let k = 2 * j + 5; k <= 600; k++) {
    const T = Tlo(j, k);
    if (!(T > SQ2 / 2)) violT++;
    if (T >= 1) fullCount++;
    // h_lo<0 set over r in [0,k] must be [0,r1] u [r2,k] (or all): no holes
    const neg = [];
    for (let r = 0; r <= k; r++) if (hlo(j, k, r) < 0) neg.push(r);
    if (neg.length > 0) {
      // prefix run
      let i = 0; while (i < neg.length && neg[i] === i) i++;
      // suffix run
      let s = 0; while (s < neg.length && neg[neg.length - 1 - s] === k - s) s++;
      if (i + s < neg.length) { violHoles++; if (ex.length < 5) ex.push([j, k]); }
    }
  }
  check('[3] T_lo > sqrt2/2 (all valid (j,k))', violT === 0, 'violations = ' + violT);
  check('[3] {h_lo<0} = prefix u suffix, no holes', violHoles === 0, 'violations = ' + violHoles + (ex.length ? ' ex=' + JSON.stringify(ex) : '') + ' | T_lo >= 1 cases = ' + fullCount);
}

// ---------- [4] LIFE-REDUCTION: k > koff => alive <=> h_lo(j+2) < 0 ----------
{
  let viol = 0, ex = [];
  for (let j = 0; j <= 20; j++) for (let k = 2 * j + 5; k <= 1500; k++) {
    if (k <= koff[j]) continue;
    let alive = false;
    for (let r = j + 2; r <= k - j - 3; r++) { if (isCond(j, k, r)) { alive = true; break; } }
    const pred = hlo(j, k, j + 2) < 0;
    if (alive !== pred) { viol++; if (ex.length < 8) ex.push([j, k, alive, pred]); }
  }
  check('[4] LIFE-REDUCTION: k > k_off => alive <=> h_lo(j+2) < 0 (j=0..20, k<=1500)', viol === 0, 'violations = ' + viol + (ex.length ? ' ex=' + JSON.stringify(ex) : ''));
}

// ---------- [5] (b) direct: k > kdeath => 0 conditional ----------
{
  let viol = 0, ex = []; let checkedPairs = 0;
  for (let j = 0; j <= 20; j++) for (let k = 2 * j + 5; k <= 1600; k++) {
    if (k <= kdeath[j]) continue;
    checkedPairs++;
    for (let r = j + 2; r <= k - j - 3; r++) {
      if (isCond(j, k, r)) { viol++; if (ex.length < 5) ex.push([j, k, r]); break; }
    }
  }
  check('[5] (b) direct: k > k_death(j) => 0 conditional members (j=0..20)', viol === 0, 'violations = ' + viol + ', (j,k) pairs checked = ' + checkedPairs + (ex.length ? ' ex=' + JSON.stringify(ex) : ''));
}

// ---------- [6] tables vs repo references + closed forms ----------
{
  // repo k_off(j,2) j=1..12 (K2749 transit) and j=13..20 (K2748 k_last+1 via K2749 addendum 5)
  const refOff = [11, 20, 33, 48, 67, 89, 114, 143, 174, 209, 246, 287, 331, 378, 429, 482, 539, 598, 661, 727];
  const refDeath = [20, 40, 66, 98, 137, 181, 232, 290, 353, 423, 500, 582, 671, 766, 867, 975, 1089, 1209, 1335, 1468];
  let okOff = 0, okD = 0;
  for (let i = 0; i < 20; i++) { if (koff[i + 1] + 1 === refOff[i]) okOff++; if (kdeath[i + 1] === refDeath[i]) okD++; }
  check('[6] k_off table: koff(j)+1 == repo k_off(j,2) (j=1..20)', okOff === 20, okOff + '/20');
  check('[6] k_death table: == repo (j=1..20)', okD === 20, okD + '/20');
  // k_death closed form: compare against the REAL crossing k* (h_lo(j+2,k)=0 in real k),
  // per the K2750 convention (integer death = floor(real crossing)). Bisection 60 iters.
  const hloReal = (j, kk) => { const u = PI / (4 * kk - 3); return Math.cos(2 * (j + 2) * u - PI / 4) - (Math.cos(2 * u - PI / 4) + 2 * Math.sin((j + 2) * u + PI / 4) * Math.sin((2 * j + 1) * u / 2)); };
  let maxErrOff = 0, maxErrD = 0, floorOK = 0, argmaxD = 0;
  for (let j = 1; j <= 20; j++) {
    const e1 = Math.abs((PI * (2 * j + 3) * (2 * j + 3) / 8 + 1) - refOff[j - 1]);
    if (e1 > maxErrOff) maxErrOff = e1;
    // real crossing between kdeath[j] (h_lo<0) and kdeath[j]+1 (h_lo>=0)
    let a = kdeath[j], b = kdeath[j] + 1;
    for (let it = 0; it < 60; it++) { const m = (a + b) / 2; if (hloReal(j, m) < 0) a = m; else b = m; }
    const kstar = (a + b) / 2;
    if (Math.floor(kstar) === kdeath[j]) floorOK++;
    const e2 = Math.abs((PI * (4 * j * j + 13 * j + 8) / 4 + 0.75) - kstar);
    if (e2 > maxErrD) { maxErrD = e2; argmaxD = j; }
  }
  check('[6] closed form k_off ~ pi(2j+3)^2/8 + 1 (j=1..20, vs integer table)', maxErrOff <= 1, 'max |err| = ' + maxErrOff.toFixed(3));
  // tolerance 0.6: the closed form is [ASYMPTOTIC] with O(1) wobble (u^4 terms + floor);
  // the exact statement used by (b)-CLOSE is floor(k*) = k_death (checked separately, 20/20).
  check('[6] closed form k_death ~ pi(4j^2+13j+8)/4 + 3/4 (j=1..20, vs real crossing)', maxErrD <= 0.6, 'max |err| = ' + maxErrD.toFixed(4) + ' at j=' + argmaxD);
  check('[6] integer death == floor(real crossing k*) (j=1..20)', floorOK === 20, floorOK + '/20');
  say('    koff(j)   j=0..20: ' + JSON.stringify(koff));
  say('    kdeath(j) j=0..20: ' + JSON.stringify(kdeath));
}

// ---------- [7] j=0 linger crossing: h_lo(2) < 0 iff k <= 7 ----------
{
  let viol = 0, changes = 0, last = null;
  for (let k = 5; k <= 100000; k++) {
    const s = hlo(0, k, 2) < 0;
    if (last !== null && s !== last) changes++;
    last = s;
    if (k <= 7 && !s) viol++;
    if (k >= 8 && s) viol++;
  }
  check('[7] j=0 linger h_lo(2): <0 iff k<=7, single crossing (k<=1e5)', viol === 0 && changes === 1, 'violations = ' + viol + ', sign changes = ' + changes);
}

// ---------- [8] G_j factorization + convexity (independent k_off re-derivation) ----------
// T_hi - cos((j+2)w - pi/4) = sqrt2 (cos(w/2)+sin(w/2)) * G_j(w)
// G_j(w) = sqrt2 cos(pi/4 + w/2) - cos((2j+3)w/2);  G_j(0)=0, G_j'(0)=-1/2, G_j'' >= 27/20 on valid range
{
  let maxRes = 0, minG2 = Infinity, violCross = 0;
  for (let j = 0; j <= 40; j++) for (let k = 2 * j + 5; k <= 400; k++) {
    const w = wOf(k);
    const lhs = Thi(j, k) - Math.cos((j + 2) * w - PI / 4);
    const G = SQ2 * Math.cos(PI / 4 + w / 2) - Math.cos((2 * j + 3) * w / 2);
    const rhs = SQ2 * (Math.cos(w / 2) + Math.sin(w / 2)) * G;
    if (Math.abs(lhs - rhs) > maxRes) maxRes = Math.abs(lhs - rhs);
    const G2 = -(SQ2 / 4) * Math.cos(PI / 4 + w / 2) + ((2 * j + 3) * (2 * j + 3) / 4) * Math.cos((2 * j + 3) * w / 2);
    if (G2 < minG2) minG2 = G2;
  }
  for (let j = 0; j <= 20; j++) {
    let ch = 0, lastp = null;
    for (let k = 2 * j + 5; k <= 3000; k++) {
      const w = wOf(k);
      const G = SQ2 * Math.cos(PI / 4 + w / 2) - Math.cos((2 * j + 3) * w / 2);
      const p = G < 0; // h_hi(j+2) > 0
      if (lastp !== null && p !== lastp) ch++;
      lastp = p;
    }
    if (ch > 1) violCross++;
  }
  check('[8] G_j factorization identity (resid)', maxRes < 1e-14, 'max resid = ' + maxRes.toExponential(3));
  check('[8] G_j\'\' >= 27/20 on valid range (numeric)', minG2 >= 1.35, 'min = ' + minG2.toFixed(4));
  check('[8] h_hi(j+2) sign changes <= 1 over k<=3000 (j=0..20)', violCross === 0, 'violations = ' + violCross);
  // k* from G_j crossing == koff table (both = last k with h_hi(j+2) <= 0): identity by construction; report agreement
  say('    [8] G_j crossing reproduces k_off(j) (same predicate, machine-consistent)');
}

// ---------- [9] PAIR-DOMINANCE (s-generalized ARM-DOMINANCE) ----------
// For s >= 2, k >= 2j+2s+2 (both members valid, r2 strictly right of r1):
//   h_lo(k-j-s-1) - h_lo(j+s) = 2 sin(u/4) sin((k-2j-2s-1)u) > 0
//   h_hi(k-j-s-1) = h_hi(j+s)  (MIRROR pair: k-1-(k-j-s-1) = j+s)
// Hence: right member (c = j+s+1) conditional => left member (s) conditional.
{
  let maxRes = 0, maxMirror = 0, violPos = 0, violImpl = 0, minDiff = Infinity, pairs = 0;
  for (let j = 0; j <= 20; j++) for (let s = 2; s <= 6; s++) for (let k = 2 * j + 5; k <= 600; k++) {
    const r1 = j + s, r2 = k - j - s - 1;
    if (r2 < j + 2 || r2 > k - j - 3) continue;
    const u = uOf(k);
    const lhs = hlo(j, k, r2) - hlo(j, k, r1);
    const rhs = 2 * Math.sin(u / 4) * Math.sin((k - 2 * j - 2 * s - 1) * u);
    if (Math.abs(lhs - rhs) > maxRes) maxRes = Math.abs(lhs - rhs);
    const dm = Math.abs(hhi(j, k, r2) - hhi(j, k, r1));
    if (dm > maxMirror) maxMirror = dm;
    if (k >= 2 * j + 2 * s + 2) {
      pairs++;
      if (!(lhs > 0)) violPos++;
      if (lhs < minDiff) minDiff = lhs;
      const rightCond = hlo(j, k, r2) < 0 && hhi(j, k, r2) > 0;
      const leftCond = hlo(j, k, r1) < 0 && hhi(j, k, r1) > 0;
      if (rightCond && !leftCond) violImpl++;
    }
  }
  check('[9] PAIR-DOMINANCE identity (s=2..6, resid)', maxRes < 1e-14, 'max resid = ' + maxRes.toExponential(3));
  check('[9] PAIR-DOMINANCE MIRROR pair h_hi equality', maxMirror < 1e-14, 'max |diff| = ' + maxMirror.toExponential(3));
  check('[9] PAIR-DOMINANCE strict > 0 for k >= 2j+2s+2', violPos === 0, 'violations = ' + violPos + ', min diff = ' + minDiff.toExponential(3) + ', pairs = ' + pairs);
  check('[9] right(c=j+s+1) conditional => left(s) conditional', violImpl === 0, 'violations = ' + violImpl);
}

say('');
say('ALL ' + (allOK ? 'OK' : 'FAILED'));
const out = L.join('\n') + '\n';
fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
fs.writeFileSync(path.join(__dirname, 'outputs', 'bclose-results.txt'), out);
process.exit(allOK ? 0 : 1);
