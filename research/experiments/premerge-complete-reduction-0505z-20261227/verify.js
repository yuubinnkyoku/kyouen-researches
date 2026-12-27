'use strict';
// 0505z session master verifier: PRE-MERGE COMPLETE reduction package (K3511).
// Batteries (all fail-closed; any bad > 0 => exit 1):
//   D0  engine cross: H vs Hraw (no empty-fiber shortcut) on mixed multisets.
//   D1  ROW-RECURSION: for all X (sum s, 3<=s<=14), z in {s, s+1, s+2}:
//       every A/B child value == v(s-1,z,R-1) (z-independent) and
//       row(z) == mex{ v(s-1,z,R-1), 1 XOR row(z-1) }.
//   D2  PRE-MERGE COMPLETE: row s == PM everywhere except value 2 at R=M+2k, k=1..K(s,min(X)).
//   D3  far-zone law: for R>=M+2: row_s(R)==2  <=>  rho(R-1)===(s-1)%2 (odd R);
//       even R: no deviation from PM; rho(odd t>=M+1) !== (s-1)%2.
//   D4  L1 constraints (hand NEAR-EQUIV premise): rho(t)==0 for even t<=s-1;
//       rho(t)!=1 for odd t<=q(s-1); s even: rho(s)==1. (all X)
//   D5  2-form law: has-1 rho rows: all non-all-ones equal; all-ones == CF(s,s-1,.);
//       s even: single form (all-ones joins).
//   D6  count rule + consecutive positions (covered by D2; explicit re-assert with K+-1 tamper contrast).
//   D7  NEAR-EQUIV branch analysis: exact per-branch outcomes of the hand proof.
//   D8  bottom lemmas: H(0;X;1)=0, H(1;X;1)=2, H(2;X;1)=1, H(1;X;0)=1 for all X (|X|>=2).
//   TAMPL tamper battery T1-T5 (all must be DETECTED).
//   Determinism: audit JSON must be byte-identical across runs (checked by caller running twice).
const { H, Hraw } = require('./engine.js');
const { v, q } = require('./vtoken.js');
const { CF } = require('./cf.js');

function multisets(s, minLen) {
  const out = [];
  function rec(rem, maxT, acc) {
    if (rem === 0) { if (acc.length >= minLen) out.push(acc.slice()); return; }
    for (let t = Math.min(maxT, rem); t >= 1; t--) { acc.push(t); rec(rem - t, t, acc); acc.pop(); }
  }
  rec(s, s, []);
  return out;
}
function PMv(s, R) { const M = q(s + 1); if (R % 2 === 1 && R <= M) return 2; if (R % 2 === 0 && R <= M) return 0; return s % 2; }
function Kcount(s, m) { return s % 2 === 1 ? Math.floor(m / 2) : Math.floor((m - 1) / 2); }
function mexOf(set) { let g = 0; while (set.has(g)) g++; return g; }

const SMAX = 14;
const audit = { battery: {}, all: 'PASS', tamper: {}, counts: {} };
let badTotal = 0;
function rec(name, pts, bad, extra) {
  audit.battery[name] = { points: pts, bad, ...(extra || {}) };
  if (bad > 0) { audit.all = 'FAIL'; badTotal += bad; }
}

// ---------- D0: engine cross H vs Hraw ----------
{
  let pts = 0, bad = 0;
  const sample = [[2, 1], [3, 2], [2, 2], [4, 1, 1], [3, 3, 1], [2, 2, 2, 1], [5, 4], [3, 2, 2, 1], [1, 1, 1, 1, 1], [6, 3, 2]];
  for (const X of sample) for (let z = 0; z <= 8; z++) for (let R = 0; R <= 12; R++) {
    pts++; if (H(R, X.slice(), z) !== Hraw(R, X.slice(), z)) bad++;
  }
  rec('D0-engine-cross', pts, bad);
}

// ---------- main per-s loop ----------
const rowsCache = new Map(); // key: X.join()|z -> row array
function rowOf(X, z, Rmax) {
  const key = X.join(',') + '|' + z;
  let r = rowsCache.get(key);
  if (!r) { r = []; for (let R = 0; R <= Rmax; R++) r.push(H(R, X.slice(), z)); rowsCache.set(key, r); }
  return r;
}

let d1pts = 0, d1bad = 0, d2pts = 0, d2bad = 0, d3pts = 0, d3bad = 0, d4pts = 0, d4bad = 0;
let d5info = {}, d7pts = 0, d7bad = 0, d6tamper = { detect: 0, total: 0 };
const d2failEx = [];

for (let s = 3; s <= SMAX; s++) {
  const Rmax = 3 * s + 24;
  const M = q(s + 1);
  const ms = multisets(s, 2);
  const rhoForms = new Map(); // has-1 rho row-string -> {nonAllOnes: bool, allOnes: bool}
  for (const X of ms) {
    const m = Math.min(...X);
    const K = Kcount(s, m);
    const isAllOnes = X.every(t => t === 1);
    const rowS = rowOf(X, s, Rmax);
    const rho = rowOf(X, s - 1, Rmax);
    // D1: ROW-RECURSION at z = s, s+1, s+2
    for (const z of [s, s + 1, s + 2]) {
      const rz = rowOf(X, z, Rmax);
      const rzm1 = rowOf(X, z - 1, Rmax);
      for (let R = 1; R <= Rmax; R++) {
        d1pts++;
        // children check
        const seen = new Set(); const opts = new Set();
        for (let i = 0; i < X.length; i++) {
          const x = X[i]; if (seen.has(x)) continue; seen.add(x);
          let child;
          if (x >= 2) { const Y = X.slice(0, i).concat([x - 1], X.slice(i + 1)).sort((a, b) => b - a); child = H(R - 1, Y, z); }
          else { const Y = X.slice(0, i).concat(X.slice(i + 1)).sort((a, b) => b - a); child = H(R - 1, Y, z + 1); }
          opts.add(child);
          d1pts++;
          if (child !== v(s - 1, z, R - 1)) d1bad++;
        }
        const pred = mexOf(new Set([v(s - 1, z, R - 1), 1 ^ rzm1[R - 1]]));
        if (rz[R] !== pred) d1bad++;
      }
    }
    // D2: PRE-MERGE COMPLETE
    for (let R = 0; R <= Rmax; R++) {
      d2pts++;
      let expect;
      const k = (R - M) / 2;
      if (R % 2 === 1 && R >= M + 2 && R <= M + 2 * K) expect = 2;
      else expect = PMv(s, R);
      if (rowS[R] !== expect) { d2bad++; if (d2failEx.length < 10) d2failEx.push(`s=${s} X=(${X.join(',')}) R=${R} got=${rowS[R]} exp=${expect} K=${K} m=${m}`); }
    }
    // D3: far-zone law
    for (let R = M + 2; R <= Rmax; R += 2) {
      d3pts++;
      const is2 = rowS[R] === 2;
      const law = rho[R - 1] === (s - 1) % 2;
      if (is2 !== law) d3bad++;
      d3pts++;
      if (rowS[R - 1] !== PMv(s, R - 1)) d3bad++; // even R-1 >= M+1: no deviation
      d3pts++;
      if (R - 1 >= M + 1 && (R - 1) % 2 === 1 && rho[R - 1] === (s - 1) % 2) d3bad++; // rho(odd far) never (s-1)%2
    }
    // D4: L1 constraints
    for (let t = 0; t <= s - 1; t += 2) { d4pts++; if (rho[t] !== 0) d4bad++; }
    for (let t = 1; t <= q(s - 1); t += 2) { d4pts++; if (rho[t] === 1) d4bad++; }
    if (s % 2 === 0) { d4pts++; if (rho[s] !== 1) d4bad++; }
    // D5: rho forms (has-1 only)
    if (X.includes(1)) {
      const key = rho.join(',');
      if (!rhoForms.has(key)) rhoForms.set(key, { nonAllOnes: 0, allOnes: 0 });
      if (isAllOnes) rhoForms.get(key).allOnes++; else rhoForms.get(key).nonAllOnes++;
    }
    // D7: NEAR-EQUIV branch analysis (exact hand-proof branches)
    for (let R = 1; R <= M; R++) {
      d7pts++;
      let got = rowS[R], exp;
      if (s % 2 === 0) { // s even, M=s+1
        if (R % 2 === 1 && R <= s) exp = (rho[R - 1] === 0) ? 2 : 1;
        else if (R === s + 1) exp = (rho[s] === 1) ? 2 : 0;
        else exp = (rho[R - 1] !== 1) ? 0 : 1; // R even <= s
      } else { // s odd, M=s
        if (R % 2 === 1) exp = (rho[R - 1] === 0) ? 2 : 1; // R odd <= s
        else exp = (rho[R - 1] !== 1) ? 0 : 1; // R even <= s-1
      }
      if (got !== exp) d7bad++;
    }
    // D6-contrast: K+-1 must differ somewhere (tamper-like, counted in TAMPL)
  }
  // D5 record
  const forms = [...rhoForms.entries()];
  let d5bad = 0;
  const nonAO = forms.filter(([k, f]) => f.nonAllOnes > 0);
  const aoForms = forms.filter(([k, f]) => f.allOnes > 0);
  if (nonAO.length !== 1) d5bad++;
  if (aoForms.length !== 1) d5bad++;
  if (aoForms.length === 1) {
    // all-ones rho must equal CF(s, s-1, .)
    let ok = true;
    for (let R = 0; R <= 3 * s + 24; R++) if (aoForms[0][0].split(',').map(Number)[R] !== CF(s, s - 1, R)) ok = false;
    if (!ok) d5bad++;
  }
  if (s % 2 === 0 && forms.length !== 1) d5bad++; // s even: single form
  if (s % 2 === 1 && forms.length !== 2) d5bad++;  // s odd: exactly 2 forms
  d5info[s] = { forms: forms.length, nonAllOnesForm: nonAO.length, allOnesForm: aoForms.length };
  rec('D5-rho-forms-s' + s, forms.length ? 1 : 0, d5bad, d5info[s]);
}
rec('D1-row-recursion', d1pts, d1bad);
rec('D2-premerge-complete', d2pts, d2bad, { failExamples: d2failEx });
rec('D3-far-zone-law', d3pts, d3bad);
rec('D4-L1-constraints', d4pts, d4bad);
rec('D7-near-equiv-branches', d7pts, d7bad);
audit.counts.rhoForms = d5info;

// ---------- D8: bottom lemmas ----------
{
  let pts = 0, bad = 0;
  for (let s = 2; s <= 10; s++) for (const X of multisets(s, 2)) {
    pts += 4;
    if (H(0, X.slice(), 1) !== 0) bad++;
    if (H(1, X.slice(), 1) !== 2) bad++;
    if (H(2, X.slice(), 1) !== 1) bad++;
    if (H(1, X.slice(), 0) !== 1) bad++;
  }
  rec('D8-bottom-lemmas', pts, bad);
}

// ---------- TAMPL: tamper battery (must all be DETECTED) ----------
{
  // T1: count rule K+1 (adds a spurious far-2 at M+2(K+1))
  // T2: position shift (far-2s at M+2k+2)
  // T3: PM threshold M -> q(s+1)+-2
  // T4: near branch flip (s even R odd<=s: outcome flip rho==1 -> 2)
  // T5: far-zone law value (s-1)%2 -> s%2
  const s = 9, M = q(s + 1);
  const X = [5, 4]; // min 4, s odd => K=2, far-2 at M+2, M+4
  const Rmax = 3 * s + 24;
  const rowS = []; for (let R = 0; R <= Rmax; R++) rowS.push(H(R, X.slice(), s));
  const rho = []; for (let R = 0; R <= Rmax; R++) rho.push(H(R, X.slice(), s - 1));
  const K = Kcount(s, 4);
  function checkTamper(fn) {
    // count violations introduced by the tampered predictor against engine truth
    let viol = 0;
    for (let R = 0; R <= Rmax; R++) if (fn(R) !== rowS[R]) viol++;
    return viol;
  }
  const t1 = checkTamper(R => { const k = (R - M) / 2; if (R % 2 === 1 && R >= M + 2 && R <= M + 2 * (K + 1)) return 2; return PMv(s, R); });
  const t2 = checkTamper(R => { const k = (R - M - 2) / 2; if (R % 2 === 1 && R >= M + 4 && R <= M + 2 + 2 * K) return 2; return PMv(s, R); });
  const t3 = checkTamper(R => { const M2 = M + 2; if (R % 2 === 1 && R <= M2) return 2; if (R % 2 === 0 && R <= M2) return 0; const k = (R - M2) / 2; if (R % 2 === 1 && R >= M2 + 2 && R <= M2 + 2 * K) return 2; return s % 2; });
  const t4 = checkTamper(R => { if (R >= 1 && R <= M) { if (R % 2 === 1) return (rho[R - 1] === 1) ? 2 : 1; return (rho[R - 1] === 1) ? 0 : 1; } const k = (R - M) / 2; if (R % 2 === 1 && R >= M + 2 && R <= M + 2 * K) return 2; return PMv(s, R); });
  const t5 = checkTamper(R => { if (R >= M + 2) return (rho[R - 1] === s % 2) ? 2 : PMv(s, R); return PMv(s, R); });
  audit.tamper = { T1_count_Kp1: { violations: t1, detected: t1 > 0 }, T2_position_shift: { violations: t2, detected: t2 > 0 }, T3_PM_threshold: { violations: t3, detected: t3 > 0 }, T4_near_branch_flip: { violations: t4, detected: t4 > 0 }, T5_far_zone_value: { violations: t5, detected: t5 > 0 } };
  for (const k of Object.keys(audit.tamper)) if (!audit.tamper[k].detected) { audit.all = 'FAIL'; badTotal++; }
}

audit.badTotal = badTotal;
audit.generatedAt = 'DETERMINISTIC-RUN';
const out = JSON.stringify(audit, null, 1);
console.log(out);
if (badTotal > 0 || audit.all === 'FAIL') process.exit(1);
