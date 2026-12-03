#!/usr/bin/env node
// w101.js — w100.js の死亡構造解析の拡張: 定理 A (forcing 二分法) + 予想 L out-of-sample (k=37..KMAX) + witness 帰属.
// コア機構 (splitD/nsDK/patterns/qrSet/witnessPrimes) は w100.js から不改変複製。
// 新規: (1) on-coset C(P) の構成と C ∩ QR(M) 判定 — 定理 A「C∩QR=∅ ⟺ dead-forcing 座標」の全パターン機械検証
//       + 証明どおりの CRT 構成 s による構成的検証 (独立第2経路)
//       (2) starvation 死の witness 帰属 (trivial: A_3/ε^s_3 off → 3, 2-part off → 2, A_5∧B_5 off → 5) と deep 残余
//       (3) 予想 L (prime-locality) の out-of-sample 検証 k=37..KMAX — witness 空集合 (選択衝突死) を探す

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
// w100.js から不改変 (witness 素数: 繊維全類が p 部分で非平方)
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
// is r a square at the p-part of M? (same rule as witnessPrimes)
function squareAtP(M, p, r) {
  if (p === 2n) {
    let v2 = 0n; { let t = BigInt(M); while (t % 2n === 0n) { t /= 2n; v2++; } }
    if (v2 <= 1n) return true;
    if (v2 === 2n) return BigInt(r) % 4n === 1n;
    return BigInt(r) % 8n === 1n;
  }
  return powmod(Number(BigInt(r) % p), Number((p - 1n) / 2n), Number(p)) === 1;
}

// on-pins of a pattern: NPGL -> [{mod: d, res: 1} for A-on split d>=3, {mod: d, res: -1} for B-on ns d>=3]
//                          GSPLIT -> [{mod: 2d, res: 1} for eps^s-on, {mod: 2d, res: -1} for eps^n-on] (all d incl 2)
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
// constructive witness s of Lemma A (CRT per prime power, exactly as in the proof):
//   at each prime p | M: eps_p in {0,+1,-1} from the pins at p (0 = no pin);
//   s = 1 mod p^a if eps_p in {0,+1}; s = -1 mod p^a if eps_p = -1 (odd p; requires p=1 mod 4 to be a square).
//   p=2 with j_2 = 1 and eps = -1: s = 1 mod 2^a (since -1 = 1 mod 2).
// returns null if pins are inconsistent at some prime (empty C) or if eps_p=-1 at p=3 mod 4 / 2 with j>=2 (forcing)
function lemmaAconstruct(M, pins) {
  const pf = primePowerFactorsNum(M);
  const comps = [];
  for (const { p, a } of pf) {
    let eps = 0, j = 0;
    for (const pin of pins) {
      const e = vOf(p, pin.mod);
      if (e === 0) continue;
      const res = (pin.res === 1 ? 1 : -1);
      const rmod = (res === 1 ? 1 : modPowNeg(p, e)); // -1 mod p^e
      // pin demands r = res mod p^e
      if (eps !== 0) {
        const prev = (eps === 1 ? 1 : modPowNeg(p, j));
        if (!congruent(prev, j, rmod, e, p)) return null; // inconsistent pins -> C empty
      }
      // merge
      if (eps === 0) { eps = res; j = e; }
      else {
        // combine: need r = eps mod p^j and r = res mod p^e
        const e2 = Math.max(j, e);
        // both must agree mod p^min(j,e)
        const m = Math.min(j, e);
        const r1 = (eps === 1 ? 1 : modPowNeg(p, j)) % Math.pow(p, m);
        const r2 = rmod % Math.pow(p, m);
        if (r1 !== r2) return null;
        eps = (e >= j ? res : eps); j = e2;
      }
    }
    // build component
    const pa = Math.pow(p, a);
    if (eps === 0 || eps === 1) comps.push({ p, a, val: 1 % pa });
    else {
      if (p !== 2 && p % 4 === 3) return null; // forcing at p (no square in the pin class)
      if (p === 2 && j >= 2) return null;      // forcing at 2
      comps.push({ p, a, val: (pa - 1) % pa }); // -1 mod p^a (square for p=1 mod 4); for p=2,j=1: -1=1 mod 2^a? no:
      // p=2, j=1: pin is r = -1 mod 2 = 1 mod 2; s = 1 mod 2^a satisfies it and is a square.
      if (p === 2) comps[comps.length - 1].val = 1 % pa;
    }
  }
  // CRT
  let s = 0n;
  const Mb = BigInt(M);
  for (const c of comps) {
    const pa = BigInt(Math.pow(c.p, c.a));
    const rest = Mb / pa;
    const inv = modInverseBig(rest % pa, pa);
    s = (s + BigInt(c.val) * rest % Mb * inv) % Mb;
  }
  return Number(s);
}
function vOf(p, m) { let e = 0; while (m % p === 0) { m /= p; e++; } return e; }
function modPowNeg(p, e) { return Math.pow(p, e) - 1; }
function congruent(r1, e1, r2, e2, p) { const m = Math.pow(p, Math.min(e1, e2)); return (r1 % m + m) % m === (r2 % m + m) % m; }
function primePowerFactorsNum(n) { const r = []; let m = n; for (let i = 2; i * i <= m; i++) { if (m % i === 0) { let a = 0; while (m % i === 0) { m /= i; a++; } r.push({ p: i, a }); } } if (m > 1) r.push({ p: m, a: 1 }); return r; }
function modInverseBig(a, m) { let [old_r, r] = [a % m, m]; let [old_s, s] = [1n, 0n]; while (r) { const q = old_r / r; [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }


// onset string of a pattern: keep '1'/'2' on-coordinates, '0' elsewhere (coordinate identity encodes sign)
function onsetOf(side, k, sD, nD, pat) { return pat; } // the pattern string itself is the onset signature (off coords are '0')
function supersetOnset(superP, subP) { // true if every on-coordinate of subP is on with the same digit in superP
  if (superP.length !== subP.length) return false;
  for (let i = 0; i < subP.length; i++) { if (subP[i] !== '0' && superP[i] !== subP[i]) return false; }
  return true;
}

function runDeathstruct(kmin, kmax) {
  const out = [];
  out.push('# w101 deathstruct: Theorem A (forcing dichotomy) + witness attribution + prime-locality out-of-sample, k=' + kmin + '..' + kmax + ', both sides.');
  out.push('# Theorem A: for every realized pattern P, C(P) ∩ QR(M) = ∅  <=>  P has a dead-forcing ns-on coordinate (Prop R condition).');
  out.push('#   verification 1 (set): C ∩ QR computed by full enumeration; equivalence checked per pattern.');
  out.push('#   verification 2 (constructive): the CRT element s of the proof is built and checked to lie in C ∩ QR for every non-forcing P.');
  out.push('# Conjecture L out-of-sample: every dead pattern has a witness prime (empty witness set = choice-conflict death = refutation).');
  out.push('# trivial witness attribution: A_3/eps^s_3 off -> 3;  2-part off (A_4 / eps^s_2 / eps^s_4-with-a>=3) -> 2;  A_5 and B_5 both off -> 5.');
  out.push('');
  let lemOK = 0, lemBad = 0, consOK = 0, consBad = 0;
  let deadTotal = 0, witTotal = 0, conflict = 0, forcingTotal = 0, starvTotal = 0;
  let conv2 = 0, conv3 = 0, conv5 = 0;
  const witDist = new Map(); // witness-set string -> count (starvation only)
  const witPrimeDist = new Map(); // single prime -> count (starvation only)
  let deepStarv = 0; const deepInfo = [];
  let starvCqr = 0, starvCqrBad = 0; // starvation deaths must have C∩QR ≠ ∅ (Lemma A corollary)
  let aliveWithCqr0 = 0, aliveBad = 0;
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const QR = qrSet(M);
      const classes = coprimeClasses(M).map(r => ({ r, pat: side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r) }));
      const fiber = new Map(), fiberClasses = new Map();
      const qrOnsets = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, qr: 0 }); fiberClasses.set(c.pat, []); }
        fiber.get(c.pat).size++; if (QR.has(c.r % M)) { fiber.get(c.pat).qr++; qrOnsets.set(c.pat, (qrOnsets.get(c.pat) || 0) + 1); }
        fiberClasses.get(c.pat).push(c.r);
      }
      let dHere = 0, wHere = 0, fHere = 0, sHere = 0, conflictHere = 0, deepHere = 0;
      let convBad2 = 0, convBad3 = 0, convBad5 = 0;
      for (const [pat, f] of fiber) {
        const pins = onPins(side, k, sD, nD, pat);
        const forcing = forcingFlag(side, k, sD, nD, pat);
        // C ∩ QR via onset counting: C(P) = {r : on(r) ⊇ on(P)}, so cqr(P) = sum of QR onset counts over supersets
        const onP = onsetOf(side, k, sD, nD, pat);
        let cqr = 0;
        for (const [t, c] of qrOnsets) if (supersetOnset(t, onP)) cqr += c;
        // Theorem A equivalence
        if ((cqr === 0) === forcing) lemOK++; else { lemBad++; out.push('# THEOREM-A VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' cqr=' + cqr + ' forcing=' + forcing); }
        // constructive check
        if (!forcing) {
          const s = lemmaAconstruct(M, pins);
          if (s === null) { consBad++; out.push('# CONSTRUCT FAIL (null) k=' + k + ' ' + side + ' pat=' + pat + ' pins=' + JSON.stringify(pins)); }
          else {
            // s must satisfy all pins and be a QR element
            let ok = true;
            for (const pin of pins) { const m = pin.mod; if (((pin.res === 1 ? 1 : m - 1) - (s % m)) % m !== 0) { ok = false; break; } }
            if (ok && QR.has(s % M) && gcdSmall(s, M) === 1) consOK++;
            else { consBad++; out.push('# CONSTRUCT FAIL k=' + k + ' ' + side + ' pat=' + pat + ' s=' + s + ' pinsOK=' + ok + ' qr=' + QR.has(s % M)); }
          }
        }
        if (f.qr > 0) {
          if (cqr === 0) aliveWithCqr0++;
          // death characterization (alive side): an alive pattern must have NO forcing coordinate and NO trivial death condition
          const sD3b = sD.filter(d => d >= 3), nD3b = nD.filter(d => d >= 3);
          let aliveTrivial = false;
          if (side === 'npgl') {
            const i3 = sD3b.indexOf(3); if (i3 >= 0 && pat[i3] === '0') aliveTrivial = true;
            const i4 = sD3b.indexOf(4); if (i4 >= 0 && pat[i4] === '0') aliveTrivial = true;
            const i8 = sD3b.indexOf(8); if (i8 >= 0 && pat[i8] === '0' && vOf(2, L) >= 3) aliveTrivial = true;
            const i5 = sD3b.indexOf(5), j5 = nD3b.indexOf(5);
            if (i5 >= 0 && pat[i5] === '0' && j5 >= 0 && pat[sD3b.length + j5] === '0') aliveTrivial = true;
          } else {
            const i3 = sD.indexOf(3); if (i3 >= 0 && pat[i3] === '0') aliveTrivial = true;
            const i2 = sD.indexOf(2); if (i2 >= 0 && pat[i2] === '0') aliveTrivial = true;
            const i4 = sD.indexOf(4); if (i4 >= 0 && pat[i4] === '0' && vOf(2, M) >= 3) aliveTrivial = true;
            const i5 = sD.indexOf(5), j5 = nD.indexOf(5);
            if (i5 >= 0 && pat[i5] === '0' && j5 >= 0 && pat[sD.length + j5] === '0') aliveTrivial = true;
          }
          if (forcing || aliveTrivial) { aliveBad++; out.push('# ALIVE-WITH-DEATH-CONDITION k=' + k + ' ' + side + ' pat=' + pat + ' forcing=' + forcing + ' trivial=' + aliveTrivial); }
          continue;
        } // alive
        // dead
        dHere++;
        const wit = witnessPrimes(M, fiberClasses.get(pat), f.size);
        const hasWit = wit.length > 0 && wit[0] !== '?';
        if (hasWit) wHere++; else { conflictHere++; out.push('# CHOICE-CONFLICT DEATH (Conjecture L refutation) k=' + k + ' ' + side + ' pat=' + pat + ' fiber=' + f.size); }
        if (forcing) { fHere++; if (cqr !== 0) { starvCqrBad++; out.push('# FORCING WITH C∩QR≠∅ (Theorem A violation direction 2) k=' + k + ' ' + side + ' pat=' + pat); } }
        else {
          sHere++;
          if (cqr === 0) { starvCqrBad++; out.push('# STARVATION WITH C∩QR=∅ (Theorem A violation) k=' + k + ' ' + side + ' pat=' + pat); }
          else starvCqr++;
          witDist.set(wit.join(','), (witDist.get(wit.join(',')) || 0) + 1);
          for (const w of wit) witPrimeDist.set(w, (witPrimeDist.get(w) || 0) + 1);
          // trivial attribution
          const sD3 = sD.filter(d => d >= 3), nD3 = nD.filter(d => d >= 3);
          let tw3 = false, tw2 = false, tw5 = false;
          if (side === 'npgl') {
            const i3 = sD3.indexOf(3); if (i3 >= 0 && pat[i3] === '0') tw3 = true;
            const i4 = sD3.indexOf(4); if (i4 >= 0 && pat[i4] === '0') tw2 = true;
            const i8 = sD3.indexOf(8); if (i8 >= 0 && pat[i8] === '0' && vOf(2, L) >= 3) tw2 = true;
            const i5 = sD3.indexOf(5), j5 = nD3.indexOf(5);
            if (i5 >= 0 && pat[i5] === '0' && j5 >= 0 && pat[sD3.length + j5] === '0') tw5 = true;
          } else {
            const i3 = sD.indexOf(3); if (i3 >= 0 && pat[i3] === '0') tw3 = true; // r ≠ 1 mod 6 -> r ≠ 1 mod 3
            const i2 = sD.indexOf(2); if (i2 >= 0 && pat[i2] === '0') tw2 = true; // r ≠ 1 mod 4
            const i4 = sD.indexOf(4); if (i4 >= 0 && pat[i4] === '0' && vOf(2, M) >= 3) tw2 = true;
            const i5 = sD.indexOf(5), j5 = nD.indexOf(5);
            if (i5 >= 0 && pat[i5] === '0' && j5 >= 0 && pat[sD.length + j5] === '0') tw5 = true;
          }
          const trivial = (tw2 && wit.includes('2')) || (tw3 && wit.includes('3')) || (tw5 && wit.includes('5'));
          if (wit.includes('3') && !tw3) convBad3++;
          if (wit.includes('2') && !tw2) convBad2++;
          if (wit.includes('5') && !tw5) convBad5++;
          if (!trivial) { deepHere++; if (deepInfo.length < 40) deepInfo.push('k=' + k + ' ' + side + ' pat=' + pat + ' wit=' + wit.join(',') + ' tw2=' + tw2 + ' tw3=' + tw3 + ' tw5=' + tw5 + ' pins=' + JSON.stringify(pins)); }
        }
      }
      deadTotal += dHere; witTotal += wHere; conflict += conflictHere; forcingTotal += fHere; starvTotal += sHere; deepStarv += deepHere;
      conv2 += convBad2; conv3 += convBad3; conv5 += convBad5;
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead=' + dHere + ' forcing=' + fHere + ' starvation=' + sHere + ' witnessed=' + wHere + ' conflicts=' + conflictHere + ' deep=' + deepHere);
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# Theorem A (set verification): ' + lemOK + ' OK, ' + lemBad + ' VIOLATIONS');
  out.push('# Theorem A (constructive s in C∩QR for every non-forcing pattern): ' + consOK + ' OK, ' + consBad + ' FAIL');
  out.push('# alive patterns with C∩QR=∅ (must be 0): ' + aliveWithCqr0);
  out.push('# DEATH CHARACTERIZATION (alive side): alive patterns with a forcing coordinate or a trivial death condition: ' + aliveBad + ' (must be 0; the dead side is deep=0)');
  out.push('# starvation deaths with C∩QR≠∅ (Lemma A corollary): ' + starvCqr + ' OK, ' + starvCqrBad + ' BAD');
  out.push('# dead: ' + deadTotal + ' (forcing ' + forcingTotal + ', starvation ' + starvTotal + '), witnessed ' + witTotal + ', choice-conflict (no witness) ' + conflict);
  out.push('# starvation witness-set distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => w + ':' + c).join(' '));
  out.push('# starvation witness-prime distribution: ' + [...witPrimeDist.entries()].sort((a, b) => Number(b[0]) - Number(a[0])).map(([w, c]) => w + ':' + c).join(' '));
  out.push('# deep starvation deaths (no trivial witness attribution): ' + deepStarv);
  out.push('# converse attribution: witness-3 without A3/eps^s_3 off: ' + conv3 + '; witness-2 without 2-part off: ' + conv2 + '; witness-5 without A5&B5 off: ' + conv5);
  for (const d of deepInfo) out.push('# DEEP: ' + d);
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'deathstruct') process.stdout.write(runDeathstruct(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w101.js deathstruct [kmin] [kmax]'); process.exit(1); }
