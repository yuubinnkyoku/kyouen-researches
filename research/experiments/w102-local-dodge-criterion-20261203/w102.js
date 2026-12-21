#!/usr/bin/env node
// w102.js — Local Dodge Criterion (LDC): the death of a realized, non-forcing f=1 pattern
// is decided prime-by-prime, without QR enumeration.
//
// Framework (proved in proof.md, machine-verified here):
//   Fix the constructive element s of Theorem A (s = eps_p mod p^a_p at pinned primes, +1 elsewhere).
//   alive <=> exists u in Q_K = QR(M) ∩ {u ≡ 1 mod D} dodging every off-cylinder
//             (cylinder (m, sigma): u ≢ s^{-1} sigma (mod m); dodged at p iff u_p ≢ s^{-1}sigma mod p^{v_p(m)}).
//   Local analysis (canonical choices):
//     pinned odd p : u_p = 1 + p^{j_p}          dodges all biting cylinders with e > j_p
//     unpinned p>=7: u_p ≡ t, t in QR(p)\{1,-1}  dodges everything at p
//     unpinned 3   : u_p ≡ 4 mod 9 (a>=2)        dodges sigma=+1 with e>=2; sigma=+1 e=1 is strictly blocked
//     unpinned 5   : two choices (1 mod 5 / 4 mod 5 based); each fails exactly one sign class with v_5(m)=1
//     p = 2        : u_p ≡ 1 + 2^J mod 2^{J+1}  dodges sigma=+1 with e > J; sigma=-1 e>=2 auto-dodged
//   strictlyBlocked(c, p) := every u in U_p matches the target mod p^{e_c}:
//     odd pinned p : sigma_c = eps_p and v_p(m_c) <= j_p
//     odd unpinned : p = 3, sigma_c = +1, v_3(m_c) = 1
//     p = 2        : (sigma_c = +1 and v_2(m_c) <= J) or (sigma_c = -1 and v_2(m_c) = 1)
//   THEOREM (LDC): dead <=> [some cylinder strictly blocked at every prime of its modulus]
//                          or [5 unpinned and both sign classes with v_5(m)=1 contain a cylinder
//                              strictly blocked at every other prime of its modulus]  (5-conflict)
//
// Modes:
//   node w102.js ldc <kmin> <kmax>   — full verification vs ground truth (QR enumeration), k range
//   Output: per-k lines, then summary; any mismatch is a VIOLATION line.

function gcdSmall(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function powmod(b, e, m) { b = ((b % m) + m) % m; let r = 1; while (e > 0) { if (e & 1) r = (r * b) % m; b = (b * b) % m; e >>= 1; } return r; }
function primeFactors(n) { const s = new Set(); let m = n; for (let i = 2n; i * i <= m; i++) { if (m % i === 0n) { s.add(i); while (m % i === 0n) m /= i; } } if (m > 1n) s.add(m); return [...s]; }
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
function qrSet(M) { const s = new Set(); for (const r of coprimeClasses(M)) s.add((r * r) % M); return s; }
function vOf(p, m) { let e = 0; while (m % p === 0) { m /= p; e++; } return e; }
function primePowerFactorsNum(n) { const r = []; let m = n; for (let i = 2; i * i <= m; i++) { if (m % i === 0) { let a = 0; while (m % i === 0) { m /= i; a++; } r.push({ p: i, a }); } } if (m > 1) r.push({ p: m, a: 1 }); return r; }
function rho2(a) { return a <= 1 ? 1 : (a === 2 ? 2 : 3); } // square constraint depth at 2

// on-pins (w101, unchanged)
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
// dead-forcing flag (w100 Prop R rule, unchanged)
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

// per-prime pin state: j_p (max v_p of pin moduli), eps_p (common sign; +1 at p=2 in the non-forcing regime).
// Consistency: pins at odd p must share the sign; at p=2 a -1 pin with v_2(m)=1 is vacuous.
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
        if (r1 !== r2) return null; // inconsistent pins -> C = empty (cannot happen for realized patterns)
      }
      if (e === 0) { e = sgn; j = vp; }
      else if (vp > j) { e = sgn; j = vp; }
      // vp == j: signs agree mod p^j already checked
    }
    jp.set(p, j);
    eps.set(p, p === 2 ? 1 : e); // at p=2 the non-forcing regime has eps=+1 (vacuous -1 pins at depth 1)
  }
  return { jp, eps };
}

// off-cylinders of a pattern: list of {m, sigma}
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

// strictlyBlocked(c, p): every admissible local choice u_p matches the target mod p^{v_p(m)}
function strictlyBlocked(c, p, jp, eps, J2) {
  const e = vOf(p, c.m);
  if (e === 0) return false;
  if (p === 2) {
    if (c.sigma === 1) return e <= J2;
    return e === 1; // sigma=-1: e=1 target -1=1 mod 2 always matched; e>=2 auto-dodged
  }
  const j = jp.get(p);
  if (j >= 1) return (c.sigma === eps.get(p)) && (e <= j);
  // unpinned odd p
  return (p === 3 && c.sigma === 1 && e === 1);
}

// LDC death predicate for a realized non-forcing pattern
function ldcDead(side, k, sD, nD, pat, M, pins) {
  const st = pinState(M, pins);
  if (!st) return { dead: false, kind: 'none', killers: [], conflict: false }; // inconsistent pins: not realized (caller filters)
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
  // 5-conflict: 5 unpinned, both sign classes with v_5(m)=1 have a cylinder blocked at all other primes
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

// trivial witness conditions (w101, unchanged semantics)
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

function witnessPrimes(M, rs, size) {
  if (!rs || rs.length !== size) return ['?'];
  const res = [];
  for (const p of primeFactors(BigInt(M))) {
    let all = true;
    if (p === 2n) {
      const m = BigInt(M);
      let v2 = 0n; { let t = m; while (t % 2n === 0n) { t /= 2n; v2++; } }
      for (const r of rs) {
        const rb = BigInt(r);
        let sq = false;
        if (v2 <= 1n) sq = true;
        else if (v2 === 2n) sq = rb % 4n === 1n;
        else sq = rb % 8n === 1n;
        if (sq) { all = false; break; }
      }
    } else {
      const pb = p;
      for (const r of rs) {
        const x = powmod(Number(BigInt(r) % pb), Number((pb - 1n) / 2n), Number(pb));
        if (x === 1) { all = false; break; }
      }
    }
    if (all) res.push(p.toString());
  }
  return res;
}

function runLDC(kmin, kmax) {
  const out = [];
  out.push('# w102 LDC: death <=> (killer cylinder) or (5-conflict), verified against QR-enumeration ground truth.');
  out.push('# also checks: D (dead => forcing | tw3 | tw2 | tw5), killer => trivial, conflict => tw5, B-type killers = 0,');
  out.push('#             witness-2 => tw2, witness-5 => tw5, and the 2-slack / 3-unpinned structure of every killer.');
  out.push('');
  let nRealized = 0, nNonForcing = 0, ldcOK = 0, ldcBad = 0;
  let deadTotal = 0, forcingTotal = 0, starvTotal = 0;
  let killerCount = 0, conflictCount = 0, bKillers = 0;
  let dViol = 0, killerNoTrivial = 0, conflictNoTw5 = 0, conv2 = 0, conv5 = 0;
  let slackCases = 0, unpinned3Cases = 0, killerContradiction = 0;
  const kindDist = new Map();
  const witPrimeDist = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const QR = qrSet(M);
      const classes = coprimeClasses(M).map(r => ({ r, pat: side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, qr: 0 }); fiberClasses.set(c.pat, []); }
        fiber.get(c.pat).size++;
        if (QR.has(c.r % M)) fiber.get(c.pat).qr++;
        fiberClasses.get(c.pat).push(c.r);
      }
      let dHere = 0, fHere = 0, sHere = 0, killHere = 0, confHere = 0;
      for (const [pat, f] of fiber) {
        nRealized++;
        const pins = onPins(side, k, sD, nD, pat);
        const forcing = forcingFlag(side, k, sD, nD, pat);
        const dead = f.qr === 0;
        const tw = trivialWits(side, k, sD, nD, pat, M, L);
        if (dead) {
          deadTotal++; dHere++;
          // Conjecture D (=> direction, data check): dead => forcing | tw3 | tw2 | tw5
          if (!(forcing || tw.tw3 || tw.tw2 || tw.tw5)) {
            dViol++;
            out.push('# D-VIOLATION k=' + k + ' ' + side + ' pat=' + pat);
          }
          // witness converse attribution (now theorems; data check)
          const wit = witnessPrimes(M, fiberClasses.get(pat), f.size);
          if (wit.includes('2') && !tw.tw2) conv2++;
          if (wit.includes('5') && !tw.tw5) conv5++;
          if (!forcing) for (const w of wit) if (w !== '?') witPrimeDist.set(w, (witPrimeDist.get(w) || 0) + 1);
        }
        if (forcing) {
          forcingTotal++; fHere++;
          if (!dead) { ldcBad++; out.push('# FORCING-ALIVE VIOLATION k=' + k + ' ' + side + ' pat=' + pat); }
          continue;
        }
        nNonForcing++;
        const r = ldcDead(side, k, sD, nD, pat, M, pins);
        if (r.dead === dead) ldcOK++; else {
          ldcBad++;
          out.push('# LDC-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' ldcDead=' + r.dead + ' truth=' + dead + ' kind=' + r.kind);
        }
        if (!dead) continue;
        starvTotal++; sHere++;
        kindDist.set(r.kind, (kindDist.get(r.kind) || 0) + 1);
        if (r.kind === 'killer') { killerCount++; killHere++; }
        if (r.conflict) { conflictCount++; confHere++; }
        // killer => trivial (per-instance check of the proof's case analysis)
        for (const c of r.killers) {
          if (c.sigma === -1) {
            bKillers++;
            out.push('# B-TYPE-KILLER k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m);
            continue;
          }
          // A-type killer: analyze the proof's cases
          const st = pinState(M, pins);
          const jp = st.jp, eps = st.eps;
          const a2 = vOf(2, M);
          const J2 = Math.max(jp.get(2), rho2(a2));
          const pps = primePowerFactorsNum(c.m);
          let allOddPinnedPlus = true, hasUnpinned3 = false;
          for (const { p } of pps) {
            if (p === 2) continue;
            const j = jp.get(p);
            if (j >= 1 && eps.get(p) === 1 && vOf(p, c.m) <= j) continue;
            allOddPinnedPlus = false;
            if ((j || 0) === 0 && p === 3 && vOf(3, c.m) === 1) hasUnpinned3 = true;
          }
          if (hasUnpinned3) {
            unpinned3Cases++;
            if (!tw.tw3) { killerNoTrivial++; out.push('# KILLER-UNPINNED3-NOTW3 k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m); }
          } else if (allOddPinnedPlus) {
            // mismatch must be at 2: v2(m) > j2 and blocked v2(m) <= J2  => 2-part off
            const v2m = vOf(2, c.m);
            if (v2m === 0) {
              killerContradiction++;
              out.push('# KILLER-CONTRADICTION (v2=0, A-on forced, yet realized) k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m);
            } else {
              if (!(v2m > (jp.get(2) || 0) && v2m <= J2)) {
                out.push('# KILLER-2STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m + ' v2m=' + v2m + ' j2=' + (jp.get(2) || 0) + ' J2=' + J2);
                killerNoTrivial++;
              } else if (v2m === 1) {
                // proof: mismatch at 2 impossible (r odd forces r = 1 mod 2), so this cannot occur in a realized pattern
                killerContradiction++;
                out.push('# KILLER-V2M1-CONTRADICTION k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m);
              } else {
                slackCases++;
                if (!tw.tw2) { killerNoTrivial++; out.push('# KILLER-SLACK-NOTW2 k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m); }
              }
            }
          } else {
            // blocking at an odd prime without a +1 pin is only p=3 unpinned v3=1 (handled) -> unreachable
            out.push('# KILLER-ODD-STRUCT-FAIL k=' + k + ' ' + side + ' pat=' + pat + ' m=' + c.m);
            killerNoTrivial++;
          }
        }
        // 5-conflict => tw5
        if (r.conflict && !tw.tw5) { conflictNoTw5++; out.push('# CONFLICT-NOTW5 k=' + k + ' ' + side + ' pat=' + pat); }
      }
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead=' + dHere + ' forcing=' + fHere + ' starvation=' + sHere + ' killers=' + killHere + ' conflicts=' + confHere);
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# realized patterns: ' + nRealized + ' (non-forcing ' + nNonForcing + ')');
  out.push('# LDC vs ground truth: ' + ldcOK + ' OK, ' + ldcBad + ' VIOLATIONS');
  out.push('# dead: ' + deadTotal + ' (forcing ' + forcingTotal + ', starvation ' + starvTotal + ')');
  out.push('# starvation death kinds: ' + [...kindDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => w + ':' + c).join(' '));
  out.push('# killer cylinders: ' + killerCount + ' (B-type: ' + bKillers + ', must be 0) ; 5-conflicts: ' + conflictCount);
  out.push('# killer structure: 2-slack cases (=>tw2): ' + slackCases + ', unpinned-3 cases (=>tw3): ' + unpinned3Cases + ', v2-contradictions (v2m=0 or v2m=1, must be 0): ' + killerContradiction);
  out.push('# D (=>) violations: ' + dViol + ' ; killer-without-trivial: ' + killerNoTrivial + ' ; conflict-without-tw5: ' + conflictNoTw5);
  out.push('# converse attribution: witness-2 without tw2: ' + conv2 + ' ; witness-5 without tw5: ' + conv5);
  out.push('# starvation witness-prime distribution (L-double-prime): ' + [...witPrimeDist.entries()].sort((a, b) => Number(b[0]) - Number(a[0])).map(([w, c]) => w + ':' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'ldc') process.stdout.write(runLDC(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w102.js ldc [kmin] [kmax]'); process.exit(1); }
