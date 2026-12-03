#!/usr/bin/env node
// w107.js — Theorem D6: the death structure of realized patterns at f=6 (sixth powers).
// First machine test of the K1587 general-f prime classification:
//   block primes {3,7} ((p-1)|6), conflict primes {5,13} ((p-1)/gcd(6,p-1)=2),
//   -1 non-sixth <=> v2(p-1) <= v2(6) = 1 (p ≡ 3 mod 4) => flag6 = flag2,
//   2-primary depth v2(6)+2 = 3 (sixth(2^a) = {1} a<=3, 1+8Z a>=4),
//   odd slack at p|f: 3-slack depth v3(6)+1 = 2 (sixth(9) = {1}, sixth(27+) = 1+9Z).
//
// Predicted D6 (pattern form): dead6 <=> flag2 ∨ tw2 (A4/A8 off, depth 3) ∨ tw3 (A3 off,
// 3-block — NO 3|k needed) ∨ tw7 (A7 off, 7-block — NO 7|k needed, unlike f=3's collision)
// ∨ tw5 (A5∧B5 off ∧ 5|k — f=2's collision form) ∨ tw13 (A13∧B13 off ∧ 13|k — new)
// ∨ 3-slack killer (v3(m)=2, j3=1, a3>=2, sigma=eps3 — f=3's mechanism, B-type possible).
// Monotonicity: sixth ⊆ QR ∩ cubes => dead2 => dead6 ∧ dead3 => dead6 (K1587 prediction).
//
// LDC6: dead6 <=> flag6 ∨ killer ∨ collision{5,13}. Collision at p: both-sign off-cylinders
// with v_p(m)=1, p unpinned, blocked at all other primes of their moduli; u_p ∈ sixth(p^a)
// has mod-p class in {1,-1} = sixth(p), each sign covered by one cylinder.
//
// Modes:
//   node w107.js d6 <kmin> <kmax>   — full verification vs ground truth, k range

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

// f-th power image of (Z/M)*: per-prime-power images, CRT membership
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

// on-pins (w101/w102/w104/w106, unchanged)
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
// flag6 = flag2 (v2(6)=1: x^6 ≡ -1 unsolvable at 2^a for a>=2, odd p ≡ 3 mod 4)
function forcingFlag6(side, k, sD, nD, pat) {
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    for (let i = 0; i < nD3.length; i++) if (pat[sD3.length + i] === '2') {
      const d = nD3[i];
      if (d % 4 === 0) return true;
      for (const p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % 4 === 3) return true;
    }
  } else {
    for (let i = 0; i < nD.length; i++) if (pat[sD.length + i] === '1') {
      const d = nD[i];
      if (d % 2 === 0) return true;
      for (const p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % 4 === 3) return true;
    }
  }
  return false;
}

// pin state with TRUE sign at p=2 (w106, unchanged)
function pinState6(M, pins) {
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
    if (p === 2 && j <= 1) e = 1; // true sign: depth-1 pins at 2 are vacuous
    jp.set(p, j);
    eps.set(p, e);
  }
  return { jp, eps };
}

// off-cylinders (w102/w104/w106, unchanged)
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

// J6 = max(j_2, min(a_2, 3)): sixth(2^a) = {1} (a ≤ 3), 1+8Z (a ≥ 4)
function J6Of(jp, aOf) { const j2 = jp.get(2) || 0; return Math.max(j2, Math.min(aOf(2), 3)); }

// rule-based blocking (Lemma B6) — the classification's predicted rules:
//   p=2: e=1, or (sigma = eps2^true ∧ e <= J6)
//   p=3 pinned: j3>=2: sigma=eps3 ∧ e<=j3; j3=1: sigma=eps3 ∧ e <= (a3>=2 ? 2 : 1)  [3-slack depth 2]
//   p=3 unpinned: sigma=+1 ∧ e <= (a3>=2 ? 2 : 1)   [block prime, depth up to 2]
//   p=7 unpinned: sigma=+1 ∧ e=1                    [block prime]
//   other pinned odd (incl. 5,7,13): sigma=eps_p ∧ e<=j_p
//   unpinned 5, 13: NEVER (conflict primes — handled by collision)
//   other unpinned: never
function strictlyBlocked6(c, p, jp, eps, aOf) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (e === 1) return true;
    return c.sigma === eps.get(2) && e <= J6Of(jp, aOf);
  }
  const j = jp.get(p) || 0;
  if (p === 3) {
    const depth = aOf(3) >= 2 ? 2 : 1;
    if (j >= 2) return c.sigma === eps.get(3) && e <= j;
    if (j === 1) return c.sigma === eps.get(3) && e <= depth; // 3-slack
    return c.sigma === 1 && e <= depth; // unpinned 3-block
  }
  if (j >= 1) return c.sigma === eps.get(p) && e <= j;
  if (p === 7) return c.sigma === 1 && e === 1; // unpinned 7-block
  return false; // unpinned 5, 13 (conflict) and others
}

// brute-force blocking: every u in U_p = sixth(p^a) ∩ {u ≡ 1 mod p^j} matches the target
function bruteBlocked6(c, p, jp, eps, sixth) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  const part = sixth.part(p);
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

// LDC6 death predicate: killer ∨ collision{5,13}
function ldc6(cyls, jp, eps, k, M, aOf) {
  let killer = null;
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlocked6(c, p, jp, eps, aOf)) { allb = false; break; }
    }
    if (allb) { killer = c; break; }
  }
  let collision = null;
  for (const p of [5, 13]) {
    if ((jp.get(p) || 0) >= 1) continue; // pinned: killer path handles
    if (!primePowerFactorsNum(M).some(q => q.p === p)) continue; // p ∤ M
    let hasPlus = false, hasMinus = false;
    for (const c of cyls) {
      if (vOf(p, c.m) !== 1) continue;
      let others = true;
      for (const { p: q } of primePowerFactorsNum(c.m)) {
        if (q === p) continue;
        if (!strictlyBlocked6(c, q, jp, eps, aOf)) { others = false; break; }
      }
      if (others) { if (c.sigma === 1) hasPlus = true; else hasMinus = true; }
    }
    if (hasPlus && hasMinus) { collision = p; break; }
  }
  return { killer, collision };
}

// clean multi-modulus CRT over pairwise-coprime prime powers with product M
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

// constructive aliveness: per-prime local dodge over U_p, then CRT + full verification
function construct6(cyls, jp, eps, M, sixth) {
  const aOf = (q) => sixth.part(q).a;
  const chosen = [];
  for (const { p, a, pa, set } of sixth.parts) {
    const j = jp.get(p) || 0;
    let pick = null;
    for (const u of set) {
      if (j >= 1 && (u % Math.pow(p, j)) !== 1) continue;
      let ok = true;
      for (const c of cyls) {
        const e = vOf(p, c.m);
        if (e === 0) continue;
        if (strictlyBlocked6(c, p, jp, eps, aOf)) continue;
        const pe = Math.pow(p, e);
        const epsP = j >= 1 ? eps.get(p) : 1;
        const tau = ((epsP * c.sigma) % pe + pe) % pe;
        if (u % pe === tau) { ok = false; break; }
      }
      if (ok) { pick = u; break; }
    }
    if (pick === null) return null; // local failure (collision or uncovered block)
    chosen.push({ pa, v: pick });
  }
  return crtJoin(chosen, M);
}

// constructive s (Lemma S6): CRT(eps_p at pinned, 1 at unpinned)
function sConstruct(M, jp, eps) {
  const pairs = primePowerFactorsNum(M).map(({ p, a }) => {
    const pa = Math.pow(p, a);
    const j = jp.get(p) || 0;
    const sv = j >= 1 ? (eps.get(p) === 1 ? 1 : pa - 1) : 1;
    return { pa, v: sv };
  });
  return crtJoin(pairs, M);
}

// witness primes at f=6: p with all fiber classes non-sixth-powers at p
function witness6(M, rs, sixth) {
  const res = [];
  for (const { p, pa, set } of sixth.parts) {
    let all = true;
    for (const r of rs) if (set.has(((r % pa) + pa) % pa)) { all = false; break; }
    if (all) res.push(p);
  }
  return res;
}

// tw conditions (Theorem D6 pattern form).
// NPGL: A_d off for d ∈ {3}, {7}, {4,8}; B_d off for d ∈ {5}, {13} (with d|k).
// GSPLIT: eps^s_d off for d ∈ {3}, {7}, {2,4}; eps^n_d off for d ∈ {5}, {13} (with d|k).
function tw6Conditions(side, k, sD, nD, pat) {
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
  const tw3 = off(3);
  const tw7 = off(7);
  let tw2 = false;
  if (side === 'npgl') { for (const d of [4, 8]) if (off(d)) { tw2 = true; break; } }
  else { for (const d of [2, 4]) if (off(d)) { tw2 = true; break; } }
  const tw5 = off(5) && nsOff(5) && (k % 5 === 0);
  const tw13 = off(13) && nsOff(13) && (k % 13 === 0);
  return { tw2, tw3, tw5, tw7, tw13 };
}

function runD6(kmin, kmax) {
  const out = [];
  out.push('# w107 Theorem D6: dead6 <=> flag2 ∨ killer6 ∨ collision{5,13};');
  out.push('# pattern form: flag2 ∨ tw2(A4/A8) ∨ tw3(A3) ∨ tw7(A7) ∨ tw5(A5∧B5∧5|k) ∨ tw13(A13∧B13∧13|k) ∨ 3slk-killer;');
  out.push('# monotonicity dead2=>dead6 ∧ dead3=>dead6 (sixth ⊆ QR ∩ cubes); B6 rules verified brute-force per (cylinder, prime).');
  out.push('');
  let nReal = 0, nDead6 = 0, nAlive6 = 0, nFlag6 = 0;
  let ldcOK = 0, ldcBad = 0, blkOK = 0, blkBad = 0, conOK = 0, conBad = 0, conLocalFail = 0, conVerifFail = 0;
  let witOK = 0, witBad = 0;
  let killerStructOK = 0, killerStructBad = 0, killerB = 0, killerB3slk = 0;
  let twDeadOK = 0, twDeadBad = 0, d6formOK = 0, d6formBad = 0;
  let src2 = 0, src3slk = 0, src3blk = 0, src7 = 0, srcMulti = 0;
  let nColl5 = 0, nColl13 = 0;
  let mono2Bad = 0, mono3Bad = 0;
  let n7blockNo7k = 0; // A7 off ∧ 7 ∤ k ∧ dead (the K1587 prediction: no 7|k needed)
  let n3blockNo3k = 0;
  // transfer matrix (f2, f3, f6 deaths)
  const transfer = new Map();
  const witDist = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const qr = powImageData(M, 2);
      const cubes = powImageData(M, 3);
      const sixth = powImageData(M, 6);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, qr: 0, cube: 0, sixth: 0 }); fiberClasses.set(c.pat, []); }
        const f = fiber.get(c.pat);
        f.size++;
        if (qr.member(c.r)) f.qr++;
        if (cubes.member(c.r)) f.cube++;
        if (sixth.member(c.r)) f.sixth++;
        fiberClasses.get(c.pat).push(c.r);
      }
      // collapse_f6 cross-check: distinct f=6 pattern strings
      const f6set = new Set();
      for (const c of classes) f6set.add(side === 'npgl' ? patternN(k, 6, sD, nD, c.r) : patternG(k, 6, sD, nD, c.r));
      let dHere = 0, flHere = 0, k2s = 0, k3s = 0, k7s = 0, collHere = 0;
      for (const [pat, f] of fiber) {
        nReal++;
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinState6(M, pins);
        if (!st) { out.push('# PINSTATE-NULL (realized?!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        const { jp, eps } = st;
        const aOf = (p) => sixth.part(p).a;
        const cyls = cylinders(side, k, sD, nD, pat);
        const dead = f.sixth === 0; // ground truth
        const flag6 = forcingFlag6(side, k, sD, nD, pat);
        const dead2 = f.qr === 0, dead3 = f.cube === 0;
        if (flag6) nFlag6++;
        // transfer matrix + monotonicity (sixth ⊆ QR ∩ cubes)
        const tkey = (dead2 ? 'D' : 'A') + (dead3 ? 'D' : 'A') + (dead ? 'D' : 'A');
        transfer.set(tkey, (transfer.get(tkey) || 0) + 1);
        if (dead2 && !dead) { mono2Bad++; out.push('# MONO2-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' dead2 but alive at f=6'); }
        if (dead3 && !dead) { mono3Bad++; out.push('# MONO3-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' dead3 but alive at f=6'); }
        // blocking rules vs brute force (Lemma B6)
        for (const c of cyls) {
          for (const { p } of primePowerFactorsNum(c.m)) {
            const rb = strictlyBlocked6(c, p, jp, eps, aOf);
            const bb = bruteBlocked6(c, p, jp, eps, sixth);
            if (rb === bb) blkOK++; else { blkBad++; out.push('# B6-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma + ' p=' + p + ' rule=' + rb + ' brute=' + bb); }
          }
        }
        // LDC6 predicate: dead <=> flag ∨ killer ∨ collision
        const r6 = ldc6(cyls, jp, eps, k, M, aOf);
        const pred = flag6 || !!r6.killer || !!r6.collision;
        if (pred === dead) ldcOK++; else { ldcBad++; out.push('# D6-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' pred=' + pred + ' truth=' + dead + ' flag6=' + flag6 + ' killer=' + (r6.killer ? r6.killer.m + '/' + r6.killer.sigma : 'none') + ' coll=' + r6.collision); }
        // Theorem D6 pattern form
        const { tw2, tw3, tw5, tw7, tw13 } = tw6Conditions(side, k, sD, nD, pat);
        let has3slk = false;
        if (r6.killer) {
          const c = r6.killer;
          if (vOf(3, c.m) === 2 && (jp.get(3) || 0) === 1 && aOf(3) >= 2 && c.sigma === eps.get(3)) has3slk = true;
        }
        const anyTw = tw2 || tw3 || tw5 || tw7 || tw13 || has3slk;
        if ((flag6 || anyTw) === dead) d6formOK++; else { d6formBad++; out.push('# D6FORM-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' flag6=' + flag6 + ' tw2=' + tw2 + ' tw3=' + tw3 + ' tw5=' + tw5 + ' tw7=' + tw7 + ' tw13=' + tw13 + ' 3slk=' + has3slk); }
        // W6: tw => dead
        if (tw2 || tw3 || tw5 || tw7 || tw13) { if (dead) twDeadOK++; else { twDeadBad++; out.push('# W6-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' tw without death'); } }
        if (dead) {
          nDead6++; dHere++;
          if (flag6) flHere++;
          if (r6.collision === 5) collHere++;
          if (r6.collision === 13) collHere++;
          // K1587 prediction counters: block primes need no p|k
          if (tw7 && k % 7 !== 0) n7blockNo7k++;
          if (tw3 && k % 3 !== 0) n3blockNo3k++;
        }
        // construction + verification (non-forcing): succeeds (r = s*u ∈ F ∩ sixth) <=> alive
        if (!flag6) {
          const s = sConstruct(M, jp, eps);
          const u = construct6(cyls, jp, eps, M, sixth);
          let conAlive = false;
          if (u !== null) {
            let v = sixth.member(u);
            if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
            const r = (s * u) % M;
            if (v) v = (patOf(r) === pat) && sixth.member(r);
            conAlive = v;
          }
          if (!dead) {
            nAlive6++;
            if (conAlive) conOK++; else { conBad++; out.push('# CONSTRUCTION-FAIL-ALIVE k=' + k + ' ' + side + ' pat=' + pat + ' u=' + u); }
          } else {
            if (conAlive) { conBad++; out.push('# CONSTRUCTION-REVIVES-DEAD k=' + k + ' ' + side + ' pat=' + pat); }
            else if (u === null) conLocalFail++; else conVerifFail++;
          }
        }
        if (dead) {
          const wit = witness6(M, fiberClasses.get(pat), sixth);
          const witSet = new Set(wit);
          if (witSet.size === 0) { witBad++; out.push('# WIT6-EMPTY k=' + k + ' ' + side + ' pat=' + pat); }
          else {
            witOK++;
            const key = (flag6 ? 'F:' : '') + '[' + [...witSet].sort((a, b) => a - b).join(',') + ']';
            witDist.set(key, (witDist.get(key) || 0) + 1);
            if (!flag6) {
              // starvation witnesses should be ⊆ {2,3,5,7,13} (classification prediction)
              for (const p of witSet) if (p !== 2 && p !== 3 && p !== 5 && p !== 7 && p !== 13) { witBad++; out.push('# WIT6-STARV-OUT k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + ']'); }
            }
          }
          // killer structure (K1_6/K2_6), non-forcing only
          if (!flag6 && r6.killer) {
            const c = r6.killer;
            if (c.sigma === -1) {
              killerB++;
              // B-type killers must be 3-slack (v3(m)=2, j3=1, sigma=eps3=-1)
              if (vOf(3, c.m) === 2 && (jp.get(3) || 0) === 1 && aOf(3) >= 2 && eps.get(3) === -1) { killerB3slk++; killerStructOK++; }
              else { killerStructBad++; out.push('# B-KILLER-NOT-3SLK k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m); }
            } else {
              // A-type: sources = non-covering primes; classify
              const src = { s2: false, s3slk: false, s3blk: false, s7: false };
              let structOK = true;
              for (const { p } of primePowerFactorsNum(c.m)) {
                const e = vOf(p, c.m);
                const j = jp.get(p) || 0;
                if (p === 2) {
                  if (e >= 2 && j < e && e <= Math.min(aOf(2), 3)) src.s2 = true;
                  if (e > J6Of(jp, aOf)) structOK = false;
                  if (e >= 2 && c.sigma !== eps.get(2)) structOK = false;
                } else if (p === 3) {
                  if (j === 1 && e === 2 && aOf(3) >= 2) src.s3slk = true;
                  else if (j === 0 && e <= (aOf(3) >= 2 ? 2 : 1)) src.s3blk = true;
                  else if (!(j >= 1 && eps.get(3) === 1 && e <= (j >= 2 ? j : (aOf(3) >= 2 ? 2 : 1)))) structOK = false;
                } else if (j >= 1) {
                  if (!(eps.get(p) === 1 && e <= j)) structOK = false;
                } else {
                  if (p === 7 && e === 1) src.s7 = true;
                  else structOK = false; // unpinned 5/13 cannot be in a killer
                }
              }
              const nsrc = (src.s2 ? 1 : 0) + (src.s3slk ? 1 : 0) + (src.s3blk ? 1 : 0) + (src.s7 ? 1 : 0);
              if (nsrc === 0) structOK = false;
              if ((src.s2 && !tw2) || (src.s3blk && !tw3) || (src.s7 && !tw7)) structOK = false;
              if (src.s3slk && !has3slk) structOK = false;
              if (structOK) {
                killerStructOK++;
                if (nsrc >= 2) srcMulti++;
                else if (src.s2) { src2++; k2s++; }
                else if (src.s3slk) { src3slk++; k3s++; }
                else if (src.s3blk) { src3blk++; k3s++; }
                else { src7++; k7s++; }
              }
              else { killerStructBad++; out.push('# KILLER-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m); }
            }
          }
          if (!flag6 && r6.collision === 5) nColl5++;
          if (!flag6 && r6.collision === 13) nColl13++;
        }
      }
      const dead6FromCollapse = fiber.size - f6set.size;
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead6=' + dHere + ' (flag=' + flHere + ' killer:2sl=' + k2s + ',3src=' + k3s + ',7blk=' + k7s + ',coll=' + collHere + ')' + ' collapse-check=' + dead6FromCollapse + (dead6FromCollapse === dHere ? '' : ' MISMATCH'));
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# realized patterns: ' + nReal + ' ; dead_6: ' + nDead6 + ' (forcing flag ' + nFlag6 + ') ; alive_6: ' + nAlive6);
  out.push('# D6 predicate (flag ∨ killer ∨ coll{5,13}) vs truth: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# D6 pattern form (flag ∨ tw2 ∨ tw3 ∨ tw5 ∨ tw7 ∨ tw13 ∨ 3slk) vs truth: ' + d6formOK + ' OK, ' + d6formBad + ' VIOLATIONS');
  out.push('# tw => dead (W6): ' + twDeadOK + ' OK, ' + twDeadBad + ' VIOLATIONS');
  out.push('# blocking rules (B6) vs brute force: ' + blkOK + ' OK, ' + blkBad + ' VIOLATIONS');
  out.push('# construction+verification non-forcing (succeeds <=> alive): ' + conOK + ' OK, ' + conBad + ' FAILURES ; dead via local failure: ' + conLocalFail + ', via verification: ' + conVerifFail);
  out.push('# monotonicity dead2=>dead6: ' + (mono2Bad === 0 ? 'OK' : mono2Bad + ' VIOLATIONS') + ' ; dead3=>dead6: ' + (mono3Bad === 0 ? 'OK' : mono3Bad + ' VIOLATIONS'));
  out.push('# witnesses present: ' + witOK + ' OK, ' + witBad + ' VIOLATIONS ; killer structure: ' + killerStructOK + ' OK, ' + killerStructBad + ' FAIL ; B-type killers: ' + killerB + ' (3-slack: ' + killerB3slk + ')');
  out.push('# killer sources: 2-slack ' + src2 + ', 3-slack ' + src3slk + ', 3-block ' + src3blk + ', 7-block ' + src7 + ', multi ' + srcMulti);
  out.push('# collisions: 5 -> ' + nColl5 + ' deaths, 13 -> ' + nColl13 + ' deaths');
  out.push('# block primes need no p|k: 7-block deaths with 7∤k: ' + n7blockNo7k + ' ; 3-block deaths with 3∤k: ' + n3blockNo3k);
  out.push('# transfer (f2,f3,f6 dead?): ' + [...transfer.entries()].sort().map(([t, c]) => t + ':' + c).join(' '));
  out.push('# witness distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => w + ':' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'd6') process.stdout.write(runD6(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w107.js d6 [kmin] [kmax]'); process.exit(1); }
