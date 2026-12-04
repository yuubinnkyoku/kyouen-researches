#!/usr/bin/env node
// w106.js — Theorem D4: the death structure of realized patterns at f=4 (fourth powers).
//
// Ground truth: a realized f=1 pattern P is dead at f=4 iff fiber(P) ∩ fourth(M) = ∅, where
// fourth(M) = {x^4 : x in (Z/M)*}. Equivalently collapse_f4 = collapse_f1 - #(dead patterns).
//
// Framework (proved in proof.md, machine-verified here), non-forcing regime:
//   Fix s = CRT(eps_p mod p^a_p at pinned primes, 1 elsewhere) with TRUE sign at p=2
//   (a -1 pin at depth 1 is vacuous: r odd). Lemma S4: s in C ∩ fourth(M) for every
//   non-forcing realized pattern; conversely the forcing flag (Prop R4) implies C ∩ fourth = ∅,
//   so flag4 <=> s ∉ fourth(M) (both directions machine-checked).
//   alive <=> exists u ∈ Q_K^(4) = fourth(M) ∩ {u ≡ 1 (mod p^{j_p}) ∀ pinned p} dodging every
//   off-cylinder c=(m,sigma): u ≢ s^{-1}sigma (mod m), i.e. r = s*u ∈ F ∩ fourth(M).
//   Local admissible sets U_p = fourth(p^a_p) ∩ {u ≡ 1 (mod p^{j_p})}:
//     odd p: 1+pZ ⊆ fourth (Sylow of odd order);
//     p=2: fourth(2^a) = {1} (a ≤ 4), 1+16Z (a ≥ 5)  => U_2 = {u ≡ 1 (mod 2^J4)},
//           J4 = max(j_2, min(a_2, 4)).
//   => pinned odd p: U_p = {u ≡ 1 (mod p^{j_p})} exactly;
//      unpinned 3 and 5: fourth(3) = fourth(5) = {1} (single class mod p) — the f=4 block primes.
//   strictlyBlocked4(c,p) := every u ∈ U_p matches the target s^{-1}sigma mod p^{v_p(m)}:
//     p=2: e=1, or (sigma = eps_2^true and e <= J4)
//     p odd pinned: sigma = eps_p and e <= j_p
//     p ∈ {3,5} unpinned: sigma = +1 and e = 1
//     other unpinned odd: never
//   THEOREM D4: dead_4(P) <=> flag4(P) or (a) killer cylinder exists, where a killer is an
//   off-cylinder strictly blocked at every prime of its modulus. There are NO collision
//   primes at f=4 (no odd p has fourth-power image {±1}: (p-1)/gcd(4,p-1) = 2 has no
//   odd-prime solution), so unlike f=2 (5-collision) and f=3 (7-collision) the LDC has
//   killers only.
//   Killer structure (K1_4/K2_4): B-type (sigma=-1) killers force r ≡ -1 (mod m) on C and
//   are unrealizable. A-type killers have sigma=+1 and at least one non-covering source:
//     (2-slack) v_2(m) = e2 ≥ 2 with j_2 < e2 ≤ min(a_2,4)  => tw2 (A_4/A_8/A_16 off)
//     (3-block) 3 unpinned, v_3(m)=1                          => tw3 (A_3 off)
//     (5-block) 5 unpinned, v_5(m)=1                          => tw5' (A_5 off — alone!
//               fourth(5)={1} so B_5 on (r ≡ -1 mod 5) is still a non-fourth-power:
//               unlike f=2, no 5|k ∧ B_5 off conjunct is needed)
//   all other odd p | m pinned with eps_p = +1 and e ≤ j_p; 2-part e ≤ J4.
//   THEOREM D4 (pattern form): dead_4 <=> flag4 ∨ tw3 ∨ tw5' ∨ tw2, all pattern-local
//   conditions; f=4 collapse counts need no fourth-power enumeration.
//   flag4 (Prop R4): an ns-on coordinate d with (NPGL: 4|d / GSPLIT: 2|d) or an odd prime
//   factor p ≢ 1 (mod 8)  <=> x^4 ≡ -1 (mod pin modulus) unsolvable (K1574 Theorem S).
//   THEOREM L4/L''4/C4: every death has a witness prime; starvation witnesses ⊆ {2,3,5};
//   witness-2 <=> tw2, witness-3 <=> tw3, witness-5 <=> tw5' (f=4 is cleaner than f=2:
//   witness-5 <=> A_5 off alone).
//
// Modes:
//   node w106.js d4 <kmin> <kmax>   — full verification vs ground truth, k range
//   Output: per-k lines, then summary; any mismatch is a VIOLATION line.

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

// on-pins (w101/w102/w104, unchanged)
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
// f=2 dead-forcing flag (w100 Prop R rule, unchanged; cross-tab only)
function forcingFlag2(side, k, sD, nD, pat) {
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
// f=4 dead-forcing flag (Prop R4): ns-on pin r ≡ -1 (mod m) with x^4 ≡ -1 (mod m) unsolvable,
// i.e. v2(m) ≥ 2 or an odd prime factor p ≢ 1 (mod 8)  (K1574 Theorem S at f=4).
function forcingFlag4(side, k, sD, nD, pat) {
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

// pin state with TRUE sign at p=2 (a -1 pin at depth 1 is vacuous; non-forcing f=4
// patterns always have eps_2^true = +1, a real -1 pin at depth ≥ 2 is forcing)
function pinState4(M, pins) {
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

// off-cylinders (w102/w104, unchanged)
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

// J4 = max(j_2, min(a_2, 4)): fourth(2^a) = {1} (a ≤ 4), 1+16Z (a ≥ 5)
function J4Of(jp, aOf) { const j2 = jp.get(2) || 0; return Math.max(j2, Math.min(aOf(2), 4)); }

// rule-based blocking (Lemma B4) — the theorem's rules
function strictlyBlocked4(c, p, jp, eps, aOf) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (e === 1) return true;
    return c.sigma === eps.get(2) && e <= J4Of(jp, aOf);
  }
  const j = jp.get(p) || 0;
  if (j >= 1) return c.sigma === eps.get(p) && e <= j;
  if ((p === 3 || p === 5) && c.sigma === 1 && e === 1) return true; // f=4 block primes
  return false; // other unpinned odd
}

// brute-force blocking: every u in U_p = fourth(p^a) ∩ {u ≡ 1 mod p^j} matches the target
function bruteBlocked4(c, p, jp, eps, fourth) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  const part = fourth.part(p);
  const j = jp.get(p) || 0;
  const pe = Math.pow(p, e);
  const epsP = j >= 1 ? eps.get(p) : 1;
  const tau = ((epsP * c.sigma) % pe + pe) % pe; // s^{-1} sigma mod p^e (s^{-1} = eps_p or 1)
  for (const u of part.set) {
    if (j >= 1 && (u % Math.pow(p, j)) !== 1) continue; // u ≡ 1 (mod p^j) at pinned p
    if (u % pe !== tau) return false;
  }
  return true;
}

// LDC4 death predicate (Theorem D4): flag4 or killer; no collisions at f=4
function ldc4(cyls, jp, eps, k, M, aOf) {
  let killer = null;
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlocked4(c, p, jp, eps, aOf)) { allb = false; break; }
    }
    if (allb) { killer = c; break; }
  }
  return { killer };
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
function construct4(cyls, jp, eps, M, fourth) {
  const aOf = (q) => fourth.part(q).a;
  const chosen = [];
  for (const { p, a, pa, set } of fourth.parts) {
    const j = jp.get(p) || 0;
    let pick = null;
    for (const u of set) {
      if (j >= 1 && (u % Math.pow(p, j)) !== 1) continue;
      let ok = true;
      for (const c of cyls) {
        const e = vOf(p, c.m);
        if (e === 0) continue;
        if (strictlyBlocked4(c, p, jp, eps, aOf)) continue;
        const pe = Math.pow(p, e);
        const epsP = j >= 1 ? eps.get(p) : 1;
        const tau = ((epsP * c.sigma) % pe + pe) % pe;
        if (u % pe === tau) { ok = false; break; }
      }
      if (ok) { pick = u; break; }
    }
    if (pick === null) return null; // local failure (killer)
    chosen.push({ pa, v: pick });
  }
  return crtJoin(chosen, M);
}

// constructive s (Theorem A element; Lemma S4): CRT(eps_p at pinned, 1 at unpinned)
function sConstruct(M, jp, eps) {
  const pairs = primePowerFactorsNum(M).map(({ p, a }) => {
    const pa = Math.pow(p, a);
    const j = jp.get(p) || 0;
    const sv = j >= 1 ? (eps.get(p) === 1 ? 1 : pa - 1) : 1;
    return { pa, v: sv };
  });
  return crtJoin(pairs, M);
}

// witness primes at f=4: p with all fiber classes non-fourth-powers at p
function witness4(M, rs, fourth) {
  const res = [];
  for (const { p, pa, set } of fourth.parts) {
    let all = true;
    for (const r of rs) if (set.has(((r % pa) + pa) % pa)) { all = false; break; }
    if (all) res.push(p);
  }
  return res;
}

// tw conditions (Theorem D4 pattern form). NPGL: A_d off for d ∈ {3}, {5}, {4,8,16};
// GSPLIT: eps^s_d off for d ∈ {3}, {5}, {2,4,8}.
function twConditions(side, k, sD, nD, pat) {
  const off = (d) => {
    if (side === 'npgl') {
      const sD3 = sD.filter(x => x >= 3);
      const i = sD3.indexOf(d);
      return i >= 0 && pat[i] === '0';
    }
    const i = sD.indexOf(d);
    return i >= 0 && pat[i] === '0';
  };
  const tw3 = off(3);
  const tw5 = off(5);
  let tw2 = false;
  if (side === 'npgl') { for (const d of [4, 8, 16]) if (off(d)) { tw2 = true; break; } }
  else { for (const d of [2, 4, 8]) if (off(d)) { tw2 = true; break; } }
  return { tw3, tw5, tw2 };
}

function runD4(kmin, kmax) {
  const out = [];
  out.push('# w106 Theorem D4: dead_4 <=> flag4 ∨ killer (no collision primes at f=4);');
  out.push('# killer => tw3 ∨ tw5(A_5 off alone) ∨ tw2(depths 2..4); witnesses: starvation ⊆ {2,3,5} with');
  out.push('# witness-p <=> tw-p; flag4 <=> s ∉ fourth(M); blocking rules verified brute-force per (cylinder, prime).');
  out.push('');
  let nReal = 0, nDead4 = 0, nAlive4 = 0, nFlag4 = 0;
  let ldcOK = 0, ldcBad = 0, blkOK = 0, blkBad = 0, conOK = 0, conBad = 0, conLocalFail = 0, conVerifFail = 0;
  let s4OK = 0, s4Bad = 0, flagSOK = 0, flagSBad = 0;
  let witOK = 0, witBad = 0, killerStructOK = 0, killerStructBad = 0, killerB = 0;
  let twDeadOK = 0, twDeadBad = 0, d4formOK = 0, d4formBad = 0;
  let src2 = 0, src3 = 0, src5 = 0, src23 = 0, src25 = 0, src35 = 0, src235 = 0;
  // transfer matrix f=2/f=3/f=4 deaths
  const transfer = new Map();
  let f2fDead4 = 0, f2fAlive4 = 0, f3dead4alive = 0, f3dead4dead = 0, f4only = 0;
  const witDist = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const qr = powImageData(M, 2);
      const cubes = powImageData(M, 3);
      const fourth = powImageData(M, 4);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, qr: 0, cube: 0, fourth: 0 }); fiberClasses.set(c.pat, []); }
        const f = fiber.get(c.pat);
        f.size++;
        if (qr.member(c.r)) f.qr++;
        if (cubes.member(c.r)) f.cube++;
        if (fourth.member(c.r)) f.fourth++;
        fiberClasses.get(c.pat).push(c.r);
      }
      // collapse_f4 cross-check: distinct f=4 pattern strings
      const f4set = new Set();
      for (const c of classes) f4set.add(side === 'npgl' ? patternN(k, 4, sD, nD, c.r) : patternG(k, 4, sD, nD, c.r));
      let dHere = 0, flHere = 0, k2s = 0, k3s = 0, k5s = 0;
      for (const [pat, f] of fiber) {
        nReal++;
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinState4(M, pins);
        if (!st) { out.push('# PINSTATE-NULL (realized?!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        const { jp, eps } = st;
        const aOf = (p) => fourth.part(p).a;
        const cyls = cylinders(side, k, sD, nD, pat);
        const dead = f.fourth === 0; // ground truth
        const flag4 = forcingFlag4(side, k, sD, nD, pat);
        const flag2 = forcingFlag2(side, k, sD, nD, pat);
        const dead2 = f.qr === 0, dead3 = f.cube === 0;
        if (flag4) nFlag4++;
        // transfer matrix
        const tkey = (dead2 ? 'D' : 'A') + (dead3 ? 'D' : 'A') + (dead ? 'D' : 'A');
        transfer.set(tkey, (transfer.get(tkey) || 0) + 1);
        if (flag2) { if (dead) f2fDead4++; else f2fAlive4++; }
        if (dead3) { if (dead) f3dead4dead++; else f3dead4alive++; }
        if (dead && !dead2 && !dead3) f4only++;
        // blocking rules vs brute force (Lemma B4)
        for (const c of cyls) {
          for (const { p } of primePowerFactorsNum(c.m)) {
            const rb = strictlyBlocked4(c, p, jp, eps, aOf);
            const bb = bruteBlocked4(c, p, jp, eps, fourth);
            if (rb === bb) blkOK++; else { blkBad++; out.push('# B4-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma + ' p=' + p + ' rule=' + rb + ' brute=' + bb); }
          }
        }
        // Lemma S4 / flag <=> s ∉ fourth
        const s = sConstruct(M, jp, eps);
        let sOK = fourth.member(s);
        if (sOK) for (const pin of pins) { if (((s % pin.mod) + pin.mod) % pin.mod !== ((pin.res === 1 ? 1 : pin.mod - 1) % pin.mod)) { sOK = false; break; } }
        const sIn = sOK;
        if (sIn === !flag4) flagSOK++; else { flagSBad++; out.push('# FLAG-S-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' flag4=' + flag4 + ' sInFourth=' + sIn); }
        if (!flag4) { if (sIn) s4OK++; else { s4Bad++; out.push('# S4-VIOLATION k=' + k + ' ' + side + ' pat=' + pat); } }
        // LDC4 predicate: dead <=> flag4 ∨ killer
        const r4 = ldc4(cyls, jp, eps, k, M, aOf);
        const pred = flag4 || !!r4.killer;
        if (pred === dead) ldcOK++; else { ldcBad++; out.push('# D4-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' pred=' + pred + ' truth=' + dead + ' flag4=' + flag4 + ' killer=' + (r4.killer ? r4.killer.m + '/' + r4.killer.sigma : 'none')); }
        // Theorem D4 pattern form: dead <=> flag4 ∨ tw3 ∨ tw5 ∨ tw2
        const { tw3, tw5, tw2 } = twConditions(side, k, sD, nD, pat);
        const anyTw = tw3 || tw5 || tw2;
        if ((flag4 || anyTw) === dead) d4formOK++; else { d4formBad++; out.push('# D4FORM-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' truth=' + dead + ' flag4=' + flag4 + ' tw3=' + tw3 + ' tw5=' + tw5 + ' tw2=' + tw2); }
        // Prop W4: tw => dead
        if (anyTw) { if (dead) twDeadOK++; else { twDeadBad++; out.push('# W4-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' tw without death'); } }
        // construction + verification (non-forcing): succeeds (r = s*u ∈ F ∩ fourth) <=> alive
        if (dead) {
          nDead4++; dHere++;
          if (flag4) flHere++;
        }
        // monotonicity dead_2 => dead_4 (Theorem D2/D4: flag2 => flag4, f=2 tw conditions => f=4 tw)
        if (dead2 && !dead) { out.push('# MONO-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' dead2 but alive at f=4'); ldcBad++; }
        if (!flag4) {
          const u = construct4(cyls, jp, eps, M, fourth);
          let conAlive = false;
          if (u !== null) {
            let v = fourth.member(u);
            if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
            const r = (s * u) % M;
            if (v) v = (patOf(r) === pat) && fourth.member(r);
            conAlive = v;
          }
          if (!dead) {
            nAlive4++;
            if (conAlive) conOK++; else { conBad++; out.push('# CONSTRUCTION-FAIL-ALIVE k=' + k + ' ' + side + ' pat=' + pat + ' u=' + u); }
          } else {
            if (conAlive) { conBad++; out.push('# CONSTRUCTION-REVIVES-DEAD k=' + k + ' ' + side + ' pat=' + pat); }
            else if (u === null) conLocalFail++; else conVerifFail++;
          }
        }
        if (dead) {
          const wit = witness4(M, fiberClasses.get(pat), fourth);
          const witSet = new Set(wit);
          if (witSet.size === 0) { witBad++; out.push('# WIT4-EMPTY k=' + k + ' ' + side + ' pat=' + pat); }
          else {
            witOK++;
            if (!flag4) {
              // starvation: witness set must equal tw-derived set, ⊆ {2,3,5}
              const expect = new Set();
              if (tw2) expect.add(2); if (tw3) expect.add(3); if (tw5) expect.add(5);
              let eq = expect.size === witSet.size && [...expect].every(p => witSet.has(p));
              if (!eq || [...witSet].some(p => p !== 2 && p !== 3 && p !== 5)) { witBad++; out.push('# WIT4-MISMATCH k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + '] expect=[' + [...expect].join(',') + ']'); }
              else {
                const key = [...witSet].sort((a, b) => a - b).join(',');
                witDist.set(key, (witDist.get(key) || 0) + 1);
              }
            } else {
              // forcing: flag's bad primes are witnesses (proved); record distribution
              const key = 'F:[' + [...witSet].sort((a, b) => a - b).join(',') + ']';
              witDist.set(key, (witDist.get(key) || 0) + 1);
            }
          }
          // killer structure (K1_4/K2_4), non-forcing only
          if (!flag4 && r4.killer) {
            const c = r4.killer;
            if (c.sigma === -1) { killerB++; out.push('# B-KILLER k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m); }
            else {
              let structOK = true;
              const src = { s2: false, s3: false, s5: false };
              for (const { p } of primePowerFactorsNum(c.m)) {
                const e = vOf(p, c.m);
                const j = jp.get(p) || 0;
                if (p === 2) {
                  if (e >= 2 && j < e && e <= Math.min(aOf(2), 4)) src.s2 = true;
                  if (e > J4Of(jp, aOf)) structOK = false;
                  if (e >= 2 && c.sigma !== eps.get(2)) structOK = false;
                } else if (j >= 1) {
                  if (!(eps.get(p) === 1 && e <= j)) structOK = false;
                } else {
                  if (p === 3 && e === 1) src.s3 = true;
                  else if (p === 5 && e === 1) src.s5 = true;
                  else structOK = false;
                }
              }
              if (!(src.s2 || src.s3 || src.s5)) structOK = false; // must be non-covering somewhere
              // sources imply tw conditions (the converse needs no hold for THIS killer:
              // a tw may come from another off-coordinate)
              if ((src.s2 && !tw2) || (src.s3 && !tw3) || (src.s5 && !tw5)) structOK = false;
              if (structOK) {
                killerStructOK++;
                const n = (src.s2 ? 1 : 0) + (src.s3 ? 1 : 0) + (src.s5 ? 1 : 0);
                if (n === 3) src235++; else if (src.s2 && src.s3) src23++; else if (src.s2 && src.s5) src25++; else if (src.s3 && src.s5) src35++;
                else if (src.s2) { src2++; k2s++; } else if (src.s3) { src3++; k3s++; } else { src5++; k5s++; }
              }
              else { killerStructBad++; out.push('# KILLER-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' tw2=' + tw2 + ' tw3=' + tw3 + ' tw5=' + tw5); }
            }
          }
        }
      }
      const dead4FromCollapse = fiber.size - f4set.size;
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead4=' + dHere + ' (flag=' + flHere + ' killer:2sl=' + k2s + ',3blk=' + k3s + ',5blk=' + k5s + ')' + ' collapse-check=' + dead4FromCollapse + (dead4FromCollapse === dHere ? '' : ' MISMATCH'));
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# realized patterns: ' + nReal + ' ; dead_4: ' + nDead4 + ' (forcing flag ' + nFlag4 + ') ; alive_4: ' + nAlive4);
  out.push('# D4 predicate (flag ∨ killer) vs truth [incl. dead2=>dead4 monotonicity]: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# D4 pattern form (flag ∨ tw3 ∨ tw5 ∨ tw2) vs truth: ' + d4formOK + ' OK, ' + d4formBad + ' VIOLATIONS');
  out.push('# tw => dead (W4): ' + twDeadOK + ' OK, ' + twDeadBad + ' VIOLATIONS');
  out.push('# blocking rules (B4) vs brute force: ' + blkOK + ' OK, ' + blkBad + ' VIOLATIONS');
  out.push('# construction+verification non-forcing (succeeds <=> alive): ' + conOK + ' OK, ' + conBad + ' FAILURES ; dead via local failure: ' + conLocalFail + ', via verification: ' + conVerifFail);
  out.push('# S4 (non-forcing => s ∈ C ∩ fourth): ' + s4OK + ' OK, ' + s4Bad + ' VIOLATIONS ; flag4 <=> s ∉ fourth: ' + flagSOK + ' OK, ' + flagSBad + ' VIOLATIONS');
  out.push('# witnesses present: ' + witOK + ' OK, ' + witBad + ' VIOLATIONS ; killer structure (K2_4): ' + killerStructOK + ' OK, ' + killerStructBad + ' FAIL ; B-type killers: ' + killerB);
  out.push('# killer non-covering sources: 2-slack ' + src2 + ', 3-block ' + src3 + ', 5-block ' + src5 + ', 2+3 ' + src23 + ', 2+5 ' + src25 + ', 3+5 ' + src35 + ', 2+3+5 ' + src235);
  out.push('# transfer (f2,f3,f4 dead?): ' + [...transfer.entries()].sort().map(([t, c]) => t + ':' + c).join(' '));
  out.push('# f2-forcing -> f4: dead ' + f2fDead4 + ', alive ' + f2fAlive4 + ' ; f3-dead -> f4: dead ' + f3dead4dead + ', alive ' + f3dead4alive + ' ; f4-only deaths (alive at f2,f3): ' + f4only);
  out.push('# witness distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => w + ':' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'd4') process.stdout.write(runD4(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w106.js d4 [kmin] [kmax]'); process.exit(1); }
