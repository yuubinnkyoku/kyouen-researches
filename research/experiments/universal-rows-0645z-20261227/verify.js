'use strict';
// UNIVERSAL ROWS verifier (K3519 candidate): Theorem U + corollaries.
// Theorem U (hand proof in report.md): for every multiset X, |X|>=2, s=sum(X),
//   every z with 0 <= z <= s-1:  H(t;X;z) = 2*(t mod 2) for 0<=t<=z, and H(z+1;X;z)=1.
// Corollaries: L1(s) universal -> PM-NEAR(s) (Thm N) -> MERGE-GENERAL universal (Thm G).
// Batteries (fail-closed; any bad>0 => exit 1):
//   U0  engine cross H vs Hraw (no empty-fiber shortcut), low rows.
//   U1  UNIVERSAL ROWS complete: s=3..18 all multisets, all z<=s-1, t<=z+1. + spots s=19,20.
//   U2  AB-CHILD LAW: s=3..12 all multisets: every A/B child of (t;X;z) (t<=z+1) = 2*((t-1)%2).
//   U2b symbolic ingredients: PM(s-1,u)=2(u%2) u<=s-1; v(s-1,s,u)=2(u%2) u<=s-1 (s<=40);
//       single-token B-child v(s-1,z+1,u)=2(u%2) u<=z (z+1<=s, s<=40); CF all-ones cross k<=20.
//   U3  MEX-STEP: s=3..12: H(t;X;z) = mex{ 2*((t-1)%2), 1 ^ H(t-1;X;z-1) } for t<=z+1, z>=1.
//   U4  L1 corollary: s=3..18 all multisets (from row s-1): even t<=s-1 -> 0; odd t<=q(s-1) -> !=1; s even -> rho(s)=1.
//   U5  PM-NEAR: s=3..18 all multisets: row s === PM on [0,M]. + spots s=19,20.
//   U6  MERGE rows spot: s=19,20 families: z=s+1..s+3, R<=s+z+n-2 (T-CSUM complete): H=v(s,z,R).
//   U7  all-ones CF cross (K3509 proved): k=3..20, z<=k-1, t<=z+1: CF===pattern.
//   TAMPL tamper battery T1-T5 (all must be DETECTED).
// Determinism: audit JSON byte-identical across runs (caller runs twice).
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
function pattern(t, z) { return t <= z ? 2 * (t % 2) : 1; }
function mexOf(set) { let g = 0; while (set.has(g)) g++; return g; }

const audit = { battery: {}, all: 'PASS', tamper: {}, counts: {} };
let badTotal = 0;
function rec(name, pts, bad, extra) {
  audit.battery[name] = { points: pts, bad, ...(extra || {}) };
  if (bad > 0) { audit.all = 'FAIL'; badTotal += bad; }
}

// ---------- U0: engine cross ----------
{
  let pts = 0, bad = 0;
  const sample = [[2, 1], [3, 2], [2, 2], [4, 1, 1], [3, 3, 1], [2, 2, 2, 1], [5, 4], [3, 2, 2, 1], [1, 1, 1, 1, 1], [6, 3, 2]];
  for (const X of sample) for (let z = 0; z <= 6; z++) for (let R = 0; R <= 10; R++) {
    pts++; if (H(R, X.slice(), z) !== Hraw(R, X.slice(), z)) bad++;
  }
  rec('U0-engine-cross', pts, bad);
}

// ---------- U1: UNIVERSAL ROWS complete s=3..18 ----------
let u1pts = 0, u1bad = 0; const u1fail = [];
{
  for (let s = 3; s <= 18; s++) {
    for (const X of multisets(s, 2)) {
      for (let z = 0; z <= s - 1; z++) {
        for (let t = 0; t <= z + 1; t++) {
          u1pts++;
          const got = H(t, X.slice(), z);
          if (got !== pattern(t, z)) { u1bad++; if (u1fail.length < 8) u1fail.push(`s=${s} X=(${X.join(',')}) z=${z} t=${t} got=${got} exp=${pattern(t, z)}`); }
        }
      }
    }
  }
  // spots s=19,20
  const spots = [[10, 9], [18, 1], [17, 2], [15, 3, 1], [14, 5], [11, 8], [10, 10], [16, 4], [12, 8], [15, 3, 1, 1, 1], [9, 9, 2], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [7, 6, 6], [7, 7, 6]];
  let spts = 0, sbad = 0;
  for (const X of spots) {
    const s = X.reduce((a, b) => a + b, 0);
    if (s !== 19 && s !== 20) continue;
    for (let z = 0; z <= s - 1; z++) for (let t = 0; t <= z + 1; t++) {
      spts++;
      if (H(t, X.slice(), z) !== pattern(t, z)) { sbad++; if (u1fail.length < 16) u1fail.push(`SPOT s=${s} X=(${X.join(',')}) z=${z} t=${t}`); }
    }
  }
  rec('U1-universal-rows', u1pts, u1bad, { failExamples: u1fail });
  rec('U1-spot-s19-20', spts, sbad);
}

// ---------- U2: AB-CHILD LAW s=3..12 ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 3; s <= 12; s++) {
    for (const X of multisets(s, 2)) {
      for (let z = 0; z <= s - 1; z++) {
        for (let t = 1; t <= z + 1; t++) {
          const u = t - 1;
          const seen = new Set();
          for (let i = 0; i < X.length; i++) {
            const x = X[i]; if (seen.has(x)) continue; seen.add(x);
            let child;
            if (x >= 2) { const Y = X.slice(0, i).concat([x - 1], X.slice(i + 1)).sort((a, b) => b - a); child = H(u, Y, z); }
            else { const Y = X.slice(0, i).concat(X.slice(i + 1)).sort((a, b) => b - a); child = H(u, Y, z + 1); }
            pts++;
            if (child !== 2 * (u % 2)) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) z=${z} t=${t} child=${child}`); }
          }
        }
      }
    }
  }
  rec('U2-ab-child-law', pts, bad, { failExamples: fails });
}

// ---------- U2b: symbolic ingredients ----------
{
  let pts = 0, bad = 0;
  for (let s = 3; s <= 40; s++) {
    for (let u = 0; u <= s - 1; u++) {
      pts++; if (PMv(s - 1, u) !== 2 * (u % 2)) bad++;
      pts++; if (v(s - 1, s, u) !== 2 * (u % 2)) bad++;
    }
    // single-token B-child: token x=s-1, row z+1 (1<=z+1<=s), u<=z
    for (let z = 0; z <= s - 1; z++) for (let u = 0; u <= z; u++) {
      pts++; if (v(s - 1, z + 1, u) !== 2 * (u % 2)) bad++;
    }
  }
  rec('U2b-symbolic-ingredients', pts, bad);
}

// ---------- U3: MEX-STEP s=3..12 ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 3; s <= 12; s++) {
    for (const X of multisets(s, 2)) {
      for (let z = 1; z <= s - 1; z++) {
        for (let t = 1; t <= z + 1; t++) {
          pts++;
          const u = t - 1;
          const wPrev = H(u, X.slice(), z - 1); // row z-1 at u (u<=z: pattern or P2 anchor)
          const pred = mexOf(new Set([2 * (u % 2), 1 ^ wPrev]));
          const got = H(t, X.slice(), z);
          if (got !== pred || got !== pattern(t, z)) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) z=${z} t=${t} got=${got} pred=${pred}`); }
        }
      }
    }
  }
  rec('U3-mex-step', pts, bad, { failExamples: fails });
}

// ---------- U4: L1 corollary s=3..18 ----------
{
  let pts = 0, bad = 0;
  for (let s = 3; s <= 18; s++) {
    for (const X of multisets(s, 2)) {
      for (let t = 0; t <= s - 1; t += 2) { pts++; if (H(t, X.slice(), s - 1) !== 0) bad++; }
      for (let t = 1; t <= q(s - 1); t += 2) { pts++; if (H(t, X.slice(), s - 1) === 1) bad++; }
      if (s % 2 === 0) { pts++; if (H(s, X.slice(), s - 1) !== 1) bad++; }
    }
  }
  rec('U4-L1-corollary', pts, bad);
}

// ---------- U5: PM-NEAR s=3..18 ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 3; s <= 18; s++) {
    const M = q(s + 1);
    for (const X of multisets(s, 2)) {
      for (let R = 0; R <= M; R++) {
        pts++;
        if (H(R, X.slice(), s) !== PMv(s, R)) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) R=${R}`); }
      }
    }
  }
  // spots s=19,20
  const spots = [[10, 9], [18, 1], [17, 2], [15, 3, 1], [10, 10], [16, 4], [12, 8], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]];
  let spts = 0, sbad = 0;
  for (const X of spots) {
    const s = X.reduce((a, b) => a + b, 0); if (s !== 19 && s !== 20) continue;
    const M = q(s + 1);
    for (let R = 0; R <= M; R++) { spts++; if (H(R, X.slice(), s) !== PMv(s, R)) sbad++; }
  }
  rec('U5-pm-near', pts, bad, { failExamples: fails });
  rec('U5-spot-s19-20', spts, sbad);
}

// ---------- U6: MERGE rows spot s=19,20 ----------
{
  const spots = [[10, 9], [18, 1], [17, 2], [15, 3, 1], [10, 10], [16, 4], [12, 8], [15, 3, 1, 1, 1], [9, 9, 2], [7, 6, 6]];
  let pts = 0, bad = 0; const fails = [];
  for (const X of spots) {
    const s = X.reduce((a, b) => a + b, 0); if (s !== 19 && s !== 20) continue;
    const n = X.length;
    for (let z = s + 1; z <= s + 3; z++) {
      const Rmax = s + z + n - 2; // complete via K1312 T-CSUM tail
      for (let R = 0; R <= Rmax; R++) {
        pts++;
        if (H(R, X.slice(), z) !== v(s, z, R)) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) z=${z} R=${R} got=${H(R, X.slice(), z)} exp=${v(s, z, R)}`); }
      }
    }
  }
  rec('U6-merge-rows-spot-s19-20', pts, bad, { failExamples: fails });
}

// ---------- U7: all-ones CF cross ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let k = 3; k <= 20; k++) {
    const X = new Array(k).fill(1);
    for (let z = 0; z <= k - 1; z++) for (let t = 0; t <= z + 1; t++) {
      pts++;
      const cf = CF(k, z, t), eng = H(t, X.slice(), z), pat = pattern(t, z);
      if (cf !== pat || eng !== pat) { bad++; if (fails.length < 8) fails.push(`k=${k} z=${z} t=${t} cf=${cf} eng=${eng} pat=${pat}`); }
    }
  }
  rec('U7-all-ones-cf-cross', pts, bad, { failExamples: fails });
}

// ---------- TAMPL: tamper battery (must all be DETECTED) ----------
{
  // family: s=9, X=(5,4). Rows z=0..8 must follow pattern; tampered predictors must violate.
  const X = [5, 4], s = 9;
  const rows = [];
  for (let z = 0; z <= s - 1; z++) { const r = []; for (let t = 0; t <= z + 1; t++) r.push(H(t, X.slice(), z)); rows.push(r); }
  function viol(fn) { let c = 0; for (let z = 0; z <= s - 1; z++) for (let t = 0; t <= z + 1; t++) if (fn(t, z) !== rows[z][t]) c++; return c; }
  const t1 = viol((t, z) => t <= z ? 2 * (t % 2) : 0);                        // P2 anchor 1 -> 0
  const t2 = viol((t, z) => t <= z ? 2 * (1 - (t % 2)) : 1);                  // P1 parity swap
  const t3 = viol((t, z) => t <= z + 1 ? 2 * (t % 2) : 1);                    // anchor moved to z+2 (pattern extended)
  const t4 = viol((t, z) => t <= z ? 2 * (t % 2) : 2 * ((z + 1) % 2));       // P2 anchor -> 2 if s odd... z+1 parity
  const t5 = viol((t, z) => t <= z - 1 ? 2 * (t % 2) : 1);                    // P1 range shrunk by 1
  audit.tamper = { T1_anchor_to_0: { violations: t1, detected: t1 > 0 }, T2_parity_swap: { violations: t2, detected: t2 > 0 }, T3_anchor_shift: { violations: t3, detected: t3 > 0 }, T4_anchor_2: { violations: t4, detected: t4 > 0 }, T5_range_shrink: { violations: t5, detected: t5 > 0 } };
  for (const k of Object.keys(audit.tamper)) if (!audit.tamper[k].detected) { audit.all = 'FAIL'; badTotal++; }
}

audit.badTotal = badTotal;
audit.generatedAt = 'DETERMINISTIC-RUN';
const out = JSON.stringify(audit, null, 1);
console.log(out);
if (badTotal > 0 || audit.all === 'FAIL') process.exit(1);
