#!/usr/bin/env node
// w104.js — Theorem D3: the death structure of realized patterns at f=3 (cubes instead of squares).
//
// Ground truth: a realized f=1 pattern P is dead at f=3 iff fiber(P) ∩ cubes(M) = ∅, where
// cubes(M) = {x^3 : x in (Z/M)*}. Equivalently collapse_f3 = collapse_f1 - #(dead patterns).
//
// Framework (proved in proof.md, machine-verified here):
//   Fix s = CRT(eps_p mod p^a_p at pinned primes, 1 elsewhere). Since -1 = (-1)^3 and 1 = 1^3,
//   s ∈ C ∩ cubes(M) for EVERY realized pattern: no forcing death exists at f=3 (NF3).
//   alive <=> exists u ∈ Q_K^(3) = cubes(M) ∩ {u ≡ 1 (mod p^{j_p}) ∀ pinned p} dodging every
//   off-cylinder c=(m,sigma): u ≢ s^{-1}sigma (mod m), i.e. r = s*u ∈ F ∩ cubes(M).
//   Local admissible sets U_p = cubes(p^a_p) ∩ {u ≡ 1 (mod p^{j_p})}:
//     p=2: cubes = all units;  odd p: 1+pZ ⊆ cubes (Sylow of odd order);
//     p=3, a>=2: cubes(3^a) = {±1}(1+9Z).
//     => pinned p (generic): U_p = {u ≡ 1 (mod p^{j_p})} exactly;
//        pinned p=3 with j_3=1, a_3>=2: U_3 = 1+9Z (strictly smaller: the 3-slack).
//   strictlyBlocked3(c,p) := every u ∈ U_p matches the target s^{-1}sigma mod p^{v_p(m)}:
//     p=2: e=1, or (pinned and sigma=eps_2 and e<=j_2)
//     p=3 pinned: j_3>=2: sigma=eps_3, e<=j_3 ; j_3=1,a_3>=2: sigma=eps_3, e<=2 (3-slack) ;
//                  j_3=1,a_3=1: sigma=eps_3, e<=1
//     p>=5 pinned: sigma=eps_p, e<=j_p ;  odd unpinned: never
//   THEOREM D3: dead_3(P) <=> (a) 3-slack killer: some off cylinder c=(m,sigma) with
//         sigma = eps_3, v_3(m)=2, j_3=1, a_3=v_3(M)>=2, every other odd p|m pinned with
//         eps_p = sigma and v_p(m) <= j_p, and [v_2(m)<=1 or (2 pinned, eps_2=sigma, v_2(m)<=j_2)]
//       or (b) 7-collision: 7 | k and 7 unpinned (A_7/B_7 resp. eps^s_7/eps^n_7 off; both sign
//         classes with v_7(m)=1 are blocked at all other primes: NPGL m=7 vacuous, GSPLIT m=14
//         blocked at 2 with e=1).
//   Also: witnesses of death ⊆ {3,7}; (a) => witness 3; (b) => witness 7; 3-collisions and
//   2-collisions never occur in realized patterns; every f=2-forcing pattern is alive at f=3
//   unless (a)/(b) holds (forcing death does not transfer from f=2 to f=3).
//
// Modes:
//   node w104.js d3 <kmin> <kmax>   — full verification vs ground truth, k range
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

// cubes of (Z/M)*: per-prime-power images, CRT membership
function cubesData(M) {
  const ppf = primePowerFactorsNum(M);
  const parts = ppf.map(({ p, a }) => {
    const pa = Math.pow(p, a);
    const set = new Set();
    for (let x = 1; x < pa; x++) if (gcdSmall(x, pa) === 1) set.add((x * x % pa) * x % pa);
    return { p, a, pa, set };
  });
  return {
    ppf,
    parts,
    member(r) { for (const { pa, set } of parts) if (!set.has(((r % pa) + pa) % pa)) return false; return true; },
    part(p) { return parts.find(q => q.p === p); }
  };
}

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
// dead-forcing flag at f=2 (w100 Prop R rule, unchanged; used only for cross-tab)
function forcingFlag(side, k, sD, nD, pat) {
  if (side === 'npgl') {
    const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
    for (let i = 0; i < nD3.length; i++) if (pat[sD3.length + i] === '2') {
      const d = nD3[i];
      if (d % 4 === 0) return true;
      for (let p of primePowerFactorsNum(d)) if (p.p !== 2 && p.p % 4 === 3) return true;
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

// pin state with TRUE sign at p=2 (f=3 has no forcing regime; a -1 pin at depth 1 is vacuous)
function pinState3(M, pins) {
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
    eps.set(p, e);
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

// rule-based blocking (Lemma B3) — the theorem's rules
function strictlyBlocked3(c, p, jp, eps, aOf) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (e === 1) return true;
    const j = jp.get(2) || 0;
    return j >= 1 && c.sigma === eps.get(2) && e <= j;
  }
  const j = jp.get(p) || 0;
  if (p === 3 && j === 1 && aOf(3) >= 2) return c.sigma === eps.get(3) && e <= 2; // 3-slack
  if (j >= 1) return c.sigma === eps.get(p) && e <= j;
  return false; // unpinned odd
}

// brute-force blocking: every u in U_p = cubes(p^a) ∩ {u ≡ 1 mod p^j} matches the target
function bruteBlocked3(c, p, jp, eps, cubes) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  const part = cubes.part(p);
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

// LDC3 death predicate (Theorem D3)
function ldc3(cyls, jp, eps, k, M, aOf) {
  let killer = null;
  for (const c of cyls) {
    let allb = true;
    for (const { p } of primePowerFactorsNum(c.m)) {
      if (!strictlyBlocked3(c, p, jp, eps, aOf)) { allb = false; break; }
    }
    if (allb) { killer = c; break; }
  }
  const coll7 = (k % 7 === 0) && M % 7 === 0 && (jp.get(7) || 0) === 0;
  return { dead: !!killer || coll7, killer, coll7 };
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

// constructive aliveness: per-prime local dodge over U_p, then CRT + full verification
function construct3(cyls, jp, eps, M, cubes) {
  const chosen = [];
  for (const { p, a, pa, set } of cubes.parts) {
    const j = jp.get(p) || 0;
    let pick = null;
    for (const u of set) {
      if (j >= 1 && (u % Math.pow(p, j)) !== 1) continue;
      let ok = true;
      for (const c of cyls) {
        const e = vOf(p, c.m);
        if (e === 0) continue;
        if (strictlyBlocked3(c, p, jp, eps, q => { const pt = cubes.part(q); return pt.a; })) continue;
        const pe = Math.pow(p, e);
        const epsP = j >= 1 ? eps.get(p) : 1;
        const tau = ((epsP * c.sigma) % pe + pe) % pe;
        if (u % pe === tau) { ok = false; break; }
      }
      if (ok) { pick = u; break; }
    }
    if (pick === null) return null; // local failure (collision or killer)
    chosen.push({ pa, v: pick });
  }
  return crtJoin(chosen, M);
}
function invmod(a, m) { a = ((a % m) + m) % m; if (gcdSmall(a, m) !== 1) throw new Error('no inverse'); let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r !== 0) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }

// constructive s (Theorem A element; NF3): CRT(eps_p at pinned, 1 at unpinned)
function sConstruct(M, jp, eps) {
  const pairs = primePowerFactorsNum(M).map(({ p, a }) => {
    const pa = Math.pow(p, a);
    const j = jp.get(p) || 0;
    const sv = j >= 1 ? (eps.get(p) === 1 ? 1 : pa - 1) : 1;
    return { pa, v: sv };
  });
  return crtJoin(pairs, M);
}

// witness primes at f=3: p with all fiber classes non-cubes at p
function witness3(M, rs, cubes) {
  const res = [];
  for (const { p, pa, set } of cubes.parts) {
    let all = true;
    for (const r of rs) if (set.has(((r % pa) + pa) % pa)) { all = false; break; }
    if (all) res.push(p);
  }
  return res;
}

function runD3(kmin, kmax) {
  const out = [];
  out.push('# w104 Theorem D3: dead_3 <=> (3-slack killer) or (7 | k and 7 unpinned); witnesses ⊆ {3,7};');
  out.push('# no forcing death at f=3 (s ∈ C ∩ cubes always); blocking rules verified brute-force per (cylinder, prime).');
  out.push('');
  let nReal = 0, nDead3 = 0, nAlive3 = 0;
  let ldcOK = 0, ldcBad = 0, blkOK = 0, blkBad = 0, conOK = 0, conBad = 0, conLocalFail = 0, conVerifFail = 0, nfOK = 0, nfBad = 0;
  let witOK = 0, witBad = 0, killerStructOK = 0, killerStructBad = 0;
  let killerA = 0, killerB = 0, coll7Count = 0, bothCount = 0;
  let forcingAlive3 = 0, forcingDead3 = 0;
  let coll3Realized = 0, coll2Realized = 0;
  const witDist = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const cubes = cubesData(M);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, cube: 0 }); fiberClasses.set(c.pat, []); }
        fiber.get(c.pat).size++;
        if (cubes.member(c.r)) fiber.get(c.pat).cube++;
        fiberClasses.get(c.pat).push(c.r);
      }
      // collapse_f3 cross-check: distinct f=3 pattern strings
      const f3set = new Set();
      for (const c of classes) f3set.add(side === 'npgl' ? patternN(k, 3, sD, nD, c.r) : patternG(k, 3, sD, nD, c.r));
      let dHere = 0, kA = 0, kB = 0, c7 = 0;
      for (const [pat, f] of fiber) {
        nReal++;
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinState3(M, pins);
        if (!st) { out.push('# PINSTATE-NULL (realized?!) k=' + k + ' ' + side + ' pat=' + pat); continue; }
        const { jp, eps } = st;
        const aOf = (p) => cubes.part(p).a;
        const cyls = cylinders(side, k, sD, nD, pat);
        const dead = f.cube === 0; // ground truth
        // blocking rules vs brute force (Lemma B3)
        for (const c of cyls) {
          for (const { p } of primePowerFactorsNum(c.m)) {
            const rb = strictlyBlocked3(c, p, jp, eps, aOf);
            const bb = bruteBlocked3(c, p, jp, eps, cubes);
            if (rb === bb) blkOK++; else { blkBad++; out.push('# B3-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma + ' p=' + p + ' rule=' + rb + ' brute=' + bb); }
          }
        }
        // NF3: s ∈ C ∩ cubes
        const s = sConstruct(M, jp, eps);
        let sOK = cubes.member(s);
        if (sOK) for (const pin of pins) { if (((s % pin.mod) + pin.mod) % pin.mod !== ((pin.res === 1 ? 1 : pin.mod - 1) % pin.mod)) { sOK = false; break; } }
        if (sOK) nfOK++; else { nfBad++; out.push('# NF3-VIOLATION k=' + k + ' ' + side + ' pat=' + pat); }
        // LDC3 predicate
        const r3 = ldc3(cyls, jp, eps, k, M, aOf);
        if (r3.dead === dead) ldcOK++; else { ldcBad++; out.push('# D3-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' ldc3=' + r3.dead + ' truth=' + dead); }
        // construction + verification: succeeds (explicit r = s*u ∈ F ∩ cubes) <=> alive
        const u = construct3(cyls, jp, eps, M, cubes);
        let conAlive = false;
        if (u !== null) {
          let v = cubes.member(u);
          if (v) for (const [p, j] of jp) { if (j >= 1 && (u % Math.pow(p, j)) !== 1) { v = false; break; } }
          const r = (s * u) % M;
          if (v) v = (patOf(r) === pat) && cubes.member(r);
          conAlive = v;
        }
        if (!dead) {
          nAlive3++;
          if (conAlive) conOK++; else { conBad++; out.push('# CONSTRUCTION-FAIL-ALIVE k=' + k + ' ' + side + ' pat=' + pat + ' u=' + u); }
        } else {
          nDead3++; dHere++;
          if (conAlive) { conBad++; out.push('# CONSTRUCTION-REVIVES-DEAD k=' + k + ' ' + side + ' pat=' + pat); }
          else if (u === null) conLocalFail++; else conVerifFail++;
          // witness
          const wit = witness3(M, fiberClasses.get(pat), cubes);
          const witSet = new Set(wit);
          if (witSet.size === 0 || [...witSet].some(p => p !== 3 && p !== 7)) { witBad++; out.push('# WIT3-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + ']'); }
          else {
            witOK++;
            const hasKiller = !!r3.killer, has7 = r3.coll7;
            const expect = new Set(); if (hasKiller) expect.add(3); if (has7) expect.add(7);
            let eq = expect.size === witSet.size && [...expect].every(p => witSet.has(p));
            if (eq) witOK++; else { witBad++; out.push('# WIT3-MISMATCH k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + wit.join(',') + '] expect=[' + [...expect].join(',') + ']'); }
            const key = [...witSet].sort((a, b) => a - b).join(',');
            witDist.set(key, (witDist.get(key) || 0) + 1);
          }
          // killer structure (Theorem D3 (a))
          if (r3.killer) {
            const c = r3.killer;
            let structOK = true;
            const a3 = aOf(3);
            if (!(vOf(3, c.m) === 2 && (jp.get(3) || 0) === 1 && a3 >= 2 && c.sigma === eps.get(3))) structOK = false;
            if (structOK) for (const { p } of primePowerFactorsNum(c.m)) {
              if (p === 3 || p === 2) continue;
              const j = jp.get(p) || 0;
              if (!(j >= 1 && eps.get(p) === c.sigma && vOf(p, c.m) <= j)) { structOK = false; break; }
            }
            if (structOK) {
              const e2 = vOf(2, c.m);
              const j2 = jp.get(2) || 0;
              if (e2 >= 2) { if (!(j2 >= 1 && eps.get(2) === c.sigma && e2 <= j2)) structOK = false; }
            }
            if (structOK) { killerStructOK++; if (c.sigma === 1) { killerA++; kA++; } else { killerB++; kB++; } }
            else { killerStructBad++; out.push('# KILLER-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' sigma=' + c.sigma); }
          }
          if (r3.coll7) { coll7Count++; c7++; }
          if (r3.killer && r3.coll7) bothCount++;
          // collisions that should never be realized: local failure at 3 or 2 without killer/coll7
          if (!r3.killer && !r3.coll7) {
            // (construction failed but predicate says alive — already flagged as D3-VIOLATION)
          }
          // f=2-forcing cross-tab
          if (forcingFlag(side, k, sD, nD, pat)) forcingDead3++;
        }
        if (!dead && forcingFlag(side, k, sD, nD, pat)) forcingAlive3++;
      }
      const dead3FromCollapse = fiber.size - f3set.size;
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead3=' + dHere + ' (killerA=' + kA + ' killerB=' + kB + ' coll7=' + c7 + ')' + ' collapse-check=' + dead3FromCollapse + (dead3FromCollapse === dHere ? '' : ' MISMATCH'));
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# realized patterns: ' + nReal + ' ; dead_3: ' + nDead3 + ' ; alive_3: ' + nAlive3);
  out.push('# D3 predicate vs truth: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# blocking rules (B3) vs brute force: ' + blkOK + ' OK, ' + blkBad + ' VIOLATIONS');
  out.push('# construction+verification (succeeds <=> alive): ' + conOK + ' OK, ' + conBad + ' FAILURES ; dead via local failure: ' + conLocalFail + ', via verification: ' + conVerifFail);
  out.push('# NF3 (s ∈ C ∩ cubes for every realized pattern): ' + nfOK + ' OK, ' + nfBad + ' VIOLATIONS');
  out.push('# witnesses: ' + witOK + ' OK, ' + witBad + ' VIOLATIONS');
  out.push('# killer structure (D3(a)): ' + killerStructOK + ' OK, ' + killerStructBad + ' FAIL ; killers A-type: ' + killerA + ', B-type: ' + killerB + ' ; 7-collisions: ' + coll7Count + ' ; both: ' + bothCount);
  out.push('# f=2-forcing patterns: alive_3: ' + forcingAlive3 + ', dead_3: ' + forcingDead3 + ' (forcing death does not transfer to f=3)');
  out.push('# witness distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => '{' + w + '}:' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'd3') process.stdout.write(runD3(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w104.js d3 [kmin] [kmax]'); process.exit(1); }
