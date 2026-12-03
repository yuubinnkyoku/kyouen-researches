
#!/usr/bin/env node
// w113.js — Theorems D5 / D7: death structure of realized patterns at f=5 and f=7
// (prime f, the two gaps in the w102–w112 f-series). Odd prime f => NO flag (x^f ≡ -1
// is solvable on every relevant modulus: odd p since v2(p-1) >= 1 > 0 = v2(f), and the
// 2-part since x = -1 works). Structure per K1587 classification:
//   f=5: block primes {} (only 2-part), slack {5} (depth v5(5)+1 = 2, image_5(5) has 4
//        classes -> 5 is NOT a block prime at f=5), conflicts {3,11}
//        ((p-1)/gcd(5,p-1)=2 -> p in {3,11}), B-type POSSIBLE (v2(4)=2 > v2(5)=0).
//   f=7: block primes {}, slack {7} (depth 2, image_7(7) = all 6 classes since x^7 ≡ x
//        (mod 7)), conflicts {3} (p-1 = 2*gcd(7,p-1) -> p in {3,15}), B-type POSSIBLE
//        (v2(6)=1 > 0).
// Predictions tested:
//   (P1) dead_f ⟺ killer ∨ collision (flag never fires).
//   (P2) refined pattern form: twFs (pin-aware f-slack: j_f=1 ∧ v_f(m)=2 ∧ σ=ε_f ∧ all
//        blocked) ∨ tw3c (A3 ∧ nsA3 off ∧ 3|k) [∨ tw11c for f=5] is exact.
//   (P3) naive form (twFs -> A_{f²} off) has FALSE POSITIVES iff f² ∈ sD is realizable:
//        naive-exactness criterion φ(f^{v_f(f)+1}) | f fails (φ(25)=20 ∤ 5, φ(49)=42 ∤ 7).
//   (P4) B-type (σ=-1) killers exist (K1588 sufficiency instances 4 and 5).
//   (P5) pinned-only killers (all sources with j >= e) are excluded by realizability
//        ("realized ⟹ pins are shallow"): a pin at any multiple of p forces the
//        p-coordinate on, so a p-cylinder cannot coexist with j_p >= 1 from a pin.
//        Machine check: killer structure must attribute every killer to the f-slack
//        source (j_f=1 < e=2); collisions attribute to conflict primes.
//   (P6) construction: alive ⟺ construct+verify succeeds; collision deaths fail
//        locally (u === null), killer deaths fail verification.
// Monotonicity: none (5,7 coprime to 4). Transfer (f4, f) recorded: dead4 gives a 4th
// independent regression vs w106; d7 mode's dead7 must equal w112's 216 (cross-run).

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

// flag_f for odd f: never fires (x = -1 solves the 2-part; odd p has v2(p-1) >= 1 > 0).
function forcingFlagP() { return false; }

function pinStateP(M, pins) {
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

// Lemma B_f rules (odd prime f = slack prime SP, depth v_f(f)+1 = 2):
//   p=2: e=1, or (j2 >= 1 ∧ σ=ε2 ∧ e <= j2)  [odd f: NO 2-slack beyond e=1 — x^f ≡ x (mod 2^a)]
//   p=SP: pinned only: σ=ε_SP ∧ e <= min(a_SP, max(j_SP, 2)); unpinned NEVER (image has >1 classes)
//   other p: pinned σ=ε_p ∧ e <= j_p; unpinned never
function strictlyBlockedP(c, p, jp, eps, aOf, SP) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (e === 1) return true;
    const j2 = jp.get(2) || 0;
    return j2 >= 1 && c.sigma === eps.get(2) && e <= j2;
  }
  const j = jp.get(p) || 0;
  if (j < 1) return false;
  if (p === SP) return c.sigma === eps.get(SP) && e <= Math.min(aOf(SP), Math.max(j, 2));
  return c.sigma === eps.get(p) && e <= j;
}

function bruteBlockedP(c, p, jp, eps, img) {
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

// LDC_f: killer ∨ collision over conflict primes (no flag at odd f).
function ldcP(cyls, jp, eps, k, M, aOf, SP, conflicts) {
  let killer = null;
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlockedP(c, p, jp, eps, aOf, SP)) { allb = false; break; }
    }
    if (allb) { killer = c; break; }
  }
  let collision = null;
  for (const p of conflicts) {
    if ((jp.get(p) || 0) >= 1) continue;
    if (!primePowerFactorsNum(M).some(q => q.p === p)) continue;
    let hasPlus = false, hasMinus = false;
    for (const c of cyls) {
      if (vOf(p, c.m) !== 1) continue;
      let others = true;
      for (const { p: q } of primePowerFactorsNum(c.m)) {
        if (q === p) continue;
        if (!strictlyBlockedP(c, q, jp, eps, aOf, SP)) { others = false; break; }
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

function constructP(cyls, jp, eps, M, img, SP) {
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
        if (strictlyBlockedP(c, p, jp, eps, aOf, SP)) continue;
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

// pattern-form terms. refined: twFs (pin-aware f-slack) ∨ conflict terms.
// naive: twFs -> A_{f^2} off (predicted false positives when f² ∈ sD).
function twPConditions(side, k, sD, nD, pat, F) {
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
  let naiveS = false;
  for (const d of sDall) if (d % (F * F) === 0 && off(d)) { naiveS = true; break; }
  const tw3c = off(3) && nsOff(3) && (k % 3 === 0);
  const tw11c = F === 5 ? (off(11) && nsOff(11) && (k % 11 === 0)) : false;
  return { naiveS, tw3c, tw11c };
}

function runDP(F, kmin, kmax) {
  const SP = F, conflicts = F === 5 ? [3, 11] : [3];
  const witAllow = F === 5 ? [2, 3, 5, 11] : [2, 3, 7];
  const out = [];
  out.push('# w113 Theorem D' + F + ': dead_' + F + ' <=> killer_' + F + ' ∨ collision_' + F + ' (odd prime f: NO flag — x^f ≡ -1 solvable everywhere relevant)');
  out.push('# block primes {} (2-part only), slack {' + SP + '} (depth 2, NOT block: image_' + F + '(' + SP + ') > 1 class), conflicts {' + conflicts.join(',') + '}, B-type POSSIBLE (v2(' + SP + '-1) > 0)');
  out.push('# refined form: tw' + SP + 's (pin-aware: j=' + SP + '1 ∧ v_' + SP + '(m)=2 ∧ σ=ε_' + SP + ') ∨ tw3c (A3 ∧ nsA3 off ∧ 3|k)' + (F === 5 ? ' ∨ tw11c (A11 ∧ nsA11 off ∧ 11|k)' : ''));
  out.push('# naive form replaces tw' + SP + 's by A_' + (SP * SP) + '-off — naive-exactness φ(' + SP + '^2) | ' + SP + ' fails, so FPs predicted iff ' + (SP * SP) + ' ∈ sD realizable');
  out.push('');
  let nReal = 0, nDead = 0, nAlive = 0;
  let ldcOK = 0, ldcBad = 0, blkOK = 0, blkBad = 0, conOK = 0, conBad = 0, conLocalFail = 0, conVerifFail = 0;
  let witOK = 0, witBad = 0;
  let formOK = 0, formBad = 0, naiveOK = 0, naiveFP = 0, naiveMiss = 0, wOK = 0, wBad = 0;
  let killerA = 0, killerB = 0, killerStructOK = 0, killerStructBad = 0, pinnedOnly = 0;
  let col3 = 0, col11 = 0, colOK = 0, colBad = 0;
  let srcSlack = 0, naiveFPCls = { j0: 0, j1: 0, jdeep: 0 };
  const transfer = new Map();
  const witDist = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const fourth = powImageData(M, 4);
      const imgF = powImageData(M, F);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { fourth: 0, pF: 0 }); fiberClasses.set(c.pat, []); }
        const f = fiber.get(c.pat);
        if (fourth.member(c.r)) f.fourth++;
        if (imgF.member(c.r)) f.pF++;
        fiberClasses.get(c.pat).push(c.r);
      }
      const fset = new Set();
      for (const c of classes) fset.add(side === 'npgl' ? patternN(k, F, sD, nD, c.r) : patternG(k, F, sD, nD, c.r));
      let dHere = 0, kHere = 0, cHere = 0, bHere = 0;
      for (const [pat, f] of fiber) {
        nReal++;
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinStateP(M, pins);
        if (!st) { out.push('# PINSTATE-NULL (realized?!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        const { jp, eps } = st;
        const aOf = (p) => imgF.part(p).a;
        const cyls = cylinders(side, k, sD, nD, pat);
        const dead = f.pF === 0;
        const dead4 = f.fourth === 0;
        const tkey = (dead4 ? 'D' : 'A') + (dead ? 'D' : 'A');
        transfer.set(tkey, (transfer.get(tkey) || 0) + 1);
        for (const c of cyls) {
          for (const { p } of primePowerFactorsNum(c.m)) {
            const rb = strictlyBlockedP(c, p, jp, eps, aOf, SP);
            const bb = bruteBlockedP(c, p, jp, eps, imgF);
            if (rb === bb) blkOK++; else { blkBad++; out.push('# B' + F + '-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma + ' p=' + p + ' rule=' + rb + ' brute=' + bb); }
          }
        }
        const rF = ldcP(cyls, jp, eps, k, M, aOf, SP, conflicts);
        const pred = !!rF.killer || rF.collision !== null;
        if (pred === dead) ldcOK++; else { ldcBad++; out.push('# D' + F + '-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' pred=' + pred + ' truth=' + dead + ' killer=' + (rF.killer ? rF.killer.m + '/' + rF.killer.sigma : 'none') + ' collision=' + rF.collision); }
        const tw = twPConditions(side, k, sD, nD, pat, F);
        let twFs = false;
        const jSP = jp.get(SP) || 0, eSP = eps.get(SP) || 0;
        if (jSP === 1) {
          for (const c of cyls) {
            if (vOf(SP, c.m) !== 2) continue;
            if (c.sigma !== eSP) continue;
            let allb = true;
            for (const { p } of primePowerFactorsNum(c.m)) {
              if (!strictlyBlockedP(c, p, jp, eps, aOf, SP)) { allb = false; break; }
            }
            if (allb) { twFs = true; break; }
          }
        }
        const refined = twFs || tw.tw3c || tw.tw11c;
        if (refined === dead) formOK++; else { formBad++; out.push('# FORM' + F + '-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' twFs=' + twFs + ' tw3c=' + tw.tw3c + ' tw11c=' + tw.tw11c); }
        if (refined && dead) wOK++; else if (refined && !dead) { wBad++; out.push('# W' + F + '-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' refined fires but alive'); }
        const naive = tw.naiveS || tw.tw3c || tw.tw11c;
        if (naive === dead) naiveOK++;
        else if (naive && !dead) {
          naiveFP++;
          if (jSP === 0) naiveFPCls.j0++; else if (jSP === 1) naiveFPCls.j1++; else naiveFPCls.jdeep++;
          out.push('# NAIVE-FP k=' + k + ' ' + side + ' pat=' + pat + ' j' + SP + '=' + jSP + ' (naive says dead, truth alive)');
        } else { naiveMiss++; out.push('# NAIVE-MISS k=' + k + ' ' + side + ' pat=' + pat); }
        if (dead) {
          nDead++; dHere++;
          const s = sConstruct(M, jp, eps);
          const u = constructP(cyls, jp, eps, M, imgF, SP);
          let conAlive = false;
          if (u !== null) {
            let v = imgF.member(u);
            if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
            const r = (s * u) % M;
            if (v) v = (patOf(r) === pat) && imgF.member(r);
            conAlive = v;
          }
          if (conAlive) { conBad++; out.push('# CONSTRUCTION-REVIVES-DEAD k=' + k + ' ' + side + ' pat=' + pat); }
          else if (u === null) conLocalFail++; else conVerifFail++;
          const wit = witnessP(M, fiberClasses.get(pat), imgF);
          const witSet = new Set(wit);
          if (witSet.size === 0) { witBad++; out.push('# WIT-EMPTY k=' + k + ' ' + side + ' pat=' + pat); }
          else {
            witOK++;
            witDist.set('[' + [...witSet].sort((a, b) => a - b).join(',') + ']', (witDist.get('[' + [...witSet].sort((a, b) => a - b).join(',') + ']') || 0) + 1);
            for (const p of witSet) if (!witAllow.includes(p)) { witBad++; out.push('# WIT-OUT k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + ']'); }
          }
          if (rF.killer) {
            kHere++;
            const c = rF.killer;
            if (c.sigma === -1) { killerB++; bHere++; } else killerA++;
            // structure: every prime of m either pinned-covered (e <= j_p, σ=ε_p) or the SP-slack source (j_SP=1 < e=2)
            let structOK = true, hasSrc = false, allPinned = true;
            for (const { p } of primePowerFactorsNum(c.m)) {
              const e = vOf(p, c.m);
              const j = jp.get(p) || 0;
              if (p === SP) {
                if (j === 1 && e === 2 && c.sigma === eps.get(SP)) hasSrc = true;
                else if (j >= e && c.sigma === eps.get(SP)) { /* pinned-covered */ }
                else structOK = false;
              } else {
                if (e === 1 && p === 2) { /* trivial */ allPinned = allPinned && true; }
                else if (j >= e && c.sigma === eps.get(p)) { /* pinned-covered */ }
                else structOK = false;
              }
            }
            if (structOK && hasSrc) { killerStructOK++; srcSlack++; }
            else if (structOK && !hasSrc) { pinnedOnly++; out.push('# PINNED-ONLY-KILLER k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma); }
            else { killerStructBad++; out.push('# KILLER-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma); }
          } else if (rF.collision !== null) {
            cHere++;
            if (rF.collision === 3) col3++; else if (rF.collision === 11) col11++;
            // collision consistency: local construction failure expected
            colOK++;
          }
        } else {
          nAlive++;
          const s = sConstruct(M, jp, eps);
          const u = constructP(cyls, jp, eps, M, imgF, SP);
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
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead' + F + '=' + dHere + ' (killer=' + kHere + ' [B=' + bHere + '], collision=' + cHere + ')' + ' collapse-check=' + deadFromCollapse + (deadFromCollapse === dHere ? '' : ' MISMATCH'));
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# realized patterns: ' + nReal + ' ; dead_' + F + ': ' + nDead + ' ; alive_' + F + ': ' + nAlive);
  out.push('# D' + F + ' predicate (killer ∨ collision) vs truth: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# refined form (tw' + SP + 's pin-aware ∨ tw3c' + (F === 5 ? ' ∨ tw11c' : '') + ') vs truth: ' + formOK + ' OK, ' + formBad + ' VIOLATIONS');
  out.push('# naive form (tw' + SP + 's -> A_' + (SP * SP) + ' off) vs truth: ' + naiveOK + ' OK, ' + naiveFP + ' FALSE-POSITIVE, ' + naiveMiss + ' MISS ; FP cls j=0:' + naiveFPCls.j0 + ' j=1:' + naiveFPCls.j1 + ' j>=2:' + naiveFPCls.jdeep);
  out.push('# W' + F + ' (refined ⟹ dead): ' + wOK + ' OK, ' + wBad + ' VIOLATIONS');
  out.push('# blocking rules B' + F + ' vs brute force: ' + blkOK + ' OK, ' + blkBad + ' VIOLATIONS');
  out.push('# construction: alive ' + conOK + ' OK / ' + conBad + ' FAIL ; dead: local-fail ' + conLocalFail + ' (collision expected), verification-fail ' + conVerifFail + ' (killer expected)');
  out.push('# collision deaths: 3-collision ' + col3 + ', 11-collision ' + col11 + ' ; collision-vs-localfail cross-check: ' + (conLocalFail === col3 + col11 ? 'MATCH' : 'MISMATCH ' + conLocalFail + ' vs ' + (col3 + col11)));
  out.push('# killers: A-type ' + killerA + ', B-type ' + killerB + ' (B predicted POSSIBLE: v2(' + SP + '-1) > 0) ; structure: slack-source ' + srcSlack + ', pinned-only ' + pinnedOnly + ' (P5 predicts 0), fail ' + killerStructBad);
  out.push('# witnesses: ' + witOK + ' OK, ' + witBad + ' VIOLATIONS (allowed set {' + witAllow.join(',') + '})');
  out.push('# transfer (f4,' + F + '): ' + [...transfer.entries()].sort().map(([t, c]) => t + ':' + c).join(' '));
  out.push('# witness distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).slice(0, 30).map(([w, c]) => w + ':' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'd5') process.stdout.write(runDP(5, Number(process.argv[3] || 4), Number(process.argv[4] || 12)));
else if (mode === 'd7') process.stdout.write(runDP(7, Number(process.argv[3] || 4), Number(process.argv[4] || 12)));
else { console.error('usage: node w113.js d5|d7 [kmin] [kmax]'); process.exit(1); }
