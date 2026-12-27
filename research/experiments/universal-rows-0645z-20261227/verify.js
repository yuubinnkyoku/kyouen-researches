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
// ADDENDUM (same session, part 2): c_s-PM identity, HAS-1 reduction, FAR-EQUIV, ODD-EXACT, EVEN-EXACT.
//   U8  C-PM identity: c_s(u)=v(s-1,s,u)===PM(s-1,u) for all u except (s odd, u=s): c_s=0, PM=2. s<=60.
//   U9  HAS-1 REDUCTION (Lemma HR): s=3..18 all has-1 families, t<=3s+24:
//       rho(t)=mex{PM(s-1,t-1),1^sigma(t-1)}; t=s+1 (s odd): mex{0,2,1^sigma(s)}.
//   U9b all-ones HR unconditional (no IH needed: no A-children) s=2..40 + sigma(s)=2 (s odd, CF cross).
//   U9c 1-free specificity: 1-free families must VIOLATE the has-1 reduction (violations>0 required).
//   U10 ODD-EXACT (proved): s odd 3..19 all has-1 families: row s === PM(s,.) COMPLETE (R<=2s+n-2,
//       tail R>=2s+n-1 is s%2=PM far by K1312 T-CSUM).
//   U11 EVEN-EXACT (proved): s even 4..18, families with >=2 ones: row s === PM complete.
//   U12 ONE-1 open case (empirical): s even, exactly one 1, |X|>=3: row s === PM complete +
//       sigma(v)!=1 for v>=s (the reduction condition; verified, not proved).
//   U13 FAR-AVOIDANCE (FE far side): s=3..18 has-1: s even rho(u)!=1 (u>=s+1); s odd rho(u)!=0 (u>=s).
//   U14 even-s uniform formula: rho(u)=mex{1,1^sigma(u-1)} for u>=s+1 (s even, has-1).
//   U15 proof ingredients: s odd: B-children of (u;X;s-1), u>=s, all 0; s even: A-children (x>=2)
//       and B-children of (u;X;s-1), u>=s+1, all 1.
//   TAMPL tamper battery T1-T7 (all must be DETECTED; T6/T7 = far-avoidance parity swaps).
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

// ---------- U8: C-PM identity (addendum Lemma C-PM) ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 2; s <= 60; s++) for (let u = 0; u <= 3 * s + 20; u++) {
    pts++;
    const cs = v(s - 1, s, u), pm = PMv(s - 1, u);
    const expectSame = !(s % 2 === 1 && u === s);
    const ok = expectSame ? cs === pm : (cs === 0 && pm === 2);
    if (!ok) { bad++; if (fails.length < 8) fails.push(`s=${s} u=${u} cs=${cs} pm=${pm}`); }
  }
  rec('U8-c-pm-identity', pts, bad, { failExamples: fails });
}

// ---------- U9: HAS-1 REDUCTION (addendum Lemma HR) ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 3; s <= 18; s++) {
    for (const X of multisets(s, 2)) {
      if (!X.includes(1)) continue;
      const Rmax = 3 * s + 24;
      for (let t = 1; t <= Rmax; t++) {
        pts++;
        const rho_t = H(t, X.slice(), s - 1);
        const sig = H(t - 1, X.slice(), s - 2);
        let pred;
        if (s % 2 === 1 && t === s + 1) pred = mexOf(new Set([0, 2, 1 ^ sig]));
        else pred = mexOf(new Set([PMv(s - 1, t - 1), 1 ^ sig]));
        if (rho_t !== pred) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) t=${t} got=${rho_t} pred=${pred}`); }
      }
    }
  }
  rec('U9-has1-reduction', pts, bad, { failExamples: fails });
}

// ---------- U9b: all-ones HR unconditional + sigma(s)=2 (s odd) ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 2; s <= 40; s++) {
    const X = new Array(s).fill(1);
    const Rmax = 3 * s + 24;
    for (let t = 1; t <= Rmax; t++) {
      pts++;
      const rho_t = H(t, X.slice(), s - 1);
      const sig = H(t - 1, X.slice(), s - 2);
      let pred;
      if (s % 2 === 1 && t === s + 1) pred = mexOf(new Set([0, 2, 1 ^ sig]));
      else pred = mexOf(new Set([PMv(s - 1, t - 1), 1 ^ sig]));
      if (rho_t !== pred) { bad++; if (fails.length < 8) fails.push(`s=${s} t=${t} got=${rho_t} pred=${pred}`); }
    }
    if (s % 2 === 1) {
      pts++; if (H(s, X.slice(), s - 2) !== 2) { bad++; fails.push(`engine sigma(s)!=2 s=${s}`); }
      pts++; if (CF(s, s - 2, s) !== 2) { bad++; fails.push(`CF sigma(s)!=2 s=${s}`); }
    }
  }
  rec('U9b-allones-unconditional', pts, bad, { failExamples: fails });
}

// ---------- U9c: 1-free specificity (violations REQUIRED) ----------
{
  let pts = 0, viol = 0;
  for (let s = 3; s <= 14; s++) {
    for (const X of multisets(s, 2)) {
      if (X.includes(1)) continue;
      const Rmax = 3 * s + 24;
      for (let t = 1; t <= Rmax; t++) {
        pts++;
        const rho_t = H(t, X.slice(), s - 1);
        const sig = H(t - 1, X.slice(), s - 2);
        let pred;
        if (s % 2 === 1 && t === s + 1) pred = mexOf(new Set([0, 2, 1 ^ sig]));
        else pred = mexOf(new Set([PMv(s - 1, t - 1), 1 ^ sig]));
        if (rho_t !== pred) viol++;
      }
    }
  }
  rec('U9c-1free-specificity', pts, viol === 0 ? 1 : 0, { violations: viol, note: 'violations>0 required (has-1 specificity)' });
}

// ---------- U10: ODD-EXACT complete (s odd 3..19) ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 3; s <= 19; s += 2) {
    for (const X of multisets(s, 2)) {
      if (!X.includes(1)) continue;
      const n = X.length, Rmax = 2 * s + n - 2;
      for (let R = 0; R <= Rmax; R++) {
        pts++;
        if (H(R, X.slice(), s) !== PMv(s, R)) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) R=${R} got=${H(R, X.slice(), s)} pm=${PMv(s, R)}`); }
      }
    }
  }
  rec('U10-odd-exact', pts, bad, { failExamples: fails });
}

// ---------- U11: EVEN-EXACT (>=2 ones) complete ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 4; s <= 18; s += 2) {
    for (const X of multisets(s, 2)) {
      let c1 = 0; for (const x of X) if (x === 1) c1++;
      if (c1 < 2) continue;
      const n = X.length, Rmax = 2 * s + n - 2;
      for (let R = 0; R <= Rmax; R++) {
        pts++;
        if (H(R, X.slice(), s) !== PMv(s, R)) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) R=${R}`); }
      }
    }
  }
  rec('U11-even-exact-2ones', pts, bad, { failExamples: fails });
}

// ---------- U12: ONE-1 open case (empirical) ----------
{
  let pts = 0, bad = 0; const fails = [];
  let sigPts = 0, sigBad = 0; const sigFails = [];
  for (let s = 4; s <= 18; s += 2) {
    for (const X of multisets(s, 2)) {
      let c1 = 0; for (const x of X) if (x === 1) c1++;
      if (c1 !== 1 || X.length < 3) continue;
      const n = X.length, Rmax = 2 * s + n - 2;
      for (let R = 0; R <= Rmax; R++) {
        pts++;
        if (H(R, X.slice(), s) !== PMv(s, R)) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) R=${R}`); }
      }
      for (let vv = s; vv <= 2 * s + n + 6; vv++) {
        sigPts++;
        if (H(vv, X.slice(), s - 2) === 1) { sigBad++; if (sigFails.length < 8) sigFails.push(`s=${s} X=(${X.join(',')}) v=${vv}`); }
      }
    }
  }
  rec('U12-one1-rows-pm', pts, bad, { failExamples: fails, note: 'open case (conjecture region): empirical, not proved' });
  rec('U12-one1-sigma-avoid1', sigPts, sigBad, { failExamples: sigFails, note: 'reduction condition verified empirically' });
}

// ---------- U13: FAR-AVOIDANCE on rho ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 3; s <= 18; s++) {
    for (const X of multisets(s, 2)) {
      if (!X.includes(1)) continue;
      const n = X.length;
      for (let u = s; u <= 2 * s + n + 6; u++) {
        pts++;
        const r = H(u, X.slice(), s - 1);
        const ok = s % 2 === 0 ? !(u >= s + 1 && r === 1) : r !== 0;
        if (!ok) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) u=${u} rho=${r}`); }
      }
    }
  }
  rec('U13-far-avoidance', pts, bad, { failExamples: fails });
}

// ---------- U14: even-s uniform rho formula ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 4; s <= 16; s += 2) {
    for (const X of multisets(s, 2)) {
      if (!X.includes(1)) continue;
      const n = X.length;
      for (let u = s + 1; u <= 2 * s + n + 6; u++) {
        pts++;
        const sig = H(u - 1, X.slice(), s - 2);
        const pred = mexOf(new Set([1, 1 ^ sig]));
        if (H(u, X.slice(), s - 1) !== pred) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) u=${u} got=${H(u, X.slice(), s - 1)} pred=${pred}`); }
      }
    }
  }
  rec('U14-even-rho-formula', pts, bad, { failExamples: fails });
}

// ---------- U15: proof ingredients (child values) ----------
{
  let pts = 0, bad = 0; const fails = [];
  for (let s = 3; s <= 17; s += 2) {
    for (const X of multisets(s, 2)) {
      if (!X.includes(1)) continue;
      const n = X.length;
      const Y = X.slice(); const i = Y.indexOf(1); Y.splice(i, 1); Y.sort((a, b) => b - a);
      for (let u = s; u <= 2 * s + n + 6; u++) {
        pts++;
        if (H(u - 1, Y, s) !== 0) { bad++; if (fails.length < 8) fails.push(`s=${s} X=(${X.join(',')}) u=${u} Bchild=${H(u - 1, Y, s)}`); }
      }
    }
  }
  for (let s = 4; s <= 16; s += 2) {
    for (const X of multisets(s, 2)) {
      if (!X.includes(1)) continue;
      const n = X.length;
      const seen = new Set();
      for (let i = 0; i < X.length; i++) {
        const x = X[i]; if (x < 2 || seen.has(x)) continue; seen.add(x);
        for (let u = s + 1; u <= 2 * s + n + 6; u++) {
          pts++;
          const Y = X.slice(0, i).concat([x - 1], X.slice(i + 1)).sort((a, b) => b - a);
          if (H(u - 1, Y, s - 1) !== 1) { bad++; if (fails.length < 8) fails.push(`A s=${s} X=(${X.join(',')}) x=${x} u=${u} val=${H(u - 1, Y, s - 1)}`); }
        }
      }
      const Y = X.slice(); const i2 = Y.indexOf(1); Y.splice(i2, 1); Y.sort((a, b) => b - a);
      for (let u = s + 1; u <= 2 * s + n + 6; u++) {
        pts++;
        if (H(u - 1, Y, s) !== 1) { bad++; if (fails.length < 8) fails.push(`B s=${s} X=(${X.join(',')}) u=${u} val=${H(u - 1, Y, s)}`); }
      }
    }
  }
  rec('U15-child-ingredients', pts, bad, { failExamples: fails });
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
  // T6/T7: far-avoidance parity swaps (addendum FE): wrong-parity avoid conditions must be violated.
  const fams = [];
  for (let s = 3; s <= 12; s++) for (const X of multisets(s, 2)) if (X.includes(1)) fams.push([s, X]);
  let t6 = 0; // claim "s even: rho(u)!=0 for u>=s+1" (wrong: real condition is !=1) -> count rho==0
  let t7 = 0; // claim "s odd: rho(u)!=1 for u>=s+1" (wrong: real condition is !=0) -> count rho==1
  for (const [s, X] of fams) {
    const n = X.length;
    for (let u = s + 1; u <= 2 * s + n + 6; u++) {
      const r = H(u, X.slice(), s - 1);
      if (s % 2 === 0 && r === 0) t6++;
      if (s % 2 === 1 && r === 1) t7++;
    }
  }
  audit.tamper = { T1_anchor_to_0: { violations: t1, detected: t1 > 0 }, T2_parity_swap: { violations: t2, detected: t2 > 0 }, T3_anchor_shift: { violations: t3, detected: t3 > 0 }, T4_anchor_2: { violations: t4, detected: t4 > 0 }, T5_range_shrink: { violations: t5, detected: t5 > 0 }, T6_far_avoid_even_wrong: { violations: t6, detected: t6 > 0 }, T7_far_avoid_odd_wrong: { violations: t7, detected: t7 > 0 } };
  for (const k of Object.keys(audit.tamper)) if (!audit.tamper[k].detected) { audit.all = 'FAIL'; badTotal++; }
}

audit.badTotal = badTotal;
audit.generatedAt = 'DETERMINISTIC-RUN';
const out = JSON.stringify(audit, null, 1);
console.log(out);
if (badTotal > 0 || audit.all === 'FAIL') process.exit(1);
