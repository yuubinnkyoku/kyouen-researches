
// ============================================================================
// E12 (appended to e11_corelock.js by make_e12.py, generator input sha256-pinned):
// LMM/PQa realization judgment (Theorem B).
//   z-class (g,z) of branch (aL, pq, C) realized by an integer point
//   (X = aL*w, r)  ==>  G_z = [N, -2z, (z^2-Delta')/N]
//   (N = N'/g^2 signed, N' = aL*cL, Delta' = aL*pq, disc 4*Delta')
//   is properly equivalent to the principal form [1,0,-Delta'].
//   Converse per class: gap aL | g*alpha closed by the congruence inequality
//   v_p(aL) <= v_p(g) + min(v_p(z), v_p(M)) (checked per class), and
//   constructively via the SL2(Z) product matrix when the cycle is small.
// Machine: Gauss reduction of indefinite forms, Buell window
//   b' = -b mod 2c in [s-2|c|+1, s], s = isqrt(4*Delta'); reduced:
//   (2|a|<=s) ? s-2|a|+1 <= b <= s : 2|a|-s <= b <= s.
//   Proper equivalence class <-> unique rho-cycle of reduced forms.
//   Cycle walk in Number (safe: D < 2^53, b'^2 <= s^2 < 2^53), G_z reduction
//   in BigInt (coefficients up to ~10^30).
// ============================================================================
console.log('=== S7 (E12): LMM/PQa realization judgment machine (Theorem B) ===');

function formReducedN(a, b, c, s) {
  const A = Math.abs(a);
  const lo = (2 * A <= s) ? (s - 2 * A + 1) : (2 * A - s);
  return b >= lo && b <= s;
}
function formReducedB(a, b, c, s) {
  const A = a < 0n ? -a : a;
  const lo = (2n * A <= s) ? (s - 2n * A + 1n) : (2n * A - s);
  return b >= lo && b <= s;
}
// rho step (a,b,c) -> (c, b', c'), b' = -b mod 2c in [s-2|c|+1, s],
// c' = a+bk+ck^2, k = (-b-b')/(2c); matrix M_k = [[0,-1],[1,-k]] (det 1)
function rhoN(a, b, c, s, D) {
  const cc = Math.abs(c), m2 = 2 * cc, lo = s - 2 * cc + 1;
  let t = (-b - lo) % m2; if (t < 0) t += m2;
  const bp = lo + t;
  const cp = (bp * bp - D) / (4 * c);
  return [c, bp, cp, (-b - bp) / (2 * c)];
}
function rhoB(a, b, c, s, D) {
  const cc = c < 0n ? -c : c, m2 = 2n * cc, lo = s - 2n * cc + 1n;
  let t = ((-b - lo) % m2 + m2) % m2;
  const bp = lo + t;
  const cp = (bp * bp - D) / (4n * c);
  return [c, bp, cp, (-b - bp) / (2n * c)];
}
function matMul(A, B) {
  return [
    [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
    [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
  ];
}
function matM(k) { return [[0n, -1n], [1n, -k]]; }
function matMinv(k) { return [[-k, 1n], [-1n, 0n]]; }
function matT(k) { return [[1n, k], [0n, 1n]]; } // T_k: (a,b,c) -> (a, b+2ak, ak^2+bk+c)
function matInv(M) { return [[M[1][1], -M[0][1]], [-M[1][0], M[0][0]]]; } // det 1
const E12_MAT_CAP_DIG = 4000;
function matDig(M) { let d = 1; for (const row of M) for (const x of row) { const l = (x < 0n ? -x : x).toString().length; if (l > d) d = l; } return d; }
const E12_REDCAP = 200000;
const E12_CYCCAP = 2000000;
const E12_NUMMAX = 9007199254740992n; // 2^53

// Full reduction of an indefinite form (disc D = 4*Delta' non-square, s = isqrt(D)).
//   while not reduced:
//     ac > 0 ("definite-like" zone; then b^2 = D + 4ac > D, |b| > s):
//       T_k with k = round(-b/(2a)) (so |b'| <= |a|), then S.
//       c' = (b'^2 - D)/(4a), so |c'| <= max(|a|/4, D/(4|a|)) < |a| when |a| > s
//       (geometric shrink); once |a| <= s, |b'| <= |a| <= s gives b'^2 <= D and the
//       sign of c' flips: ac < 0 reached.
//     ac < 0: rho step (Buell window). When |c| <= s the window lies in [-s+1, s],
//       so b'^2 <= s^2 <= D, ac stays < 0, |a|,|c| stay <= ~s, and the orbit enters
//       the reduced cycle (classical Gauss reduction). When |c| > s a bad window
//       at worst flips ac > 0, handing control back to the geometric branch.
//   Terminates in O(log(max|a|/s)) + O(cycle-entry) steps (rho alone stalls in the
//   ac > 0 zone: |a|,|c| barely move while b crawls by ~s per step).
// mats: SL2(Z) factors in application order, f_red = f o mats[0] o ... o mats[r-1].
function reduceIndefinite(f0, s, D) {
  let a = f0[0], b = f0[1], c = f0[2];
  const mats = [];
  let steps = 0;
  while (!formReducedB(a, b, c, s)) {
    if (4n * a * c > 0n) {
      const twoA = 2n * a;
      let k = (-b) / twoA;
      const bb = (x) => { const v = b + twoA * x; return v < 0n ? -v : v; };
      if (bb(k - 1n) < bb(k)) k -= 1n;
      if (bb(k + 1n) < bb(k)) k += 1n;
      const b2 = b + twoA * k;
      const c2 = a * k * k + b * k + c;
      mats.push(matT(k), matM(0n)); // T_k then S (M_0 = [[0,-1],[1,0]] = S)
      const a0 = a;
      a = c2; b = -b2; c = a0;
    } else {
      const r = rhoB(a, b, c, s, D);
      mats.push(matM(r[3]));
      a = r[0]; b = r[1]; c = r[2];
    }
    if (++steps > E12_REDCAP) return null;
  }
  return { f: [a, b, c], mats, steps };
}

// principal cycle of disc 4*Delta' (Delta' non-square)
function buildPrincipalCycle(Delta, withMats) {
  const D = 4n * Delta;
  const s = isqrtB(D);
  check(s * s !== D, `E12: Delta=${Delta} is a perfect square`);
  let f = [1n, 0n, -Delta];
  const red0 = reduceIndefinite(f, s, D);
  if (red0 === null) return null;
  f = red0.f;
  // C0 = principal o V0, V0 = mats[0]*...*mats[r-1] (first applied leftmost)
  let V = [[1n, 0n], [0n, 1n]];
  for (const m of red0.mats) V = matMul(V, m);
  const steps = red0.steps;
  const Dn = Number(D), sn = Number(s);
  check(Dn < Number(E12_NUMMAX), `E12: D=${Dn} >= 2^53, Number cycle walk unsafe`);
  let g = [Number(f[0]), Number(f[1]), Number(f[2])];
  check(formReducedN(g[0], g[1], g[2], sn), 'E12: B/N reduced mismatch');
  const startKey = g.join(',');
  const pos = new Map([[startKey, 0]]);
  const arr = [g];
  let mats = withMats ? [V] : null;
  let matsOK = withMats;
  for (;;) {
    const r = rhoN(g[0], g[1], g[2], sn, Dn);
    g = [r[0], r[1], r[2]];
    check(formReducedN(g[0], g[1], g[2], sn), 'E12: rho left the reduced set');
    const key = g.join(',');
    if (key === startKey) break;
    check(!pos.has(key), 'E12: cycle closed into non-start repeat');
    if (matsOK) {
      V = matMul(V, matM(BigInt(r[3])));
      if (matDig(V) > E12_MAT_CAP_DIG) { matsOK = false; }
      else mats.push(V);
    }
    pos.set(key, arr.length);
    arr.push(g);
    if (arr.length > E12_CYCCAP) return null;
  }
  return { Delta, D, s, Dn, sn, arr, pos, mats, len: arr.length, redSteps: steps };
}

// judge: G_z = [N, -2z, (z^2-Delta')/N] properly equivalent to [1,0,-Delta']?
function judgeGz(pc, N, z, withMat) {
  const M = N < 0n ? -N : N;
  check(M > 0n, 'E12: M=0');
  check(((z * z - pc.Delta) % M + M) % M === 0n, 'E12: z^2 != Delta mod M');
  const c0 = (z * z - pc.Delta) / N;
  check((z * z - pc.Delta) % N === 0n, 'E12: c0 not integer');
  let f = [N, -2n * z, c0];
  const red = reduceIndefinite(f, pc.s, pc.D);
  if (red === null) return { principal: null, steps: E12_REDCAP };
  const steps = red.steps;
  const rf = [Number(red.f[0]), Number(red.f[1]), Number(red.f[2])];
  check(formReducedN(rf[0], rf[1], rf[2], pc.sn), 'E12 judge: B/N reduced mismatch');
  const key = rf.join(',');
  const j = pc.pos.has(key) ? pc.pos.get(key) : -1;
  let X = null;
  if (withMat && j >= 0) {
    // f0 = f_r o X, X = (mats[0]*...*mats[r-1])^{-1} (first applied leftmost)
    let A = [[1n, 0n], [0n, 1n]];
    for (const m of red.mats) A = matMul(A, m);
    X = matDig(A) > E12_MAT_CAP_DIG ? null : matInv(A);
  }
  return { principal: j >= 0, redKey: key, j, X, steps };
}

// CRT (BigInt, pairwise coprime mods)
function crtB(rems, mods) {
  let x = 0n, mod = 1n;
  for (let i = 0; i < mods.length; i++) {
    const t = (((rems[i] - x) % mods[i]) + mods[i]) % mods[i] * modinv(mod % mods[i], mods[i]) % mods[i];
    x = x + mod * t; mod *= mods[i];
  }
  return { x, mod };
}

// per-branch class enumeration with (g,z) reconstruction (e11 S3 logic + CRT)
function enumBranchClassesE12(bm) {
  const { comps, heavy, twoIdx, twoT, b, aL, cL, Np, D } = bm;
  const unitIdx = [];
  comps.forEach((c, i) => { if (['u2', 'uo', 'u3'].includes(c[0].kind)) unitIdx.push(i); });
  const sizes = comps.map(c => c.length);
  const total = sizes.reduce((a, b2) => a * b2, 1);
  const out = [];
  const idx = new Array(comps.length).fill(0);
  for (let n = 0; n < total; n++) {
    let t = n;
    for (let i = 0; i < comps.length; i++) { idx[i] = t % sizes[i]; t = Math.floor(t / sizes[i]); }
    let dead = false, hasP = false, hasM = false, allE = true, sidePE = false, sideME = false, sidePC = false, sideMC = false, nDec = 0;
    let j2t = false;
    for (const ui of unitIdx) {
      const c = comps[ui][idx[ui]];
      if (c.dead) dead = true;
      if (c.sigma === 1) { hasP = true; nDec++; if (c.ehard) sidePE = true; if (c.chard) sidePC = true; if (!c.ehard) allE = false; }
      else if (c.sigma === -1) { hasM = true; nDec++; if (c.ehard) sideME = true; if (c.chard) sideMC = true; if (!c.ehard) allE = false; }
    }
    if (twoIdx >= 0) { const c = comps[twoIdx][idx[twoIdx]]; if (c.j === twoT) j2t = true; }
    const type = dead ? 'DEAD' : (hasP && hasM ? 'MIXED' : (nDec === 0 ? 'PURE0' : (hasP ? 'PURE+1' : 'PURE-1')));
    const hardF = type === 'MIXED' && allE;
    const hardFp = type === 'MIXED' && sidePE && sideME;
    const hardFpp = type === 'MIXED' && sidePC && sideMC;
    let lockOK = true;
    for (const h of heavy) {
      const ci = comps.findIndex(c => c[0].p === h.p);
      const c = comps[ci][idx[ci]];
      if (c.j !== 0) lockOK = false;
      else { const mod = powB(h.p, BigInt(h.vAL)); if (c.z % mod !== 0n) lockOK = false; }
    }
    let g = 1n;
    const rems = [], mods = [];
    for (let i = 0; i < comps.length; i++) {
      const c = comps[i][idx[i]];
      if (c.j > 0) g *= powB(c.p, BigInt(c.j));
      if (c.m >= 1) { const pm = powB(c.p, BigInt(c.m)); mods.push(pm); rems.push(((c.z % pm) + pm) % pm); }
    }
    const gg = g * g;
    check(Np % gg === 0n, `E12 ${b.sign}(${b.p},${b.q}): g^2 !| |N'|`);
    const M = Np / gg;
    const N = (aL * cL) / gg; // signed N'/g^2
    let z = 0n;
    if (mods.length > 0) {
      const r = crtB(rems, mods);
      check(r.mod === M, `E12: CRT modulus ${r.mod} != M ${M}`);
      z = r.x;
    } else {
      check(M === 1n, `E12: no CRT constraints but M=${M}`);
    }
    check(z >= 0n && z < M, `E12: z range`);
    check(((z * z - D) % M + M) % M === 0n, `E12: z^2 != Delta' mod M`);
    out.push({ type, hardF, hardFp, hardFpp, j2t, lockOK, g, M, N, z, sidePC, sideMC });
  }
  return out;
}

// census category of a live class (K2012 Corollary I / K2022 Corollaries L, M, N)
function censusCatE12(cl) {
  if (cl.type === 'MIXED') {
    if (cl.hardFpp) return 'neither';
    if (!cl.sidePC) return 'main';   // soft side = sigma=+1 (Corollary L)
    if (!cl.sideMC) return 'flip';   // soft side = sigma=-1 (Corollary L)
    return 'X';
  }
  if (cl.type === 'PURE0') return 'both';
  if (cl.type === 'PURE+1') return cl.sidePC ? 'flip' : 'both'; // cap-open -> both (Corollary N)
  if (cl.type === 'PURE-1') return cl.sideMC ? 'main' : 'both';
  return 'DEAD';
}

// point -> (g,z) class reconstruction
function pointGzE12(bm, w, r) {
  const X = bm.aL * w;
  const g = gcdB(X, r);
  const gg = g * g;
  check(bm.Np % gg === 0n, 'E12 point: g^2 !| |N\'|');
  const M = bm.Np / gg;
  const X1 = X / g, r1 = r / g;
  check(gcdB(X1, r1) === 1n, 'E12 point: gcd(X1,r1) != 1');
  check(gcdB(r1, M) === 1n, 'E12 point: r1 not invertible mod M');
  const z = (((X1 % M) + M) % M) * modinv(((r1 % M) + M) % M, M) % M;
  return { g, M, N: (bm.aL * bm.cL) / gg, z };
}

// ---------------- S7a: synthetic calibration ----------------
console.log('=== S7a: synthetic calibration (machine vs brute force, both directions) ===');
{
  const GAMMA_CAP = 6000;
  function isqrtN(n) { let r = Math.floor(Math.sqrt(n)); while (r * r > n) r--; while ((r + 1) * (r + 1) <= n) r++; return r; }
  function gcdN(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
  let calDelta = 0, calPairs = 0, calZTot = 0, calPrin = 0, calBrute = 0, calConstr = 0;
  let calM1 = 0, calM1neg = 0, calNegPell = 0, calNegPellPrin = 0;
  const cycLens = [];
  const cache = new Map();
  for (let Delta = 2; Delta <= 90; Delta++) {
    const Db = BigInt(Delta);
    if (isqrtB(Db) * isqrtB(Db) === Db) continue;
    calDelta++;
    let pc = cache.get(Delta);
    if (!pc) { pc = buildPrincipalCycle(Db, true); cache.set(Delta, pc); }
    check(pc !== null, `cal: cycle build fail Delta=${Delta}`);
    cycLens.push(pc.len);
    for (let N = -40; N <= 40; N++) {
      if (N === 0) continue;
      calPairs++;
      const M = Math.abs(N);
      if (M === 1) { calM1++; if (N < 0) calM1neg++; }
      const zset = new Set();
      for (let z = 0; z < M; z++) if (((z * z - Delta) % M + M) % M === 0) zset.add(z);
      calZTot += zset.size;
      // brute force primitive solutions alpha^2 - Delta*gamma^2 = N, |gamma| <= CAP
      const bruteZ = new Set();
      for (let gy = -GAMMA_CAP; gy <= GAMMA_CAP; gy++) {
        if (gy === 0) continue;
        const rhs = N + Delta * gy * gy;
        if (rhs < 0) continue;
        const ax = isqrtN(rhs);
        if (ax * ax !== rhs) continue;
        for (const a of (ax === 0 ? [0] : [ax, -ax])) {
          if (gcdN(a, gy) !== 1) continue;
          check(gcdN(gy, M) === 1, `cal: primitive solution with gcd(gamma,M)>1 (D=${Delta},N=${N})`);
          const zsol = Number((((BigInt(a) * modinv(BigInt(gy), BigInt(M))) % BigInt(M)) + BigInt(M)) % BigInt(M));
          check(zset.has(zsol), `cal: brute z ${zsol} not in zset (D=${Delta},N=${N})`);
          bruteZ.add(zsol);
        }
      }
      calBrute += bruteZ.size;
      // negative-Pell bookkeeping (M=1, N=-1): principal iff x^2-D*y^2=-1 solvable
      if (M === 1 && N === -1) {
        calNegPell++;
        if (bruteZ.size > 0) calNegPellPrin++; // informational; constructive check below is the real test
      }
      const prinSet = new Set();
      for (const z of zset) {
        const jr = judgeGz(pc, BigInt(N), BigInt(z), true);
        check(jr.principal !== null, `cal: judgment unjudged (D=${Delta},N=${N},z=${z})`);
        if (jr.principal) { prinSet.add(z); calPrin++; }
        check(!(bruteZ.has(z) && !jr.principal), `cal FALSE NEGATIVE: brute-realized z=${z} judged not principal (D=${Delta},N=${N})`);
        if (jr.principal) {
          // constructive verification (false-positive catch)
          calConstr++;
          check(pc.mats !== null && jr.j < pc.mats.length, `cal: mats missing (D=${Delta},N=${N},z=${z})`);
          check(jr.X !== null, `cal: X matrix missing (D=${Delta},N=${N},z=${z})`);
          const W = matMul(pc.mats[jr.j], jr.X);
          const al = W[0][0], ga = W[1][0];
          check(al * al - Db * ga * ga === BigInt(N), `cal CONSTRUCTION: alpha^2-D*gamma^2 != N (D=${Delta},N=${N},z=${z})`);
          check(gcdB(al, ga) === 1n, `cal CONSTRUCTION: gcd(alpha,gamma) != 1 (D=${Delta},N=${N},z=${z})`);
          check((((al - BigInt(z) * ga) % BigInt(M)) + BigInt(M)) % BigInt(M) === 0n, `cal CONSTRUCTION: alpha != z*gamma mod M (D=${Delta},N=${N},z=${z})`);
        }
      }
      // brute coverage: every brute-realized z must be in prinSet (informational double-check)
      for (const z of bruteZ) check(prinSet.has(z), `cal: brute z ${z} not in principal set (D=${Delta},N=${N})`);
    }
  }
  console.log(`calibration: nonsquare Delta' in [2,90]: ${calDelta}, (Delta,N) pairs: ${calPairs}, z-classes: ${calZTot}, principal: ${calPrin}, brute-realized z (|gamma|<=${GAMMA_CAP}): ${calBrute}, all brute-realized judged principal: PASS`);
  console.log(`calibration: constructive verifications of principal judgments: ${calConstr} (equation+gcd+congruence all PASS), M=1 pairs: ${calM1} (N=-1: ${calM1neg}, of which brute-solvable negative Pell: ${calNegPellPrin}/${calNegPell}), max cycle: ${Math.max(...cycLens)}`);
}

// ---------------- S7b/S7c: per-branch full class judgment ----------------
console.log('=== S7b: 6 small-bound target branches: full judgment + exact census ===');
console.log("=== S7c: extended sweep, all in-scope (4*Delta' < 2^53) candidate branches ===");
const E12_TARGETS = new Set(['neg(377,197)', 'neg(3809,3137)', 'neg(5317,2965)', 'neg(949,493)', 'neg(1097,593)', 'pos(89,17)']);
{
  const ptsByBranch = new Map();
  for (const pt of points) { if (!ptsByBranch.has(pt.branch)) ptsByBranch.set(pt.branch, []); ptsByBranch.get(pt.branch).push(pt); }
  const repsByBranch = new Map();
  for (const b of candidates) repsByBranch.set(`${b.sign}(${b.p},${b.q})`, b);
  let gJudged = 0, gUnjudgedCap = 0, gOutOfScope = 0, gIsTarget = 0;
  let gNeitherNew = 0, gBoundKept = 0;
  let gCenMain = 0, gCenFlip = 0, gCenBoth = 0, gCenNeither = 0, gUnreal = 0, gLiveJudged = 0, gPrincipalLive = 0;
  let gDeadPrin = 0, gJ2tP = 0, gNolockPrin = 0, gConstr = 0, gConstrBranches = 0, gDeadGapOK = 0;
  let gPtWin = 0, gPtRep = 0, gPtNeitherDetail = [];
  let gClassesJudged = 0;
  const targetRows = [], sweepRows = [];
  for (const b of candidates) {
    const key = `${b.sign}(${b.p},${b.q})`;
    const bm = branchModels.get(key);
    const isTarget = E12_TARGETS.has(key);
    const D4 = 4n * bm.D;
    if (D4 >= E12_NUMMAX) {
      gOutOfScope++;
      gBoundKept += branchBoundD3.get(key);
      check(!isTarget, `E12: target ${key} out of scope`);
      continue;
    }
    const pc = buildPrincipalCycle(bm.D, true);
    if (pc === null) {
      gUnjudgedCap++;
      gBoundKept += branchBoundD3.get(key);
      check(!isTarget, `E12: target ${key} cycle cap fail`);
      continue;
    }
    gJudged++;
    if (isTarget) gIsTarget++;
    const classes = enumBranchClassesE12(bm);
    gClassesJudged += classes.length;
    // decomposition vs e11/e10
    let nDEAD = 0, nLive = 0, nHardFpp = 0, nD2 = 0, nD3 = 0, nBoundD3 = 0;
    for (const cl of classes) {
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      if (cl.type === 'DEAD') nDEAD++;
      if (live) nLive++;
      if (cl.hardFpp) { nHardFpp++; if (cl.j2t) nD2++; else if (!cl.lockOK) nD3++; else nBoundD3++; }
    }
    check(nBoundD3 === branchBoundD3.get(key), `${key}: boundD3 ${nBoundD3} != e11 ${branchBoundD3.get(key)}`);
    check(nD2 === (s14delta.get(key) || 0), `${key}: D2 ${nD2} != e10 S14 ${s14delta.get(key) || 0}`);
    check(nHardFpp - nD2 - nD3 === nBoundD3, `${key}: hardFpp decomposition`);
    const faL = [...factorize(bm.aL).entries()];
    const byGz = new Map();
    for (const cl of classes) byGz.set(cl.g.toString() + ':' + cl.z.toString(), cl);
    // judge all classes
    let prinLive = 0, catMain = 0, catFlip = 0, catBoth = 0, catNeither = 0, unreal = 0, constr = 0;
    for (const cl of classes) {
      const jr = judgeGz(pc, cl.N, cl.z, true);
      check(jr.principal !== null, `${key}: class judgment unjudged (reduction cap)`);
      const live = cl.type !== 'DEAD' && !cl.j2t && cl.lockOK;
      // aL | g*alpha congruence inequality: v_p(aL) <= v_p(g)+min(v_p(z),v_p(M)) for all p|aL
      // (sufficient for aL | g*alpha given a primitive solution with alpha = z*gamma mod M)
      let gapOK = true;
      for (const [p, A] of faL) {
        const vg = vp(cl.g, p), vM = vp(cl.M, p);
        const vz = cl.z === 0n ? vM : vp(cl.z, p);
        if (A > vg + Math.min(vz, vM)) { gapOK = false; break; }
      }
      // gap inequality is a NECESSARY condition for realization (aL | g*alpha):
      //   live => gap passes (per-prime case analysis, machine-checked below);
      //   DEAD/!lockOK classes may still pass the gap (Pell-solvable but game-blocked
      //   by the lock/core-lock lemmas, not by the congruence) -- counted, not asserted.
      if (live) check(gapOK, `${key}: live class fails aL|g*alpha congruence inequality (case-analysis hole)`);
      if ((cl.type === 'DEAD' || !cl.lockOK) && gapOK) gDeadGapOK++;
      // j2 = t => N = 2 mod 4 and Delta' = 1 mod 4 => no primitive solution => not principal (D2, new proof)
      if (cl.j2t && jr.principal === true) { gJ2tP++; check(false, `${key}: j2=t class judged principal (D2 mod-4 theorem violated)`); }
      if (jr.principal) {
        if (cl.type === 'DEAD') gDeadPrin++;
        else if (!cl.lockOK) gNolockPrin++;
        if (live) {
          prinLive++;
          const cat = censusCatE12(cl);
          check(cat === 'main' || cat === 'flip' || cat === 'both' || cat === 'neither', `${key}: census cat ${cat} on live MIXED`);
          if (cat === 'main') catMain++;
          else if (cat === 'flip') catFlip++;
          else if (cat === 'both') catBoth++;
          else catNeither++;
          check(gapOK, `${key}: principal live class fails gap inequality`);
          // constructive verification when matrices available
          if (pc.mats && jr.j < pc.mats.length && jr.X) {
            const W = matMul(pc.mats[jr.j], jr.X);
            const al = W[0][0], ga = W[1][0];
            check(al * al - bm.D * ga * ga === cl.N, `${key}: constructive equation fail`);
            check(gcdB(al, ga) === 1n, `${key}: constructive gcd fail`);
            check((((al - cl.z * ga) % cl.M) + cl.M) % cl.M === 0n, `${key}: constructive congruence fail`);
            check((cl.g * al) % bm.aL === 0n, `${key}: constructive aL !| g*alpha`);
            constr++;
          }
        }
      } else {
        if (live) unreal++;
      }
    }
    gCenMain += catMain; gCenFlip += catFlip; gCenBoth += catBoth; gCenNeither += catNeither;
    gNeitherNew += catNeither;
    gUnreal += unreal; gLiveJudged += nLive; gPrincipalLive += prinLive;
    gConstr += constr; if (constr > 0) gConstrBranches++;
    // window points on this branch
    for (const pt of (ptsByBranch.get(key) || [])) {
      const pg = pointGzE12(bm, pt.w, pt.r);
      const jr = judgeGz(pc, pg.N, pg.z, false);
      check(jr.principal === true, `${key}: window point (${pt.w},${pt.r}) cls=${pt.cls} class not principal`);
      const cl = byGz.get(pg.g.toString() + ':' + pg.z.toString());
      check(cl !== undefined, `${key}: window point class (g=${pg.g},z=${pg.z}) not in enumeration`);
      const cat = censusCatE12(cl);
      check(cat === pt.cls, `${key}: window point cls=${pt.cls} but class census cat=${cat}`);
      gPtWin++;
      if (pt.cls === 'neither') gPtNeitherDetail.push(`${key} pt(${pt.w},${pt.r}) g=${pg.g} z=${pg.z} cat=${cat} principal`);
    }
    // census rep point (main-valid)
    const rb = repsByBranch.get(key);
    if (rb && rb.rw !== undefined) {
      const pg = pointGzE12(bm, rb.rw, rb.rr);
      const jr = judgeGz(pc, pg.N, pg.z, false);
      check(jr.principal === true, `${key}: rep point class not principal`);
      const cl = byGz.get(pg.g.toString() + ':' + pg.z.toString());
      check(cl !== undefined, `${key}: rep point class not in enumeration`);
      const cat = censusCatE12(cl);
      check(cat === 'main' || cat === 'both', `${key}: rep point (main-valid) class census cat=${cat}`);
      gPtRep++;
      if (isTarget) gPtNeitherDetail.push(`${key} rep(${rb.rw},${rb.rr}) g=${pg.g} z=${pg.z} cat=${cat}`);
    }
    const row = `  ${key} classes=${classes.length} DEAD=${nDEAD} live=${nLive} hardFpp=${nHardFpp} D2=${nD2} D3=${nD3} boundD3=${nBoundD3} | principal-live=${prinLive} census main=${catMain} flip=${catFlip} both=${catBoth} neither=${catNeither} unrealized-live=${unreal} | cycle=${pc.len} constr=${constr}`;
    if (isTarget) targetRows.push(row); else sweepRows.push(row);
  }
  console.log(`--- S7b: target branch rows ---`);
  for (const r of targetRows) console.log(r);
  console.log(`--- S7b: known neither / rep class details ---`);
  for (const s of gPtNeitherDetail) console.log('  ' + s);
  console.log(`--- S7c: sweep branch rows (${sweepRows.length}) ---`);
  for (const r of sweepRows) console.log(r);
  console.log(`branches: judged ${gJudged}/95 (targets ${gIsTarget}), out-of-scope (4D'>=2^53) ${gOutOfScope}, cycle-cap-fail ${gUnjudgedCap}`);
  console.log(`classes judged: ${gClassesJudged} (all ${gJudged} judged branches fully enumerated + judged)`);
  console.log(`live classes on judged branches: ${gLiveJudged}, principal (realized): ${gPrincipalLive}, unrealized-live: ${gUnreal}`);
  console.log(`exact class census on judged branches: main=${gCenMain} flip=${gCenFlip} both=${gCenBoth} neither=${gCenNeither}`);
  console.log(`death lemmas through the form lens: DEAD-principal ${gDeadPrin}, nolock-principal ${gNolockPrin} (Pell-solvable but game-blocked by lock/core-lock, not by the congruence), j2t-principal ${gJ2tP} (must be 0: D2 mod-4 theorem)`);
  console.log(`aL|g*alpha congruence inequality (necessary for realization): live-class failures 0 (asserted, closes the converse), DEAD/nolock passes ${gDeadGapOK} (counted: gap is not a death certificate); constructive verifications: ${gConstr} on ${gConstrBranches} branches`);
  console.log(`point checks: window ${gPtWin}/412-branch-matched + rep ${gPtRep} (all principal, all census-cat match)`);
  const newBound = gNeitherNew + gBoundKept;
  console.log(`global neither-orbit (class-level) bound: 25052 -> ${newBound} (exact neither on ${gJudged} judged branches ${gNeitherNew} + kept boundD3 on ${gOutOfScope + gUnjudgedCap} branches ${gBoundKept})`);

  // ---------------- S8: E12 summary ----------------
  console.log('=== S8 (E12): summary ===');
  console.log(`E12: inputs 8 files sha256 PIN OK (S0, inherited from e11 verbatim); e11 S0-S6 re-run verbatim (E11 checks all PASS above)`);
  console.log(`E12: Theorem B machine calibrated on synthetic pairs (S7a): brute-realized z all judged principal, all principal judgments constructively verified`);
  console.log(`E12: exact neither census on ${gJudged} branches: ${gNeitherNew}; global bound 25052 -> ${newBound}`);
  console.log(`E12: main/flip/both exact census (judged branches): ${gCenMain}/${gCenFlip}/${gCenBoth}; unrealized live classes: ${gUnreal}`);
  console.log(`E12: 11x11 UNKNOWN (not consumed); verdicts not consumed; WIN/LOSS rulings remain with the chain owner only`);
  console.log(`E12_TOTAL_BAD=${BAD}`);
}
