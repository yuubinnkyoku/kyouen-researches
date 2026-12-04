#!/usr/bin/env node
// w105.js — Witness calculus (Theorem W) + f=2 collapse table extension (k=37..160, incl. k=121).
//
// Builds on w102.js (K1581, theorem LDC). Core pattern/pin/cylinder/LDC logic is ported unchanged
// from research/experiments/w102-local-dodge-criterion-20261203/w102.js; the enumeration loop is
// restructured (incremental fiber aggregation, no per-class string retention) for large k, and all
// witness-calculus / collapse-table checks are new.
//
// NEW THEOREM (proved in proof.md, machine-verified here):
//   Theorem W (witness calculus), for every realized pattern (both sides, k >= 4), prime p | M:
//     p = 2: witness-2 <=> tw2          (K1578 prop W + K1581 theorem C(i))
//     p = 3: witness-3 <=> tw3          (K1581 theorem C(ii))
//     p = 5: witness-5 <=> tw5 <=> (5 | k and 5 unpinned)   [NEW: 5 ∤ k => 5 never a witness,
//            closing the K1581 theorem C(iii) gap; witness-5 <=> tw5 now fully universal]
//     p >= 7: witness-p <=> (p pinned with eps_p = -1 and p ≡ 3 (mod 4)); in particular
//            witness-p => forcing and witness-p => p | k. This also supplies the inclusion
//            direction of theorem L'' (hunger witnesses ⊆ {2,3,5}): the published K1581 proof
//            of L'' only established existence of a witness in {2,3,5}.
//   Mechanism (fiber dichotomy, proof.md §2): for unpinned p, M = p^a * M', reduced fiber F':
//     p ∤ k: all cylinders with p | m have sigma = +1 (B-type needs p | d | k) and only exclude
//            classes ≡ 1 (mod p); so F_rho ≅ F' for every rho not ≡ 1 (mod p). F' ≠ ∅ gives a
//            surviving class at any rho ∈ QR(p) \ {1} (nonempty for p >= 5); F' = ∅ forces all
//            fiber classes ≡ 1 (mod p). Either way p is not a witness.
//     p | k: A_p and B_p both off (unpinned) exclude rho ≡ ±1 (mod p); F ≅ F' × {rho not ≡ ±1};
//            F' ≠ ∅ gives a surviving class at any rho ∈ QR(p) \ {±1} (nonempty for p >= 7).
//     pinned: eps_p = +1 => classes ≡ 1 ∈ QR(p); eps_p = -1 needs B/eps^n on with p | d (so
//            p | k), classes ≡ -1 (mod p), non-square iff p ≡ 3 (mod 4), and that ns-on pin
//            with p ≡ 3 (mod 4) | d makes the pattern forcing.
//
// NEW DATA (f=2 collapse table, theorem Q of K1576):
//   collapse_f2(k) = #{f=1 patterns P : fiber(P) ∩ QR(M) ≠ ∅} = #alive patterns.
//   Minimal period T(k) of the f=2 pattern map p ↦ pattern_1(p^2): lcm of effective moduli of
//   the non-constant coordinates:
//     [x² ≡ 1 (mod m)] on units: strip 2^a (a ≤ 3), 2^a → 2^(a-1) (a ≥ 4), strip 3^1, else p^b;
//     [x² ≡ −1 (mod m)]: constant 0 if 4 | m or some p ≡ 3 (mod 4) | m, else ∏ p^b (p ≡ 1 mod 4).
//   Flip-merge pairs (Merge Lemma, K1573) among alive patterns: (A_k, B_k) = (1,0) ↔ (0,2)
//   (NPGL) and (ε^s_k, ε^n_k) = (1,0) ↔ (0,1) for odd k (GSPLIT).
//   Regression: published collapse k=4..36 (K1573/K1576), periods k=29..36, flip pairs
//   k=5: 1/1, k=13: 2/2, k=17: 4/6, k=29: 6/6.
//
// Modes:
//   node w105.js full <kmin> <kmax>   — w102 LDC battery (regression) + witness calculus + collapse table
//   Output: per-k lines, then summaries; any mismatch is a VIOLATION line.

function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function powmod(b, e, m) { b = ((b % m) + m) % m; let r = 1; while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e >>= 1; } return r; }
function primeFactors(n) { const s = new Set(); let m = n; for (let i = 2n; i * i <= m; i++) { if (m % i === 0n) { s.add(i); while (m % i === 0n) m /= i; } } if (m > 1n) s.add(m); return [...s]; }
function splitD(k) { const s = []; for (let d = 2; d <= k; d++) { for (let t = 1; t * d <= k; t++) { const rem = k - t * d; if (rem >= 0 && rem <= 2) { s.push(d); break; } } } return s; }
function nsDK(k) { const s = []; for (let d = 2; d <= k; d++) if (k % d === 0) s.push(d); return s; }
function lcmArr(arr) { let l = 1; for (const d of arr) l = l / gcdSmall(l, d) * d; return l; }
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
function rho2(a) { return a <= 1 ? 1 : (a === 2 ? 2 : 3); }

// on-pins (w101/w102, unchanged)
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
// dead-forcing flag (w100 prop R rule, unchanged)
function forcingFlag(side, k, sD, nD, pat) {
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    for (let i = 0; i < nD3.length; i++) if (pat[sD3.length + i] === '2') {
      const d = nD3[i];
      if (d % 4 === 0) return true;
      for (const p of primeFactors(BigInt(d))) if (p !== 2n && p % 4n === 3n) return true;
    }
  } else {
    for (let i = 0; i < nD.length; i++) if (pat[sD.length + i] === '1') {
      const d = nD[i];
      if (d % 2 === 0) return true;
      for (const p of primeFactors(BigInt(d))) if (p !== 2n && p % 4n === 3n) return true;
    }
  }
  return false;
}
// per-prime pin state (w102, unchanged)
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
    jp.set(p, j);
    eps.set(p, p === 2 ? 1 : e);
  }
  return { jp, eps };
}
// off-cylinders (w102, unchanged)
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
// strictlyBlocked (w102, unchanged)
function strictlyBlocked(c, p, jp, eps, J2) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (c.sigma === 1) return e <= J2;
    return e === 1;
  }
  const j = jp.get(p);
  if (j >= 1) return (c.sigma === eps.get(p)) && (e <= j);
  return (p === 3 && c.sigma === 1 && e === 1);
}
// LDC death predicate (w102, unchanged)
function ldcDead(side, k, sD, nD, pat, M, pins) {
  const st = pinState(M, pins);
  if (!st) return { dead: false, kind: 'none', killers: [], conflict: false };
  const { jp, eps } = st;
  const a2 = vOf(2, M);
  const J2 = Math.max(jp.get(2), rho2(a2));
  const cyls = cylinders(side, k, sD, nD, pat);
  const killers = [];
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlocked(c, p, jp, eps, J2)) { allb = false; break; }
    }
    if (allb) killers.push(c);
  }
  let conflict = false;
  if ((jp.get(5) || 0) === 0 && primePowerFactorsNum(M).some(x => x.p === 5)) {
    let hasPlus = false, hasMinus = false;
    for (const c of cyls) {
      if (vOf(5, c.m) !== 1) continue;
      let allb = true;
      for (const { p } of primePowerFactorsNum(c.m)) {
        if (p === 5) continue;
        if (!strictlyBlocked(c, p, jp, eps, J2)) { allb = false; break; }
      }
      if (allb) { if (c.sigma === 1) hasPlus = true; else hasMinus = true; }
    }
    conflict = hasPlus && hasMinus;
  }
  const dead = killers.length > 0 || conflict;
  return { dead, kind: killers.length > 0 ? 'killer' : (conflict ? 'conflict' : 'none'), killers, conflict };
}
// trivial witness conditions (w101/w102, unchanged semantics)
function trivialWits(side, k, sD, nD, pat, M, L) {
  let tw3 = false, tw2 = false, tw5 = false;
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    const i3 = sD3.indexOf(3); if (i3 >= 0 && pat[i3] === '0') tw3 = true;
    const i4 = sD3.indexOf(4); if (i4 >= 0 && pat[i4] === '0') tw2 = true;
    const i8 = sD3.indexOf(8); if (i8 >= 0 && pat[i8] === '0' && vOf(2, L) >= 3) tw2 = true;
    const i5 = sD3.indexOf(5), j5 = nD3.indexOf(5);
    if (i5 >= 0 && pat[i5] === '0' && j5 >= 0 && pat[sD3.length + j5] === '0') tw5 = true;
  } else {
    const i3 = sD.indexOf(3); if (i3 >= 0 && pat[i3] === '0') tw3 = true;
    const i2 = sD.indexOf(2); if (i2 >= 0 && pat[i2] === '0') tw2 = true;
    const i4 = sD.indexOf(4); if (i4 >= 0 && pat[i4] === '0' && vOf(2, M) >= 3) tw2 = true;
    const i5 = sD.indexOf(5), j5 = nD.indexOf(5);
    if (i5 >= 0 && pat[i5] === '0' && j5 >= 0 && pat[sD.length + j5] === '0') tw5 = true;
  }
  return { tw3, tw2, tw5 };
}

// ---- w105 additions ----

// is r a square in the p-component of (Z/M)* (same criterion as w102 witnessPrimes)
function isSquareAt(r, p, M) {
  if (p === 2) {
    const v2 = vOf(2, M);
    if (v2 <= 1) return true;
    if (v2 === 2) return r % 4 === 1;
    return r % 8 === 1;
  }
  return powmod(r % p, (p - 1) / 2, p) === 1;
}
// effective modulus of [x^2 ≡ 1 (mod m)] on units (1 = constant on units)
function effA(m) {
  let e = 1;
  for (const { p, a } of primePowerFactorsNum(m)) {
    if (p === 2) { if (a >= 4) e *= Math.pow(2, a - 1); }
    else if (p === 3) { if (a >= 2) e *= Math.pow(3, a); }
    else e *= Math.pow(p, a);
  }
  return e;
}
// effective modulus of [x^2 ≡ -1 (mod m)] on units (null = constant 0)
function effB(m) {
  let e = 1;
  for (const { p, a } of primePowerFactorsNum(m)) {
    if (p === 2) { if (a >= 2) return null; }
    else {
      if (p % 4 === 3) return null;
      e *= Math.pow(p, a);
    }
  }
  return e;
}
// minimal period of the f=2 pattern map p -> pattern_1(p^2): lcm of non-constant coordinate eff moduli
function f2Period(side, k, sD, nD) {
  let T = 1;
  if (side === 'npgl') {
    for (const d of sD) if (d >= 3) { const e = effA(d); T = T / gcdSmall(T, e) * e; }
    for (const d of nD) if (d >= 3) { const e = effB(d); if (e) T = T / gcdSmall(T, e) * e; }
  } else {
    for (const d of sD) { const e = effA(2 * d); T = T / gcdSmall(T, e) * e; }
    for (const d of nD) { const e = effB(2 * d); if (e) T = T / gcdSmall(T, e) * e; }
  }
  return T;
}

// published regression tables (K1573 k=4..28, K1576 k=29..36)// ground truth: research/experiments/w95b-primepower-f2-pattern-20261203/outputs/w95b_patterns.txt (k=4..28)
// and research/knowledge/items/K1576-f2-outofsample-k2936.md (k=29..36). NOTE: the comma list inside the
// K1573 item title is a garbled transcription of the w95b table; w95b_patterns.txt is authoritative.
const PUB_COLLAPSE = {
  npgl: { 4:1,5:2,6:2,7:4,8:2,9:4,10:4,11:8,12:4,13:6,14:4,15:8,16:8,17:12,18:8,19:8,20:8,21:8,22:8,23:8,24:4,25:8,26:9,27:18,28:12,29:18,30:8,31:8,32:12,33:12,34:18,35:16,36:16 },
  gsplit: { 4:1,5:2,6:2,7:4,8:4,9:8,10:8,11:8,12:4,13:6,14:4,15:8,16:12,17:18,18:12,19:8,20:8,21:8,22:8,23:8,24:8,25:16,26:18,27:18,28:12,29:18,30:8,31:8,32:16,33:16,34:24,35:16,36:16 }
};
const PUB_PERIOD = {
  npgl: { 4:1,5:5,6:5,7:35,8:7,9:63,10:45,11:495,12:55,13:143,14:91,15:455,16:280,17:680,18:1224,19:2907,20:855,21:665,22:385,23:1771,24:253,25:575,26:325,27:8775,28:2457,29:5481,30:1015,31:4495,32:2480,33:5456,34:2992,35:6545,36:5355 },
  gsplit: { 4:1,5:5,6:5,7:35,8:56,9:504,10:360,11:495,12:55,13:143,14:91,15:455,16:560,17:1360,18:2448,19:2907,20:855,21:665,22:385,23:1771,24:2024,25:4600,26:2600,27:8775,28:2457,29:5481,30:1015,31:4495,32:4960,33:10912,34:5984,35:6545,36:5355 }
};
const PUB_FLIPS = { 5: [1, 1], 13: [2, 2], 17: [4, 6], 29: [6, 6] }; // [npgl, gsplit]; all other k=4..36: [0,0]

// Theorem FM (flip-merge existence, proved in proof.md §4):
//   Merge-Lemma flip pairs among alive patterns exist <=> k is a prime ≡ 1 (mod 4).
//   In that case the flip is a bijection alive-(1,0) <-> alive-(0,2) (NPGL) resp. (0,1) (GSPLIT),
//   so #pairs = #alive-(1,0) = #alive-(0,2) >= 1 (the all-A-on pattern and its flip).
//   Obstructions: composite k (or k = 2m, m >= 3): a proper divisor d >= 3 of k forces B_d (resp.
//   eps^n_d) to flip together with B_k, so the flip vector is unrealizable; 4 | k: s ≡ −1 (mod 4)
//   non-square at 2; prime p ≡ 3 (mod 4): s ≡ −1 (mod p) non-square (Euler). Existence for prime
//   p ≡ 1 (mod 4): CRT t' ≡ t (mod Λ'), (t+Λ'u)² ≡ −1 (mod p) has discriminant −4Λ'², solvable
//   iff −1 ∈ QR(p).
function isPrimeK(n) { if (n < 2) return false; for (let i = 2; i * i <= n; i++) if (n % i === 0) return false; return true; }

function runFull(kmin, kmax) {
  const out = [];
  out.push('# w105 full: w102 LDC battery (regression) + witness calculus (Theorem W) + f=2 collapse table (theorem Q).');
  out.push('# witness calculus: wit2<=>tw2, wit3<=>tw3, wit5<=>tw5, p>=7: witp <=> (eps_p=-1 & p≡3 mod 4);');
  out.push('#   p>=7 witness => forcing; non-forcing witnesses ⊆ {2,3,5}; witness-p (p>=5) => p | k; tw* => dead (prop W).');
  out.push('# collapse table: collapse_f2 = #alive patterns; period = minimal period of p -> pattern_1(p^2);');
  out.push('#   flips = Merge-Lemma pairs among alive patterns ((A_k,B_k) (1,0)<->(0,2) npgl / odd-k gsplit (1,0)<->(0,1)).');
  out.push('# regression: k=4..36 collapse (K1573/K1576), k=29..36 periods, flip pairs k=5/13/17/29.');
  out.push('');
  let nRealized = 0, nNonForcing = 0, ldcOK = 0, ldcBad = 0;
  let deadTotal = 0, forcingTotal = 0, starvTotal = 0;
  let killerCount = 0, conflictCount = 0, bKillers = 0;
  let dViol = 0, killerNoTrivial = 0, conflictNoTw5 = 0;
  let wit2Bad = 0, wit3Bad = 0, wit5Bad = 0, wit7Bad = 0, wit7NoForcing = 0, witBigNoK = 0;
  let starveWitnessOutside235 = 0, twAliveViol = 0, forcingWitnessBadClass = 0, pinNull = 0;
  let tw2Count = 0, tw3Count = 0, tw5Count = 0, wit5Count = 0, wit7Count = 0;
  let pubCollapseBad = 0, pubPeriodBad = 0, pubFlipBad = 0, fmBad = 0;
  const witPrimeDist = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const primesM = primeFactors(BigInt(M)).map(Number);
      // coprime flags sieve
      const flags = new Uint8Array(M + 1).fill(1);
      flags[0] = 0;
      for (const { p } of primePowerFactorsNum(M)) { for (let j = p; j <= M; j += p) flags[j] = 0; }
      // single pass: aggregate fibers incrementally (size, qr count, per-prime "seen a square" flags)
      const fiber = new Map(); // pat -> {size, qr, seen:Set of primes with a square fiber class}
      for (let i = 1; i <= M; i++) {
        if (!flags[i]) continue;
        const pat = side === 'npgl' ? patternN(k, 1, sD, nD, i) : patternG(k, 1, sD, nD, i);
        let e = fiber.get(pat);
        if (!e) { e = { size: 0, qr: 0, seen: new Set() }; fiber.set(pat, e); }
        e.size++;
        let allSq = true;
        for (const p of primesM) {
          if (isSquareAt(i, p, M)) e.seen.add(p); else allSq = false;
        }
        if (allSq) e.qr++;
      }
      let dHere = 0, fHere = 0, sHere = 0, killHere = 0, confHere = 0, aliveHere = 0, flipHere = 0;
      const aliveSet = new Set();
      for (const [pat, e] of fiber) {
        nRealized++;
        const pins = onPins(side, k, sD, nD, pat);
        const forcing = forcingFlag(side, k, sD, nD, pat);
        const dead = e.qr === 0;
        const tw = trivialWits(side, k, sD, nD, pat, M, L);
        if (tw.tw2) tw2Count++; if (tw.tw3) tw3Count++; if (tw.tw5) tw5Count++;
        if ((tw.tw2 || tw.tw3 || tw.tw5) && !dead) {
          twAliveViol++;
          out.push('# TW-ALIVE VIOLATION k=' + k + ' ' + side + ' pat=' + pat);
        }
        if (!dead) { aliveHere++; aliveSet.add(pat); continue; }
        dHere++; deadTotal++;
        // witness set: primes of M with NO square fiber class
        const wit = primesM.filter(p => !e.seen.has(p)).map(String);
        const wit2 = wit.includes('2'), wit3 = wit.includes('3'), wit5 = wit.includes('5');
        if (wit2 !== tw.tw2) { wit2Bad++; out.push('# WIT2-MISMATCH k=' + k + ' ' + side + ' pat=' + pat + ' wit2=' + wit2 + ' tw2=' + tw.tw2); }
        if (wit3 !== tw.tw3) { wit3Bad++; out.push('# WIT3-MISMATCH k=' + k + ' ' + side + ' pat=' + pat + ' wit3=' + wit3 + ' tw3=' + tw.tw3); }
        if (wit5 !== tw.tw5) { wit5Bad++; out.push('# WIT5-MISMATCH k=' + k + ' ' + side + ' pat=' + pat + ' wit5=' + wit5 + ' tw5=' + tw.tw5); }
        if (wit5) wit5Count++;
        const st = pinState(M, pins);
        if (!st) { pinNull++; out.push('# PINSTATE-NULL (realized pattern!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        for (const p of primesM) {
          if (p < 7) continue;
          const witp = wit.includes(String(p));
          const cond = (st.eps.get(p) === -1) && (p % 4 === 3);
          if (witp !== cond) { wit7Bad++; out.push('# WIT7-MISMATCH k=' + k + ' ' + side + ' pat=' + pat + ' p=' + p + ' witp=' + witp + ' eps=' + st.eps.get(p)); }
          if (witp) {
            wit7Count++;
            if (!forcing) { wit7NoForcing++; out.push('# WIT7-NONFORCING k=' + k + ' ' + side + ' pat=' + pat + ' p=' + p); }
            if (k % p !== 0) { witBigNoK++; out.push('# WITP-NOT-DIVIDING k=' + k + ' ' + side + ' pat=' + pat + ' p=' + p); }
            if (p % 4 !== 3) { forcingWitnessBadClass++; out.push('# WIT7-BADCLASS k=' + k + ' ' + side + ' pat=' + pat + ' p=' + p); }
          }
        }
        if (!forcing) {
          for (const w of wit) if (w !== '2' && w !== '3' && w !== '5') {
            starveWitnessOutside235++;
            out.push('# STARVE-WITNESS-OUTSIDE-235 k=' + k + ' ' + side + ' pat=' + pat + ' p=' + w);
          }
          for (const w of wit) witPrimeDist.set(w, (witPrimeDist.get(w) || 0) + 1);
        }
        if (!(forcing || tw.tw3 || tw.tw2 || tw.tw5)) {
          dViol++;
          out.push('# D-VIOLATION k=' + k + ' ' + side + ' pat=' + pat);
        }
        if (forcing) { forcingTotal++; fHere++; continue; }
        starvTotal++; sHere++;
        const r = ldcDead(side, k, sD, nD, pat, M, pins);
        if (!r.dead) { ldcBad++; out.push('# LDC-DEAD-MISS k=' + k + ' ' + side + ' pat=' + pat); }
        if (r.kind === 'killer') { killerCount++; killHere++; }
        if (r.conflict) { conflictCount++; confHere++; }
        for (const c of r.killers) if (c.sigma === -1) { bKillers++; out.push('# B-TYPE-KILLER k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m); }
        if (r.conflict && !tw.tw5) { conflictNoTw5++; out.push('# CONFLICT-NOTW5 k=' + k + ' ' + side + ' pat=' + pat); }
      }
      for (const [pat, e] of fiber) {
        if (e.qr === 0) continue;
        const pins = onPins(side, k, sD, nD, pat);
        if (forcingFlag(side, k, sD, nD, pat)) continue;
        nNonForcing++;
        const r = ldcDead(side, k, sD, nD, pat, M, pins);
        if (r.dead) { ldcBad++; out.push('# LDC-ALIVE-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' kind=' + r.kind); }
        else ldcOK++;
      }
      // flip-merge pairs among alive patterns (Merge Lemma, K1573)
      let iAk = -1, iBk = -1;
      if (side === 'npgl') {
        const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
        iAk = sD3.indexOf(k); iBk = sD3.length + nD3.indexOf(k);
      } else {
        iAk = sD.indexOf(k); iBk = sD.length + nD.indexOf(k);
      }
      const canFlip = (iAk >= 0 && iBk >= 0) && (side === 'npgl' || k % 2 === 1);
      if (canFlip) {
        for (const pat of aliveSet) {
          if (pat[iAk] === '1' && pat[iBk] === '0') {
            const flipped = pat.slice(0, iAk) + '0' + pat.slice(iAk + 1, iBk) + (side === 'npgl' ? '2' : '1') + pat.slice(iBk + 1);
            if (aliveSet.has(flipped)) flipHere++;
          }
        }
      }
      // Theorem FM machine check: #pairs = #alive-(1,0) = #alive-(0,2)/(0,1) iff k prime ≡ 1 (mod 4), else 0
      let a10 = 0, a20 = 0;
      if (iAk >= 0 && iBk >= 0) {
        const offVal = side === 'npgl' ? '2' : '1';
        for (const pat of aliveSet) {
          if (pat[iAk] === '1' && pat[iBk] === '0') a10++;
          if (pat[iAk] === '0' && pat[iBk] === offVal) a20++;
        }
      }
      const fmExpect = (isPrimeK(k) && k % 4 === 1) ? a10 : 0;
      if (flipHere !== fmExpect) { fmBad++; out.push('# FM-MISMATCH k=' + k + ' ' + side + ' flips=' + flipHere + ' expected=' + fmExpect + ' a10=' + a10 + ' a20=' + a20); }
      if (fmExpect > 0 && a10 !== a20) { fmBad++; out.push('# FM-BIJ-MISMATCH k=' + k + ' ' + side + ' a10=' + a10 + ' a20=' + a20); }
      const period = f2Period(side, k, sD, nD);
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead=' + dHere + ' forcing=' + fHere + ' starvation=' + sHere + ' killers=' + killHere + ' conflicts=' + confHere + ' collapse=' + aliveHere + ' period=' + period + ' flips=' + flipHere + ' a10=' + a10 + ' a20=' + a20);
      if (k <= 36) {
        const pc = PUB_COLLAPSE[side][k];
        if (pc !== undefined && pc !== aliveHere) { pubCollapseBad++; out.push('# PUB-COLLAPSE-MISMATCH k=' + k + ' ' + side + ' published=' + pc + ' computed=' + aliveHere); }
        const pp = PUB_PERIOD[side][k];
        if (pp !== undefined && pp !== period) { pubPeriodBad++; out.push('# PUB-PERIOD-MISMATCH k=' + k + ' ' + side + ' published=' + pp + ' computed=' + period); }
        const pf = PUB_FLIPS[k] || [0, 0];
        const expected = side === 'npgl' ? pf[0] : pf[1];
        if (expected !== flipHere) { pubFlipBad++; out.push('# PUB-FLIP-MISMATCH k=' + k + ' ' + side + ' published=' + expected + ' computed=' + flipHere); }
      }
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# realized patterns: ' + nRealized + ' (non-forcing ' + nNonForcing + ')');
  out.push('# LDC: alive-side OK ' + ldcOK + ', VIOLATIONS ' + ldcBad + ' ; B-type killers: ' + bKillers + ' ; conflict-without-tw5: ' + conflictNoTw5 + ' ; D (=>) violations: ' + dViol + ' ; pinstate-null: ' + pinNull);
  out.push('# dead: ' + deadTotal + ' (forcing ' + forcingTotal + ', starvation ' + starvTotal + ') ; killers: ' + killerCount + ' ; 5-conflicts: ' + conflictCount);
  out.push('# witness calculus (Theorem W): wit2<=>tw2 mismatches: ' + wit2Bad + ' ; wit3<=>tw3: ' + wit3Bad + ' ; wit5<=>tw5: ' + wit5Bad);
  out.push('#   p>=7 witp<=>(eps=-1 & p≡3 mod 4) mismatches: ' + wit7Bad + ' ; p>=7 witness without forcing: ' + wit7NoForcing + ' ; witness-p (p>=5) with p∤k: ' + witBigNoK + ' ; p>=7 witness with p≡1 mod 4: ' + forcingWitnessBadClass);
  out.push('#   non-forcing witnesses outside {2,3,5}: ' + starveWitnessOutside235 + ' (L\'\' inclusion, now proved) ; tw*-alive violations (prop W): ' + twAliveViol);
  out.push('# counts: tw2=' + tw2Count + ' tw3=' + tw3Count + ' tw5=' + tw5Count + ' ; witness5=' + wit5Count + ' witness7plus=' + wit7Count);
  out.push('# starvation witness-prime distribution: ' + [...witPrimeDist.entries()].sort((a, b) => Number(b[0]) - Number(a[0])).map(([w, c]) => w + ':' + c).join(' '));
  out.push('# published regression: collapse mismatches: ' + pubCollapseBad + ' ; period mismatches: ' + pubPeriodBad + ' ; flip-pair mismatches: ' + pubFlipBad);
  out.push('# Theorem FM (flip-merge existence: pairs iff k prime ≡ 1 mod 4; then pairs = a10 = a20): VIOLATIONS ' + fmBad);
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'full') process.stdout.write(runFull(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w105.js full [kmin] [kmax]'); process.exit(1); }