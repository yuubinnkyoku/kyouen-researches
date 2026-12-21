#!/usr/bin/env node
// bf.js — Theorem B_f (the blocking rule for f-th power cylinders) — independent
// machine validation of the closed-form predicate, accompanying the hand proof
// (proof.md). This closes the gap recorded in K1614's scope: "B_f 拡張規則の独立
// 筆算証明は未実施 (機械全列挙 111,418 照合・7 回目の回帰一致に基づく)".
//
// THE UNIFIED RULE (Theorem B_f, proved in proof.md; p^a || M, cylinder (m, sigma)
// with e = v_p(m) >= 1, pin state (j_p, eps_p), eps_p := +1 when j_p = 0):
//   lambda_p := 1 + v_p(f)   (odd p)   — depth of the f-power map on principal units
//   lambda_2 := 2 + v_2(f)   (p = 2, f even)
//   (1) p = 2, e = 1:                     blocked  (all units are 1 mod 2)
//   (2) p = 2, e >= 2, f even:            sigma = eps_2  AND  e <= min(a, max(j_2, lambda_2))
//   (3) p = 2, e >= 2, f odd:             j_2 >= 1 AND sigma = eps_2 AND e <= j_2
//   (4) p odd, j_p >= 1:                  sigma = eps_p  AND  e <= min(a, max(j_p, lambda_p))
//   (5) p odd, j_p = 0, (p-1) | f:        sigma = +1    AND  e <= min(a, lambda_p)   [block prime]
//   (6) p odd, j_p = 0, (p-1) ∤ f:        never blocked
// The engine casing (w102-w116) is the corollary: block prime depth D_p = lambda_p
// (since p ∤ p-1), slack prime depth v_p(f)+1 = lambda_p with pinned-only, other
// primes lambda_p = 1, and the 2-slack depth v_2(f)+2 = lambda_2.
//
// SEMANTICS (identical to the engine's bruteBlocked): blocked(c, p) holds iff every
// f-th power residue u mod p^a with u ≡ 1 (mod p^{j_p}) (pin compatibility; vacuous
// when j_p = 0) satisfies u ≡ eps_p * sigma (mod p^e).
//
// VALIDATION PARTS (all must end with 0 mismatches):
//   fil  — Lemma FIL / FIL0 / FIL2 set equalities: the pin-compatible f-power image
//          is EXACTLY 1 + p^{min(a, max(j, lambda_p))}Z/p^a (odd p, j >= 1), the
//          unpinned block-prime image is 1 + p^{min(a, lambda_p)}Z/p^a, and the
//          p = 2 analogues. Complete enumeration over f <= 36, p^a <= 20000.
//   grid — rule vs brute over the complete parameter grid f <= 36, p in the 15
//          primes <= 47, a <= 6, all j, eps, sigma, e. (Subsumes the engine's
//          per-f B_f brute cross-checks and extends them to every f <= 36.)
//   deep — targeted deep checks at large a: (f,p,a) in {9,3,9},{18,3,9},{27,3,10},
//          {36,3,9},{25,5,7},{20,5,7},{50,5,6},{16,2,12},{24,2,12},{32,2,14},{8,2,10},
//          {27,3,8},{49,7,5},{21,7,5},{22,11,4},{26,13,4} x all j/eps/sigma/e.
//   corpus — the full realized-pattern corpus k = 4..57, both sides (the exact
//          setting of theorems D_f): every realized pattern, every cylinder, every
//          prime p | m, for EVERY f in 2..30 (not only the f's already published).
//          Cross-check: the number of (pattern, cylinder, p) pairs must equal the
//          published 111,418 for every f (the pair count is f-independent).
//
// Modes:
//   node bf.js fil|grid|deep|corpus <args>

'use strict';

// ---------------- verbatim corpus machinery from w116.js (published, sha 254574bf) ----------------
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

// ---------------- fresh implementations (this file) ----------------

// The unified closed-form rule (Theorem B_f). Independent of the engine's
// strictlyBlocked: written directly from the theorem statement.
function ruleBlocked(f, p, a, j, eps, e, sigma) {
  if (e <= 0) return false;
  if (e > a) return false; // cannot happen for real cylinders (m | M) but guard anyway
  if (p === 2) {
    if (e === 1) return true;
    if (f % 2 === 0) {
      const lam2 = 2 + vOf(2, f);
      const epsEff = j >= 1 ? eps : 1;
      if (sigma !== epsEff) return false;
      return e <= Math.min(a, Math.max(j, lam2));
    }
    return j >= 1 && sigma === eps && e <= j;
  }
  const lam = 1 + vOf(p, f);
  if (j >= 1) {
    if (sigma !== eps) return false;
    return e <= Math.min(a, Math.max(j, lam));
  }
  if (f % (p - 1) === 0) {
    return sigma === 1 && e <= Math.min(a, lam);
  }
  return false;
}

// Fresh brute force: direct enumeration of all units x mod p^a (no subgroup
// shortcuts, no reuse of the engine's image machinery).
function imageBrute(p, a, f) {
  const pa = Math.pow(p, a);
  const set = new Set();
  for (let x = 1; x < pa; x++) {
    if (x % p === 0) continue;
    set.add(powmod(x, f, pa));
  }
  return set;
}
function bruteBlocked(p, a, f, j, eps, e, sigma) {
  const pe = Math.pow(p, e);
  const pj = j >= 1 ? Math.pow(p, j) : 1;
  const epsEff = j >= 1 ? eps : 1;
  const tau = ((epsEff * sigma) % pe + pe) % pe;
  for (const u of imageBrute(p, a, f)) {
    if (j >= 1 && (u % pj) !== 1) continue;
    if (u % pe !== tau) return false;
  }
  return true;
}

// ---------------- part: fil — Lemma FIL / FIL0 / FIL2 set equalities ----------------
// principalSet(p, a, s): units mod p^a congruent to 1 mod p^s (s >= 1); s = 0 -> all units.
function principalSet(p, a, s) {
  const pa = Math.pow(p, a);
  const set = new Set();
  const t = s >= 1 ? Math.pow(p, s) : 1;
  for (let u = 1; u < pa; u++) {
    if (u % p === 0) continue;
    if ((u - 1) % t === 0) set.add(u);
  }
  return set;
}
function setsEqual(A, B) {
  if (A.size !== B.size) return false;
  for (const u of A) if (!B.has(u)) return false;
  return true;
}
function partFil() {
  const out = [];
  out.push('# bf part FIL — set equality of the pin-compatible f-power image (Lemma FIL/FIL0/FIL2):');
  out.push('#   odd p, j>=1:          {x^f : x^f = 1 mod p^j} = 1 + p^{min(a,max(j,1+v_p(f)))}Z/p^a');
  out.push('#   odd p, j=0, (p-1)|f:  image_f(p^a)              = 1 + p^{min(a,1+v_p(f))}Z/p^a');
  out.push('#   odd p, j=0, (p-1)!|f: image contains an element != 1 mod p (witness property)');
  out.push('#   p=2, f even, j>=1:     {x^f : x^f = 1 mod 2^j} = 1 + 2^{min(a,max(j,2+v_2(f)))}Z/2^a');
  out.push('#   p=2, f even, j=0:     image_f(2^a)              = 1 + 2^{min(a,2+v_2(f))}Z/2^a');
  out.push('#   p=2, f odd, j=0 or 1: pin-compatible image = all units (f-power bijection)');
  out.push('#   p=2, f odd, j>=2:     {x^f : x^f = 1 mod 2^j} = 1 + 2^{min(a,j)}Z/2^a');
  out.push('# complete enumeration: f = 1..36, p in the 15 primes <= 47, a = 1..min(6, log_p 20000), j = 0..a.');
  const primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47];
  let checks = 0, bad = 0;
  const badLines = [];
  for (let f = 1; f <= 36; f++) {
    for (const p of primes) {
      let a = 1;
      while (a <= 6 && Math.pow(p, a) <= 20000) {
        const img = imageBrute(p, a, f);
        for (let j = 0; j <= a; j++) {
          const pj = Math.pow(p, j);
          const sBrute = new Set();
          for (const u of img) if (j === 0 || (u % pj) === 1) sBrute.add(u);
          let sRule = null, label = '';
          if (p === 2) {
            if (f % 2 === 0) {
              const s = j >= 1 ? Math.min(a, Math.max(j, 2 + vOf(2, f))) : Math.min(a, 2 + vOf(2, f));
              sRule = principalSet(2, a, s); label = `1+2^${s}Z`;
            } else {
              if (j <= 1) { sRule = principalSet(2, a, 0); label = 'all-units'; }
              else { sRule = principalSet(2, a, Math.min(a, j)); label = `1+2^${Math.min(a, j)}Z`; }
            }
          } else {
            const lam = 1 + vOf(p, f);
            if (j >= 1) { const s = Math.min(a, Math.max(j, lam)); sRule = principalSet(p, a, s); label = `1+p^${s}Z`; }
            else if (f % (p - 1) === 0) { const s = Math.min(a, lam); sRule = principalSet(p, a, s); label = `1+p^${s}Z`; }
            else {
              // witness property: image not contained in 1 + pZ
              checks++;
              let wit = false;
              for (const u of img) if ((u - 1) % p !== 0) { wit = true; break; }
              if (!wit) { bad++; badLines.push(`FIL0-WITNESS-FAIL f=${f} p=${p} a=${a}`); }
              continue;
            }
          }
          checks++;
          if (!setsEqual(sRule, sBrute)) { bad++; badLines.push(`FIL f=${f} p=${p} a=${a} j=${j} rule=${label} |rule|=${sRule.size} |brute|=${sBrute.size}`); }
        }
        a++;
      }
    }
  }
  out.push(`# set-equality + witness checks: ${checks} ; mismatches: ${bad}`);
  out.push(...badLines.slice(0, 20));
  return out.join('\n') + '\n';
}

// ---------------- part: grid — rule vs brute over the complete parameter grid ----------------
function partGrid(fmax, pamax) {
  const out = [];
  out.push(`# bf part grid — rule vs brute, complete grid: f = 1..${fmax}, p <= 47 (15 primes),`);
  out.push(`# a = 1..min(6, floor(log_p ${pamax})), j = 0..a, eps in {+1,-1} (used iff j>=1), sigma in {+1,-1}, e = 1..a.`);
  const primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47];
  let checks = 0, agree = 0;
  const badLines = [];
  for (let f = 1; f <= fmax; f++) {
    for (const p of primes) {
      let a = 1;
      while (a <= 6 && Math.pow(p, a) <= pamax) {
        const img = imageBrute(p, a, f);
        const pa = Math.pow(p, a);
        for (let j = 0; j <= a; j++) {
          const pj = Math.pow(p, j);
          const epsVals = j >= 1 ? [1, -1] : [1];
          for (const eps of epsVals) {
            for (const sigma of [1, -1]) {
              for (let e = 1; e <= a; e++) {
                const pe = Math.pow(p, e);
                const tau = ((eps * sigma) % pe + pe) % pe;
                let bb = true;
                for (const u of img) {
                  if (j >= 1 && (u % pj) !== 1) continue;
                  if (u % pe !== tau) { bb = false; break; }
                }
                const rb = ruleBlocked(f, p, a, j, eps, e, sigma);
                checks++;
                if (rb === bb) agree++;
                else badLines.push(`GRID f=${f} p=${p} a=${a} j=${j} eps=${eps} e=${e} sigma=${sigma} rule=${rb} brute=${bb}`);
              }
            }
          }
        }
        a++;
      }
    }
    out.push(`# f=${f}: cumulative checks=${checks} agree=${agree} mismatches=${checks - agree}`);
  }
  out.push(`# TOTAL checks: ${checks} ; agree: ${agree} ; MISMATCHES: ${checks - agree}`);
  out.push(...badLines.slice(0, 20));
  return out.join('\n') + '\n';
}

// ---------------- part: deep — targeted large-a checks ----------------
function partDeep() {
  const out = [];
  out.push('# bf part deep — rule vs brute at large a (depth regimes of the f-series and beyond)');
  const spots = [
    [9, 3, 9], [18, 3, 9], [27, 3, 10], [36, 3, 9], [45, 3, 8], [54, 3, 8],
    [25, 5, 7], [20, 5, 7], [50, 5, 6], [125, 5, 5],
    [16, 2, 12], [24, 2, 12], [32, 2, 14], [8, 2, 10], [40, 2, 12], [48, 2, 13],
    [27, 3, 8], [49, 7, 5], [21, 7, 5], [22, 11, 4], [26, 13, 4], [34, 17, 3],
    [33, 3, 8], [11, 3, 8], [13, 3, 8], [19, 3, 8], [31, 3, 8],
  ];
  let checks = 0, bad = 0;
  const badLines = [];
  for (const [f, p, a] of spots) {
    const pa = Math.pow(p, a);
    const img = imageBrute(p, a, f);
    for (let j = 0; j <= a; j++) {
      const pj = Math.pow(p, j);
      for (const eps of (j >= 1 ? [1, -1] : [1])) {
        for (const sigma of [1, -1]) {
          for (let e = 1; e <= a; e++) {
            const pe = Math.pow(p, e);
            const tau = ((eps * sigma) % pe + pe) % pe;
            let bb = true;
            for (const u of img) {
              if (j >= 1 && (u % pj) !== 1) continue;
              if (u % pe !== tau) { bb = false; break; }
            }
            const rb = ruleBlocked(f, p, a, j, eps, e, sigma);
            checks++;
            if (rb !== bb) { bad++; badLines.push(`DEEP f=${f} p=${p} a=${a} j=${j} eps=${eps} e=${e} sigma=${sigma} rule=${rb} brute=${bb}`); }
          }
        }
      }
    }
    out.push(`# (f=${f}, p=${p}, a=${a}): pa=${pa} |image|=${img.size} cumulative checks=${checks} mismatches=${bad}`);
  }
  out.push(`# TOTAL deep checks: ${checks} ; MISMATCHES: ${bad}`);
  out.push(...badLines.slice(0, 20));
  return out.join('\n') + '\n';
}

// ---------------- part: corpus — realized patterns k=4..57, both sides, f=2..30 ----------------
function partCorpus(fmin, fmax) {
  const out = [];
  out.push(`# bf part corpus — every realized pattern (k=4..57, npgl+gsplit), every cylinder, every prime p | m:`);
  out.push(`# rule vs brute for f = ${fmin}..${fmax}. Pair count must equal 111,418 for every f (f-independent).`);
  let pairTotal = 0, pinNull = 0;
  const perF = new Map();
  // Pre-walk the corpus once: collect (k, side, pattern, pinstate, cylinders)
  const corpus = [];
  for (let k = 4; k <= 57; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const fiber = new Set();
      for (const r of coprimeClasses(M)) fiber.add(patOf(r));
      for (const pat of fiber) {
        const pins = onPins(side, k, sD, nD, pat);
        const st = pinState(M, pins);
        if (!st) { pinNull++; continue; }
        const cyls = cylinders(side, k, sD, nD, pat);
        corpus.push({ k, side, M, pat, jp: st.jp, eps: st.eps, cyls });
      }
    }
  }
  out.push(`# corpus: realized patterns=${corpus.length} ; pin-state-null=${pinNull} (expected 0)`);
  for (let f = fmin; f <= fmax; f++) {
    let pairs = 0, bad = 0;
    const badLines = [];
    // cache images per (p, a) with the M-parts of the corpus
    const imgCache = new Map();
    for (const entry of corpus) {
      const { M, jp, eps, cyls } = entry;
      for (const c of cyls) {
        for (const { p } of primePowerFactorsNum(c.m)) {
          const e = vOf(p, c.m);
          if (e === 0) continue;
          const a = vOf(p, M);
          const key = p + ':' + a;
          if (!imgCache.has(key)) imgCache.set(key, imageBrute(p, a, f));
          const img = imgCache.get(key);
          const j = jp.get(p) || 0;
          const epsP = eps.get(p) || 0;
          const pe = Math.pow(p, e);
          const pj = j >= 1 ? Math.pow(p, j) : 1;
          const epsEff = j >= 1 ? epsP : 1;
          const tau = ((epsEff * c.sigma) % pe + pe) % pe;
          let bb = true;
          for (const u of img) {
            if (j >= 1 && (u % pj) !== 1) continue;
            if (u % pe !== tau) { bb = false; break; }
          }
          const rb = ruleBlocked(f, p, a, j, epsP, e, c.sigma);
          pairs++;
          if (rb !== bb) { bad++; if (badLines.length < 10) badLines.push(`CORPUS f=${f} k=${entry.k} ${entry.side} pat=${entry.pat} m=${c.m} sigma=${c.sigma} p=${p} rule=${rb} brute=${bb}`); }
        }
      }
      imgCache.clear();
    }
    pairTotal += pairs;
    perF.set(f, { pairs, bad });
    out.push(`# f=${f}: pairs=${pairs} mismatches=${bad}${bad ? ' ' + badLines.join(' | ') : ''}`);
  }
  const allBad = [...perF.values()].reduce((s, v) => s + v.bad, 0);
  const pairSet = new Set([...perF.values()].map(v => v.pairs));
  out.push(`# TOTAL corpus pairs over f=${fmin}..${fmax}: ${pairTotal} ; mismatches: ${allBad} ; pair-count per f: ${[...pairSet].join(',')} (must be {111418})`);
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'fil') process.stdout.write(partFil());
else if (mode === 'grid') process.stdout.write(partGrid(Number(process.argv[3] || 36), Number(process.argv[4] || 20000)));
else if (mode === 'deep') process.stdout.write(partDeep());
else if (mode === 'corpus') process.stdout.write(partCorpus(Number(process.argv[3] || 2), Number(process.argv[4] || 30)));
else { console.error('usage: node bf.js fil|grid [fmax] [pamax]|deep|corpus [fmin] [fmax]'); process.exit(1); }
