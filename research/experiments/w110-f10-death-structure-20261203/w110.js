#!/usr/bin/env node
// w110.js — Theorem D10: the death structure of realized patterns at f=10 (tenth powers).
// Fourth machine test of the K1587 general-f prime classification, and the FIRST EVEN f
// with an odd-prime slack term (5-slack, since 5|10):
//   block primes {3,11} ((p-1)|10), conflict primes {5} ((p-1)/gcd(10,p-1)=2),
//   -1 non-tenth <=> v2(p-1) <= v2(10)=1 <=> p ≡ 3 (mod 4) => flag10 (same as f=2/6),
//   2-slack depth v2(10)+2 = 3 (tenth(2^a) = {1} a<=3, 1+8Z a>=4),
//   5-slack depth v5(10)+1 = 2 (tenth(5^a) = {±1}·(1+25Z)),
//   B-type killers POSSIBLE for the first time at an even f (K1588 general corollary:
//     odd p|f with v2(p-1) > v2(f): p=5, v2(4)=2 > 1). Non-flag B-type killers must take
//     the 5-slack source (2-slack B-type needs eps2=-1 => flag): predicted 25|k only.
//
// Predicted D10: dead10 <=> flag10 (p ≡ 3 (mod 4)) ∨ killer10 ∨ collision{5}.
// Pattern form (refined): flag10 ∨ tw2 (A4/A8 off, depth 3) ∨ tw3 (A3 off, 3-block,
//   no 3|k needed) ∨ tw11 (A11 off, 11-block, no 11|k needed — NEW block prime)
//   ∨ tw5 (A5∧B5 off ∧ 5|k, conflict) ∨ tw5s (pin-aware 5-slack killer: off cylinder
//   with 25|m, sigma=eps5, j5=1, all primes blocked).
// Naive bit form replaces tw5s by "A_d off for some 25|d" / "B_d off for some 25|d" —
//   predicted to FAIL exactly on the 5-slack term (first even-f failure; the 2-slack,
//   block and conflict terms stay pure bits). FP taxonomy predicted NARROWER than f=9:
//   deep-pin (j5>=2) and composite-other-prime FPs are excluded in range by the lattice
//   (A_d on with 25|d' forces A_d' on), leaving j5=0 and eps5-mismatch classes.
// Monotonicity: tenth ⊆ QR ∩ fifth => dead2 => dead10 ∧ dead5 => dead10 (first f=5 data).
//
// Modes:
//   node w110.js d10 <kmin> <kmax>   — full verification vs ground truth, k range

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
    ppf,
    parts,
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

// flag10: x^10 ≡ -1 (mod p^a) solvable ⟺ v2(p-1) > 1 ⟺ p ≡ 1 (mod 4); 2-part: a = 1 only
// (x^10 ≡ 1 (mod 4) for all odd x). Same shape as flag2/flag6.
function forcingFlag10(side, k, sD, nD, pat) {
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    for (let i = 0; i < nD3.length; i++) if (pat[sD3.length + i] === '2') {
      const d = nD3[i];
      if (d % 4 === 0) return true;
      for (const p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % 4 !== 1) return true;
    }
  } else {
    for (let i = 0; i < nD.length; i++) if (pat[sD.length + i] === '1') {
      const d = nD[i];
      if (d % 2 === 0) return true;
      for (const p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % 4 !== 1) return true;
    }
  }
  return false;
}

function pinState10(M, pins) {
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

// J10 = max(j_2, min(a_2, 3)): tenth(2^a) = {1} (a ≤ 3), 1+8Z (a ≥ 4)
function J10Of(jp, aOf) { const j2 = jp.get(2) || 0; return Math.max(j2, Math.min(aOf(2), 3)); }

// Lemma B10 rules:
//   p=2: e=1, or (sigma = eps2^true ∧ e <= J10)
//   p=3: pinned sigma=eps3 ∧ e<=j3 ; unpinned sigma=+1 ∧ e=1 (3-block)
//   p=11: pinned sigma=eps11 ∧ e<=j11 ; unpinned sigma=+1 ∧ e=1 (11-block)
//   p=5: pinned sigma=eps5 ∧ e <= min(a5, max(j5, 2)) (5-slack depth 2) ; unpinned NEVER (conflict)
//   other pinned: sigma=eps_p ∧ e<=j_p ; other unpinned: never
function strictlyBlocked10(c, p, jp, eps, aOf) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (e === 1) return true;
    return c.sigma === eps.get(2) && e <= J10Of(jp, aOf);
  }
  const j = jp.get(p) || 0;
  if (p === 5) {
    if (j < 1) return false;
    return c.sigma === eps.get(5) && e <= Math.min(aOf(5), Math.max(j, 2));
  }
  if (j >= 1) return c.sigma === eps.get(p) && e <= j;
  if (p === 3) return c.sigma === 1 && e === 1;
  if (p === 11) return c.sigma === 1 && e === 1;
  return false;
}

function bruteBlocked10(c, p, jp, eps, tenth) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  const part = tenth.part(p);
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

// LDC10: killer ∨ collision{5}
function ldc10(cyls, jp, eps, k, M, aOf) {
  let killer = null;
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlocked10(c, p, jp, eps, aOf)) { allb = false; break; }
    }
    if (allb) { killer = c; break; }
  }
  let collision = null;
  for (const p of [5]) {
    if ((jp.get(p) || 0) >= 1) continue;
    if (!primePowerFactorsNum(M).some(q => q.p === p)) continue;
    let hasPlus = false, hasMinus = false;
    for (const c of cyls) {
      if (vOf(p, c.m) !== 1) continue;
      let others = true;
      for (const { p: q } of primePowerFactorsNum(c.m)) {
        if (q === p) continue;
        if (!strictlyBlocked10(c, q, jp, eps, aOf)) { others = false; break; }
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

function construct10(cyls, jp, eps, M, tenth) {
  const aOf = (q) => tenth.part(q).a;
  const chosen = [];
  for (const { p, a, pa, set } of tenth.parts) {
    const j = jp.get(p) || 0;
    let pick = null;
    for (const u of set) {
      if (j >= 1 && (u % Math.pow(p, j)) !== 1) continue;
      let ok = true;
      for (const c of cyls) {
        const e = vOf(p, c.m);
        if (e === 0) continue;
        if (strictlyBlocked10(c, p, jp, eps, aOf)) continue;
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

function witness10(M, rs, tenth) {
  const res = [];
  for (const { p, pa, set } of tenth.parts) {
    let all = true;
    for (const r of rs) if (set.has(((r % pa) + pa) % pa)) { all = false; break; }
    if (all) res.push(p);
  }
  return res;
}

// tw conditions (Theorem D10 pattern form).
// Pure-bit terms: tw2 (2-slack depth 3: NPGL A4/A8, GSPLIT eps^s_2/eps^s_4),
//   tw3 (A3 off, 3-block), tw11 (A11 off, 11-block — new), tw5 (A5∧B5 off ∧ 5|k, conflict).
// 5-slack term: naive bits (A_d off / B_d off for some 25|d) vs pin-aware refined
//   (off cylinder m with v5(m)=2, sigma=eps5, j5=1, all primes blocked per B10).
function tw10Conditions(side, k, sD, nD, pat, jp, eps, aOf) {
  const off = (d) => {
    if (side === 'npgl') {
      const sD3 = sD.filter(x => x >= 3);
      const i = sD3.indexOf(d);
      return i >= 0 && pat[i] === '0';
    }
    const i = sD.indexOf(d);
    return i >= 0 && pat[i] === '0';
  };
  const nsOff = (d) => {
    if (side === 'npgl') {
      const sD3 = sD.filter(x => x >= 3);
      const nD3 = nD.filter(x => x >= 3);
      const i = nD3.indexOf(d);
      return i >= 0 && pat[sD3.length + i] === '0';
    }
    const i = nD.indexOf(d);
    return i >= 0 && pat[sD.length + i] === '0';
  };
  const sDall = side === 'npgl' ? sD.filter(x => x >= 3) : sD;
  const nDall = side === 'npgl' ? nD.filter(x => x >= 3) : nD;
  let tw2 = false;
  if (side === 'npgl') { for (const d of [4, 8]) if (off(d)) { tw2 = true; break; } }
  else { for (const d of [2, 4]) if (off(d)) { tw2 = true; break; } }
  const tw3 = off(3);
  const tw11 = off(11);
  const tw5 = off(5) && nsOff(5) && (k % 5 === 0);
  let tw5sAn = false, tw5sBn = false;
  for (const d of sDall) if (d % 25 === 0 && off(d)) { tw5sAn = true; break; }
  for (const d of nDall) if (d % 25 === 0 && nsOff(d)) { tw5sBn = true; break; }
  // refined pin-aware 5-slack killer term
  let tw5sA = false, tw5sB = false;
  const j5 = jp.get(5) || 0, e5 = eps.get(5) || 0;
  if (j5 === 1) {
    for (const c of cylinders(side, k, sD, nD, pat)) {
      if (vOf(5, c.m) !== 2) continue;
      if (c.sigma !== e5) continue;
      let allb = true;
      for (const { p } of primePowerFactorsNum(c.m)) {
        if (!strictlyBlocked10(c, p, jp, eps, aOf)) { allb = false; break; }
      }
      if (allb) { if (c.sigma === 1) tw5sA = true; else tw5sB = true; break; }
    }
  }
  return { tw2, tw3, tw11, tw5, tw5sAn, tw5sBn, tw5sA, tw5sB };
}

function runD10(kmin, kmax) {
  const out = [];
  out.push('# w110 Theorem D10: dead10 <=> flag10 (p ≡ 3 (mod 4)) ∨ killer10 ∨ collision{5};');
  out.push('# pattern form: flag10 ∨ tw2(A4/A8, depth 3) ∨ tw3(A3) ∨ tw11(A11) ∨ tw5(A5∧B5∧5|k) ∨ tw5s(pin-aware 5-slack);');
  out.push('# naive bit form replaces tw5s by A_d/B_d off for 25|d — predicted to fail on the 5-slack term only (first even-f failure).');
  out.push('# monotonicity dead2=>dead10 ∧ dead5=>dead10 (tenth ⊆ QR ∩ fifth); B10 rules verified brute-force per (cylinder, prime).');
  out.push('');
  let nReal = 0, nDead10 = 0, nAlive10 = 0, nFlag10 = 0;
  let ldcOK = 0, ldcBad = 0, blkOK = 0, blkBad = 0, conOK = 0, conBad = 0, conLocalFail = 0, conVerifFail = 0;
  let witOK = 0, witBad = 0;
  let killerStructOK = 0, killerStructBad = 0, killerA = 0, killerB = 0;
  let twDeadOK = 0, twDeadBad = 0, d10formOK = 0, d10formBad = 0;
  let naiveFormOK = 0, naiveFormBad = 0;
  let src2 = 0, src3blk = 0, src11blk = 0, src5slack = 0, srcMulti = 0;
  let nColl5 = 0;
  let mono2Bad = 0, mono5Bad = 0;
  let n3blockNo3k = 0, n11blockNo11k = 0, n5slackNo5k = 0;
  const transfer = new Map();
  const witDist = new Map();
  const naiveCls = { j0: 0, j5deep: 0, epsMismatchA: 0, epsMismatchB: 0, otherPrime: 0 };
  const naiveViol = [];
  const btypeKs = new Map();
  const a5slackKs = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const qr = powImageData(M, 2);
      const fifth = powImageData(M, 5);
      const tenth = powImageData(M, 10);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, qr: 0, fifth: 0, tenth: 0 }); fiberClasses.set(c.pat, []); }
        const f = fiber.get(c.pat);
        f.size++;
        if (qr.member(c.r)) f.qr++;
        if (fifth.member(c.r)) f.fifth++;
        if (tenth.member(c.r)) f.tenth++;
        fiberClasses.get(c.pat).push(c.r);
      }
      const f10set = new Set();
      for (const c of classes) f10set.add(side === 'npgl' ? patternN(k, 10, sD, nD, c.r) : patternG(k, 10, sD, nD, c.r));
      let dHere = 0, flHere = 0, k2s = 0, k3s = 0, k11s = 0, k5s = 0, kB = 0, collHere = 0;
      for (const [pat, f] of fiber) {
        nReal++;
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinState10(M, pins);
        if (!st) { out.push('# PINSTATE-NULL (realized?!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        const { jp, eps } = st;
        const aOf = (p) => tenth.part(p).a;
        const cyls = cylinders(side, k, sD, nD, pat);
        const dead = f.tenth === 0; // ground truth
        const flag10 = forcingFlag10(side, k, sD, nD, pat);
        const dead2 = f.qr === 0, dead5 = f.fifth === 0;
        if (flag10) nFlag10++;
        const tkey = (dead2 ? 'D' : 'A') + (dead5 ? 'D' : 'A') + (dead ? 'D' : 'A');
        transfer.set(tkey, (transfer.get(tkey) || 0) + 1);
        if (dead2 && !dead) { mono2Bad++; out.push('# MONO2-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' dead2 but alive at f=10'); }
        if (dead5 && !dead) { mono5Bad++; out.push('# MONO5-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' dead5 but alive at f=10'); }
        for (const c of cyls) {
          for (const { p } of primePowerFactorsNum(c.m)) {
            const rb = strictlyBlocked10(c, p, jp, eps, aOf);
            const bb = bruteBlocked10(c, p, jp, eps, tenth);
            if (rb === bb) blkOK++; else { blkBad++; out.push('# B10-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma + ' p=' + p + ' rule=' + rb + ' brute=' + bb); }
          }
        }
        const r10 = ldc10(cyls, jp, eps, k, M, aOf);
        const pred = flag10 || !!r10.killer || !!r10.collision;
        if (pred === dead) ldcOK++; else { ldcBad++; out.push('# D10-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' pred=' + pred + ' truth=' + dead + ' flag10=' + flag10 + ' killer=' + (r10.killer ? r10.killer.m + '/' + r10.killer.sigma : 'none') + ' coll=' + r10.collision); }
        const tw = tw10Conditions(side, k, sD, nD, pat, jp, eps, aOf);
        const anyTwRefined = tw.tw2 || tw.tw3 || tw.tw11 || tw.tw5 || tw.tw5sA || tw.tw5sB;
        if ((flag10 || anyTwRefined) === dead) d10formOK++; else { d10formBad++; out.push('# D10FORM-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' flag10=' + flag10 + ' tw2=' + tw.tw2 + ' tw3=' + tw.tw3 + ' tw11=' + tw.tw11 + ' tw5=' + tw.tw5 + ' tw5sA=' + tw.tw5sA + ' tw5sB=' + tw.tw5sB); }
        if (anyTwRefined) { if (dead) twDeadOK++; else { twDeadBad++; out.push('# W10-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' refined tw without death'); } }
        const anyTwNaive = tw.tw2 || tw.tw3 || tw.tw11 || tw.tw5 || tw.tw5sAn || tw.tw5sBn;
        if ((flag10 || anyTwNaive) === dead) naiveFormOK++; else { naiveFormBad++; if (naiveViol.length < 40) naiveViol.push('# NAIVE-FORM-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' tw5sAn=' + tw.tw5sAn + ' tw5sBn=' + tw.tw5sBn + ' j5=' + (jp.get(5) || 0) + ' eps5=' + (eps.get(5) || 0)); }
        if ((tw.tw5sAn || tw.tw5sBn) && !dead) {
          const j5c = jp.get(5) || 0, e5c = eps.get(5) || 0;
          if (j5c === 0) naiveCls.j0++;
          else if (j5c >= 2) naiveCls.j5deep++;
          else if (tw.tw5sAn && e5c !== 1) naiveCls.epsMismatchA++;
          else if (tw.tw5sBn && e5c !== -1) naiveCls.epsMismatchB++;
          else naiveCls.otherPrime++;
        }
        if (dead) {
          nDead10++; dHere++;
          if (flag10) flHere++;
          if (r10.collision === 5) { nColl5++; collHere++; }
          if (tw.tw3 && k % 3 !== 0) n3blockNo3k++;
          if (tw.tw11 && k % 11 !== 0) n11blockNo11k++;
        }
        if (!flag10) {
          const s = sConstruct(M, jp, eps);
          const u = construct10(cyls, jp, eps, M, tenth);
          let conAlive = false;
          if (u !== null) {
            let v = tenth.member(u);
            if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
            const r = (s * u) % M;
            if (v) v = (patOf(r) === pat) && tenth.member(r);
            conAlive = v;
          }
          if (!dead) {
            nAlive10++;
            if (conAlive) conOK++; else { conBad++; out.push('# CONSTRUCTION-FAIL-ALIVE k=' + k + ' ' + side + ' pat=' + pat + ' u=' + u); }
          } else {
            if (conAlive) { conBad++; out.push('# CONSTRUCTION-REVIVES-DEAD k=' + k + ' ' + side + ' pat=' + pat); }
            else if (u === null) conLocalFail++; else conVerifFail++;
          }
        }
        if (dead) {
          const wit = witness10(M, fiberClasses.get(pat), tenth);
          const witSet = new Set(wit);
          if (witSet.size === 0) { witBad++; out.push('# WIT10-EMPTY k=' + k + ' ' + side + ' pat=' + pat); }
          else {
            witOK++;
            const key = (flag10 ? 'F:' : '') + '[' + [...witSet].sort((a, b) => a - b).join(',') + ']';
            witDist.set(key, (witDist.get(key) || 0) + 1);
            if (!flag10) {
              for (const p of witSet) if (p !== 2 && p !== 3 && p !== 5 && p !== 11) { witBad++; out.push('# WIT10-STARV-OUT k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + ']'); }
            }
          }
          if (!flag10 && r10.killer) {
            const c = r10.killer;
            const isB = c.sigma === -1;
            const src = { s2: false, s3: false, s11: false, s5: false };
            let structOK = true;
            for (const { p } of primePowerFactorsNum(c.m)) {
              const e = vOf(p, c.m);
              const j = jp.get(p) || 0;
              if (p === 2) {
                if (e >= 2 && j < e && e <= Math.min(aOf(2), 3)) src.s2 = true;
                if (e > J10Of(jp, aOf)) structOK = false;
                if (e >= 2 && c.sigma !== eps.get(2)) structOK = false;
              } else if (p === 5) {
                if (j >= 1) {
                  if (!(c.sigma === eps.get(5) && e <= Math.min(aOf(5), Math.max(j, 2)))) structOK = false;
                  if (j === 1 && e === 2) src.s5 = true;
                } else structOK = false; // unpinned 5 (conflict) cannot be in a killer
              } else if (j >= 1) {
                if (!(eps.get(p) === c.sigma && e <= j)) structOK = false;
              } else {
                if (p === 3 && e === 1) src.s3 = true;
                else if (p === 11 && e === 1) src.s11 = true;
                else structOK = false; // unpinned others cannot be in a killer
              }
            }
            const nsrc = (src.s2 ? 1 : 0) + (src.s3 ? 1 : 0) + (src.s11 ? 1 : 0) + (src.s5 ? 1 : 0);
            if (nsrc === 0) structOK = false;
            if (isB) {
              // B-type at even f: only via 5-slack with eps5=-1 (2-slack B needs eps2=-1 => flag)
              if (!(src.s5 && eps.get(5) === -1 && k % 25 === 0)) structOK = false;
            } else {
              if ((src.s2 && !tw.tw2) || (src.s3 && !tw.tw3) || (src.s11 && !tw.tw11) || (src.s5 && !tw.tw5sA)) structOK = false;
            }
            if (structOK) {
              killerStructOK++;
              if (isB) { killerB++; kB++; btypeKs.set(k, (btypeKs.get(k) || 0) + 1); }
              else {
                killerA++;
                if (src.s5 && nsrc === 1) { k5s++; a5slackKs.set(k, (a5slackKs.get(k) || 0) + 1); if (k % 5 !== 0) n5slackNo5k++; }
                else if (src.s2) k2s++;
                else if (src.s3) k3s++;
                else if (src.s11) k11s++;
              }
              if (nsrc >= 2) srcMulti++;
              else if (src.s2) src2++;
              else if (src.s3) src3blk++;
              else if (src.s11) src11blk++;
              else src5slack++;
            }
            else { killerStructBad++; out.push('# KILLER-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma); }
          }
        }
      }
      const dead10FromCollapse = fiber.size - f10set.size;
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead10=' + dHere + ' (flag=' + flHere + ' killer:2sl=' + k2s + ',3blk=' + k3s + ',11blk=' + k11s + ',5slA=' + k5s + ',B=' + kB + ',coll5=' + collHere + ')' + ' collapse-check=' + dead10FromCollapse + (dead10FromCollapse === dHere ? '' : ' MISMATCH'));
    }
  }
  out.push(...perK);
  out.push('');
  out.push(...naiveViol);
  if (naiveViol.length) out.push('# (naive-form violations listed above, cap 40)');
  out.push('');
  out.push('# realized patterns: ' + nReal + ' ; dead_10: ' + nDead10 + ' (forcing flag ' + nFlag10 + ') ; alive_10: ' + nAlive10);
  out.push('# D10 predicate (flag ∨ killer ∨ coll{5}) vs truth: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# D10 refined pattern form (flag ∨ tw2 ∨ tw3 ∨ tw11 ∨ tw5 ∨ tw5s pin-aware) vs truth: ' + d10formOK + ' OK, ' + d10formBad + ' VIOLATIONS');
  out.push('# naive bit form (tw5s as A_d/B_d off for 25|d) vs truth: ' + naiveFormOK + ' OK, ' + naiveFormBad + ' VIOLATIONS  [first even-f failure, 5-slack term only]');
  out.push('# refined tw => dead (W10): ' + twDeadOK + ' OK, ' + twDeadBad + ' VIOLATIONS');
  out.push('# blocking rules (B10) vs brute force: ' + blkOK + ' OK, ' + blkBad + ' VIOLATIONS');
  out.push('# construction+verification non-forcing (succeeds <=> alive): ' + conOK + ' OK, ' + conBad + ' FAILURES ; dead via local failure: ' + conLocalFail + ', via verification: ' + conVerifFail);
  out.push('# monotonicity dead2=>dead10: ' + (mono2Bad === 0 ? 'OK' : mono2Bad + ' VIOLATIONS') + ' ; dead5=>dead10: ' + (mono5Bad === 0 ? 'OK' : mono5Bad + ' VIOLATIONS'));
  out.push('# witnesses present: ' + witOK + ' OK, ' + witBad + ' VIOLATIONS ; killer structure: ' + killerStructOK + ' OK, ' + killerStructBad + ' FAIL ; A-type: ' + killerA + ', B-type: ' + killerB);
  out.push('# killer sources: 2-slack ' + src2 + ', 3-block ' + src3blk + ', 11-block ' + src11blk + ', 5-slack ' + src5slack + ', multi ' + srcMulti);
  out.push('# B-type killers by k (K1588 corollary, first even f): ' + (btypeKs.size ? [...btypeKs.entries()].sort((a, b) => a[0] - b[0]).map(([kk, c]) => 'k=' + kk + ':' + c).join(' ') : 'NONE'));
  out.push('# A-type 5-slack-source killers by k: ' + (a5slackKs.size ? [...a5slackKs.entries()].sort((a, b) => a[0] - b[0]).map(([kk, c]) => 'k=' + kk + ':' + c).join(' ') : 'NONE'));
  out.push('# block primes need no p|k: 3-block deaths with 3∤k: ' + n3blockNo3k + ' ; 11-block deaths with 11∤k: ' + n11blockNo11k + ' ; 5-slack deaths with 5∤k: ' + n5slackNo5k);
  out.push('# collisions: 5 -> ' + nColl5 + ' deaths');
  out.push('# naive false-positive classification: 5-unpinned(j5=0): ' + naiveCls.j0 + ' ; deep-5-pin(j5>=2): ' + naiveCls.j5deep + ' ; eps5 mismatch A-side: ' + naiveCls.epsMismatchA + ' ; B-side: ' + naiveCls.epsMismatchB + ' ; other-prime unblocked: ' + naiveCls.otherPrime);
  out.push('# transfer (f2,f5,f10 dead?): ' + [...transfer.entries()].sort().map(([t, c]) => t + ':' + c).join(' '));
  out.push('# witness distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => w + ':' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'd10') process.stdout.write(runD10(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w110.js d10 [kmin] [kmax]'); process.exit(1); }
