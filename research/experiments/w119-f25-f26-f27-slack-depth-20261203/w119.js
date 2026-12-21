// w119.js — Theorems D25 / D26 / D27: death structure of realized patterns at f=25, 26, 27
// (continuing the accessible f-series at k <= 57 after w102-w117; the parallel w118 run
// proved Theorem B_f, the universal cylinder-blocking rule — this engine's slack branch
// independently implements case (4) of Theorem B_f: odd p, j_p >= 1: sigma = eps_p and
// e <= min(a, max(j_p, 1+v_p(f)))).
//
// NEW IN w119 — SLACK DEPTH (the main discovery of this run): the depth-2 hardcoded
// slack branch (strictlyBlocked: e <= max(j,2); pattern term: j_p=1 and v_p(m)=2;
// killer source: j=1 and e=2) FAILED at f=27: LDC missed 90 deaths at k=27,28,29
// (all with 27 in sD(k)) and B_27 showed 1,060 violations, because v_3(27)+1 = 4 > 2:
// the m=27 cylinder (e=3) with sigma=eps_3 is a valid slack source at j_3=2.
// Generalization (case (4) of Theorem B_f / Lemma FIL, K1616 — rediscovered here
// bottom-up from the violations): slack efficacy of a source cylinder with v_p(m)=e
// requires j_p < e <= v_p(f)+1 (=: lambda_p). Engine changes (3 sites):
//   strictlyBlocked slack branch: e <= min(aOf(p), max(j, v_p(f)+1));
//   twSA/twSB pattern term: keep j_p < e <= v_p(f)+1 (was: j_p=1, v_p(m)=2);
//   killer source: j >= 1 and e > j and e <= v_p(f)+1 (was: j=1, e=2).
// f <= 24 has lambda_p = 2 for every slack prime, so the old behavior is exactly
// reproduced (regression-verified: d8-d24 all match published values, 0 violations).
// f=25 is the first f with a depth-3 slack allowance (lambda_5 = v_5(25)+1 = 3) but
// no m=125 cylinder exists at k <= 57 (125 > k), so depth 2 suffices in range;
// f=27 is the first f where depth > 2 BITES: lambda_3 = 4, m=27/54/108 cylinders
// (v_3(m)=3) kill 264 patterns the depth-2 theory misses (all at k = 0,1,2 mod 27,
// i.e. 27 in sD(k) — the miss window k = 0,1,2 mod p^(d+1) of a depth-d theory,
// the slack analogue of the w116 block observation).
//
// Historical header of w117 (kept for context):
// (continuing the accessible f-series at k <= 57 after w102-w116). Generalized engine with
// calibration modes d8/d10/d11/d13 (independent reimplementation of w108/w110/w114) and
// regression modes d14-d17 (w115 published values).
//
// NEW IN w116 — BLOCK DEPTH (the main discovery of this run): a block prime p of f
// ((p-1) | f) satisfies image_f(p^e) = {1} not only at e=1 but for ALL e <= D_p, where
// D_p = v_p(f/(p-1)) + 1 (exponent of (Z/p^e)* is (p-1)p^(e-1); x^f ≡ 1 for all units
// iff (p-1)p^(e-1) | f). f=18 is the first f with D_p > 1: D_3 = v_3(9)+1 = 3
// (x^18 ≡ 1 (mod 27) for all units — A3/A9/A27 all off); f=20 has D_5 = v_5(5)+1 = 2
// (A5/A25 off). All f <= 17 had D_p = 1 for every block prime, so the depth-1 block
// theory of w102-w115 was exact there (regression-verified: d16/d11 unchanged).
// The depth-1 engine MISSED 219 deaths at f=18 (all at k ≡ 0,1,2 (mod 9), i.e. 9 ∈ sD(k))
// and 55 at f=20 (all at k ≡ 0,1,2 (mod 25), i.e. 25 ∈ sD(k)) — quantified with the
// depth1-forced copy w116depth1.js (not published). Engine changes: blockDepthOf();
// strictlyBlocked block branch (pinned: σ=ε_p ∧ e<=max(j_p,D_p); unpinned: σ=+1 ∧ e<=D_p);
// twB pattern terms extended to A_p/A_{p^2}/.../A_{p^D_p} off; killer src.blocks
// condition likewise. After the fix: all violations 0 (both modes, k=4..57).
//
// Pre-theory per K1587 (general-f prime classification), machine-derived (NOT the
// w116 §8 memo, which has ONE error for f=21 — see below):
//   f=21 = 3·7 (odd): NO flag, blocks {} ((p-1)|21 has no odd prime solution),
//            conflicts {3,7,43} (p-1 = 2*gcd(21,p-1) -> p-1 in {2,6,14,42} ->
//            p in {3,7,15,43}) — **w116 §8 memo listed {3,43}, missing 7** (7 is
//            simultaneously a CONFLICT (image_21(7) = {1,6} = {±1}) and a SLACK
//            prime — the SECOND dual-role prime after 3 at f=15; f=21 is the
//            first f with TWO dual-role primes). Slack {3,7} both depth 2
//            (v_3(21)+1 = v_7(21)+1 = 2) — f=15-type two odd slacks.
//            43-collision at k=43 only (6th instance of w113 law 2).
//            B-type POSSIBLE (f odd) via 3-slack (9|k, eps3=-1) and 7-slack
//            (49|k, eps7=-1) — w113 B-law p^2|k. Naive FPs predicted at 9|d and
//            49|d coordinates (phi(9)=6 ∤ 21, phi(49)=42, gcd(21,42)=21 -> 2 classes).
//   f=22 = 2·11 (even): flag22 (4|d pins), blocks {3,23} ((p-1)|22 -> p in {3,23};
//            both depth 1), conflicts {5} only (p-1 = 2*gcd(22,p-1) -> p-1 = 4 or
//            44 -> p in {5}; 45 composite), slack {11} depth 2 UNREALIZABLE
//            (121 > 2k at k <= 57 -> no slack cylinder, no naive FP), 2-slack
//            depth v2(22)+2 = 3. B-type impossible non-flag (eps2 = -1 -> flag).
//   f=23 (prime, odd): NO flag, blocks {}, conflicts {3,47} (p-1 = 2*gcd(23,p-1) ->
//            p-1 in {2,46} -> p in {3,47}) — the f=11 pattern (conflicts {3,23}):
//            47-collision predicted at k=47 only (7th instance of w113 law 2);
//            3-collision excluded by law 1. Slack {23} depth 2 unrealizable
//            (529 > 2k at k <= 57), B-type needs 23^2 | k -> none.
//            Law prediction: dead_23 = 47-collision deaths at k=47 only.
//   f=24 = 2³·3 (even): flag24 (4|d pins), blocks {3,5,7,13} ((p-1)|24 ->
//            p in {3,5,7,13}), **D_3 = v_3(12)+1 = 2 — deep block (A3/A9 off),
//            the second f with D_p > 1 after f=18** (D_5 = D_7 = D_13 = 1),
//            conflicts {17} only (p-1 = 2*gcd(24,p-1) -> p-1 = 16 or 48 ->
//            p in {17}; 49 composite) — 17 is a CONFLICT at f=8 and f=24 but a
//            BLOCK at f=16 ((p-1)|f classification; fires at 17|k, i.e. k in
//            {17,34,51}), no odd slack (3 is a block), 2-slack depth v2(24)+2 = 5.
//
//   f=25 = 5^2 (odd): NO flag, blocks {} ((p-1)|25 has no odd prime solution),
//            conflicts {3,11} (p-1 = 2*gcd(25,p-1) -> p-1 in {2,10} -> p in {3,11}),
//            slack {5} depth 3 (v_5(25)+1) — FIRST depth-3 slack allowance, but
//            m=125 > k so no slack cylinder in range (depth 2 suffices at k <= 57);
//            B-type at 25|k (k=25,50). 11-collision fires at 11|k.
//   f=26 = 2*13 (even): flag26 (4|d pins), blocks {3} depth 1 (lambda_3 = v_3(26)+1 = 1),
//            conflicts {5,53} (p-1 = 2*gcd(26,p-1) -> p-1 in {4,52} -> p in {5,53}),
//            53-collision at k=53 only (8th instance of w113 law 2), slack {13}
//            depth 2 unrealizable (169 > 2k at k <= 57), 2-slack depth v2(26)+2 = 3.
//   f=27 = 3^3 (odd): NO flag, blocks {} (2 does not divide 27), conflicts {3,7,19}
//            (p-1 = 2*gcd(27,p-1) -> p-1 in {2,6,18} -> p in {3,7,19}), slack {3}
//            depth 4 (v_3(27)+1) — 3 is dual-role (conflict AND slack) as at f=15/21;
//            m=27/54/108 cylinders (e=3) exist in range, e=4 would need 81 in sD(k)
//            i.e. k >= 81 (out of range). 7-collision fires at 7|k, 19-collision at
//            k=19,38,57 (k=p,2p,3p firing — 2nd p>3 instance after f=24's 17),
//            B-type at 9|k (f=15/21-type).
//
// Monotonicity (x^g' ∈ image_g whenever g | g'): f=21: dead3 => dead21, dead7 => dead21;
//   f=22: dead2 => dead22, dead11 => dead22; f=24: dead2 => dead4 => dead8 => dead24,
//   dead3 => dead6 => dead24, dead12 => dead24.
// Regressions: realized patterns 6,917 (k=4..57 both sides), B_f pairs 111,418,
//   dead4 (k=4..50) = 4,714 (w106 published value).
//
// Modes:
//   node w119.js d8|d10|d11|d13|d14|d15|d16|d17|d18|d19|d20|d21|d22|d23|d24|d25|d26|d27 <kmin> <kmax>

function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function powmod(b, e, m) { b = ((b % m) + m) % m; let r = 1; while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e >>= 1; } return r; }
function splitD(k) { const s = []; for (let d = 2; d <= k; d++) { for (let t = 1; t * d <= k; t++) { const rem = k - t * d; if (rem >= 0 && rem <= 2) { s.push(d); break; } } } return s; }
function nsDK(k) { const s = []; for (let d = 2; d <= k; d++) if (k % d === 0) s.push(d); return s; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }
function coprimeClasses(M) { const r = []; for (let i = 1; i <= M; i++) if (gcdSmall(i, M) === 1) r.push(i); return r; }
function patternN(k, f, sD, nD, r) {
  const np = [];
  for (const d of sD) if (d >= 3) np.push(powmod(r, f, d) === 1 ? 1 : 0);
  for (const d of nD) if (d >= 3) np.push(powmod(r, f, d) === d - 1 ? 2 : 0);
  return np.join('');
}
function patternG(k, f, sD, nD, r) {
  const gp = [];
  for (const d of sD) gp.push(powmod(r, f, 2 * d) === 1 ? 1 : 0);
  for (const d of nD) gp.push(powmod(r, f, 2 * d) === 2 * d - 1 ? 1 : 0);
  return gp.join('');
}
function vOf(p, m) { let e = 0; while (m % p === 0) { m /= p; e++; } return e; }
function primePowerFactorsNum(n) { const r = []; let m = n; for (let i = 2; i * i <= m; i++) { if (m % i === 0) { let a = 0; while (m % i === 0) { m /= i; a++; } r.push({ p: i, a }); } } if (m > 1) r.push({ p: m, a: 1 }); return r; }

function powImageData(M, f) {
  const ppf = primePowerFactorsNum(M);
  const parts = ppf.map(({ p, a }) => {
    const pa = Math.pow(p, a);
    const set = new Set();
    for (let x = 1; x < pa; x++) if (gcdSmall(x, pa) === 1) { let y = 1; for (let i = 0; i < f; i++) y = (y * x) % pa; set.add(y); }
    return { p, a, pa, set };
  });
  return {
    ppf, parts,
    member(r) { for (const { pa, set } of parts) if (!set.has(((r % pa) + pa) % pa)) return false; return true; },
    part(p) { return parts.find(q => q.p === p); }
  };
}

function onPins(side, k, sD, nD, pat) {
  const pins = [];
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    for (let i = 0; i < sD3.length; i++) if (pat[i] === '1') pins.push({ mod: sD3[i], res: 1 });
    for (let i = 0; i < nD3.length; i++) if (pat[sD3.length + i] === '2') pins.push({ mod: nD3[i], res: -1 });
  } else {
    for (let i = 0; i < sD.length; i++) if (pat[i] === '1') pins.push({ mod: 2 * sD[i], res: 1 });
    for (let i = 0; i < nD.length; i++) if (pat[sD.length + i] === '1') pins.push({ mod: 2 * nD[i], res: -1 });
  }
  return pins;
}

function pinState(M, pins) {
  const pf = primePowerFactorsNum(M);
  const jp = new Map(), eps = new Map();
  for (const { p, a } of pf) {
    let j = 0, e = 0;
    for (const pin of pins) {
      const vp = vOf(p, pin.mod);
      if (vp === 0) continue;
      const sgn = pin.res;
      if (e !== 0) {
        const mn = Math.min(vp, j);
        const mm = Math.pow(p, mn);
        const r1 = (e === 1 ? 1 : (Math.pow(p, j) - 1)) % mm;
        const r2 = (sgn === 1 ? 1 : (Math.pow(p, vp) - 1)) % mm;
        if (r1 !== r2) return null;
      }
      if (e === 0) { e = sgn; j = vp; }
      else if (vp > j) { e = sgn; j = vp; }
    }
    if (p === 2 && j <= 1) e = 1;
    jp.set(p, j);
    eps.set(p, e);
  }
  return { jp, eps };
}

function cylinders(side, k, sD, nD, pat) {
  const cyls = [];
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    for (let i = 0; i < sD3.length; i++) if (pat[i] === '0') cyls.push({ m: sD3[i], sigma: 1 });
    for (let i = 0; i < nD3.length; i++) if (pat[sD3.length + i] === '0') cyls.push({ m: nD3[i], sigma: -1 });
  } else {
    for (let i = 0; i < sD.length; i++) if (pat[i] === '0') cyls.push({ m: 2 * sD[i], sigma: 1 });
    for (let i = 0; i < nD.length; i++) if (pat[sD.length + i] === '0') cyls.push({ m: 2 * nD[i], sigma: -1 });
  }
  return cyls;
}

// ---------------- per-f configuration ----------------
// slack depth of prime p is v_p(f)+1 (all 2 for f <= 24; 3 for f=25's 5; 2 for f=26's 13; 4 for f=27's 3) — case (4) of Theorem B_f (K1616), brute cross-checked below.
const CFG = {
  8:  { f: 8,  even: true,  v2f: 3, depth2: 5, blocks: [3, 5],     conflicts: [17],        slack: [],          partners: [2, 4],   witAllow: [2, 3, 5, 17] },
  10: { f: 10, even: true,  v2f: 1, depth2: 3, blocks: [3, 11],    conflicts: [5],         slack: [5],         partners: [2, 5],   witAllow: [2, 3, 5, 11] },
  11: { f: 11, even: false, v2f: 0, depth2: 0, blocks: [],         conflicts: [3, 23],     slack: [11],        partners: [4],       witAllow: [2, 3, 11, 23] },
  13: { f: 13, even: false, v2f: 0, depth2: 0, blocks: [],         conflicts: [3],         slack: [13],        partners: [4],       witAllow: [2, 3, 13] },
  14: { f: 14, even: true,  v2f: 1, depth2: 3, blocks: [3],        conflicts: [5, 29],     slack: [7],         partners: [2, 7],   witAllow: [2, 3, 5, 7, 29] },
  15: { f: 15, even: false, v2f: 0, depth2: 0, blocks: [],         conflicts: [3, 7, 11, 31], slack: [3, 5],   partners: [3, 5],   witAllow: [2, 3, 5, 7, 11, 31] },
  16: { f: 16, even: true,  v2f: 4, depth2: 6, blocks: [3, 5, 17], conflicts: [],           slack: [],          partners: [2, 4, 8], witAllow: [2, 3, 5, 17] },
  17: { f: 17, even: false, v2f: 0, depth2: 0, blocks: [],        conflicts: [3],          slack: [17],        partners: [],       witAllow: [2, 3, 17] },
  18: { f: 18, even: true,  v2f: 1, depth2: 3, blocks: [3, 7, 19],  conflicts: [5, 13, 37],  slack: [],          partners: [2, 3, 6, 9], witAllow: [2, 3, 5, 7, 13, 19, 37] },
  19: { f: 19, even: false, v2f: 0, depth2: 0, blocks: [],        conflicts: [3],          slack: [19],        partners: [],       witAllow: [2, 3, 19] },
  20: { f: 20, even: true,  v2f: 2, depth2: 4, blocks: [3, 5, 11],  conflicts: [41],         slack: [],          partners: [2, 4, 5, 10], witAllow: [2, 3, 5, 11, 41] },
  21: { f: 21, even: false, v2f: 0, depth2: 0, blocks: [],        conflicts: [3, 7, 43],  slack: [3, 7],      partners: [3, 7],     witAllow: [2, 3, 7, 43] },
  22: { f: 22, even: true,  v2f: 1, depth2: 3, blocks: [3, 23],   conflicts: [5],         slack: [11],       partners: [2, 11],    witAllow: [2, 3, 5, 11, 23] },
  23: { f: 23, even: false, v2f: 0, depth2: 0, blocks: [],        conflicts: [3, 47],     slack: [23],       partners: [],       witAllow: [2, 3, 23, 47] },
  25: { f: 25, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 11], slack: [5], partners: [5], witAllow: [2, 3, 5, 11] },
  26: { f: 26, even: true,  v2f: 1, depth2: 3, blocks: [3], conflicts: [5, 53], slack: [13], partners: [2, 13], witAllow: [2, 3, 5, 13, 53] },
  27: { f: 27, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 19], slack: [3], partners: [3, 9], witAllow: [2, 3, 7, 19] },
  24: { f: 24, even: true,  v2f: 3, depth2: 5, blocks: [3, 5, 7, 13], conflicts: [17],       slack: [],          partners: [2, 3, 4, 6, 8, 12], witAllow: [2, 3, 5, 7, 13, 17] },
};

// flag_f (even f): a pin r ≡ -1 (mod d) forces death whenever x^f ≡ -1 is unsolvable on the
// pin modulus: 4 | d (2-part; x^f ≡ 1 (mod 8) for even f), or an odd p | d with v2(p-1) <= v2(f),
// i.e. p ≢ 1 (mod 2^{v2f+1}).
function forcingFlag(side, k, sD, nD, pat, cfg) {
  if (!cfg.even) return false;
  const m = Math.pow(2, cfg.v2f + 1);
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    for (let i = 0; i < nD3.length; i++) if (pat[sD3.length + i] === '2') {
      const d = nD3[i];
      if (d % 4 === 0) return true;
      for (const p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % m !== 1) return true;
    }
  } else {
    for (let i = 0; i < nD.length; i++) if (pat[sD.length + i] === '1') {
      const d = nD[i];
      if (d % 2 === 0) return true;
      for (const p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % m !== 1) return true;
    }
  }
  return false;
}

// Lemma B_f rules:
//   p=2: e=1; even f: (σ=ε2 ∧ e <= max(j2, min(a2, depth2))); odd f: (j2>=1 ∧ σ=ε2 ∧ e<=j2)
//   p in slack (p | f odd): pinned only: σ=ε_p ∧ e <= min(a_p, max(j_p, 2)) [depth v_p(f)+1 = 2]
//   p in blocks: pinned σ=ε_p ∧ e<=max(j_p, D_p); unpinned σ=+1 ∧ e<=D_p
//     where D_p = blockDepth(p) = v_p(f/(p-1)) + 1 — image_f(p^e) = {1} for ALL e <= D_p
//     (exponent of (Z/p^e)* is (p-1)p^(e-1); x^f ≡ 1 for all x iff (p-1)p^(e-1) | f).
//     DISCOVERY (w116): f=18 (3² | 18) is the first f with D_p > 1 (p=3: D=3 —
//     x^18 ≡ 1 (mod 27) for all units); f=20 has D_5 = 2 (x^20 ≡ 1 (mod 25)).
//     All previous modes (f <= 17) had D_p = 1 for every block prime.
//   p in conflicts / other: pinned σ=ε_p ∧ e<=j_p; unpinned never
function blockDepthOf(f, p) { if (f % (p - 1) !== 0) return 0; return vOf(p, f / (p - 1)) + 1; }
function strictlyBlocked(c, p, jp, eps, aOf, cfg) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (e === 1) return true;
    if (cfg.even) return c.sigma === eps.get(2) && e <= Math.max(jp.get(2) || 0, Math.min(aOf(2), cfg.depth2));
    const j2 = jp.get(2) || 0;
    return j2 >= 1 && c.sigma === eps.get(2) && e <= j2;
  }
  const j = jp.get(p) || 0;
  if (cfg.slack.includes(p)) {
    if (j < 1) return false;
    return c.sigma === eps.get(p) && e <= Math.min(aOf(p), Math.max(j, vOf(p, cfg.f) + 1));
  }
  const inBlk = cfg.blocks.includes(p);
  const D = inBlk ? blockDepthOf(cfg.f, p) : 0;
  if (j >= 1) return c.sigma === eps.get(p) && (e <= j || e <= D);
  if (inBlk) return c.sigma === 1 && e <= D;
  return false;
}

function bruteBlocked(c, p, jp, eps, img) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  const part = img.part(p);
  const j = jp.get(p) || 0;
  const pe = Math.pow(p, e);
  const epsP = j >= 1 ? eps.get(p) : 1;
  const tau = ((epsP * c.sigma) % pe + pe) % pe;
  for (const u of part.set) {
    if (j >= 1 && (u % Math.pow(p, j)) !== 1) continue;
    if (u % pe !== tau) return false;
  }
  return true;
}

// LDC_f: killer ∨ collision over conflict primes.
function ldc(cyls, jp, eps, k, M, aOf, cfg) {
  let killer = null;
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlocked(c, p, jp, eps, aOf, cfg)) { allb = false; break; }
    }
    if (allb) { killer = c; break; }
  }
  let collision = null;
  for (const p of cfg.conflicts) {
    if ((jp.get(p) || 0) >= 1) continue;
    if (!primePowerFactorsNum(M).some(q => q.p === p)) continue;
    let hasPlus = false, hasMinus = false;
    for (const c of cyls) {
      if (vOf(p, c.m) !== 1) continue;
      let others = true;
      for (const { p: q } of primePowerFactorsNum(c.m)) {
        if (q === p) continue;
        if (!strictlyBlocked(c, q, jp, eps, aOf, cfg)) { others = false; break; }
      }
      if (others) { if (c.sigma === 1) hasPlus = true; else hasMinus = true; }
    }
    if (hasPlus && hasMinus) { collision = p; break; }
  }
  return { killer, collision };
}

function crtJoin(pairs, M) {
  let x = 0n;
  const Mb = BigInt(M);
  for (const { pa, v } of pairs) {
    const paB = BigInt(pa);
    const rest = Mb / paB;
    const inv = BigInt(invmod(Number(rest % BigInt(pa)), pa));
    x += BigInt(v) * rest * inv;
  }
  return Number(((x % Mb) + Mb) % Mb);
}
function invmod(a, m) { a = ((a % m) + m) % m; if (gcdSmall(a, m) !== 1) throw new Error('no inverse'); let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r !== 0) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }

function construct(cyls, jp, eps, M, img, cfg) {
  const aOf = (q) => img.part(q).a;
  const chosen = [];
  for (const { p, a, pa, set } of img.parts) {
    const j = jp.get(p) || 0;
    let pick = null;
    for (const u of set) {
      if (j >= 1 && (u % Math.pow(p, j)) !== 1) continue;
      let ok = true;
      for (const c of cyls) {
        const e = vOf(p, c.m);
        if (e === 0) continue;
        if (strictlyBlocked(c, p, jp, eps, aOf, cfg)) continue;
        const pe = Math.pow(p, e);
        const epsP = j >= 1 ? eps.get(p) : 1;
        const tau = ((epsP * c.sigma) % pe + pe) % pe;
        if (u % pe === tau) { ok = false; break; }
      }
      if (ok) { pick = u; break; }
    }
    if (pick === null) return null;
    chosen.push({ pa, v: pick });
  }
  return crtJoin(chosen, M);
}

function sConstruct(M, jp, eps) {
  const pairs = primePowerFactorsNum(M).map(({ p, a }) => {
    const pa = Math.pow(p, a);
    const j = jp.get(p) || 0;
    const sv = j >= 1 ? (eps.get(p) === 1 ? 1 : pa - 1) : 1;
    return { pa, v: sv };
  });
  return crtJoin(pairs, M);
}

function witnessP(M, rs, img) {
  const res = [];
  for (const { p, pa, set } of img.parts) {
    let all = true;
    for (const r of rs) if (set.has(((r % pa) + pa) % pa)) { all = false; break; }
    if (all) res.push(p);
  }
  return res;
}

// 2-power coordinate lists for the tw2 term.
function tw2Lists(cfg) {
  const npgl = [], gsplit = [];
  let d = 4;
  while (d <= 57 && Math.log2(d) <= cfg.depth2) { npgl.push(d); d *= 2; }
  let g = 2;
  while (2 * g <= Math.pow(2, cfg.depth2)) { gsplit.push(g); g *= 2; }
  return { npgl, gsplit };
}

// Pattern-form terms. Refined: flag ∨ tw2 ∨ block terms ∨ conflict terms ∨ pin-aware slack.
// Naive: slack replaced by "A_d off / B_d off for some p² | d".
function twConditions(side, k, sD, nD, pat, jp, eps, aOf, cfg) {
  const off = (d) => {
    if (side === 'npgl') { const sD3 = sD.filter(x => x >= 3); const i = sD3.indexOf(d); return i >= 0 && pat[i] === '0'; }
    const i = sD.indexOf(d); return i >= 0 && pat[i] === '0';
  };
  const nsOff = (d) => {
    if (side === 'npgl') { const sD3 = sD.filter(x => x >= 3); const nD3 = nD.filter(x => x >= 3); const i = nD3.indexOf(d); return i >= 0 && pat[sD3.length + i] === '0'; }
    const i = nD.indexOf(d); return i >= 0 && pat[sD.length + i] === '0';
  };
  const sDall = side === 'npgl' ? sD.filter(x => x >= 3) : sD;
  const nDall = side === 'npgl' ? nD.filter(x => x >= 3) : nD;
  let tw2 = false;
  if (cfg.even) {
    const L = tw2Lists(cfg);
    const lst = side === 'npgl' ? L.npgl : L.gsplit;
    for (const d of lst) if (off(d)) { tw2 = true; break; }
  }
  const twB = {}; for (const p of cfg.blocks) { twB[p] = false; const D = blockDepthOf(cfg.f, p); for (let ee = 1; ee <= D; ee++) { if (off(Math.pow(p, ee))) { twB[p] = true; break; } } }
  const twC = {}; for (const p of cfg.conflicts) twC[p] = off(p) && nsOff(p) && (k % p === 0);
  const cyls = cylinders(side, k, sD, nD, pat);
  const twSA = {}, twSB = {}, twSAn = {}, twSBn = {};
  for (const p of cfg.slack) {
    twSA[p] = false; twSB[p] = false; twSAn[p] = false; twSBn[p] = false;
    const jp_p = jp.get(p) || 0, ep = eps.get(p) || 0;
    if (jp_p >= 1) {
      for (const c of cyls) {
        { const ev = vOf(p, c.m); if (ev <= jp_p || ev > vOf(p, cfg.f) + 1) continue; }
        if (c.sigma !== ep) continue;
        let allb = true;
        for (const { p: q } of primePowerFactorsNum(c.m)) {
          if (!strictlyBlocked(c, q, jp, eps, aOf, cfg)) { allb = false; break; }
        }
        if (allb) { if (c.sigma === 1) twSA[p] = true; else twSB[p] = true; break; }
      }
    }
    for (const d of sDall) if (d % (p * p) === 0 && off(d)) { twSAn[p] = true; break; }
    for (const d of nDall) if (d % (p * p) === 0 && nsOff(d)) { twSBn[p] = true; break; }
  }
  return { tw2, twB, twC, twSA, twSB, twSAn, twSBn };
}

function runD(F, kmin, kmax) {
  const cfg = CFG[F];
  const out = [];
  out.push('# w119 Theorem D' + F + ' (generalized engine): dead_' + F + ' <=> ' + (cfg.even ? 'flag_' + F + ' ∨ ' : '') + 'killer_' + F + ' ∨ collision_' + F);
  out.push('# blocks {' + cfg.blocks.join(',') + '} conflicts {' + cfg.conflicts.join(',') + '} slack {' + cfg.slack.map(p => p + ' (depth ' + (vOf(p, cfg.f) + 1) + ')').join(', ') + '}' + (cfg.even ? ' 2-slack depth ' + cfg.depth2 + ' flag mod 2^' + (cfg.v2f + 1) : ' (odd f: no flag, no 2-slack)'));
  const formTerms = [(cfg.even ? 'flag' : ''), (cfg.even ? 'tw2' : '')].concat(cfg.blocks.map(p => { const D = blockDepthOf(cfg.f, p); const lst = []; for (let ee = 1; ee <= D; ee++) lst.push('A' + Math.pow(p, ee)); return 'tw' + p + '(' + lst.join('/') + ' off' + (D > 1 ? ', blockDepth=' + D : '') + ')'; }), cfg.conflicts.map(p => 'tw' + p + 'c(A' + p + '∧nsA' + p + ' off ∧ ' + p + '|k)'), cfg.slack.map(p => 'tw' + p + 's(pin-aware j' + p + ' < e ≤ v_' + p + '(' + cfg.f + ')+1=' + (vOf(p, cfg.f) + 1) + ' ∧ σ=ε_' + p + ')')).filter(t => t);
  out.push('# refined pattern form: ' + formTerms.join(' ∨ '));
  out.push('# naive form replaces each pin-aware slack term twps by A_d/B_d off for p²|d; partners (monotonicity g|f): {' + cfg.partners.join(',') + '}');
  out.push('');
  let nReal = 0, nDead = 0, nAlive = 0, nFlag = 0;
  let ldcOK = 0, ldcBad = 0, blkOK = 0, blkBad = 0;
  let conOK = 0, conBad = 0, conLocalFail = 0, conVerifFail = 0;
  let witOK = 0, witBad = 0;
  let formOK = 0, formBad = 0, naiveOK = 0, naiveFP = 0, naiveMiss = 0, wOK = 0, wBad = 0;
  let killerA = 0, killerB = 0, killerStructOK = 0, killerStructBad = 0, pinnedOnly = 0, srcMulti = 0;
  const srcCount = { s2: 0 }; for (const p of cfg.blocks) srcCount['b' + p] = 0; for (const p of cfg.slack) srcCount['s' + p] = 0;
  const colCount = {}; for (const p of cfg.conflicts) colCount[p] = 0;
  const colNF = {}; for (const p of cfg.conflicts) colNF[p] = 0;
  const naiveCls = {}; for (const p of cfg.slack) naiveCls[p] = { j0: 0, j1: 0, jdeep: 0 };
  const btypeKs = new Map();
  const transfer = new Map();
  const witDist = new Map();
  const monoBad = {};
  const allG = [...cfg.partners, F].sort((a, b) => a - b);
  for (let i = 0; i < allG.length; i++) for (let j = i + 1; j < allG.length; j++) if (allG[j] % allG[i] === 0) monoBad[allG[i] + '=>' + allG[j]] = 0;
  let dead4Total = 0;
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const imgF = powImageData(M, F);
      const img4 = powImageData(M, 4);
      const imgP = cfg.partners.map(g => [g, powImageData(M, g)]);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { pF: 0, fourth: 0, pg: cfg.partners.map(() => 0) }); fiberClasses.set(c.pat, []); }
        const f = fiber.get(c.pat);
        if (imgF.member(c.r)) f.pF++;
        if (img4.member(c.r)) f.fourth++;
        imgP.forEach(([g, img], idx) => { if (img.member(c.r)) f.pg[idx]++; });
        fiberClasses.get(c.pat).push(c.r);
      }
      const fset = new Set();
      for (const c of classes) fset.add(side === 'npgl' ? patternN(k, F, sD, nD, c.r) : patternG(k, F, sD, nD, c.r));
      let dHere = 0, flHere = 0, kAHere = 0, kBHere = 0, colHere = 0; const srcK = new Map();
      for (const [pat, f] of fiber) {
        nReal++;
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinState(M, pins);
        if (!st) { out.push('# PINSTATE-NULL (realized?!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        const { jp, eps } = st;
        const aOf = (p) => imgF.part(p).a;
        const cyls = cylinders(side, k, sD, nD, pat);
        const dead = f.pF === 0;
        const dead4 = f.fourth === 0;
        if (dead4 && k <= 50) dead4Total++;
        const deadP = cfg.partners.map((g, idx) => f.pg[idx] === 0);
        const flag = forcingFlag(side, k, sD, nD, pat, cfg);
        if (flag) nFlag++;
        const tkey = deadP.map(x => x ? 'D' : 'A').join('') + (dead ? 'D' : 'A');
        transfer.set(tkey, (transfer.get(tkey) || 0) + 1);
        for (let i = 0; i < allG.length; i++) for (let j = i + 1; j < allG.length; j++) {
          if (allG[j] % allG[i] !== 0) continue;
          const di = (allG[i] === F ? dead : deadP[cfg.partners.indexOf(allG[i])]);
          const dj = (allG[j] === F ? dead : deadP[cfg.partners.indexOf(allG[j])]);
          if (di && !dj) { monoBad[allG[i] + '=>' + allG[j]]++; out.push('# MONO-VIOLATION ' + allG[i] + '=>' + allG[j] + ' k=' + k + ' ' + side + ' pat=' + pat); }
        }
        for (const c of cyls) {
          for (const { p } of primePowerFactorsNum(c.m)) {
            const rb = strictlyBlocked(c, p, jp, eps, aOf, cfg);
            const bb = bruteBlocked(c, p, jp, eps, imgF);
            if (rb === bb) blkOK++; else { blkBad++; out.push('# B' + F + '-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma + ' p=' + p + ' rule=' + rb + ' brute=' + bb); }
          }
        }
        const rF = ldc(cyls, jp, eps, k, M, aOf, cfg);
        const pred = flag || !!rF.killer || rF.collision !== null;
        if (pred === dead) ldcOK++; else { ldcBad++; out.push('# D' + F + '-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' pred=' + pred + ' truth=' + dead + ' flag=' + flag + ' killer=' + (rF.killer ? rF.killer.m + '/' + rF.killer.sigma : 'none') + ' collision=' + rF.collision); }
        const tw = twConditions(side, k, sD, nD, pat, jp, eps, aOf, cfg);
        const anyRefined = tw.tw2 || cfg.blocks.some(p => tw.twB[p]) || cfg.conflicts.some(p => tw.twC[p]) || cfg.slack.some(p => tw.twSA[p] || tw.twSB[p]);
        const refined = flag || anyRefined;
        if (refined === dead) formOK++; else { formBad++; out.push('# FORM' + F + '-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' flag=' + flag + ' tw2=' + tw.tw2 + ' twB=' + JSON.stringify(tw.twB) + ' twC=' + JSON.stringify(tw.twC) + ' twSA=' + JSON.stringify(tw.twSA) + ' twSB=' + JSON.stringify(tw.twSB)); }
        if (anyRefined) { if (dead) wOK++; else { wBad++; out.push('# W' + F + '-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' refined fires but alive'); } }
        const anyNaive = tw.tw2 || cfg.blocks.some(p => tw.twB[p]) || cfg.conflicts.some(p => tw.twC[p]) || cfg.slack.some(p => tw.twSAn[p] || tw.twSBn[p]);
        const naive = flag || anyNaive;
        if (naive === dead) naiveOK++;
        else if (naive && !dead) {
          naiveFP++;
          for (const p of cfg.slack) {
            if (!(tw.twSAn[p] || tw.twSBn[p])) continue;
            const jp_p = jp.get(p) || 0;
            if (jp_p === 0) naiveCls[p].j0++; else if (jp_p === 1) naiveCls[p].j1++; else naiveCls[p].jdeep++;
          }
          out.push('# NAIVE-FP k=' + k + ' ' + side + ' pat=' + pat + ' j-classes=' + JSON.stringify(cfg.slack.map(p => [p, jp.get(p) || 0])) + ' (naive says dead, truth alive)');
        } else { naiveMiss++; out.push('# NAIVE-MISS k=' + k + ' ' + side + ' pat=' + pat); }
        if (dead) {
          nDead++; dHere++;
          if (flag) flHere++;
          if (rF.collision !== null) { colCount[rF.collision]++; colHere++; if (!flag) { colNF[rF.collision]++; } }
          const s = sConstruct(M, jp, eps);
          const u = construct(cyls, jp, eps, M, imgF, cfg);
          let conAlive = false;
          if (u !== null) {
            let v = imgF.member(u);
            if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
            const r = (s * u) % M;
            if (v) v = (patOf(r) === pat) && imgF.member(r);
            conAlive = v;
          }
          if (flag) { /* construction skipped for flag deaths */ }
          else if (conAlive) { conBad++; out.push('# CONSTRUCTION-REVIVES-DEAD k=' + k + ' ' + side + ' pat=' + pat); }
          else if (u === null) conLocalFail++; else conVerifFail++;
          const wit = witnessP(M, fiberClasses.get(pat), imgF);
          const witSet = new Set(wit);
          if (witSet.size === 0) { witBad++; out.push('# WIT-EMPTY k=' + k + ' ' + side + ' pat=' + pat); }
          else {
            witOK++;
            const key = (flag ? 'F:' : '') + '[' + [...witSet].sort((a, b) => a - b).join(',') + ']';
            witDist.set(key, (witDist.get(key) || 0) + 1);
            if (!flag) for (const p of witSet) if (!cfg.witAllow.includes(p)) { witBad++; out.push('# WIT-OUT k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + ']'); }
          }
          if (!flag && rF.killer) {
            const c = rF.killer;
            const isB = c.sigma === -1;
            const src = { s2: false, blocks: {}, slack: {} };
            let structOK = true, hasSrc = false;
            for (const { p } of primePowerFactorsNum(c.m)) {
              const e = vOf(p, c.m);
              const j = jp.get(p) || 0;
              if (p === 2) {
                if (e === 1) continue;
                if (cfg.even) {
                  const J = Math.max(j, Math.min(aOf(2), cfg.depth2));
                  if (j < e && e <= J) { src.s2 = true; hasSrc = true; if (c.sigma !== eps.get(2)) structOK = false; }
                  else if (j >= e && c.sigma === eps.get(2)) { /* pinned-covered */ }
                  else structOK = false;
                } else {
                  if (j >= e && c.sigma === eps.get(2)) { /* pinned-covered */ }
                  else structOK = false;
                }
              } else if (cfg.slack.includes(p)) {
                if (j >= 1 && e > j && e <= vOf(p, cfg.f) + 1 && c.sigma === eps.get(p)) { src.slack[p] = true; hasSrc = true; }
                else if (j >= e && c.sigma === eps.get(p)) { /* pinned-covered */ }
                else structOK = false;
              } else if (cfg.blocks.includes(p)) {
                const D = blockDepthOf(cfg.f, p);
                if (j < 1 && c.sigma === 1 && e <= D) { src.blocks[p] = true; hasSrc = true; }
                else if (j >= e && c.sigma === eps.get(p)) { /* pinned-covered */ }
                else if (j >= 1 && j < e && e <= D && c.sigma === eps.get(p)) { src.blocks[p] = true; hasSrc = true; }
                else structOK = false;
              } else {
                if (j >= e && c.sigma === eps.get(p)) { /* pinned-covered */ }
                else structOK = false;
              }
            }
            if (!hasSrc) { pinnedOnly++; out.push('# PINNED-ONLY-KILLER k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma); }
            else {
              const nsrc = (src.s2 ? 1 : 0) + Object.keys(src.blocks).length + Object.keys(src.slack).length;
              if (isB) {
                const slackSrc = Object.keys(src.slack).map(Number);
                if (!(slackSrc.length === 1 && src.s2 === false && Object.keys(src.blocks).length === 0 && eps.get(slackSrc[0]) === -1 && k % (slackSrc[0] * slackSrc[0]) === 0)) structOK = false;
              } else {
                if ((src.s2 && !tw.tw2)) structOK = false;
                for (const p of Object.keys(src.blocks)) if (!tw.twB[p]) structOK = false;
                for (const p of Object.keys(src.slack)) if (!tw.twSA[p]) structOK = false;
              }
              if (structOK) {
                killerStructOK++;
                if (isB) { killerB++; kBHere++; btypeKs.set(k, (btypeKs.get(k) || 0) + 1); }
                else {
                  killerA++; kAHere++;
                  let srcTag;
                  if (nsrc >= 2) { srcMulti++; srcTag = 'multi'; }
                  else if (src.s2) { srcCount.s2++; srcTag = 's2'; }
                  else if (Object.keys(src.blocks).length) { const p = Object.keys(src.blocks)[0]; srcCount['b' + p]++; srcTag = 'b' + p; }
                  else if (Object.keys(src.slack).length) { const p = Object.keys(src.slack)[0]; srcCount['s' + p]++; srcTag = 's' + p; }
                  if (srcTag) srcK.set(srcTag, (srcK.get(srcTag) || 0) + 1);
                }
              } else { killerStructBad++; out.push('# KILLER-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma); }
            }
          }
        } else {
          nAlive++;
          const s = sConstruct(M, jp, eps);
          const u = construct(cyls, jp, eps, M, imgF, cfg);
          let conAlive = false;
          if (u !== null) {
            let v = imgF.member(u);
            if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
            const r = (s * u) % M;
            if (v) v = (patOf(r) === pat) && imgF.member(r);
            conAlive = v;
          }
          if (conAlive) conOK++; else { conBad++; out.push('# CONSTRUCTION-FAIL-ALIVE k=' + k + ' ' + side + ' pat=' + pat + ' u=' + u); }
        }
      }
      const deadFromCollapse = fiber.size - fset.size;
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead' + F + '=' + dHere + ' (flag=' + flHere + ' killerA=' + kAHere + ' killerB=' + kBHere + ' collision=' + colHere + ')' + ' sources=' + (srcK.size ? [...srcK.entries()].sort().map(([t, c]) => t + ':' + c).join(',') : '-') + ' collapse-check=' + deadFromCollapse + (deadFromCollapse === dHere ? '' : ' MISMATCH'));
    }
  }
  out.push(...perK);
  out.push('');
  const colTotal = Object.values(colCount).reduce((a, b) => a + b, 0);
  const colNFTotal = Object.values(colNF).reduce((a, b) => a + b, 0);
  out.push('# realized patterns: ' + nReal + ' ; dead_' + F + ': ' + nDead + ' (flag ' + nFlag + ') ; alive_' + F + ': ' + nAlive);
  out.push('# D' + F + ' predicate (' + (cfg.even ? 'flag ∨ ' : '') + 'killer ∨ collision) vs truth: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# refined pattern form vs truth: ' + formOK + ' OK, ' + formBad + ' VIOLATIONS');
  out.push('# naive pattern form vs truth: ' + naiveOK + ' OK, ' + naiveFP + ' FALSE-POSITIVE, ' + naiveMiss + ' MISS' + (cfg.slack.length ? ' ; FP j-classes: ' + cfg.slack.map(p => 'j' + p + '(0/1/deep): ' + naiveCls[p].j0 + '/' + naiveCls[p].j1 + '/' + naiveCls[p].jdeep).join(' ') : ''));
  out.push('# refined ⟹ dead (W' + F + '): ' + wOK + ' OK, ' + wBad + ' VIOLATIONS');
  out.push('# blocking rules B' + F + ' vs brute force: ' + blkOK + ' OK, ' + blkBad + ' VIOLATIONS');
  out.push('# construction: alive ' + conOK + ' OK / ' + conBad + ' FAIL ; non-flag dead: local-fail ' + conLocalFail + ', verification-fail ' + conVerifFail + ' (collision deaths ' + colTotal + ', non-flag collision ' + colNFTotal + ', non-flag killer-only ' + (nDead - nFlag - colNFTotal) + ')');
  out.push('# killers: A-type ' + killerA + ', B-type ' + killerB + ' ; structure OK ' + killerStructOK + ' fail ' + killerStructBad + ' ; pinned-only ' + pinnedOnly + ' (predicted 0) ; multi-source ' + srcMulti);
  out.push('# killer sources: ' + Object.entries(srcCount).map(([t, c]) => t + ':' + c).join(' '));
  out.push('# B-type killers by k: ' + (btypeKs.size ? [...btypeKs.entries()].sort((a, b) => a[0] - b[0]).map(([kk, c]) => 'k=' + kk + ':' + c).join(' ') : 'NONE'));
  out.push('# collisions: ' + Object.entries(colCount).map(([p, c]) => p + ':' + c).join(' ') + ' (total ' + colTotal + '; non-flag ' + Object.entries(colNF).filter(([, c]) => c > 0).map(([p, c]) => p + ':' + c).join(' ') + ' = ' + colNFTotal + ')');
  out.push('# witnesses: ' + witOK + ' OK, ' + witBad + ' VIOLATIONS (allowed {' + cfg.witAllow.join(',') + '})');
  out.push('# monotonicity: ' + Object.entries(monoBad).map(([t, c]) => t + ':' + (c === 0 ? 'OK' : c + ' VIOLATIONS')).join(' '));
  out.push('# dead4 regression (k<=50 rows so far): ' + dead4Total);
  out.push('# transfer (' + allG.join(',') + '): ' + [...transfer.entries()].sort().map(([t, c]) => t + ':' + c).join(' '));
  out.push('# witness distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).slice(0, 30).map(([w, c]) => w + ':' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
const F = Number(mode && mode.slice(1));
if (mode && CFG[F]) process.stdout.write(runD(F, Number(process.argv[3] || 4), Number(process.argv[4] || 12)));
else { console.error('usage: node w118.js d8|d10|d11|d13|d14|d15|d16|d17|d18|d19|d20|d21|d22|d23|d24|d25|d26|d27 [kmin] [kmax]'); process.exit(1); }
