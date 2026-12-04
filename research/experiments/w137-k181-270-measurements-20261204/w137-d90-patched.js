#!/usr/bin/env node
// w132.js — CFG 83..96 harness (w130.js — CFG 70..82 harness) (w128.js — CFG 62..69 harness) (w124.js — Theorem D48..D57) (no 47/53): composite f = 48/49/50/51/52/54/55/56/57 death structure
// (CFG-only extension of w130.js — engine logic unchanged vs w130; d11 calibration byte-identical modulo the w128->w132 title token)
// NEW IN w132 — CFG ENTRIES for f=83..96 (harness-grade promotion of the w131 diff-level
//   set counts; engine logic unchanged vs w130; w130.js sha 0e7993ab fetched from main and
//   used as the byte-exact base). Derivation rules as in w122-w130 (f+1-block theorem
//   applied; collision enumeration excludes 2g | f, i.e. those p are blocks). 2f+1-type
//   conflicts (p = 2f+1) are omitted when the firing window k = p is outside the k<=61
//   universe (w128/w130 convention: f=83/89/95 -> 167/179/191 all omitted, inert anyway).
//   The D_f computation is CFG-independent (w127/w129/w131), so the w131 diff-level dead
//   counts are direct predictions for these harness modes (14 f x 2 universes = 28 values).
// (f-series k<=57 COMPLETE: continuous f=2..57; 47/53 are w121 prime modes)
// (CFG-only extension of w123.js — engine logic unchanged; d11 calibration byte-identical)
// (continuing the accessible f-series at k <= 57 after w102-w116, skipping ahead of the
// w116 §8 next-candidates f=21/22/24 which the parallel session is executing). Engine is
// w116.js (sha 254574bf) plus the GENERALIZED SLACK DEPTH; all w116 modes d8-d20 are kept
// byte-compatible (their slack primes all have v_p(f) = 1, i.e. depth 2 — verified by the
// d11/d16/d18/d20 calibration regressions below).
//
// NEW IN w121 — CFG ENTRIES for f=37/41/43/47/53 (Theorem PF spot-checks; K1587 classification machine-derived;
//   no engine-logic change vs w120). NEW IN w119 — GENERALIZED SLACK DEPTH slackDepthOf(f,p) = v_p(f)+1 (K1587 (v), already
// used ad hoc as the constant 3 in w109's f=9 engine; now uniform). The B_f proof
// (Lemma FIL, this run) shows the pinned slack prime blocks up to e <= max(j_p, v_p(f)+1):
// the f-power image of 1+p^sZ is 1+p^{s+v_p(f)}Z. Engine changes: strictlyBlocked slack
// branch; twSA/twSB source condition (j >= 1 ∧ j < e <= depth instead of j=1 ∧ e=2);
// killer src.slack condition likewise. For depth 2 these reduce exactly to the w116 forms.
//   f=25 = 5² (odd): NO flag, blocks {} ((p-1)|25 has no odd prime solution), conflicts
//            {3,11} (3-collision excluded by w113 law 1; 11-collision is the first at a
//            prime whose square also divides f), slack {5} depth v_5(25)+1 = 3 (125 ∈ sD
//            needs k >= 123 -> only the depth-2 coordinate 25 is realizable, at
//            k ≡ 0,1,2 (mod 25) ∩ k <= 57 = {25,26,27,50,51,52}), B-type POSSIBLE
//            (25 | k: k in {25,50} — the first f since 15 with a realizable p² | k
//            B-type source at depth 2), no 2-slack (f odd). Partners: {5}.
//   f=26 = 2·13 (even): flag26 (4|d pins), blocks {3} (depth D_3 = v_3(13)+1 = 1),
//            conflicts {5,53} (53-collision at k=53 only — 6th instance of w113 law 2,
//            first at a prime > 2k/2 boundary of previous instances), slack {13}
//            depth 2 UNREALIZABLE (169 ∈ sD needs k >= 167), B-type needs 169 | k ->
//            none, 2-slack depth v_2(26)+2 = 3. Partners: {2,13} (dead_13 = 0).
//   f=27 = 3³ (odd): NO flag, blocks {}, conflicts {3,7,19} (3 is conflict AND slack,
//            like f=15/f=21; 3-collision excluded by law 1), slack {3} depth v_3(27)+1 = 4
//            — THE RECORD DEPTH (81 ∈ sD needs k >= 79 -> depth-3 coordinate 27 realizable
//            at k ∈ {27,28,29,54,55,56}, depth-4 not realizable at k <= 57), B-type
//            POSSIBLE (9 | k: k in {9,18,27,36,45,54}), no 2-slack. Partners: {3,9}.
// Monotonicity: dead_5 => dead_25 (5|25); dead_2 => dead_26, dead_13 => dead_26;
//   dead_3 => dead_27, dead_9 => dead_27.
// Regressions: realized patterns 6,917 (k=4..57 both sides), B_f pairs 111,418,
//   dead4 (k=4..50) = 4,714 (w106 published value), d11/d16/d18/d20 calibration modes.
//
// Modes:
//   node w122.js d8|d10|d11|d13|d14|d15|d16|d17|d18|d19|d20|d25|d26|d27|d29|d30|d31|d32|d33|d34|d35|d36|d37|d38|d39|d40|d41|d42|d43|d44|d45|d46|d47|d53 <kmin> <kmax>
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
// Pre-theory per K1587 (general-f prime classification), as recorded in w115 §8:
//   f=18 = 2·3² (even): flag18 (4|d pins), blocks {3,7,19} ((p-1)|18 -> p in {3,7,19}),
//            conflicts {5,13,37} ((p-1)/gcd(18,p-1)=2 -> p in {5,13,37}; 37-collision
//            at k=37 only — 4th instance of w113 law 2), no odd slack (3 is a block),
//            2-slack depth v2(18)+2 = 3. D_3 = 3 (deep block — see above).
//   f=19 (prime, odd): NO flag, blocks {} ((p-1)|19 has no odd prime solution), conflicts
//            {3} only (p-1 = 2*gcd(19,p-1) -> p in {3}; 3-collision excluded by w113 law 1),
//            slack {19} depth 2 unrealizable (289 > 2k at k <= 57), B-type needs 19^2 | k
//            -> none. Law prediction (w115 §8): dead_19 = 0 — the THIRD law-predicted
//            all-alive f (after 13, 17); run confirms.
//   f=20 = 2²·5 (even): flag20 (4|d pins), blocks {3,5,11} ((p-1)|20 -> p in {3,5,11}),
//            conflicts {41} ((41-1)/gcd(20,40) = 2; 41-collision at k=41 only — 5th
//            instance of w113 law 2), no odd slack (5 is a block), 2-slack depth
//            v2(20)+2 = 4. D_5 = 2 (deep block — A5/A25 off; 25 ∈ sD(k) at
//            k in {25,26,27,50,51,52}).
//
// Monotonicity (x^g' ∈ image_g whenever g | g'): f=18: dead2 => dead18, dead3 => dead18,
//   dead6 => dead18, dead9 => dead18; f=20: dead2 => dead20, dead4 => dead20,
//   dead5 => dead20, dead10 => dead20.
// Regressions: realized patterns 6,917 (k=4..57 both sides), B_f pairs 111,418,
//   dead4 (k=4..50) = 4,714 (w106 published value).
//
// (The block-depth discovery notes above are w116's, kept for context; the w116
//  pre-theory for f=18/19/20 and its monotonicity notes apply to the d18/d19/d20
//  calibration modes retained in this engine.)

// NEW IN w128 — CFG ENTRIES for f=62..69 (harness-grade promotion of the w127 diff-level
//   set counts; engine logic unchanged vs w124; w124.js sha 86b866d5 verified byte-identical).
//   Derivation rules as in w122-w124 (f+1-block theorem applied; collision enumeration
//   excludes 2g | f). The D_f computation is CFG-independent (w127), so the diff-level
//   dead counts of K1625 are direct predictions for these harness modes:
//   f=62 = 2·31 (even): flag62 (4|d pins, v2=1), blocks {3} (D_3 = v_3(31)+1 = 1),
//            conflicts {5} (g in {1,2} -> 3 block, 5; 2p+1 = 63 composite -> NO f+1
//            block, NO split — the w127 2p-family no-split condition), slack {31}
//            unrealizable (961 > 2k at k <= 61), 2-slack depth v2(62)+2 = 3.
//            Profile identical to f=34/38/58 -> dead_62 = dead_34 (k<=57 collapse
//            D_34=D_38=D_58=D_62, w127 machine-confirmed at set level).
//   f=63 = 3²·7 (odd): NO flag, blocks {} ((p-1)|63 -> p in {2,4,8,10,22,64}), conflicts
//            {3,7,19,43} (g in {1,3,7,9,21,63} -> 3,7,19,43; 127 never fires at k<=61;
//            43 = 2·21+1 fires at k in {43}; 3 excluded by w113 law 1), slack {3,7} —
//            3 is conflict AND slack (the SEVENTH double-role instance: 15/21/33/39/51/57/63)
//            with depth v_3(63)+1 = 3 (deep 3-slack: 27-cylinder blocking realizable at
//            k ≡ 0,1,2 mod 27, B-type at 9|k — KFIX does NOT transfer from depth-2 f),
//            7-slack depth 2 realizable (49-cylinder at k in {49,50,51}, B-type at 49|k) —
//            the FIRST f with a depth-3 3-slack AND a second realizable slack prime.
//   f=64 = 2⁶ (even): flag64 (128|d pins, v2=6), blocks {3,5,17} (all D=1), conflicts {}
//            (4th no-conflict instance after 16/32/52), slack {}, 2-slack depth v2(64)+2
//            = 8 (2-power family: 16≡32≡64 at k<=57, w127 set-confirmed; 64|m realizable
//            at m = 64 = 2·32, k in {32,33,34} gsplit; 128|m needs k >= 64 -> not at k<=61).
//   f=65 = 5·13 (odd): NO flag, blocks {}, conflicts {3,11} (g in {1,5,13,65} -> 3,11;
//            131 = 2f+1 > 61 never fires), slack {5,13} — 5 realizable depth 2
//            (25-cylinder, B-type at 25|k: k in {25,50}), 13 unrealizable (169 > 2k).
//            Product-type collapse D_5 = D_25 = D_65 = 590 (w127 MW-condition instance).
//   f=66 = 2·3·11 (even): flag66 (4|d pins, v2=1), blocks {3,7,23,67} (67 = f+1 — the
//            FIFTH f+1-block instance: 40->41, 42->43, 46->47, 52->53, 66->67; D_67 = 1
//            but 67 ∈ sD(k) needs k >= 66 -> NEVER fires at k <= 61, the first f+1 block
//            beyond the universe), conflicts {5,13} (g in {2,3,6,11} -> 5,7,13,23; 7 and
//            23 are blocks), slack {11} unrealizable (121 ∈ sD(k) needs k >= 119),
//            2-slack depth v2(66)+2 = 3.
//   f=67 (prime, odd): NO flag, blocks {}, conflicts {3} (2f+1 = 135 composite -> no
//            collision can ever fire — PF rule), slack {67} unrealizable (4489 > 2k),
//            B-type none. PF-law prediction: dead_67 = 0 (all-alive), w127 measured 0/0.
//   f=68 = 2²·17 (even): flag68 (8|d pins, v2=2), blocks {3,5} (D_3 = v_3(34)+1 = 1,
//            D_5 = v_5(17)+1 = 1), conflicts {137} (137 = 2f+1 > 61 never fires),
//            slack {17} unrealizable (289 > 2k), 2-slack depth v2(68)+2 = 4.
//   f=69 = 3·23 (odd): NO flag, blocks {} ((p-1)|69 -> p in {2,4,24,70}), conflicts
//            {3,7,47} (g in {1,3,23,69} -> 3,7,47,139; 47 = 2·23+1 fires at k in {47}
//            — the 3p-family break at p=23, w127 measured only-69 = 24 = C(47)),
//            slack {3,23} — 3 is conflict AND slack depth 2 (the EIGHTH double-role
//            instance; KFIX predicts s3 = 697 A + 178 B), 23 unrealizable (529 > 2k).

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
// slack depths are all v_p(f)+1 = 2 in these configs (asserted by the B_f brute cross-check).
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
  25: { f: 25, even: false, v2f: 0, depth2: 0, blocks: [],        conflicts: [3, 11],      slack: [5],         partners: [5],      witAllow: [2, 3, 5, 11] },
  26: { f: 26, even: true,  v2f: 1, depth2: 3, blocks: [3],       conflicts: [5, 53],     slack: [13],        partners: [2, 13],  witAllow: [2, 3, 5, 13, 53] },
  27: { f: 27, even: false, v2f: 0, depth2: 0, blocks: [],        conflicts: [3, 7, 19],  slack: [3],         partners: [3, 9],   witAllow: [2, 3, 7, 19] },
  29: { f: 29, even: false, v2f: 0, depth2: 0, blocks: [],        conflicts: [3, 59],     slack: [29],        partners: [],       witAllow: [2, 3, 29, 59] },
  30: { f: 30, even: true,  v2f: 1, depth2: 3, blocks: [3, 7, 11, 31], conflicts: [5, 13, 61], slack: [5],     partners: [2, 3, 5, 6, 10, 15], witAllow: [2, 3, 5, 7, 11, 13, 31, 61] },
  31: { f: 31, even: false, v2f: 0, depth2: 0, blocks: [],        conflicts: [3],         slack: [31],        partners: [],       witAllow: [2, 3, 31] },
  32: { f: 32, even: true,  v2f: 5, depth2: 7, blocks: [3, 5, 17], conflicts: [],          slack: [],          partners: [2, 4, 8, 16], witAllow: [2, 3, 5, 17] },
  // Theorem PF spot-check modes (prime f >= 29; 2f+1: 75c, 83p, 87c, 95c, 107p — all > 57 or
  // composite, so NO collision can fire; slack {f} depth 2 needs f^2 | m > 114 -> nonexistent;
  // blocks {} (elementary: (p-1)|f prime -> p-1 in {1,f} -> no odd prime); B-type needs f^2|k -> none.
  37: { f: 37, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3],        slack: [37], partners: [], witAllow: [2, 3, 37] },
  41: { f: 41, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 83],   slack: [41], partners: [], witAllow: [2, 3, 41, 83] },
  43: { f: 43, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3],        slack: [43], partners: [], witAllow: [2, 3, 43] },
  47: { f: 47, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3],        slack: [47], partners: [], witAllow: [2, 3, 47] },
  53: { f: 53, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 107],  slack: [53], partners: [], witAllow: [2, 3, 53, 107] },
  // NEW IN w122 — CFG ENTRIES for f=33/34/35/36 (w120 proof §9 next-candidates; K1587 classification
  // machine-derived; no engine-logic change vs w121). Derivation (all machine-checkable from f):
  //   blocks = {odd p: (p-1) | f} (depth D_p = v_p(f/(p-1))+1, computed by blockDepthOf);
  //   conflicts = {p = 2g+1 prime: g | f} minus blocks; slack = {odd p | f} minus blocks;
  //   partners = divisors of f greater than 1; witAllow = {2} ∪ blocks ∪ conflicts ∪ slack.
  //   f=33 = 3·11 (odd): NO flag, blocks {} ((p-1)|33 -> p in {2,4,12,34}), conflicts
  //            {3,7,23,67} (g in {1,3,11,33} -> p = 3,7,23,67; 67 = 2f+1 > 57 never fires;
  //            3-collision excluded by w113 law 1), slack {3,11} BOTH depth v+1 = 2 —
  //            3 is conflict AND slack (the f=15/f=21/f=27 double role; the w120 §9 note
  //            "slack {11}" OMITTED 3, so its dead_33 = C(7)+C(23) = 528 prediction is an
  //            UNDER-prediction: the 3-slack killer set is f-independent (patterns are of
  //            r^1; blocking at 9-cylinders depends only on v_3(f)+1 = 2) and equals the
  //            f=15 s3 set: 697 A-type + 172 B-type (9|k) = 869 deaths already);
  //            11-slack cylinder 121 > 2k unrealizable, B-type 121|k none.
  //   f=34 = 2·17 (even): flag34 (4|d pins, v2=1), blocks {3} (D_3 = v_3(17)+1 = 1),
  //            conflicts {5} (g in {1,2} -> 3 block, 5; 17->35, 34->69 not prime),
  //            slack {17} depth 2 unrealizable (289 > 2k), B-type 289|k none,
  //            2-slack depth v2(34)+2 = 3. f=26-type profile minus the 53-collision:
  //            at k=53 the 40 53-collision deaths overlap the (f-independent) b3/s2
  //            killers in 32 cases (npgl |K|=36,|C|=16,|K∩C|=12 -> 4 collision-only;
  //            gsplit |K|=60,|C|=24 -> 4 collision-only) -> dead_34 = dead_26 - 8
  //            = 5,590 predicted (w120 §9 said 5,558 = -40: OVER-subtraction corrected).
  //   f=35 = 5·7 (odd): NO flag, blocks {} ((p-1)|35 -> p in {2,6,8,36}), conflicts
  //            {3,11,71} (g in {1,5,7,35} -> 3,11,71; 71 = 2f+1 > 57 never fires),
  //            slack {5,7} both depth 2 BOTH REALIZABLE (25,49 <= 2k — the f=15-type
  //            two-realizable-slack profile), B-type at 25|k (k=50) and 49|k (k=49).
  //   f=36 = 2²·3² (even): flag36 (8|d pins, v2=2), blocks {3,5,7,13,19,37} ((p-1)|36),
  //            D_3 = v_3(18)+1 = 3 — the SECOND deep block (f=18-type; 27-cylinder
  //            blocking at e=3 realizable at k ≡ 0,1,2 mod 27), D_5 = v_5(9)+1 = 1,
  //            D_7 = v_7(6)+1 = 1, D_13 = v_13(3)+1 = 1, D_19 = v_19(2)+1 = 1,
  //            D_37 = v_37(1)+1 = 1, conflicts {73} (73 = 2f+1 > 57 never fires,
  //            73 ∤ M since prime factors of M are <= k <= 57), slack {} (3 is a block),
  //            2-slack depth v2(36)+2 = 4 (f=20-type). Monotonicity: 18 | 36 -> dead_18
  //            => dead_36; also 2,3,4,6,9,12.
  33: { f: 33, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 23, 67], slack: [3, 11], partners: [3, 11], witAllow: [2, 3, 7, 11, 23, 67] },
  34: { f: 34, even: true, v2f: 1, depth2: 3, blocks: [3], conflicts: [5], slack: [17], partners: [2, 17], witAllow: [2, 3, 5, 17] },
  35: { f: 35, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 11, 71], slack: [5, 7], partners: [5, 7], witAllow: [2, 3, 5, 7, 11, 71] },
  36: { f: 36, even: true, v2f: 2, depth2: 4, blocks: [3, 5, 7, 13, 19, 37], conflicts: [73], slack: [], partners: [2, 3, 4, 6, 9, 12, 18], witAllow: [2, 3, 5, 7, 13, 19, 37, 73] },
  // SERIES EXTENSION f=38/39/40 (f=37 is prime, done in w121) -> continuous f=2..40 at k <= 57.
  //   f=38 = 2·19 (even): IDENTICAL k<=57 profile to f=34 (flag v2=1, blocks {3} D=1, conflicts
  //            {5}, slack {19} unrealizable 361 > 2k, depth2 3; at k<=57 slack-19 and "other"-19
  //            blocking coincide at e=1, and 19^2 | m is impossible) -> COLLAPSE PREDICTION
  //            dead_38 = dead_34 = 5,590 (the 2p-family: f=26 differs only by the 53-collision
  //            = 4p+1 with p=13; f=46 will carry a 2p+1 = 47-collision; f=34/38 are clean).
  //   f=39 = 3·13 (odd): NO flag, blocks {} ((p-1)|39 -> p in {2,4,14,40}), conflicts
  //            {3,7,79} (g in {1,3,13,39} -> 3,7,79; 79 = 2f+1 > 57 never fires),
  //            slack {3,13} — 3 is conflict AND slack (4th instance of the double role:
  //            f=15/21/33/39), 13-slack unrealizable (169 > 2k). KILLER-FIX prediction:
  //            the 3-slack killer set is the same 875 instances (697 A + 178 B at 9|k)
  //            as f=15/21/33; dead_39 = |875-set ∪ C_7(444)| ∈ [1247, 1319].
  //   f=40 = 2³·5 (even): flag40 (16|d pins, v2=3), blocks {3,5,11,41} ((p-1)|40; 41 = f+1
  //            is a BLOCK prime with D_41 = v_41(1)+1 = 1 — the first f+1 block since
  //            f=36's 37; an initial CFG slip that put 41 in conflicts was CAUGHT by the
  //            engine's own B_f brute cross-check (176 rule-vs-brute violations at k=41,
  //            all p=41 m=41 sigma=+1, plus 12 missed deaths at k=42) and corrected before
  //            publication — the p = 2g+1 collision enumeration must exclude 2g | f,
  //            which is exactly the block condition), all D=1 (D_3 = v_3(20)+1 = 1,
  //            D_5 = v_5(8)+1 = 1, D_11 = v_11(4)+1 = 1), conflicts {17} only
  //            (g=8 -> 17, 16 ∤ 40; C(17) = 134 at k in {17,34,51}), slack {} (5 is a
  //            block), 2-slack depth v2(40)+2 = 5 (f=24-type; 32|m realizable at
  //            m = 96 = 2·48, k in {48,49,50} — the deepest REALIZED 2-slack so far).
  //            f=24 vs f=40 blocks differ ({3,5,7,13} vs {3,5,11,41}) -> no collapse.
  38: { f: 38, even: true, v2f: 1, depth2: 3, blocks: [3], conflicts: [5], slack: [19], partners: [2, 19], witAllow: [2, 3, 5, 19] },
  39: { f: 39, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 79], slack: [3, 13], partners: [3, 13], witAllow: [2, 3, 7, 13, 79] },
  40: { f: 40, even: true, v2f: 3, depth2: 5, blocks: [3, 5, 11, 41], conflicts: [17], slack: [], partners: [2, 4, 5, 8, 10, 20], witAllow: [2, 3, 5, 11, 17, 41] },
  // NEW IN w123 — CFG ENTRIES for f=42/44/45/46 (series extension -> continuous f=2..46 at k<=57;
  //   no engine-logic change vs w122). Derivation rules as in w122, plus the f+1-block theorem:
  //   ANY prime q = f+1 satisfies q-1 = f | f -> q is a BLOCK prime with D_q = v_q(1)+1 = 1.
  //   This corrects w122 proof §4's f=46 prediction: 2p+1 = 47 for f = 2·23 is a BLOCK
  //   (the same 2g | f trap that w122 §8 documented for f=40's 41 — re-committed in w122 §4's
  //   own next-candidate note, caught here before running, machine-verified below).
  //   f=42 = 2·3·7 (even): flag42 (4|d pins, v2=1), blocks {3,7,43} (43 = f+1 block;
  //            D_3 = v_3(21)+1 = 2 — the THIRD depth-2 block (f=30 had D_3=2);
  //            D_7 = v_7(7)+1 = 2 — the FIRST depth-2 block at 7 (49-cylinder blocking
  //            realizable at k in {49,50,51}); D_43 = 1), conflicts {5,13,29}
  //            (g in {2,6,14} -> 5,13,29; all fire: C(5)=517, C(13)=158, C(29)=40),
  //            slack {} (3,7 are blocks), 2-slack depth v2(42)+2 = 3.
  //   f=44 = 2²·11 (even): flag44 (8|d pins, v2=2), blocks {3,5,23} (D_3 = v_3(22)+1 = 1,
  //            D_5 = v_5(11)+1 = 1, D_23 = v_23(2)+1 = 1), conflicts {89} (> 57 never
  //            fires, 89 ∤ M), slack {11} depth 2 unrealizable (121 > 2k), B-type none,
  //            2-slack depth v2(44)+2 = 4.
  //   f=45 = 3²·5 (odd): NO flag, blocks {} ((p-1)|45 -> p in {2,4,6,10,16,46}),
  //            conflicts {3,7,11,19,31} (g in {1,3,5,9,15} -> all prime; C(7)=444,
  //            C(11)=222, C(19)=160, C(31)=24 expected; 3 excluded by law 1),
  //            slack {3,5} — 3-slack depth v_3(45)+1 = 3 (the SECOND depth-3 slack
  //            after f=25's 5-slack; 27-cylinder realizable at k ≡ 0,1,2 mod 27 =
  //            {27,28,29,54,55,56}), 5-slack depth 2 (25 realizable), B-type at
  //            9|k and 25|k. NOTE: KFIX does NOT transfer from f=15/21/33/39 (depth 2)
  //            — the 27-cylinder blocking (j_3=1, e=3 <= 3) adds NEW 3-slack killers;
  //            compare f=27 (v_3(27)+1 = 4, 27-cylinder realizable, 81 not).
  //   f=46 = 2·23 (even): flag46 (4|d pins, v2=1), blocks {3,47} (47 = f+1 = 2p+1
  //            prime -> BLOCK with D_47 = 1, firing as b47 killer source at
  //            k in {47,48,49}; D_3 = v_3(23)+1 = 1), conflicts {5} (g=2 -> 5;
  //            g=23 -> 47 is a block, NOT a collision — corrects w122 §4), slack {23}
  //            depth 2 unrealizable (529 > 2k), 2-slack depth v2(46)+2 = 3.
  //            2p-family refined: dead_46 = dead_34-profile + 47-block deaths only.
  42: { f: 42, even: true, v2f: 1, depth2: 3, blocks: [3, 7, 43], conflicts: [5, 13, 29], slack: [], partners: [2, 3, 6, 7, 14, 21], witAllow: [2, 3, 5, 7, 13, 29, 43] },
  44: { f: 44, even: true, v2f: 2, depth2: 4, blocks: [3, 5, 23], conflicts: [89], slack: [11], partners: [2, 4, 11, 22], witAllow: [2, 3, 5, 11, 23, 89] },
  45: { f: 45, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 11, 19, 31], slack: [3, 5], partners: [3, 5, 9, 15], witAllow: [2, 3, 5, 7, 11, 19, 31] },
  46: { f: 46, even: true, v2f: 1, depth2: 3, blocks: [3, 47], conflicts: [5], slack: [23], partners: [2, 23], witAllow: [2, 3, 5, 23, 47] },
  // NEW IN w124 — CFG ENTRIES for f=48/49/50/51/52/54/55/56/57 -> the ENTIRE f-series
  //   f=2..57 at k<=57 is complete (47/53 are w121 prime modes). Derivation rules as in
  //   w122/w123 (f+1-block theorem applied; collision enumeration excludes 2g | f).
  //   f=48 = 2⁴·3 (even): flag48 (32|d pins, v2=4), blocks {3,5,7,13,17} (all D=1),
  //            conflicts {97} (2f+1 > 57 never fires), slack {} (3 is a block),
  //            2-slack depth v2(48)+2 = 6 (f=16-type; 64 | m realizable at
  //            m = 64 = 2·32, k in {32,33,34} gsplit — the deepest REALIZED 2-slack).
  //   f=49 = 7² (odd): NO flag, blocks {}, conflicts {3} only (g in {1,7,49} ->
  //            3,15,99; 3-collision excluded by law 1), slack {7} depth v_7(49)+1 = 3
  //            — the THIRD depth-3 slack (f=25's 5, f=45's 3, now 7); 49-cylinder
  //            realizable at k in {49,50,51}, B-type at 49|k (k=49).
  //   f=50 = 2·5² (even): flag50 (4|d pins, v2=1), blocks {3,11} (D_3 = v_3(25)+1 = 1,
  //            D_11 = v_11(5)+1 = 1), conflicts {5,101} (5 is conflict AND slack —
  //            the f=30 double role at depth 3; 101 = 2f+1 > 57 never fires),
  //            slack {5} depth v_5(50)+1 = 3 (f=25-type: 125 ∈ sD impossible,
  //            25 realizable at k ≡ 0,1,2 mod 25, B-type at 25|k),
  //            2-slack depth v2(50)+2 = 3.
  //   f=51 = 3·17 (odd): NO flag, blocks {}, conflicts {3,7,103} (103 > 57),
  //            slack {3,17} — 3 is conflict AND slack depth 2 (the FIFTH double-role
  //            instance: 15/21/33/39/51; KFIX predicts s3 = 697 A + 178 B),
  //            17 unrealizable (289 > 2k).
  //   f=52 = 2²·13 (even): flag52 (8|d pins, v2=2), blocks {3,5,53} (53 = f+1 —
  //            the FOURTH f+1-block instance: 40→41, 42→43, 46→47, 52→53;
  //            D_53 = 1, fires at k in {53,54,55}; D_3 = v_3(26)+1 = 1,
  //            D_5 = v_5(13)+1 = 1),
  //            conflicts {} — NO conflict primes (3rd instance after f=16/32),
  //            slack {13} unrealizable (169 > 2k), 2-slack depth v2(52)+2 = 4.
  //   f=54 = 2·3³ (even): flag54 (4|d pins, v2=1), blocks {3,7,19} with
  //            D_3 = v_3(27)+1 = 4 — THE DEEPEST BLOCK SO FAR (f=18/36 had D_3=3);
  //            realized depth 3 (27-cylinder at k ≡ 0,1,2 mod 27; 81 | m impossible
  //            at k<=57), D_7 = v_7(9)+1 = 1, D_19 = v_19(3)+1 = 1,
  //            conflicts {5,13,37,109} (109 > 57; C(5), C(13), C(37) all fire),
  //            slack {} (3 is a block), 2-slack depth v2(54)+2 = 3.
  //   f=55 = 5·11 (odd): NO flag, blocks {}, conflicts {3,11,23} (all fire:
  //            C(11) = 222, C(23) = 84), slack {5,11} — 5 realizable depth 2
  //            (KFIX-5 predicts s5 = 280, 3rd instance after f=15/45),
  //            11 unrealizable (121 > 2k), B-type at 25|k.
  //   f=56 = 2³·7 (even): flag56 (16|d pins, v2=3), blocks {3,5,29} (D_29 = v_29(2)+1
  //            = 1, fires at k in {29,30,31,58..}; D_3 = 1, D_5 = 1),
  //            conflicts {17,113} (113 > 57; C(17) = 134 fires),
  //            slack {7} depth 2 realizable (49-cylinder at k in {49,50,51},
  //            B-type at 49|k), 2-slack depth v2(56)+2 = 5.
  //   f=57 = 3·19 (odd): NO flag, blocks {}, conflicts {3,7} (C(7) = 444 fires),
  //            slack {3,19} — 3 is conflict AND slack depth 2 (the SIXTH
  //            double-role instance; KFIX predicts s3 = 697 A + 178 B),
  //            19 unrealizable (361 > 2k).
  48: { f: 48, even: true, v2f: 4, depth2: 6, blocks: [3, 5, 7, 13, 17], conflicts: [97], slack: [], partners: [2, 3, 4, 6, 8, 12, 16, 24], witAllow: [2, 3, 5, 7, 13, 17, 97] },
  49: { f: 49, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3], slack: [7], partners: [7], witAllow: [2, 3, 7] },
  50: { f: 50, even: true, v2f: 1, depth2: 3, blocks: [3, 11], conflicts: [5, 101], slack: [5], partners: [2, 5, 10, 25], witAllow: [2, 3, 5, 11, 101] },
  51: { f: 51, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 103], slack: [3, 17], partners: [3, 17], witAllow: [2, 3, 7, 17, 103] },
  52: { f: 52, even: true, v2f: 2, depth2: 4, blocks: [3, 5, 53], conflicts: [], slack: [13], partners: [2, 4, 13, 26], witAllow: [2, 3, 5, 13, 53] },
  54: { f: 54, even: true, v2f: 1, depth2: 3, blocks: [3, 7, 19], conflicts: [5, 13, 37, 109], slack: [], partners: [2, 3, 6, 9, 18, 27], witAllow: [2, 3, 5, 7, 13, 19, 37] },
  55: { f: 55, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 11, 23], slack: [5, 11], partners: [5, 11], witAllow: [2, 3, 5, 11, 23] },
  56: { f: 56, even: true, v2f: 3, depth2: 5, blocks: [3, 5, 29], conflicts: [17, 113], slack: [7], partners: [2, 4, 7, 8, 14, 28], witAllow: [2, 3, 5, 7, 17, 29] },
  57: { f: 57, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7], slack: [3, 19], partners: [3, 19], witAllow: [2, 3, 7, 19] },
  62: { f: 62, even: true, v2f: 1, depth2: 3, blocks: [3], conflicts: [5], slack: [31], partners: [2, 31], witAllow: [2, 3, 5, 31] },
  63: { f: 63, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 19, 43], slack: [3, 7], partners: [3, 7, 9, 21], witAllow: [2, 3, 7, 19, 43] },
  64: { f: 64, even: true, v2f: 6, depth2: 8, blocks: [3, 5, 17], conflicts: [], slack: [], partners: [2, 4, 8, 16, 32], witAllow: [2, 3, 5, 17] },
  65: { f: 65, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 11], slack: [5, 13], partners: [5, 13], witAllow: [2, 3, 5, 11, 13] },
  66: { f: 66, even: true, v2f: 1, depth2: 3, blocks: [3, 7, 23, 67], conflicts: [5, 13], slack: [11], partners: [2, 3, 6, 11, 22, 33], witAllow: [2, 3, 5, 7, 11, 13, 23, 67] },
  67: { f: 67, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3], slack: [67], partners: [], witAllow: [2, 3, 67] },
  68: { f: 68, even: true, v2f: 2, depth2: 4, blocks: [3, 5], conflicts: [137], slack: [17], partners: [2, 4, 17, 34], witAllow: [2, 3, 5, 17, 137] },
  69: { f: 69, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 47], slack: [3, 23], partners: [3, 23], witAllow: [2, 3, 7, 23, 47] },
  70: { f: 70, even: true, v2f: 1, depth2: 3, blocks: [3, 11, 71], conflicts: [5, 29], slack: [5, 7], partners: [2, 5, 7, 10, 14, 35], witAllow: [2, 3, 5, 7, 11, 29, 71] },
  71: { f: 71, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3], slack: [71], partners: [], witAllow: [2, 3, 71] },
  72: { f: 72, even: true, v2f: 3, depth2: 5, blocks: [3, 5, 7, 13, 19, 37, 73], conflicts: [17], slack: [], partners: [2, 3, 4, 6, 8, 9, 12, 18, 24, 36], witAllow: [2, 3, 5, 7, 13, 17, 19, 37, 73] },
  73: { f: 73, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3], slack: [73], partners: [], witAllow: [2, 3, 73] },
  74: { f: 74, even: true, v2f: 1, depth2: 3, blocks: [3], conflicts: [5], slack: [37], partners: [2, 37], witAllow: [2, 3, 5, 37] },
  75: { f: 75, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 11, 31], slack: [3, 5], partners: [3, 5, 15, 25], witAllow: [2, 3, 5, 7, 11, 31] },
  76: { f: 76, even: true, v2f: 2, depth2: 4, blocks: [3, 5], conflicts: [], slack: [19], partners: [2, 4, 19, 38], witAllow: [2, 3, 5, 19] },
  77: { f: 77, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 23], slack: [7, 11], partners: [7, 11], witAllow: [2, 3, 7, 11, 23] },
  78: { f: 78, even: true, v2f: 1, depth2: 3, blocks: [3, 7, 79], conflicts: [5, 13, 53], slack: [13], partners: [2, 3, 6, 13, 26, 39], witAllow: [2, 3, 5, 7, 13, 53, 79] },
  79: { f: 79, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3], slack: [79], partners: [], witAllow: [2, 3, 79] },
  80: { f: 80, even: true, v2f: 4, depth2: 6, blocks: [3, 5, 11, 17, 41], conflicts: [], slack: [], partners: [2, 4, 5, 8, 10, 16, 20, 40], witAllow: [2, 3, 5, 11, 17, 41] },
  81: { f: 81, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 19], slack: [3], partners: [3, 9, 27], witAllow: [2, 3, 7, 19] },
  82: { f: 82, even: true, v2f: 1, depth2: 3, blocks: [3, 83], conflicts: [5], slack: [41], partners: [2, 41], witAllow: [2, 3, 5, 41] },
  // NEW IN w132 — CFG ENTRIES for f=83..96 (w131 promotion; per-f derivation notes):
  //   f=83 (prime): blocks {} (no even divisor of 83), conflicts {3} (g=1; 167 = 2f+1 omitted),
  //            slack {83} depth 2 unrealizable (6889 > 2k) -> PF profile, dead_83 = 0 predicted.
  //   f=84 = 2^2·3·7 (even): flag84 (4|d pins, v2=2), blocks {3,5,7,13,29,43} (p-1 in
  //            {2,4,6,12,28,42} | 84; D_3 = v_3(42)+1 = 2, D_7 = v_7(14)+1 = 2, others D=1),
  //            conflicts {} (all 2g+1 primes with g|84 are blocks — the f=42 C5/C13/C29
  //            role-swap: killers now), slack {} (3,7 are blocks) — PURE BLOCK type (f=80 next).
  //   f=85 = 5·17 (odd): blocks {}, conflicts {3,11} (g in {1,5} -> 3,11; 171 = 2f+1 omitted),
  //            slack {5,17} — 5 depth 2 realizable (25-cylinder, B at 25|k), 17 unrealizable
  //            (289 > 122). Profile = f=5/25/65 -> 5-family member, dead_85 = 590 predicted.
  //   f=86 = 2·43 (even): flag86, blocks {3}, conflicts {5} (g=2; 173 omitted), slack {43}
  //            unrealizable. Profile = f=34/74/82 -> 2p-family, dead_86 = 5,590/6,002 predicted.
  //   f=87 = 3·29 (odd): blocks {}, conflicts {3,7,59} (g in {1,3,29} -> 3,7,59; 59 = 2·29+1
  //            FIRES at k=59 — the (87,93) split window), slack {3,29} — 3 depth 2, 29
  //            unrealizable. dead_87 = 1,267/1,291 predicted (only-87 = 24 at k=59).
  //   f=88 = 2^3·11 (even): flag88 (8|d pins, v2=3), blocks {3,5,23,89} (89 = f+1 prime —
  //            f+1-block theorem; inert at k<=61, window k>=88), conflicts {17} (g=8; fires
  //            at k=17), slack {11} depth 2 (121-cylinder needs k>=61: k=61 row only).
  //   f=89 (prime): blocks {}, conflicts {3} (179 omitted), slack {89} -> PF, dead_89 = 0.
  //   f=90 = 2·3^2·5 (even): flag90, blocks {3,7,11,19,31} (p-1 in {2,6,10,18,30} | 90;
  //            D_3 = v_3(45)+1 = 3 — the second D=3 block after f=18), conflicts {5,13,37,61}
  //            (g in {2,6,18,30}; 61 = 2·30+1 FIRES at k=61), slack {5} — 5 is CONFLICT AND
  //            SLACK (double-role, same as f=30: v_5(90)+1 = 2, 25-cylinder window
  //            k in {25,26,27,50,51,52}, B-type at 25|k). f=30 superset: b19 + C37 + the
  //            deeper D_3 are the only-90 additions. [initial CFG slip had slack {} —
  //            CAUGHT by the B_f battery as 602 p=5 blocking violations + 62 D-violations
  //            at exactly the 25-cylinder ks; the truth side is CFG-independent so the
  //            dead counts were unaffected]
  //   f=91 = 7·13 (odd): blocks {}, conflicts {3} (g in {7,13} -> 15,27 composite),
  //            slack {7,13} — 7 depth 2 realizable (49-cylinder k in {49,50,51}, B at 49|k),
  //            13 unrealizable. dead_91 = 216 predicted (= f=77's 300 minus C(23):84).
  //   f=92 = 2^2·23 (even): flag92, blocks {3,5,47}, conflicts {} (all 2g+1 primes are
  //            blocks), slack {23} unrealizable (529 > 122).
  //   f=93 = 3·31 (odd): blocks {}, conflicts {3,7} (g in {1,3}; 63,187 composite),
  //            slack {3,31} — 3 depth 2, 31 unrealizable. Profile = f=87 minus C59 ->
  //            dead_93 = 1,267 both universes (D_87 = D_93 at k<=57).
  //   f=94 = 2·47 (even): flag94, blocks {3}, conflicts {5} (189 omitted), slack {47}
  //            unrealizable. Profile = f=34/74/82/86 -> dead_94 = 5,590/6,002 predicted.
  //   f=95 = 5·19 (odd): blocks {}, conflicts {3,11} (g in {1,5}; 191 omitted), slack {5,19}
  //            — 5 realizable, 19 unrealizable. Profile = f=5/25/65/85 -> dead_95 = 590.
  //   f=96 = 2^5·3 (even): flag96 (32|d pins, v2=5), blocks {3,5,7,13,17,97} (97 = f+1 prime,
  //            inert at k<=61), conflicts {} (all 2g+1 primes are blocks), slack {}.
  //            Profile = f=48 (blocks {3,5,7,13,17}) + b97 inert -> D_48 = D_96 predicted
  //            (6,631/7,095), 2-slack depth v2(96)+2 = 7 (2^7 = 128 > 2·61: no new cylinders).
  83: { f: 83, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3], slack: [83], partners: [], witAllow: [2, 3, 83] },
  84: { f: 84, even: true, v2f: 2, depth2: 4, blocks: [3, 5, 7, 13, 29, 43], conflicts: [], slack: [], partners: [2, 3, 4, 6, 7, 12, 14, 21, 28, 42], witAllow: [2, 3, 5, 7, 13, 29, 43] },
  85: { f: 85, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 11], slack: [5, 17], partners: [5, 17], witAllow: [2, 3, 5, 11, 17] },
  86: { f: 86, even: true, v2f: 1, depth2: 3, blocks: [3], conflicts: [5], slack: [43], partners: [2, 43], witAllow: [2, 3, 5, 43] },
  87: { f: 87, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7, 59], slack: [3, 29], partners: [3, 29], witAllow: [2, 3, 7, 29, 59] },
  88: { f: 88, even: true, v2f: 3, depth2: 5, blocks: [3, 5, 23, 89], conflicts: [17], slack: [11], partners: [2, 4, 8, 11, 22, 44], witAllow: [2, 3, 5, 11, 17, 23, 89] },
  89: { f: 89, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3], slack: [89], partners: [], witAllow: [2, 3, 89] },
  90: { f: 90, even: true, v2f: 1, depth2: 3, blocks: [3, 7, 11, 19, 31], conflicts: [5, 13, 37, 61, 181], slack: [5], partners: [2, 3, 5, 6, 9, 10, 15, 18, 30, 45], witAllow: [2, 3, 5, 7, 11, 13, 19, 31, 37, 61, 181] },
  91: { f: 91, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3], slack: [7, 13], partners: [7, 13], witAllow: [2, 3, 7, 13] },
  92: { f: 92, even: true, v2f: 2, depth2: 4, blocks: [3, 5, 47], conflicts: [], slack: [23], partners: [2, 4, 23, 46], witAllow: [2, 3, 5, 23, 47] },
  93: { f: 93, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 7], slack: [3, 31], partners: [3, 31], witAllow: [2, 3, 7, 31] },
  94: { f: 94, even: true, v2f: 1, depth2: 3, blocks: [3], conflicts: [5], slack: [47], partners: [2, 47], witAllow: [2, 3, 5, 47] },
  95: { f: 95, even: false, v2f: 0, depth2: 0, blocks: [], conflicts: [3, 11], slack: [5, 19], partners: [5, 19], witAllow: [2, 3, 5, 11, 19] },
  96: { f: 96, even: true, v2f: 5, depth2: 7, blocks: [3, 5, 7, 13, 17, 97], conflicts: [], slack: [], partners: [2, 3, 4, 6, 8, 12, 16, 24, 32, 48], witAllow: [2, 3, 5, 7, 13, 17, 97] },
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
// slack depth (K1587 (v), w109's f=9 form, now uniform): v_p(f) + 1. All w116 configs had
// v_p(f) = 1 for their slack primes (depth 2); f=25 has v_5(25)+1 = 3 and f=27 has the
// record v_3(27)+1 = 4 (Lemma FIL of the B_f proof: the f-power image of 1+p^sZ is
// 1+p^{s+v_p(f)}Z, so a pinned slack prime blocks up to e <= max(j_p, v_p(f)+1)).
function slackDepthOf(f, p) { return vOf(p, f) + 1; }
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
    return c.sigma === eps.get(p) && e <= Math.min(aOf(p), Math.max(j, slackDepthOf(cfg.f, p)));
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
        const ev = vOf(p, c.m);
        if (ev <= jp_p || ev > slackDepthOf(cfg.f, p)) continue;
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
  out.push('# w128 Theorem D' + F + ' (generalized engine): dead_' + F + ' <=> ' + (cfg.even ? 'flag_' + F + ' ∨ ' : '') + 'killer_' + F + ' ∨ collision_' + F);
  out.push('# blocks {' + cfg.blocks.join(',') + '} conflicts {' + cfg.conflicts.join(',') + '} slack {' + cfg.slack.join(', ') + '} (depth 2)' + (cfg.even ? ' 2-slack depth ' + cfg.depth2 + ' flag mod 2^' + (cfg.v2f + 1) : ' (odd f: no flag, no 2-slack)'));
  const formTerms = [(cfg.even ? 'flag' : ''), (cfg.even ? 'tw2' : '')].concat(cfg.blocks.map(p => { const D = blockDepthOf(cfg.f, p); const lst = []; for (let ee = 1; ee <= D; ee++) lst.push('A' + Math.pow(p, ee)); return 'tw' + p + '(' + lst.join('/') + ' off' + (D > 1 ? ', blockDepth=' + D : '') + ')'; }), cfg.conflicts.map(p => 'tw' + p + 'c(A' + p + '∧nsA' + p + ' off ∧ ' + p + '|k)'), cfg.slack.map(p => 'tw' + p + 's(pin-aware j>=1 ∧ j<v_' + p + '(m)<=v_' + p + '(f)+1 ∧ σ=ε_' + p + ')')).filter(t => t);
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
                if (j >= 1 && j < e && e <= slackDepthOf(cfg.f, p) && c.sigma === eps.get(p)) { src.slack[p] = true; hasSrc = true; }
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
else { console.error('usage: node w132.js d8|d10|d11|d13|d14..d20|d25..d27|d29..d36|d37..d40|d42|d44..d46|d48..d52|d54..d57|d62..d69|d70..d96 [kmin] [kmax]'); process.exit(1); }
