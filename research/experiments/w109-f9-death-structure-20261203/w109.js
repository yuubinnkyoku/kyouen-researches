#!/usr/bin/env node
// w109.js — Theorem D9: the death structure of realized patterns at f=9 (ninth powers).
// Third machine test of the K1587 general-f prime classification, first ODD COMPOSITE f:
//   block primes: none ((p-1)|9 has no odd prime solution),
//   conflict primes {3,7,19} ((p-1)/gcd(9,p-1)=2),
//   NO flag (f odd => x^9 = -1 always solvable => NF9, like f=3),
//   NO 2-slack (x^9 bijective on (Z/2^a)* => depth 1),
//   3-slack depth v3(9)+1 = 3 (ninth(3^a) ∩ (1+3Z) = 1+27Z),
//   B-type killers POSSIBLE (K1588 general corollary: odd p|f with v2(p-1) > v2(f)=0; p=3 qualifies).
//
// Predicted D9 (LDC form): dead9 <=> killer9 (3-slack, sigma=eps3, v3(m) in {2,3}, j3<=2)
//   ∨ collision{3,7,19} (p|k, p unpinned, both sign cylinders at v_p(m)=1, others blocked).
//   3-collision is predicted non-realizable (A3∧B3 off => F=∅).
// Pattern form: tw7 (A7∧B7 off ∧ 7|k) and tw19 (A19∧B19 off ∧ 19|k) are pure bit conditions
//   (pins at p are auto-excluded when both sign bits are off); the 3-slack killer term is
//   pin-aware (j3 ∈ {1,2}, eps3 = sigma) — at f=9 there is no flag to mask deep/mismatched
//   3-pins, so the naive bit form (A_d off for some 9|d) is expected to FAIL (new for the series).
// Monotonicity: ninth ⊆ cubes => dead3 => dead9. No claimed relation to f=2.
//
// Modes:
//   node w109.js d9 <kmin> <kmax>   — full verification vs ground truth, k range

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

// NF9: f odd => no forcing flag (x^9 ≡ -1 always solvable). flag9 is always false.
function forcingFlag9(side, k, sD, nD, pat) { return false; }

function pinState9(M, pins) {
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

// Lemma B9 rules (predicted from K1587 + ninth image structure):
//   p=2: e=1, or (pinned ∧ sigma=eps2 ∧ e<=j2)   [x^9 bijective on (Z/2^a)* => no 2-slack]
//   p=3 pinned (j3>=1): sigma=eps3 ∧ e <= min(a3, max(j3, 3))   [3-slack depth 3]
//   p>=5 pinned: sigma=eps_p ∧ e<=j_p
//   unpinned (incl. 3,7,19 conflicts): never
function strictlyBlocked9(c, p, jp, eps, aOf) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (e === 1) return true;
    const j2 = jp.get(2) || 0;
    return j2 >= 1 && c.sigma === eps.get(2) && e <= j2;
  }
  const j = jp.get(p) || 0;
  if (j < 1) return false;
  if (p === 3) return c.sigma === eps.get(3) && e <= Math.min(aOf(3), Math.max(j, 3));
  return c.sigma === eps.get(p) && e <= j;
}

function bruteBlocked9(c, p, jp, eps, ninth) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  const part = ninth.part(p);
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

// LDC9: killer ∨ collision{3,7,19}
function ldc9(cyls, jp, eps, k, M, aOf) {
  let killer = null;
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlocked9(c, p, jp, eps, aOf)) { allb = false; break; }
    }
    if (allb) { killer = c; break; }
  }
  let collision = null;
  for (const p of [3, 7, 19]) {
    if ((jp.get(p) || 0) >= 1) continue;
    if (!primePowerFactorsNum(M).some(q => q.p === p)) continue;
    let hasPlus = false, hasMinus = false;
    for (const c of cyls) {
      if (vOf(p, c.m) !== 1) continue;
      let others = true;
      for (const { p: q } of primePowerFactorsNum(c.m)) {
        if (q === p) continue;
        if (!strictlyBlocked9(c, q, jp, eps, aOf)) { others = false; break; }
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

function construct9(cyls, jp, eps, M, ninth) {
  const aOf = (q) => ninth.part(q).a;
  const chosen = [];
  for (const { p, a, pa, set } of ninth.parts) {
    const j = jp.get(p) || 0;
    let pick = null;
    for (const u of set) {
      if (j >= 1 && (u % Math.pow(p, j)) !== 1) continue;
      let ok = true;
      for (const c of cyls) {
        const e = vOf(p, c.m);
        if (e === 0) continue;
        if (strictlyBlocked9(c, p, jp, eps, aOf)) continue;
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

function witness9(M, rs, ninth) {
  const res = [];
  for (const { p, pa, set } of ninth.parts) {
    let all = true;
    for (const r of rs) if (set.has(((r % pa) + pa) % pa)) { all = false; break; }
    if (all) res.push(p);
  }
  return res;
}

// tw conditions.
// Pure-bit (naive) form — expected to FAIL at f=9 for the 3-slack term (no flag masking):
//   tw3sAn: A_d off for some d in sD with 9|d ; tw3sBn: B_d off for some d in nD with 9|d.
// Pin-aware (refined) 3-slack killer term: exists an off cylinder m with 9|m whose sigma
//   matches eps3, j3 in {1,2}, and whose other primes are blocked per B9 (== exists killer).
// Conflict terms are pure bits (pins at p auto-excluded when both sign bits off):
//   tw7: A7∧B7 off ∧ 7|k ; tw19: A19∧B19 off ∧ 19|k ; tw3c: A3∧B3 off ∧ 3|k (predicted never).
function tw9Conditions(side, k, sD, nD, pat, jp, eps, aOf) {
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
  let tw3sAn = false, tw3sBn = false;
  for (const d of sDall) if (d % 9 === 0 && off(d)) { tw3sAn = true; break; }
  for (const d of nDall) if (d % 9 === 0 && nsOff(d)) { tw3sBn = true; break; }
  const tw7 = off(7) && nsOff(7) && (k % 7 === 0);
  const tw19 = off(19) && nsOff(19) && (k % 19 === 0);
  const tw3c = off(3) && nsOff(3) && (k % 3 === 0);
  // refined 3-slack killer term: exists off cylinder with 9|m, sigma=eps3, j3 in {1,2}, all primes blocked
  let tw3sA = false, tw3sB = false;
  const j3 = jp.get(3) || 0, e3 = eps.get(3) || 0;
  if (j3 >= 1 && j3 <= 2) {
    for (const c of cylinders(side, k, sD, nD, pat)) {
      if (vOf(3, c.m) < 2) continue;
      if (c.sigma !== e3) continue;
      let allb = true;
      for (const { p } of primePowerFactorsNum(c.m)) {
        if (!strictlyBlocked9(c, p, jp, eps, aOf)) { allb = false; break; }
      }
      if (allb) { if (c.sigma === 1) tw3sA = true; else tw3sB = true; break; }
    }
  }
  return { tw3sAn, tw3sBn, tw3sA, tw3sB, tw7, tw19, tw3c };
}

function runD9(kmin, kmax) {
  const out = [];
  out.push('# w109 Theorem D9: dead9 <=> killer9 (3-slack, depth 3) ∨ collision{3,7,19}; NO flag (f odd, NF9);');
  out.push('# pattern form: tw3s (pin-aware: eps3=sigma, j3<=2, 9|m off-cylinder fully blocked) ∨ tw7 ∨ tw19 (pure bits);');
  out.push('# naive bit form (A_d off for 9|d) is tracked separately — f=9 has no flag to mask deep/mismatched 3-pins.');
  out.push('# monotonicity dead3=>dead9 (ninth ⊆ cubes); B9 rules verified brute-force per (cylinder, prime).');
  out.push('');
  let nReal = 0, nDead9 = 0, nAlive9 = 0;
  let ldcOK = 0, ldcBad = 0, blkOK = 0, blkBad = 0, conOK = 0, conBad = 0, conLocalFail = 0, conVerifFail = 0;
  let witOK = 0, witBad = 0;
  let killerStructOK = 0, killerStructBad = 0, killerA = 0, killerB = 0;
  let twDeadOK = 0, twDeadBad = 0, d9formOK = 0, d9formBad = 0;
  let naiveFormOK = 0, naiveFormBad = 0;
  let srcV3_2 = 0, srcV3_3 = 0;
  let nColl3 = 0, nColl7 = 0, nColl19 = 0;
  let mono3Bad = 0;
  let nf9OK = 0, nf9Bad = 0;
  let tw3cFire = 0;
  const naiveCls = { j0: 0, j3deep: 0, epsMismatchA: 0, epsMismatchB: 0, otherPrime: 0 };
  const transfer = new Map();
  const witDist = new Map();
  const naiveViol = [];
  const btypeKs = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const qr = powImageData(M, 2);
      const cubes = powImageData(M, 3);
      const ninth = powImageData(M, 9);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, qr: 0, cubes: 0, ninth: 0 }); fiberClasses.set(c.pat, []); }
        const f = fiber.get(c.pat);
        f.size++;
        if (qr.member(c.r)) f.qr++;
        if (cubes.member(c.r)) f.cubes++;
        if (ninth.member(c.r)) f.ninth++;
        fiberClasses.get(c.pat).push(c.r);
      }
      const f9set = new Set();
      for (const c of classes) f9set.add(side === 'npgl' ? patternN(k, 9, sD, nD, c.r) : patternG(k, 9, sD, nD, c.r));
      let dHere = 0, kA = 0, kB = 0, collHere = 0, k32 = 0, k33 = 0;
      for (const [pat, f] of fiber) {
        nReal++;
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinState9(M, pins);
        if (!st) { out.push('# PINSTATE-NULL (realized?!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        const { jp, eps } = st;
        const aOf = (p) => ninth.part(p).a;
        const cyls = cylinders(side, k, sD, nD, pat);
        const dead = f.ninth === 0; // ground truth
        const dead3 = f.cubes === 0, dead2 = f.qr === 0;
        // NF9: s = CRT(eps_p/1) must be a ninth power (pin-coset ∩ ninth ≠ ∅ always)
        const s = sConstruct(M, jp, eps);
        if (ninth.member(s)) nf9OK++; else { nf9Bad++; out.push('# NF9-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' s=' + s); }
        const tkey = (dead2 ? 'D' : 'A') + (dead3 ? 'D' : 'A') + (dead ? 'D' : 'A');
        transfer.set(tkey, (transfer.get(tkey) || 0) + 1);
        if (dead3 && !dead) { mono3Bad++; out.push('# MONO3-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' dead3 but alive at f=9'); }
        for (const c of cyls) {
          for (const { p } of primePowerFactorsNum(c.m)) {
            const rb = strictlyBlocked9(c, p, jp, eps, aOf);
            const bb = bruteBlocked9(c, p, jp, eps, ninth);
            if (rb === bb) blkOK++; else { blkBad++; out.push('# B9-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma + ' p=' + p + ' rule=' + rb + ' brute=' + bb); }
          }
        }
        const r9 = ldc9(cyls, jp, eps, k, M, aOf);
        const pred = !!r9.killer || !!r9.collision;
        if (pred === dead) ldcOK++; else { ldcBad++; out.push('# D9-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' pred=' + pred + ' truth=' + dead + ' killer=' + (r9.killer ? r9.killer.m + '/' + r9.killer.sigma : 'none') + ' coll=' + r9.collision); }
        const tw = tw9Conditions(side, k, sD, nD, pat, jp, eps, aOf);
        if (tw.tw3c) tw3cFire++;
        const anyTwRefined = tw.tw3sA || tw.tw3sB || tw.tw7 || tw.tw19;
        if (anyTwRefined === dead) d9formOK++; else { d9formBad++; out.push('# D9FORM-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' tw3sA=' + tw.tw3sA + ' tw3sB=' + tw.tw3sB + ' tw7=' + tw.tw7 + ' tw19=' + tw.tw19); }
        if (anyTwRefined) { if (dead) twDeadOK++; else { twDeadBad++; out.push('# W9-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' refined tw without death'); } }
        const anyTwNaive = tw.tw3sAn || tw.tw3sBn || tw.tw7 || tw.tw19;
        if (anyTwNaive === dead) naiveFormOK++; else { naiveFormBad++; if (naiveViol.length < 40) naiveViol.push('# NAIVE-FORM-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' tw3sAn=' + tw.tw3sAn + ' tw3sBn=' + tw.tw3sBn + ' tw7=' + tw.tw7 + ' tw19=' + tw.tw19 + ' j3=' + (jp.get(3) || 0) + ' eps3=' + (eps.get(3) || 0)); }
        if (anyTwNaive && !dead) {
          // classify the false positive of the naive bit form
          const j3c = jp.get(3) || 0, e3c = eps.get(3) || 0;
          if (j3c === 0) naiveCls.j0++;
          else if (j3c >= 3) naiveCls.j3deep++;
          else if (tw.tw3sAn && e3c !== 1) naiveCls.epsMismatchA++;
          else if (tw.tw3sBn && e3c !== -1) naiveCls.epsMismatchB++;
          else naiveCls.otherPrime++; // 3-part OK but another prime of the off cylinder unblocked
        }
        if (dead) {
          nDead9++; dHere++;
          if (r9.collision === 3) nColl3++;
          if (r9.collision === 7) { nColl7++; collHere++; }
          if (r9.collision === 19) { nColl19++; collHere++; }
        }
        {
          const u = construct9(cyls, jp, eps, M, ninth);
          let conAlive = false;
          if (u !== null) {
            let v = ninth.member(u);
            if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
            const r = (s * u) % M;
            if (v) v = (patOf(r) === pat) && ninth.member(r);
            conAlive = v;
          }
          if (!dead) {
            nAlive9++;
            if (conAlive) conOK++; else { conBad++; out.push('# CONSTRUCTION-FAIL-ALIVE k=' + k + ' ' + side + ' pat=' + pat + ' u=' + u); }
          } else {
            if (conAlive) { conBad++; out.push('# CONSTRUCTION-REVIVES-DEAD k=' + k + ' ' + side + ' pat=' + pat); }
            else if (u === null) conLocalFail++; else conVerifFail++;
          }
        }
        if (dead) {
          const wit = witness9(M, fiberClasses.get(pat), ninth);
          const witSet = new Set(wit);
          if (witSet.size === 0) { witBad++; out.push('# WIT9-EMPTY k=' + k + ' ' + side + ' pat=' + pat); }
          else {
            witOK++;
            const key = '[' + [...witSet].sort((a, b) => a - b).join(',') + ']';
            witDist.set(key, (witDist.get(key) || 0) + 1);
            for (const p of witSet) if (p !== 3 && p !== 7 && p !== 19) { witBad++; out.push('# WIT9-STARV-OUT k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + ']'); }
          }
          if (r9.killer) {
            const c = r9.killer;
            const isB = c.sigma === -1;
            let structOK = true;
            const e3 = vOf(3, c.m);
            const j3 = jp.get(3) || 0;
            if (!(c.sigma === eps.get(3))) structOK = false;
            if (!(e3 >= 2 && e3 <= 3 && j3 >= 1 && j3 <= 2 && e3 > j3)) structOK = false;
            for (const { p } of primePowerFactorsNum(c.m)) {
              const e = vOf(p, c.m);
              if (p === 3) continue;
              if (p === 2) {
                if (!(e === 1 || (c.sigma === eps.get(2) && e <= (jp.get(2) || 0)))) structOK = false;
              } else {
                const j = jp.get(p) || 0;
                if (!(j >= 1 && eps.get(p) === c.sigma && e <= j)) structOK = false;
              }
            }
            if (structOK) {
              killerStructOK++;
              if (isB) { killerB++; kB++; btypeKs.set(k, (btypeKs.get(k) || 0) + 1); } else { killerA++; kA++; }
              if (e3 === 2) { srcV3_2++; k32++; } else { srcV3_3++; k33++; }
            }
            else { killerStructBad++; out.push('# KILLER-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma); }
          }
        }
      }
      const dead9FromCollapse = fiber.size - f9set.size;
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead9=' + dHere + ' (killerA:' + kA + ' killerB:' + kB + ' v3=2:' + k32 + ' v3=3:' + k33 + ', coll:' + collHere + ')' + ' collapse-check=' + dead9FromCollapse + (dead9FromCollapse === dHere ? '' : ' MISMATCH'));
    }
  }
  out.push(...perK);
  out.push('');
  out.push(...naiveViol);
  if (naiveViol.length) out.push('# (naive-form violations listed above, cap 40)');
  out.push('');
  out.push('# realized patterns: ' + nReal + ' ; dead_9: ' + nDead9 + ' ; alive_9: ' + nAlive9);
  out.push('# D9 predicate (killer ∨ coll{3,7,19}) vs truth: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# D9 refined pattern form (tw3s pin-aware ∨ tw7 ∨ tw19) vs truth: ' + d9formOK + ' OK, ' + d9formBad + ' VIOLATIONS');
  out.push('# naive bit form (A_d off 9|d ∨ tw7 ∨ tw19) vs truth: ' + naiveFormOK + ' OK, ' + naiveFormBad + ' VIOLATIONS  [f=9-specific: no flag masking]');
  out.push('# refined tw => dead (W9): ' + twDeadOK + ' OK, ' + twDeadBad + ' VIOLATIONS');
  out.push('# NF9 (s = CRT(eps) is a ninth power): ' + nf9OK + ' OK, ' + nf9Bad + ' VIOLATIONS');
  out.push('# blocking rules (B9) vs brute force: ' + blkOK + ' OK, ' + blkBad + ' VIOLATIONS');
  out.push('# construction+verification (succeeds <=> alive): ' + conOK + ' OK, ' + conBad + ' FAILURES ; dead via local failure: ' + conLocalFail + ', via verification: ' + conVerifFail);
  out.push('# monotonicity dead3=>dead9: ' + (mono3Bad === 0 ? 'OK' : mono3Bad + ' VIOLATIONS'));
  out.push('# witnesses present: ' + witOK + ' OK, ' + witBad + ' VIOLATIONS ; starvation witnesses ⊆ {3,7,19} enforced');
  out.push('# killer structure (K2_9): ' + killerStructOK + ' OK, ' + killerStructBad + ' ' + 'FAIL ; A-type: ' + killerA + ', B-type: ' + killerB + ' ; 3-slack source v3(m)=2: ' + srcV3_2 + ', v3(m)=3: ' + srcV3_3);
  out.push('# B-type killers by k: ' + [...btypeKs.entries()].sort((a, b) => a[0] - b[0]).map(([kk, c]) => 'k=' + kk + ':' + c).join(' '));
  out.push('# naive false-positive classification: 3-unpinned(j3=0): ' + naiveCls.j0 + ' ; deep-3-pin(j3>=3): ' + naiveCls.j3deep + ' ; eps3 mismatch A-side: ' + naiveCls.epsMismatchA + ' ; B-side: ' + naiveCls.epsMismatchB + ' ; other-prime unblocked: ' + naiveCls.otherPrime);
  out.push('# collisions: 3 -> ' + nColl3 + ' ; 7 -> ' + nColl7 + ' ; 19 -> ' + nColl19 + ' ; tw3c (A3∧B3 off ∧ 3|k) fired: ' + tw3cFire);
  out.push('# transfer (f2,f3,f9 dead?): ' + [...transfer.entries()].sort().map(([t, c]) => t + ':' + c).join(' '));
  out.push('# witness distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => w + ':' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'd9') process.stdout.write(runD9(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w109.js d9 [kmin] [kmax]'); process.exit(1); }
