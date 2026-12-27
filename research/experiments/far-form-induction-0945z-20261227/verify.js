'use strict';
// K3523 kit: FAR-FORM INDUCTION (fast lane 0945z 2026-12-27).
// THEOREM J (assembly + s-induction, hand proof in report.md; this kit machine-checks
// every reduction step pointwise + the far forms themselves as finite confirmation).
//
// For has-1 non-all-ones X, sum s:
//   s even >=4:  (i) sigma(u)=0  u>=s   (ii) tau(R)<>1  R>=s-1   (iii) rho(u)=0  u>=s+1
//   s odd  >=5: (iv) sigma(u)=1  u>=s+1  (v) tau(u)<>0  u>=s   (vi) rho(u)=1  u>=s+2
// Unconditional lemmas (ALL has-1 incl all-ones, s odd): (vii) rho(s+1)=1, (viii) sigma(s)<>0.
// Induction skeleton: PE(s) [=i] <== BE(s) [=ii] <== PO(s-1) [=iv] <== PE(s-2)+RHO0(s-2) [=iii];
//   RHO0(s) <== PE(s) via uniform formula rho=mex{1,1^sigma(u-1)} (u>=s+1, proved);
//   PO(s) <== RHO0(s-1)+BO(s) [=v]; BO(s) <== PE(s-1)+RHO0(s-1).
//   ==> PE(s) <== PE(s-2); base PE(4) <== proved pieces only (U/PM-EXACT/merge/K3514/K0832).
// Every "child value" claim of the proof is checked pointwise below (R-series).
const { H, Hraw } = require('./engine.js');
const { v } = require('./vtoken.js');
const { CF } = require('./cf.js');
function q(k) { return k % 2 === 1 ? k : k - 1; }
function PM(s, R) { const M = q(s + 1); if (R <= M) return (R % 2 === 1) ? 2 : 0; return s % 2; }
function freshEngine() {
  for (const k of Object.keys(require.cache)) if (k.endsWith('engine.js')) delete require.cache[k];
  for (let i = module.children.length - 1; i >= 0; i--) if (module.children[i].filename.endsWith('engine.js')) module.children.splice(i, 1);
  const e = require('./engine.js');
  if (typeof global !== 'undefined' && typeof global.gc === 'function') global.gc();
  return e;
}
function famsHas1(s, minN) { // all has-1 families (incl all-ones)
  const out = [];
  function rec(rem, maxT, cur) {
    if (rem === 0) { if (cur.length >= (minN || 2) && cur.includes(1)) out.push(cur.slice()); return; }
    for (let t = Math.min(maxT, rem); t >= 1; t--) { cur.push(t); rec(rem - t, t, cur); cur.pop(); }
  }
  rec(s, s, []); return out;
}
const isAllOnes = X => X.every(x => x === 1);
function achilds(X) { // distinct A-child families (a>=2 -> a-1)
  const out = [], seen = new Set();
  for (let i = 0; i < X.length; i++) { const a = X[i]; if (a < 2 || seen.has(a)) continue; seen.add(a);
    out.push(X.slice(0, i).concat([a - 1], X.slice(i + 1)).sort((p, r) => r - p)); }
  return out;
}
function bchild(X) { const i = X.indexOf(1); return X.slice(0, i).concat(X.slice(i + 1)).sort((p, r) => r - p); }
function mex(s) { let g = 0; while (s.has(g)) g++; return g; }

const audit = { meta: { kit: 'far-form-induction-0945z-20261227', generated: '2026-12-27T09:45Z' } };
let FAIL = false;
const B = { pts: 0, bad: 0, tags: {} };
function chk(cond, tag) { B.pts++; if (!cond) { B.bad++; B.tags[tag] = (B.tags[tag] || 0) + 1; if (B.bad <= 30) console.error('BAD ' + tag); } }
function sec(name, obj) { audit[name] = { pts: obj.pts, bad: obj.bad, tags: obj.tags }; }

// ---------- F: far forms, complete census s=4..18 (+ all-ones for vii/viii) ----------
{
  const e = freshEngine(); const H2 = e.H;
  const F = { pts: 0, bad: 0, tags: {} }; const fc = (c, t) => { F.pts++; if (!c) { F.bad++; F.tags[t] = (F.tags[t] || 0) + 1; } };
  let famCount = 0;
  for (let s = 4; s <= 18; s++) {
    for (const X of famsHas1(s, 2)) {
      famCount++;
      const n = X.length, Rmax = 2 * s + n - 2, t = s - 1;
      if (isAllOnes(X)) {
        if (s % 2 === 1) { // vii, viii for all has-1 (all-ones included)
          fc(H2(s + 1, X, s - 1) === 1, 'F-vii-allones');
          fc(H2(s, X, s - 2) !== 0, 'F-viii-allones');
        }
        continue;
      }
      if (s % 2 === 0) {
        for (let u = s; u <= Rmax; u++) fc(H2(u, X, s - 2) === 0, 'F-i');
        for (let R = s - 1; R <= Rmax; R++) fc(H2(R, X, s - 3) !== 1, 'F-ii');
        for (let u = s + 1; u <= Rmax; u++) fc(H2(u, X, s - 1) === 0, 'F-iii');
      } else {
        for (let u = s + 1; u <= Rmax; u++) fc(H2(u, X, s - 2) === 1, 'F-iv');
        for (let u = s; u <= Rmax; u++) fc(H2(u, X, s - 3) !== 0, 'F-v');
        for (let u = s + 2; u <= Rmax; u++) fc(H2(u, X, s - 1) === 1, 'F-vi');
        fc(H2(s + 1, X, s - 1) === 1, 'F-vii');
        fc(H2(s, X, s - 2) !== 0, 'F-viii');
      }
    }
  }
  audit.F = { pts: F.pts, bad: F.bad, tags: F.tags, fams: famCount, range: 's=4..18 complete (non-all-ones: i..vi; all has-1: vii,viii)' };
  if (F.bad) FAIL = true;
  console.log('F far forms: ' + F.pts + ' pts bad ' + F.bad + ' fams ' + famCount);
}

// ---------- FS: far-form spots s=19..22 (non-all-ones, R window [s, s+24]) ----------
{
  const e = freshEngine(); const H2 = e.H;
  const F = { pts: 0, bad: 0, tags: {} }; const fc = (c, t) => { F.pts++; if (!c) { F.bad++; F.tags[t] = (F.tags[t] || 0) + 1; } };
  let famCount = 0;
  for (let s = 19; s <= 22; s++) {
    for (const X of famsHas1(s, 2)) {
      if (isAllOnes(X)) { if (s % 2 === 1) { fc(H2(s + 1, X, s - 1) === 1, 'FS-vii'); fc(H2(s, X, s - 2) !== 0, 'FS-viii'); } continue; }
      famCount++;
      const cap = s + 24;
      if (s % 2 === 0) {
        for (let u = s; u <= cap; u++) fc(H2(u, X, s - 2) === 0, 'FS-i');
        for (let R = s - 1; R <= cap; R++) fc(H2(R, X, s - 3) !== 1, 'FS-ii');
        for (let u = s + 1; u <= cap; u++) fc(H2(u, X, s - 1) === 0, 'FS-iii');
      } else {
        for (let u = s + 1; u <= cap; u++) fc(H2(u, X, s - 2) === 1, 'FS-iv');
        for (let u = s; u <= cap; u++) fc(H2(u, X, s - 3) !== 0, 'FS-v');
        for (let u = s + 2; u <= cap; u++) fc(H2(u, X, s - 1) === 1, 'FS-vi');
        fc(H2(s + 1, X, s - 1) === 1, 'FS-vii');
        fc(H2(s, X, s - 2) !== 0, 'FS-viii');
      }
    }
  }
  audit.FS = { pts: F.pts, bad: F.bad, tags: F.tags, fams: famCount, range: 's=19..22 spots (R window s..s+24)' };
  if (F.bad) FAIL = true;
  console.log('FS spots: ' + F.pts + ' pts bad ' + F.bad + ' fams ' + famCount);
}

// ---------- R: reduction steps (proof-critical child-value claims), s=4..16 ----------
{
  const e = freshEngine(); const H2 = e.H;
  const R = { pts: 0, bad: 0, tags: {} }; const rc = (c, t) => { R.pts++; if (!c) { R.bad++; R.tags[t] = (R.tags[t] || 0) + 1; if (R.bad <= 40) console.error('BAD ' + t); } };
  for (let s = 4; s <= 16; s++) {
    const t = s - 1;
    for (const X of famsHas1(s, 2)) {
      const n = X.length, cap = Math.min(2 * s + n - 2, s + 14);
      const ones = X.filter(x => x === 1).length;
      const AO = isAllOnes(X);
      const is2_1k = !AO && X.filter(x => x > 1).length === 1 && X.includes(2);
      // R16: Theorem U window sanity on rows s-4..s-1 (kit indexing guard)
      for (const z of [s - 4, s - 3, s - 2, s - 1]) { if (z < 0) continue;
        for (let w = 0; w <= z; w++) rc(H2(w, X, z) === 2 * (w % 2), 'R16-U');
        rc(H2(z + 1, X, z) === 1, 'R16-U+1');
      }
      // vii/viii lemma children (s odd, ALL has-1)
      if (s % 2 === 1) {
        // R13: sigma_X(s) B-child == 0 (PM-EXACT / PM-NEAR)
        rc(H2(s - 1, bchild(X), s - 1) === 0, 'R13-sigB0');
        // R12: rho_X(s+1) children: A==2 (PM), B==0 (merge), C!=1
        for (const Y of achilds(X)) rc(H2(s, Y, s - 1) === 2, 'R12-A2');
        rc(H2(s, bchild(X), s) === 0, 'R12-B0');
        rc((1 ^ H2(s, X, s - 2)) !== 1, 'R12-C!=1');
        rc(H2(s + 1, X, s - 1) === 1, 'R12-rho(s+1)=1');
      }
      if (AO) continue;
      if (s % 2 === 0) {
        // PE(s) children: A!=0 (K3520), B!=0, C!=0 <=> tau!=1
        for (let u = s; u <= cap; u++) {
          for (const Y of achilds(X)) rc(H2(u - 1, Y, s - 2) !== 0, 'R1-PE-A!=0');
          rc(H2(u - 1, bchild(X), s - 1) !== 0, 'R2-PE-B!=0');
        }
        // BE(s) boundary children:
        // R=s-1: A-children == 1 (U z+1 of sigma row of X_a)
        for (const Y of achilds(X)) rc(H2(s - 2, Y, s - 3) === 1, 'R4-BE(s-1)A=1');
        // R=s: B-child == 1 (U z+1 of rho row of Z)
        rc(H2(s - 1, bchild(X), s - 2) === 1, 'R5-BE(s)B=1');
        // R>=s+1: A-children == 1 (PO(t) far); all-ones X_a sub-case:
        for (let R = s + 1; R <= cap; R++) {
          for (const Y of achilds(X)) {
            if (isAllOnes(Y)) {
              if (R === s + 1) rc(H2(R - 1, Y, s - 3) === 0, 'R7-A0(K3514)');
              else rc(H2(R - 1, Y, s - 3) === 1, 'R8-A1(K3514)');
            } else rc(H2(R - 1, Y, s - 3) === 1, 'R6-A1(PO)');
          }
          if (is2_1k && R === s + 1) rc(H2(s, bchild(X), s - 2) === 1, 'R7-B1(rho(s+1))');
        }
        // R14: uniform formula rho(u)=mex{1,1^sigma(u-1)} for u>=s+1
        for (let u = s + 1; u <= cap; u++) {
          const opts = new Set([1, 1 ^ H2(u - 1, X, s - 2)]);
          rc(H2(u, X, s - 1) === mex(opts), 'R14-uniform');
          for (const Y of achilds(X)) rc(H2(u - 1, Y, s - 1) === 1, 'R14-A=1');
          rc(H2(u - 1, bchild(X), s) === 1, 'R14-B=1');
        }
      } else {
        // PO(s) children: 0 in S via A (RHO0(t)) or B (all-ones sub-case); B in {0,2}
        for (let u = s + 1; u <= cap; u++) {
          let zeroIn = false;
          for (const Y of achilds(X)) { const a = H2(u - 1, Y, s - 2); if (a === 0) zeroIn = true; if (!isAllOnes(Y)) rc(a === 0, 'R9-A=0'); }
          const bb = H2(u - 1, bchild(X), s - 1);
          rc(bb === 0 || bb === 2, 'R10-B in {0,2}');
          if (is2_1k && u === s + 2) rc(bb === 0, 'R9-B=0(allones-sub)');
          if (is2_1k) rc(zeroIn || bb === 0, 'R9-0inS');
          else rc(zeroIn, 'R9-0inS');
        }
        // BO(s) children: 0 in S via A (PE(t)) or B (all-ones sub-case at u=s+3)
        for (let u = s; u <= cap; u++) {
          let zeroIn = false;
          for (const Y of achilds(X)) { const a = H2(u - 1, Y, s - 3); if (a === 0) zeroIn = true; if (!isAllOnes(Y)) rc(a === 0, 'R11-A=0'); }
          if (is2_1k && u === s + 3) rc(H2(u - 1, bchild(X), s - 2) === 0, 'R11-B=0(sub)');
          if (is2_1k) rc(zeroIn || H2(u - 1, bchild(X), s - 2) === 0, 'R11-0inS');
          else rc(zeroIn, 'R11-0inS');
        }
      }
    }
  }
  audit.R = { pts: R.pts, bad: R.bad, tags: R.tags, range: 's=4..16 complete, cap=min(2s+n-2, s+14)' };
  if (R.bad) FAIL = true;
  console.log('R reductions: ' + R.pts + ' pts bad ' + R.bad);
}

// ---------- C0: ladder forms vs engine (2-token (x,1), proved K3502/K3503) ----------
{
  const e = freshEngine(); const H2 = e.H;
  function lad1_0(z, x, R) { const zp = z % 2, off = R - z;
    if (zp === 1) { if (off % 2 === 0 && off <= 0) return 2; if (off === 1) return 1; return 0; }
    else { if (off % 2 !== 0 && off <= -1) return 2; if (off >= 1) return 1; return 0; } }
  function lad1_1(z, x, R) { const zp = z % 2, off = R - z;
    if (zp === 1) { if (off % 2 === 0 && off <= 0) return 2; if (off === 2) return 2; if (off === 1) return 1; if (off >= 3) return 1; return 0; }
    else { if (off % 2 !== 0 && off <= -1) return 2; if (off === 1) return 1; return 0; } }
  globalThis.lad1_0 = lad1_0; globalThis.lad1_1 = lad1_1;
  const C = { pts: 0, bad: 0 };
  for (let x = 2; x <= 30; x++) { const z0 = x, c0 = (x + 1) + z0 + 30;
    for (let R = 0; R <= c0; R++) { C.pts++; if (H2(R, [x, 1], z0) !== lad1_0(z0, x, R)) C.bad++; } }
  for (let x = 3; x <= 30; x++) { const z1 = x - 1, c1 = (x + 1) + z1 + 30;
    for (let R = 0; R <= c1; R++) { C.pts++; if (H2(R, [x, 1], z1) !== lad1_1(z1, x, R)) C.bad++; } }
  audit.C0 = C; if (C.bad) FAIL = true;
  console.log('C0 ladder cross: ' + C.pts + ' pts bad ' + C.bad);
}

// ---------- R15: all-ones auxiliary laws (engine + CF cross + body-form sub-cases) ----------
{
  const e = freshEngine(); const H2 = e.H;
  const lad1_0 = globalThis.lad1_0, lad1_1 = globalThis.lad1_1;
  const R = { pts: 0, bad: 0, tags: {} }; const rc = (c, t) => { R.pts++; if (!c) { R.bad++; R.tags[t] = (R.tags[t] || 0) + 1; } };
  for (let t = 2; t <= 24; t++) {
    const X = new Array(t).fill(1);
    // CF cross (K3509 proved) on rho/sigma rows
    for (let w = Math.max(0, t - 2); w <= t + 6; w++) {
      rc(H2(w, X, t - 1) === CF(t, t - 1, w), 'R15-CF-rho');
      rc(H2(w, X, t - 2) === CF(t, t - 2, w), 'R15-CF-sigma');
    }
    if (t % 2 === 1) {
      // PE all-ones A-child: rho deviation at t+2 == 2; elsewhere body (=1 for v>=t)
      rc(H2(t + 2, X, t - 1) === 2, 'R15-PE-dev2');
      for (let v = t; v <= 2 * t + 4; v++) if (v !== t + 2) rc(H2(v, X, t - 1) === 1, 'R15-PE-body1');
      // BE all-ones A-child: sigma deviation at t+1 == 0; body 1 for v>=t+2
      rc(H2(t + 1, X, t - 2) === 0, 'R15-BE-dev0');
      for (let v = t + 2; v <= 2 * t + 4; v++) rc(H2(v, X, t - 2) === 1, 'R15-BE-body1');
    } else if (t >= 4) {
      // PO all-ones A-child (t=2: s=3 base case, covered by F census; sigma dev at t+3=5 is absent): rho row = body EXACTLY for v>=t+1 (body=0 there)
      for (let v = t + 1; v <= 2 * t + 4; v++) rc(H2(v, X, t - 1) === lad1_0(t - 1, t - 1, v), 'R15-PO-bodyexact');
      // BO all-ones A-child: sigma = 0 for v>=t except v=t+3 (==2)
      for (let v = t; v <= 2 * t + 4; v++) rc(H2(v, X, t - 2) === (v === t + 3 ? 2 : 0), 'R15-BO-sigma0');
    }
  }
  audit.R15 = { pts: R.pts, bad: R.bad, tags: R.tags };
  if (R.bad) FAIL = true;
  console.log('R15 all-ones: ' + R.pts + ' pts bad ' + R.bad);
}

// ---------- R17: claim (vi) children (s odd, non-all-ones X, u>=s+2) ----------
{
  const e = freshEngine(); const H2 = e.H;
  const R = { pts: 0, bad: 0, tags: {} }; const rc = (c, t) => { R.pts++; if (!c) { R.bad++; R.tags[t] = (R.tags[t] || 0) + 1; } };
  for (let s = 5; s <= 15; s += 2) {
    for (const X of famsHas1(s, 2)) {
      if (isAllOnes(X)) continue;
      const cap = Math.min(2 * s + X.length - 2, s + 14);
      for (let u = s + 2; u <= cap; u++) {
        // A-child: pre-merge row of X_a at z=s-1=t (t even): PM(t,u-1)=0 for u-1>=t+2; AO X_a: all-ones z=sum law
        for (const Y of achilds(X)) rc(H2(u - 1, Y, s - 1) === 0, 'R17-A=0');
        // B-child: merge regime z=s=t+1>=sum(Z)+1: v(t,t+1,u-1)=0 (t even, u-1>=t+2)
        rc(H2(u - 1, bchild(X), s) === 0, 'R17-B=0');
        // C-child: 1^sigma(u-1)=0 <=> sigma(u-1)=1 (claim iv at s, u-1>=s+1)
        rc((1 ^ H2(u - 1, X, s - 2)) === 0, 'R17-C=0');
      }
    }
  }
  audit.R17 = { pts: R.pts, bad: R.bad, tags: R.tags, range: 's=5..15 odd complete, u in [s+2, cap]' };
  if (R.bad) FAIL = true;
  console.log('R17 vi children: ' + R.pts + ' pts bad ' + R.bad);
}

// ---------- R18: all-ones z=sum row law + merge-form cross ----------
{
  const e = freshEngine(); const H2 = e.H;
  const R = { pts: 0, bad: 0, tags: {} }; const rc = (c, t) => { R.pts++; if (!c) { R.bad++; R.tags[t] = (R.tags[t] || 0) + 1; } };
  // H(w; 1^t; t) = (t even ? 0 : 1) for w >= t+2
  for (let t = 2; t <= 24; t++) {
    const X = new Array(t).fill(1);
    for (let w = t + 2; w <= Math.min(2 * t + 4, t + 16); w++)
      rc(H2(w, X, t) === (t % 2 === 0 ? 0 : 1), 'R18-zsum');
  }
  // v(t, t+1, w) = 0 for t even, w >= t+2 (merge form used by R17-B and R14-B)
  for (let t = 2; t <= 30; t += 2)
    for (let w = t + 2; w <= t + 12; w++)
      rc(v(t, t + 1, w) === 0, 'R18-vform');
  audit.R18 = { pts: R.pts, bad: R.bad, tags: R.tags };
  if (R.bad) FAIL = true;
  console.log('R18 zsum+vform: ' + R.pts + ' pts bad ' + R.bad);
}

// ---------- BASE: s=3 layer + t=2 exception (induction base PE(4)) ----------
{
  const e = freshEngine(); const H2 = e.H;
  const R = { pts: 0, bad: 0, tags: {} }; const rc = (c, t) => { R.pts++; if (!c) { R.bad++; R.tags[t] = (R.tags[t] || 0) + 1; } };
  for (const X of famsHas1(3, 2)) {
    const AO = isAllOnes(X);
    if (!AO) { // X = (2,1): claims iv, v, vi at s=3 (non-all-ones only)
      for (let u = 4; u <= 10; u++) rc(H2(u, X, 1) === 1, 'B3-iv');
      for (let u = 3; u <= 10; u++) rc(H2(u, X, 0) !== 0, 'B3-v');
      for (let u = 5; u <= 10; u++) rc(H2(u, X, 2) === 1, 'B3-vi');
      // PO(3) children: A (1,1) z=1 rho row =0 for v>=3; B (2) z=2 pre-merge in {0,2}; C != 1
      for (let u = 4; u <= 10; u++) {
        rc(H2(u - 1, [1, 1], 1) === 0, 'B3-PO-A');
        rc(H2(u - 1, [2], 2) !== 1, 'B3-PO-B');
        rc((1 ^ H2(u - 1, X, 0)) !== 1, 'B3-PO-C');
      }
      // BO(3) children: A (1,1) z=0 sigma row =0 for v>=2 (t=2 exception: NO t+3 deviation);
      // B (2) z=1 single-token: 0 for v>=3
      for (let u = 3; u <= 10; u++) {
        rc(H2(u - 1, [1, 1], 0) === 0, 'B3-BO-A');
        if (u >= 4) rc(H2(u - 1, [2], 1) === 0, 'B3-BO-B'); // u=3: B=1, irrelevant (A=0 gives 0 in child set)
      }
    }
    // vii(3)/viii(3): unconditional, ALL has-1 sum 3 (incl (1,1,1))
    rc(H2(4, X, 2) === 1, 'B3-vii');
    rc(H2(3, X, 1) !== 0, 'B3-viii');
    // vii/viii children (PM-EXACT / merge): A=PM(2,3)=2, B=v(2,3,3)=0; sig B=PM(2,2)=0
    for (const Y of achilds(X)) rc(H2(3, Y, 2) === 2, 'B3-vii-A');
    rc(H2(3, bchild(X), 3) === 0, 'B3-vii-B');
    rc(H2(2, bchild(X), 2) === 0, 'B3-viii-B');
  }
  // PE(4) A-child boundary values (X_a sum 3): U z+1 at v=3; vii(3) at v=4; vi(3) at v>=5
  for (const Y of famsHas1(3, 2)) {
    rc(H2(3, Y, 2) === 1, 'B3-PE-A-u4');
    rc(H2(4, Y, 2) === 1, 'B3-PE-A-u5');
    // PE(4) needs A != 0: non-AO X_a: rho = 1 (claim vi at 3); AO X_a = (1,1,1): rho = 1 except v=5 -> 2 (deviation)
    for (let v = 5; v <= 10; v++) rc(H2(v, Y, 2) === (isAllOnes(Y) && v === 5 ? 2 : 1), 'B3-PE-A-far');
  }
  // BE(4) AO A-child sub-case: X=(2,1,1): A=(1,1,1) sigma z=1: 0 at v=4 (dev), 1 for v>=5; B=rho_Z(4)=vii(3)=1
  rc(H2(4, [1, 1, 1], 1) === 0, 'B3-BE4-AO-dev');
  for (let v = 5; v <= 10; v++) rc(H2(v, [1, 1, 1], 1) === 1, 'B3-BE4-AO-body');
  rc(H2(4, [2, 1], 2) === 1, 'B3-BE4-AO-B');
  audit.BASE = { pts: R.pts, bad: R.bad, tags: R.tags, range: 's=3 layer + PE(4)/BE(4) base child values' };
  if (R.bad) FAIL = true;
  console.log('BASE s=3 layer: ' + R.pts + ' pts bad ' + R.bad);
}

// ---------- X: engine vs raw cross ----------
{
  const e = freshEngine(); const H2 = e.H, Hr = e.Hraw;
  const X = { pts: 0, bad: 0 }; let n = 0;
  for (const Xf of [[2, 1], [2, 1, 1], [3, 1, 1], [2, 2, 1], [3, 2, 1], [4, 1, 1], [2, 1, 1, 1], [3, 3, 1], [4, 2, 1], [5, 1, 1]]) {
    const s = Xf.reduce((a, b) => a + b, 0);
    for (let z = Math.max(0, s - 4); z <= s; z++) for (let R = 0; R <= s + 8; R++) { n++; if (H2(R, Xf, z) !== Hr(R, Xf, z)) X.bad++; }
  }
  X.pts = n;
  audit.X = X; if (X.bad) FAIL = true;
  console.log('X engine/raw cross: ' + n + ' pts bad ' + X.bad);
}

// ---------- T: tamper battery (tampered claims must FAIL: violations = pts - matches) ----------
{
  const e = freshEngine(); const H2 = e.H;
  const T = {};
  const scan = (smin, smax, sstep, fn) => { let m = 0, n = 0;
    for (let s = smin; s <= smax; s += sstep) for (const X of famsHas1(s, 2)) { if (fn.skipAO && isAllOnes(X)) continue;
      n += fn.run(X, s); }
    return { matches: m, pts: n }; };
  // T1: tampered 's even sigma==1'
  let m1 = 0, n1 = 0;
  for (let s = 4; s <= 12; s += 2) for (const X of famsHas1(s, 2)) { if (isAllOnes(X)) continue;
    for (let u = s; u <= s + 8; u++) { n1++; if (H2(u, X, s - 2) === 1) m1++; } }
  T.T1 = { claim: 's even sigma==1 (tampered)', pts: n1, matches: m1, violations: n1 - m1 };
  // T2: tampered 's odd sigma==0'
  let m2 = 0, n2 = 0;
  for (let s = 5; s <= 11; s += 2) for (const X of famsHas1(s, 2)) { if (isAllOnes(X)) continue;
    for (let u = s + 1; u <= s + 8; u++) { n2++; if (H2(u, X, s - 2) === 0) m2++; } }
  T.T2 = { claim: 's odd sigma==0 (tampered)', pts: n2, matches: m2, violations: n2 - m2 };
  // T3: tampered 's even tau==1'
  let m3 = 0, n3 = 0;
  for (let s = 4; s <= 12; s += 2) for (const X of famsHas1(s, 2)) { if (isAllOnes(X)) continue;
    for (let R = s - 1; R <= s + 8; R++) { n3++; if (H2(R, X, s - 3) === 1) m3++; } }
  T.T3 = { claim: 's even tau==1 (tampered)', pts: n3, matches: m3, violations: n3 - m3 };
  // T4: tampered 's odd tau==0'
  let m4 = 0, n4 = 0;
  for (let s = 5; s <= 11; s += 2) for (const X of famsHas1(s, 2)) { if (isAllOnes(X)) continue;
    for (let u = s; u <= s + 8; u++) { n4++; if (H2(u, X, s - 3) === 0) m4++; } }
  T.T4 = { claim: 's odd tau==0 (tampered)', pts: n4, matches: m4, violations: n4 - m4 };
  // T5: tampered 'rho(s+1)==2' (s odd, incl all-ones)
  let m5 = 0, n5 = 0;
  for (let s = 5; s <= 13; s += 2) for (const X of famsHas1(s, 2)) { n5++; if (H2(s + 1, X, s - 1) === 2) m5++; }
  T.T5 = { claim: 'rho(s+1)==2 (tampered)', pts: n5, matches: m5, violations: n5 - m5 };
  // T6: tampered uniform formula rho(u)=mex{0, 1^sigma(u-1)} (wrong constant)
  let m6 = 0, n6 = 0;
  for (let s = 4; s <= 12; s += 2) for (const X of famsHas1(s, 2)) { if (isAllOnes(X)) continue;
    for (let u = s + 1; u <= s + 8; u++) { n6++; const opts = new Set([0, 1 ^ H2(u - 1, X, s - 2)]); if (H2(u, X, s - 1) === mex(opts)) m6++; } }
  T.T6 = { claim: 'uniform formula mex{0,...} (tampered)', pts: n6, matches: m6, violations: n6 - m6 };
  // T7: tampered 'rho(s+1) A-child==0'
  let m7 = 0, n7 = 0;
  for (let s = 5; s <= 11; s += 2) for (const X of famsHas1(s, 2)) { for (const Y of achilds(X)) { n7++; if (H2(s, Y, s - 1) === 0) m7++; } }
  T.T7 = { claim: 'rho(s+1) A-child==0 (tampered)', pts: n7, matches: m7, violations: n7 - m7 };
  // T8: overgeneralized 'sigma==0 for ALL has-1 s even (incl all-ones)' -> violations = all-ones sigma=2 points only
  let m8 = 0, n8 = 0, tags8 = {};
  for (let s = 4; s <= 12; s += 2) for (const X of famsHas1(s, 2)) {
    for (let u = s; u <= s + 8; u++) { n8++; if (H2(u, X, s - 2) === 0) m8++; else tags8[X.join(',')] = (tags8[X.join(',')] || 0) + 1; } }
  T.T8 = { claim: 'sigma==0 for ALL has-1 incl all-ones (overgeneralized)', pts: n8, matches: m8, violations: n8 - m8, violators: tags8 };
  audit.TAMPER = T;
  const ok = (n1 - m1) > 0 && (n2 - m2) > 0 && (n3 - m3) > 0 && (n4 - m4) > 0 && (n5 - m5) > 0 && (n6 - m6) > 0 && (n7 - m7) > 0 && (n8 - m8) > 0;
  if (!ok) { FAIL = true; console.error('TAMPER NOT DETECTED'); }
  console.log('TAMPER: ' + JSON.stringify(T));
}

audit.FAIL = FAIL;
console.log((FAIL ? 'AUDIT FAIL' : 'AUDIT PASS') + ' total pts ' + B.pts);
require('fs').writeFileSync(__dirname + '/output/audit.json', JSON.stringify(audit, null, 1));
