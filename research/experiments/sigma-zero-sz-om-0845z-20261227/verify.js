'use strict';
// K3522 kit: SIGMA-ZERO EQUIVALENCE (SZ) + ODD-MIRROR (OM) + far-2 count row-(s-1) identity
// + all-ones-only exception censuses. Deterministic, fail-closed.
//
// THEOREM SZ (proved by assembly, machine-checked here pointwise):
//   For EVERY multiset X with 1 in X, |X|>=2, s=sum(X) EVEN, s>=4, and every R>=s:
//     H(R;X;s-2) = 0   <=>   H(R-1;X;s-3) <> 1.
//   Proof: sigma(R)=mex{A-children, B-child, C-child}.
//     A-child (token x>=2 -> x-1): H(R-1;X';s-2), X' has-1, sum s-1 odd, row (s-1)-1 = rho row
//       of X'; by K3520 Theorem FE + OE (row s-1 of X' = PM(s-1,.), proved) rho'(u)<>0 for
//       u>=s-1; here u=R-1>=s-1. So A<>0.
//     B-child (remove a 1): H(R-1;Y;s-1), sum(Y)=s-1, z=s-1=sum(Y) = pre-merge row of Y.
//       ones>=2: Y has-1 => pre-merge row = PM(s-1,.) exactly (PM-EXACT-IF-1, K3520/K3521
//       proved); PM(s-1,t) in {2,1} for t>=s-1, so B<>0.
//       ones=1: Y 1-free => K3511 Theorem F (far-zone, proved): H(t;Y;s-1... sigma) in
//       {s'%2,2}={1,2} for t>=M+1, and =PM near; PM(s-1,s-1)=2. So B<>0 for t>=s-1.
//     C-child: 1 XOR H(R-1;X;s-3) = 1 XOR tau(R-1).
//     mex=0 iff 0 not in child set iff tau(R-1)<>1. (All-ones: A vacuous, B via PM-EXACT.)
//
// THEOREM OM (odd mirror, proved by assembly):
//   For EVERY multiset X with 1 in X, |X|>=2, s=sum(X) ODD, s>=5, and every t>=s+2:
//     H(t;X;s-1) in {1,2}, and H(t;X;s-1)=2 <=> H(t-1;X;s-2)=0.
//   Proof: HR collapse (K3520 Lemma HR, now unconditional since PM-EXACT-IF-1 and
//   MERGE-GENERAL are proved): rho(t)=mex{PM(s-1,t-1), c_s(t-1), 1 XOR sigma(t-1)}.
//     A = PM(s-1,t-1): for t-1>=s+1>M=q(s)=s: PM=(s-1)%2=0.
//     B = c_s(t-1)=v(s-1,s,t-1): x=s-1 even, m=q(x)=s-2, t-1>=s+1>s-2 => far => x%2=0.
//     C = 1 XOR sigma(t-1).
//     rho(t)=mex{0,0,1 XOR sigma(t-1)} = 2 iff sigma(t-1)=0, else 1.
//
// COUNT IDENTITY (proved via K3511 Theorem F):
//   For 1-free X, |X|>=2: far2count(X) = #{u in [s+1, 2s+n-3] : H(u;X;s-1) = (s-1)%2}.
//   (far2count = #{R>M : H(R;X;s)=2}; PM tail beyond 2s+n-3 by K1312 T-CSUM.)
const { H, Hraw } = require('./engine.js');
const { CF, q } = require('./cf.js');
function PM(s, R) { const M = q(s + 1); if (R <= M) return (R % 2 === 1) ? 2 : 0; return s % 2; }
function fams(s) {
  const out = [];
  function rec(rem, maxT, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push(cur.slice()); return; }
    for (let t = Math.min(maxT, rem); t >= 1; t--) { cur.push(t); rec(rem - t, t, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
function isAllOnes(X) { return X.every(x => x === 1); }
const B = { pts: 0, bad: 0, tags: {} };
function chk(cond, tag) { B.pts++; if (!cond) { B.bad++; B.tags[tag] = (B.tags[tag] || 0) + 1; } }
function countTag(tag) { B.tags[tag] = (B.tags[tag] || 0) + 1; }

// ---------- S1: SZ pointwise, s even 4..18 complete ----------
let s1 = 0;
for (let s = 4; s <= 18; s += 2) {
  for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    const n = X.length, Rmax = 2 * s + n - 2;
    for (let R = s; R <= Rmax; R++) {
      const sig = H(R, X, s - 2), tau = H(R - 1, X, s - 3);
      chk((sig === 0) === (tau !== 1), 'S1-SZ');
      s1++;
    }
  }
}
countTag('S1-pts ' + s1);

// ---------- S2: sigma=2 localization (s even, R>=s) ----------
let s2pts = 0; const sig2 = [];
for (let s = 4; s <= 18; s += 2) {
  for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    const n = X.length, Rmax = 2 * s + n - 2;
    for (let R = s; R <= Rmax; R++) {
      s2pts++;
      if (H(R, X, s - 2) === 2) {
        sig2.push({ s, X: X.join(','), R });
        chk(isAllOnes(X) && R === s + 3, 'S2-LOCATION');
        chk(H(R - 1, X, s - 3) === 1, 'S2-TAU1');
      } else if (!isAllOnes(X)) {
        chk(H(R, X, s - 2) === 0, 'S2-NONALLONES-ZERO');
      }
    }
  }
}
// s=2 edge (row 0; SZ not applicable, s-3<0): census only
{
  const row = [];
  for (let R = 0; R <= 4; R++) row.push(H(R, [1, 1], 0));
  chk(JSON.stringify(row) === JSON.stringify([0, 1, 0, 0, 0]), 'S2-S2ROW0');
}
// s=20 all-ones spot (the 9th P6 point)
{
  const X = Array(20).fill(1), s = 20, Rmax = 2 * s + 20 - 2;
  let found = -1;
  for (let R = s; R <= Rmax; R++) if (H(R, X, s - 2) === 2) { found = R; break; }
  chk(found === 23, 'S2-S20-SPOT');
  if (found === 23) chk(H(22, X, 17) === 1, 'S2-S20-TAU');
  sig2.push({ s: 20, X: '1x20', R: found });
}
countTag('S2-pts ' + s2pts);
countTag('S2-sig2 ' + sig2.length);

// ---------- O1: OM pointwise, s odd 5..17 complete ----------
let o1 = 0;
for (let s = 5; s <= 17; s += 2) {
  for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    const n = X.length, Rmax = 2 * s + n - 2;
    for (let t = s + 2; t <= Rmax; t++) {
      const rho = H(t, X, s - 1), sig = H(t - 1, X, s - 2);
      chk(rho === 1 || rho === 2, 'O1-RHO12');
      chk((rho === 2) === (sig === 0), 'O1-MIRROR');
      o1++;
    }
  }
}
countTag('O1-pts ' + o1);

// ---------- O2: rho=2 localization + universal rho(s),rho(s+1),sigma(s) (s odd) ----------
let o2pts = 0; const rho2 = [];
for (let s = 5; s <= 17; s += 2) {
  for (const X of fams(s)) {
    if (!X.includes(1)) continue;
    const n = X.length, Rmax = 2 * s + n - 2;
    chk(H(s, X, s - 1) === 1, 'O2-RHOS');         // window edge (Theorem U)
    chk(H(s + 1, X, s - 1) === 1, 'O2-RHOS1');     // special form resolves to 1
    chk(H(s, X, s - 2) === 2, 'O2-SIGMAS');        // sigma(s)=2 universally
    for (let t = s + 2; t <= Rmax; t++) {
      o2pts++;
      if (H(t, X, s - 1) === 2) {
        rho2.push({ s, X: X.join(','), t });
        chk(isAllOnes(X) && t === s + 2, 'O2-LOCATION');
        chk(H(t - 1, X, s - 2) === 0, 'O2-SIG0');
      }
    }
  }
}
// s=19 all-ones spot
{
  const X = Array(19).fill(1), s = 19, Rmax = 2 * s + 19 - 2;
  let found = -1;
  for (let t = s + 2; t <= Rmax; t++) if (H(t, X, s - 1) === 2) { found = t; break; }
  chk(found === 21, 'O2-S19-SPOT');
  rho2.push({ s: 19, X: '1x19', t: found });
}
countTag('O2-pts ' + o2pts);
countTag('O2-rho2 ' + rho2.length);

// ---------- C1: count identity + count rule (1-free, s<=18 complete) ----------
let c1f = 0, c1p = 0; const ruleMismatch = [];
for (let s = 4; s <= 18; s++) {
  for (const X of fams(s)) {
    if (X.includes(1)) continue;
    const n = X.length, M = q(s + 1), Rmax = 2 * s + n - 2;
    let Kd = 0, Kr = 0;
    for (let R = 0; R <= Rmax; R++) { if (R > M && H(R, X, s) === 2) Kd++; }
    for (let u = s + 1; u <= 2 * s + n - 3; u++) { if (H(u, X, s - 1) === (s - 1) % 2) Kr++; }
    chk(Kd === Kr, 'C1-IDENTITY');
    const Kc = Math.floor((X[X.length - 1] + (s % 2) - 1) / 2);
    if (Kd !== Kc) ruleMismatch.push({ s, X: X.join(','), Kd, Kc });
    c1f++; c1p += (Rmax + 1) + (2 * s + n - 3 - s);
  }
}
countTag('C1-fams ' + c1f);
countTag('C1-rule-mismatch ' + ruleMismatch.length);

// ---------- A1: all-ones CF cross at exception rows (k=2..20, z=s-3,s-2,s-1) ----------
let a1 = 0;
for (let k = 2; k <= 20; k++) {
  const X = Array(k).fill(1), s = k, n = k, Rmax = 2 * s + n - 2;
  for (const z of [s - 3, s - 2, s - 1]) {
    if (z < 0) continue;
    for (let R = 0; R <= Rmax; R++) {
      chk(H(R, X, z) === CF(k, z, R), 'A1-CF');
      a1++;
    }
  }
  // engine vs raw engine spot (no empty-fiber shortcut divergence)
  for (let R = 0; R <= Math.min(Rmax, 3 * s); R++) {
    chk(H(R, X, s - 2) === Hraw(R, X, s - 2), 'A1-HRAW');
    a1++;
  }
}
countTag('A1-pts ' + a1);

// ---------- TAMPER batteries (violations of tampered claims must be detected; fail-closed) ----------
function tamperViol(fn) { let v = 0; for (let s = 4; s <= 12; s += 2) for (const X of fams(s)) { if (!X.includes(1)) continue; const n = X.length, Rmax = 2 * s + n - 2; for (let R = s; R <= Rmax; R++) if (!fn(s, X, R)) v++; } return v; }
const t1 = tamperViol((s, X, R) => (H(R, X, s - 2) === 0) === (H(R - 1, X, s - 3) === 1)); // SZ sense flipped: claim must fail everywhere it can
const t2 = tamperViol((s, X, R) => H(R, X, s - 2) === 0); // tampered claim "sigma==0 everywhere": must fail exactly at all-ones exceptions
let t3 = 0;
for (let s = 4; s <= 14; s++) for (const X of fams(s)) { if (X.includes(1)) continue; const n = X.length, M = q(s + 1), Rmax = 2 * s + n - 2; let Kd = 0, Kr = 0; for (let R = 0; R <= Rmax; R++) { if (R > M && H(R, X, s) === 2) Kd++; } for (let u = s + 1; u <= 2 * s + n - 3; u++) { if (H(u, X, s - 1) === s % 2) Kr++; } if (Kd !== Kr) t3++; }
let t4 = 0;
for (let k = 4; k <= 12; k += 2) { if (CF(k, k - 2, k + 3) !== 0) t4++; } // tampered claim "CF=0 at the exception point": must fail (CF gives 2)
let t5 = 0;
for (let s = 5; s <= 11; s += 2) for (const X of fams(s)) { if (!X.includes(1)) continue; const n = X.length, Rmax = 2 * s + n - 2; for (let t = s + 2; t <= Rmax; t++) { const rho = H(t, X, s - 1), sig = H(t - 1, X, s - 2); if (!((rho === 2) === (sig === 1))) t5++; } } // OM trigger flipped
chk(t1 > 1000, 'TAMPL-T1');
chk(t2 >= 1 && t2 <= 20, 'TAMPL-T2');   // exactly the all-ones exception points
chk(t3 >= 1, 'TAMPL-T3');
chk(t4 >= 1, 'TAMPL-T4');              // CF genuinely gives 2 at k+3; tampered 0-expectation must fail
chk(t5 >= 100, 'TAMPL-T5');

// ---------- report ----------
const audit = {
  kit: 'sigma-zero-sz-om-0845z-20261227',
  generated: '2026-12-27T08:45:00Z',
  pts: B.pts, bad: B.bad, tags: B.tags,
  sig2Points: sig2, rho2Points: rho2, ruleMismatchCount: ruleMismatch.length,
  tamper: { T1_flipped_SZ_sense: t1, T2_sigma0_everywhere: t2, T3_identity_wrong_parity: t3, T4_CF_control: t4, T5_OM_trigger_flipped: t5 },
  verdict: B.bad === 0 ? 'ALL-PASS' : 'FAIL',
};
console.log(JSON.stringify(audit, null, 1));
process.exit(B.bad === 0 ? 0 : 1);
