#!/usr/bin/env node
// w112.js — Theorem D28: the death structure of realized patterns at f=28 (28th powers).
// DIVERGENCE TEST of the w111 unified criterion (K1592 §10). f=28 = 2^2·7:
//   block primes {3,5,29} ((p-1)|28), conflict primes {} (ratio-2 equation has no prime
//   solution: p-1=2·gcd(28,p-1) -> p ∈ {9,57} only), flag28: p ≢ 1 (mod 8) (= flag12),
//   2-slack depth v2(28)+2 = 4 (image(2^a)={1} a<=4), 7-slack depth v7(28)+1 = 2.
// KEY PREDICTION (w111 divergence): the slack prime 7 is NOT a block prime
//   (image(7) = {1,2,4}, 3 classes) and image(49) = {1,18,30} is NOT a singleton, so:
//   (i)  B-type killers IMPOSSIBLE (v2(7-1)=1 <= v2(28)=2 — K1588 criterion, proven
//        necessary in general by w111 §3) => machine must find 0;
//   (ii) the naive 7-slack term A49-off does NOT kill unconditionally (a 28th power
//        can be ≡ 18 or 30 (mod 49)) => the naive pattern form
//        flag ∨ tw2 ∨ tw3 ∨ tw5 ∨ tw29 ∨ A49-off  MUST have false positives,
//        while the refined pin-aware form (v7(m)=2 ∧ σ=ε7 ∧ j7=1 ∧ all blocked)
//        must be exact. If (i) and (ii) both hold, the two conditions of the
//        unified criterion are SEPARATED (divergence confirmed).
// Monotonicity: 28th ⊆ fourth ∩ seventh => dead4 => dead28 ∧ dead7 => dead28.
//
// Modes:
//   node w112.js d28 <kmin> <kmax>   — full verification vs ground truth, k range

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

// flag28: x^28 ≡ -1 (mod p^a) solvable ⟺ v2(p-1) > 2 ⟺ p ≡ 1 (mod 8); 2-part: a = 1 only.
// IDENTICAL to flag12 (v2(f)=2).
function forcingFlag28(side, k, sD, nD, pat) {
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    for (let i = 0; i < nD3.length; i++) if (pat[sD3.length + i] === '2') {
      const d = nD3[i];
      if (d % 4 === 0) return true;
      for (const p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % 8 !== 1) return true;
    }
  } else {
    for (let i = 0; i < nD.length; i++) if (pat[sD.length + i] === '1') {
      const d = nD[i];
      if (d % 2 === 0) return true;
      for (const p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % 8 !== 1) return true;
    }
  }
  return false;
}

function pinState28(M, pins) {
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

// J28 = max(j_2, min(a_2, 4)): image(2^a) = {1} (a <= 4), 1+16Z (a >= 5). Same depth as f=12.
function J28Of(jp, aOf) { const j2 = jp.get(2) || 0; return Math.max(j2, Math.min(aOf(2), 4)); }

// Lemma B28 rules:
//   p=2: e=1, or (sigma = eps2^true ∧ e <= J28)
//   p=3/5/29 (block, NO slack — p ∤ 28 for 3,5; 29 is block): pinned sigma=eps_p ∧ e<=j_p;
//        unpinned sigma=+1 ∧ e=1
//   p=7 (slack, NOT block — image(7)={1,2,4} 3 classes): pinned sigma=eps7 ∧
//        e <= min(a7, max(j7, 2)) (7-slack depth 2); unpinned NEVER
//   other pinned: sigma=eps_p ∧ e<=j_p ; other unpinned: never
function strictlyBlocked28(c, p, jp, eps, aOf) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (e === 1) return true;
    return c.sigma === eps.get(2) && e <= J28Of(jp, aOf);
  }
  const j = jp.get(p) || 0;
  if (p === 7) {
    if (j >= 1) return c.sigma === eps.get(7) && e <= Math.min(aOf(7), Math.max(j, 2));
    return false;
  }
  if (j >= 1) return c.sigma === eps.get(p) && e <= j;
  if (p === 3 || p === 5 || p === 29) return c.sigma === 1 && e === 1;
  return false;
}

function bruteBlocked28(c, p, jp, eps, img) {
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

// LDC28: killer only (f=28 has NO conflict primes)
function ldc28(cyls, jp, eps, k, M, aOf) {
  let killer = null;
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlocked28(c, p, jp, eps, aOf)) { allb = false; break; }
    }
    if (allb) { killer = c; break; }
  }
  return { killer, collision: null };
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

function construct28(cyls, jp, eps, M, img) {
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
        if (strictlyBlocked28(c, p, jp, eps, aOf)) continue;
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

function witness28(M, rs, img) {
  const res = [];
  for (const { p, pa, set } of img.parts) {
    let all = true;
    for (const r of rs) if (set.has(((r % pa) + pa) % pa)) { all = false; break; }
    if (all) res.push(p);
  }
  return res;
}

// pure-bit tw conditions (no 7-term here — 7 is not a block prime at f=28).
function tw28Conditions(side, k, sD, nD, pat) {
  const off = (d) => {
    if (side === 'npgl') {
      const sD3 = sD.filter(x => x >= 3);
      const i = sD3.indexOf(d);
      return i >= 0 && pat[i] === '0';
    }
    const i = sD.indexOf(d);
    return i >= 0 && pat[i] === '0';
  };
  let tw2 = false;
  if (side === 'npgl') { for (const d of [4, 8, 16]) if (off(d)) { tw2 = true; break; } }
  else { for (const d of [2, 4, 8]) if (off(d)) { tw2 = true; break; } }
  const tw3 = off(3);
  const tw5 = off(5);
  const tw29 = off(29);
  // naive 7-slack term: A_d off for some 49|d in sD (predicted FALSE POSITIVES)
  let naive7 = false;
  const sDall = side === 'npgl' ? sD.filter(x => x >= 3) : sD;
  for (const d of sDall) if (d % 49 === 0 && off(d)) { naive7 = true; break; }
  return { tw2, tw3, tw5, tw29, naive7 };
}

function runD28(kmin, kmax) {
  const out = [];
  out.push('# w112 Theorem D28: dead28 <=> flag28 (p ≢ 1 (mod 8)) ∨ killer28 (NO conflict primes);');
  out.push('# refined pattern form: flag28 ∨ tw2(A4/A8/A16, depth 4) ∨ tw3(A3) ∨ tw5(A5) ∨ tw29(A29) ∨ tw7s(pin-aware 7-slack: v7(m)=2 ∧ σ=ε7 ∧ j7=1);');
  out.push('# naive form replaces tw7s by A49-off — DIVERGENCE PREDICTION (w111/K1592 §10): B-type killers 0 (v2(6)=1<=v2(28)=2)');
  out.push('# BUT naive form MUST have false positives (image(49)={1,18,30} is not a singleton). Both together separate the unified criterion.');
  out.push('# monotonicity dead4=>dead28 ∧ dead7=>dead28 (28th ⊆ fourth ∩ seventh); B28 rules verified brute-force per (cylinder, prime).');
  out.push('');
  let nReal = 0, nDead28 = 0, nAlive28 = 0, nFlag28 = 0;
  let ldcOK = 0, ldcBad = 0, blkOK = 0, blkBad = 0, conOK = 0, conBad = 0, conLocalFail = 0, conVerifFail = 0;
  let witOK = 0, witBad = 0;
  let killerStructOK = 0, killerStructBad = 0, killerB = 0;
  let twDeadOK = 0, twDeadBad = 0, d28formOK = 0, d28formBad = 0;
  let naiveOK = 0, naiveFP = 0, naiveMiss = 0;
  let src2 = 0, src3blk = 0, src5blk = 0, src29blk = 0, src7slack = 0, srcMulti = 0;
  let mono4Bad = 0, mono7Bad = 0;
  let n3blkNo3k = 0, n5blkNo5k = 0, n29blkNo29k = 0, n7slNo7k = 0;
  const fpCls = { j0: 0, j1notkiller: 0, jdeep: 0, other: 0 };
  const transfer = new Map();
  const witDist = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const fourth = powImageData(M, 4);
      const seventh = powImageData(M, 7);
      const img28 = powImageData(M, 28);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, fourth: 0, seventh: 0, p28: 0 }); fiberClasses.set(c.pat, []); }
        const f = fiber.get(c.pat);
        if (fourth.member(c.r)) f.fourth++;
        if (seventh.member(c.r)) f.seventh++;
        if (img28.member(c.r)) f.p28++;
        fiberClasses.get(c.pat).push(c.r);
      }
      const f28set = new Set();
      for (const c of classes) f28set.add(side === 'npgl' ? patternN(k, 28, sD, nD, c.r) : patternG(k, 28, sD, nD, c.r));
      let dHere = 0, flHere = 0, k2s = 0, k3b = 0, k5b = 0, k29b = 0, k7s = 0;
      for (const [pat, f] of fiber) {
        nReal++;
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinState28(M, pins);
        if (!st) { out.push('# PINSTATE-NULL (realized?!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        const { jp, eps } = st;
        const aOf = (p) => img28.part(p).a;
        const cyls = cylinders(side, k, sD, nD, pat);
        const dead = f.p28 === 0; // ground truth
        const flag28 = forcingFlag28(side, k, sD, nD, pat);
        const dead4 = f.fourth === 0, dead7 = f.seventh === 0;
        if (flag28) nFlag28++;
        const tkey = (dead4 ? 'D' : 'A') + (dead7 ? 'D' : 'A') + (dead ? 'D' : 'A');
        transfer.set(tkey, (transfer.get(tkey) || 0) + 1);
        if (dead4 && !dead) { mono4Bad++; out.push('# MONO4-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' dead4 but alive at f=28'); }
        if (dead7 && !dead) { mono7Bad++; out.push('# MONO7-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' dead7 but alive at f=28'); }
        for (const c of cyls) {
          for (const { p } of primePowerFactorsNum(c.m)) {
            const rb = strictlyBlocked28(c, p, jp, eps, aOf);
            const bb = bruteBlocked28(c, p, jp, eps, img28);
            if (rb === bb) blkOK++; else { blkBad++; out.push('# B28-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma + ' p=' + p + ' rule=' + rb + ' brute=' + bb); }
          }
        }
        const r28 = ldc28(cyls, jp, eps, k, M, aOf);
        const pred = flag28 || !!r28.killer;
        if (pred === dead) ldcOK++; else { ldcBad++; out.push('# D28-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' pred=' + pred + ' truth=' + dead + ' flag28=' + flag28 + ' killer=' + (r28.killer ? r28.killer.m + '/' + r28.killer.sigma : 'none')); }
        const tw = tw28Conditions(side, k, sD, nD, pat);
        // refined pin-aware 7-slack killer term
        let tw7sA = false;
        const j7 = jp.get(7) || 0, e7v = eps.get(7) || 0;
        if (j7 === 1) {
          for (const c of cyls) {
            if (vOf(7, c.m) !== 2) continue;
            if (c.sigma !== e7v) continue;
            let allb = true;
            for (const { p } of primePowerFactorsNum(c.m)) {
              if (!strictlyBlocked28(c, p, jp, eps, aOf)) { allb = false; break; }
            }
            if (allb) { tw7sA = true; break; }
          }
        }
        const anyTwR = tw.tw2 || tw.tw3 || tw.tw5 || tw.tw29 || tw7sA;
        if ((flag28 || anyTwR) === dead) d28formOK++; else { d28formBad++; out.push('# D28FORM-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' flag28=' + flag28 + ' tw2=' + tw.tw2 + ' tw3=' + tw.tw3 + ' tw5=' + tw.tw5 + ' tw29=' + tw.tw29 + ' tw7sA=' + tw7sA); }
        if (anyTwR) { if (dead) twDeadOK++; else { twDeadBad++; out.push('# W28-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' refined tw without death'); } }
        // naive form: replaces tw7sA by naive7 (A49-off) — divergence test
        const anyTwN = tw.tw2 || tw.tw3 || tw.tw5 || tw.tw29 || tw.naive7;
        const naivePred = flag28 || anyTwN;
        if (naivePred === dead) naiveOK++;
        else if (naivePred && !dead) {
          naiveFP++;
          if (!flag28) {
            if (j7 === 0) fpCls.j0++;
            else if (j7 === 1) fpCls.j1notkiller++;
            else if (j7 >= 2) fpCls.jdeep++;
            else fpCls.other++;
          }
          out.push('# NAIVE-FP k=' + k + ' ' + side + ' pat=' + pat + ' j7=' + j7 + ' (naive says dead, truth alive — DIVERGENCE)');
        } else { naiveMiss++; out.push('# NAIVE-MISS k=' + k + ' ' + side + ' pat=' + pat + ' (refined fires, naive does not)'); }
        if (dead) {
          nDead28++; dHere++;
          if (flag28) flHere++;
          if (tw.tw3 && k % 3 !== 0) n3blkNo3k++;
          if (tw.tw5 && k % 5 !== 0) n5blkNo5k++;
          if (tw.tw29 && k % 29 !== 0) n29blkNo29k++;
          if (tw7sA && k % 7 !== 0) n7slNo7k++;
        }
        if (!flag28) {
          const s = sConstruct(M, jp, eps);
          const u = construct28(cyls, jp, eps, M, img28);
          let conAlive = false;
          if (u !== null) {
            let v = img28.member(u);
            if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
            const r = (s * u) % M;
            if (v) v = (patOf(r) === pat) && img28.member(r);
            conAlive = v;
          }
          if (!dead) {
            nAlive28++;
            if (conAlive) conOK++; else { conBad++; out.push('# CONSTRUCTION-FAIL-ALIVE k=' + k + ' ' + side + ' pat=' + pat + ' u=' + u); }
          } else {
            if (conAlive) { conBad++; out.push('# CONSTRUCTION-REVIVES-DEAD k=' + k + ' ' + side + ' pat=' + pat); }
            else if (u === null) conLocalFail++; else conVerifFail++;
          }
        }
        if (dead) {
          const wit = witness28(M, fiberClasses.get(pat), img28);
          const witSet = new Set(wit);
          if (witSet.size === 0) { witBad++; out.push('# WIT28-EMPTY k=' + k + ' ' + side + ' pat=' + pat); }
          else {
            witOK++;
            const key = (flag28 ? 'F:' : '') + '[' + [...witSet].sort((a, b) => a - b).join(',') + ']';
            witDist.set(key, (witDist.get(key) || 0) + 1);
            if (!flag28) {
              for (const p of witSet) if (p !== 2 && p !== 3 && p !== 5 && p !== 7 && p !== 29) { witBad++; out.push('# WIT28-STARV-OUT k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + ']'); }
            }
          }
          if (!flag28 && r28.killer) {
            const c = r28.killer;
            if (c.sigma === -1) {
              killerB++;
              killerStructBad++; out.push('# B-KILLER-IMPOSSIBLE k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m);
            } else {
              const src = { s2: false, s3b: false, s5b: false, s29b: false, s7s: false };
              let structOK = true;
              for (const { p } of primePowerFactorsNum(c.m)) {
                const e = vOf(p, c.m);
                const j = jp.get(p) || 0;
                if (p === 2) {
                  if (e >= 2 && j < e && e <= Math.min(aOf(2), 4)) src.s2 = true;
                  if (e > J28Of(jp, aOf)) structOK = false;
                  if (e >= 2 && c.sigma !== eps.get(2)) structOK = false;
                } else if (p === 7) {
                  if (j >= 1) {
                    if (!(c.sigma === eps.get(7) && e <= Math.min(aOf(7), Math.max(j, 2)))) structOK = false;
                    if (j === 1 && e === 2) src.s7s = true;
                  } else {
                    structOK = false; // unpinned 7 can never be in a killer
                  }
                } else if (j >= 1) {
                  if (!(eps.get(p) === c.sigma && e <= j)) structOK = false;
                } else {
                  if (p === 3 && e === 1) src.s3b = true;
                  else if (p === 5 && e === 1) src.s5b = true;
                  else if (p === 29 && e === 1) src.s29b = true;
                  else structOK = false; // unpinned others cannot be in a killer
                }
              }
              const nsrc = (src.s2 ? 1 : 0) + (src.s3b ? 1 : 0) + (src.s5b ? 1 : 0) + (src.s29b ? 1 : 0) + (src.s7s ? 1 : 0);
              if (nsrc === 0) structOK = false;
              if ((src.s2 && !tw.tw2) || (src.s3b && !tw.tw3) || (src.s5b && !tw.tw5) || (src.s29b && !tw.tw29) || (src.s7s && !tw7sA)) structOK = false;
              if (structOK) {
                killerStructOK++;
                if (nsrc >= 2) srcMulti++;
                else if (src.s2) { src2++; k2s++; }
                else if (src.s3b) { src3blk++; k3b++; }
                else if (src.s5b) { src5blk++; k5b++; }
                else if (src.s29b) { src29blk++; k29b++; }
                else { src7slack++; k7s++; }
              }
              else { killerStructBad++; out.push('# KILLER-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m); }
            }
          }
        }
      }
      const dead28FromCollapse = fiber.size - f28set.size;
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead28=' + dHere + ' (flag=' + flHere + ' killer:2sl=' + k2s + ',3blk=' + k3b + ',5blk=' + k5b + ',29blk=' + k29b + ',7sl=' + k7s + ')' + ' collapse-check=' + dead28FromCollapse + (dead28FromCollapse === dHere ? '' : ' MISMATCH'));
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# realized patterns: ' + nReal + ' ; dead_28: ' + nDead28 + ' (forcing flag ' + nFlag28 + ') ; alive_28: ' + nAlive28);
  out.push('# D28 predicate (flag ∨ killer) vs truth: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# D28 refined form (flag ∨ tw2 ∨ tw3 ∨ tw5 ∨ tw29 ∨ tw7s pin-aware) vs truth: ' + d28formOK + ' OK, ' + d28formBad + ' VIOLATIONS');
  out.push('# D28 NAIVE form (tw7s -> A49-off) vs truth: ' + naiveOK + ' OK, ' + naiveFP + ' FALSE-POSITIVE, ' + naiveMiss + ' MISS — DIVERGENCE TEST');
  out.push('# naive FP classification: j7=0 (unpinned): ' + fpCls.j0 + ' ; j7=1 not-killer: ' + fpCls.j1notkiller + ' ; j7>=2 deep: ' + fpCls.jdeep + ' ; other: ' + fpCls.other);
  out.push('# tw => dead (W28, refined): ' + twDeadOK + ' OK, ' + twDeadBad + ' VIOLATIONS');
  out.push('# blocking rules (B28) vs brute force: ' + blkOK + ' OK, ' + blkBad + ' VIOLATIONS');
  out.push('# construction+verification non-forcing (succeeds <=> alive): ' + conOK + ' OK, ' + conBad + ' FAILURES ; dead via local failure: ' + conLocalFail + ', via verification: ' + conVerifFail);
  out.push('# monotonicity dead4=>dead28: ' + (mono4Bad === 0 ? 'OK' : mono4Bad + ' VIOLATIONS') + ' ; dead7=>dead28: ' + (mono7Bad === 0 ? 'OK' : mono7Bad + ' VIOLATIONS'));
  out.push('# witnesses present: ' + witOK + ' OK, ' + witBad + ' VIOLATIONS ; killer structure: ' + killerStructOK + ' OK, ' + killerStructBad + ' FAIL ; B-type killers: ' + killerB + ' (predicted 0 — K1588/w111 §3)');
  out.push('# killer sources: 2-slack ' + src2 + ', 3-block ' + src3blk + ', 5-block ' + src5blk + ', 29-block ' + src29blk + ', 7-slack ' + src7slack + ', multi ' + srcMulti);
  out.push('# block/slack primes need no p|k: 3-term with 3∤k: ' + n3blkNo3k + ' ; 5-block with 5∤k: ' + n5blkNo5k + ' ; 29-block with 29∤k: ' + n29blkNo29k + ' ; 7-slack with 7∤k: ' + n7slNo7k);
  out.push('# transfer (f4,f7,f28 dead?): ' + [...transfer.entries()].sort().map(([t, c]) => t + ':' + c).join(' '));
  out.push('# witness distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => w + ':' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'd28') process.stdout.write(runD28(Number(process.argv[3] || 4), Number(process.argv[4] || 12)));
else { console.error('usage: node w112.js d28 [kmin] [kmax]'); process.exit(1); }
