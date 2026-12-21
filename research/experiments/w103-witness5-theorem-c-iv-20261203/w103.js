#!/usr/bin/env node
// w103.js — Theorem C(iv): when 5 does not divide k, the prime 5 is never a witness.
//
// Closes the gap left in K1581 (w102 Theorem C(iii)): "witness-5 with 5 !| k" (0 occurrences for k<=160).
// Universal theorem (proved in proof.md, machine-verified here):
//
//   THEOREM C(iv). Let k >= 4 with 5 !| k, and P a realized pattern (either side) with 5 | M.
//   Then F(P) contains an element whose 5-component is a square in (Z/5^a5)*. In particular
//   5 is never a witness prime of P.
//     Case 1 (pin at 5): every on-coordinate with 5 | m has sigma = +1 (a sigma = -1 coordinate
//       would need 5 | d | k), so eps_5 = +1, j_5 >= 1 and every r in F satisfies r = 1 (mod 5),
//       i.e. r lies in the 5-Sylow 1+5Z/5^a5, which is contained in QR(5^a5) (squaring is an
//       automorphism of a cyclic group of odd order).
//     Case 2 (no pin at 5): pick r in F (realized), let H = {h in (Z/M)* : h = 1 (mod M/5^a5)}.
//       H is a subgroup of the pin kernel K_C (at p != 5 the congruence h = 1 (mod p^a_p) is
//       stronger than the pin h = 1 (mod p^{j_p}); at 5 there is no pin), so rH ⊆ C.
//       Choose h0 in H with 5-component -r^{-1}; then r*h0 = -1 (mod 5^a5).
//       Cylinders with 5 !| m do not bite rH (h0 = 1 mod m); a cylinder with 5 | m has sigma = +1
//       and would require r*h0 = 1 (mod 5), contradicting r*h0 = -1 (mod 5). So r*h0 in F.
//       -1 is a square mod 5^a5 because 5 = 1 (mod 4).
//   Combined with Theorem C(iii) (K1581) and Proposition W (K1578):
//     witness-5  <=>  tw5  (= 5 in sD and 5 | k and A5/B5 resp. eps^s_5/eps^n_5 off), universally.
//   Corollary (exact witness sets): for a starvation (non-forcing) death the witness set equals
//     {2 if tw2} union {3 if tw3} union {5 if tw5} exactly.
//
// Modes:
//   node w103.js wit5 <kmin> <kmax>   — full verification, k range
//   Output: per-k lines, then summary; any failure is a VIOLATION line.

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

// trivial witness conditions (w101/w102, unchanged semantics)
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

// CRT: x = a1 (mod n1), x = a2 (mod n2), gcd(n1,n2)=1
function crt2(a1, n1, a2, n2) {
  const g = gcdSmall(n1, n2);
  if (g !== 1) throw new Error('non-coprime CRT');
  let m = 0n, b = BigInt(n1) * BigInt(n2);
  const A1 = BigInt(a1), A2 = BigInt(a2);
  m = (A1 * BigInt(n2) * BigInt(invmod(n2 % n1, n1)) + A2 * BigInt(n1) * BigInt(invmod(n1 % n2, n2))) % b;
  return Number(((m % b) + b) % b);
}
function invmod(a, m) { a = ((a % m) + m) % m; if (gcdSmall(a, m) !== 1) throw new Error('no inverse'); let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r !== 0) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }

function runWit5(kmin, kmax) {
  const out = [];
  out.push('# w103 Theorem C(iv): 5 !| k  =>  5 is never a witness (F always contains a 5-square element).');
  out.push('# constructive check: no pin at 5 => exists r*h0 in F with r*h0 = -1 (mod 5^a5) (h0 = 1 mod M/5^a5, -r^-1 mod 5^a5);');
  out.push('#                        pin at 5 => every r in F satisfies r = 1 (mod 5).');
  out.push('# also: witness-5 <=> tw5 over all dead patterns; starvation witness set == {2:tw2, 3:tw3, 5:tw5} exactly.');
  out.push('');
  let nRealized = 0, nDead = 0, nForcing = 0, nStarv = 0;
  let n5notk = 0, n5notkPin = 0, n5notkNoPin = 0;
  let constrOK = 0, constrBad = 0, pinOK = 0, pinBad = 0;
  let wit5tw5OK = 0, wit5tw5Bad = 0, tw5nowit5 = 0; // tw5 => witness-5 (Prop W direction, data check)
  let jointOK = 0, jointBad = 0;
  const witDist = new Map();
  const perK = [];
  for (let k = kmin; k <= kmax; k++) {
    const sD = splitD(k), nD = nsDK(k), L = lcmArr([...new Set([...sD, ...nD])]);
    const k5 = (k % 5 === 0);
    for (const side of ['npgl', 'gsplit']) {
      const M = side === 'npgl' ? L : 2 * L;
      const a5 = vOf(5, M);
      const QR = qrSet(M);
      const patOf = (r) => side === 'npgl' ? patternN(k, 1, sD, nD, r) : patternG(k, 1, sD, nD, r);
      const classes = coprimeClasses(M).map(r => ({ r, pat: patOf(r) }));
      const fiber = new Map(), fiberClasses = new Map();
      for (const c of classes) {
        if (!fiber.has(c.pat)) { fiber.set(c.pat, { size: 0, qr: 0 }); fiberClasses.set(c.pat, []); }
        fiber.get(c.pat).size++;
        if (QR.has(c.r % M)) fiber.get(c.pat).qr++;
        fiberClasses.get(c.pat).push(c.r);
      }
      let dHere = 0, fHere = 0, sHere = 0, c5Here = 0;
      for (const [pat, f] of fiber) {
        nRealized++;
        const pins = onPins(side, k, sD, nD, pat);
        const forcing = forcingFlag(side, k, sD, nD, pat);
        const dead = f.qr === 0;
        const tw = trivialWits(side, k, sD, nD, pat, M, L);
        // ---- Theorem C(iv) constructive verification (5 !| k, 5 | M) ----
        if (!k5 && a5 >= 1) {
          n5notk++;
          const pinAt5 = pins.some(p => vOf(5, p.mod) >= 1);
          const rs = fiberClasses.get(pat);
          if (pinAt5) {
            n5notkPin++;
            // all r in F satisfy r = 1 (mod 5)
            let ok = true;
            for (const r of rs) { if (r % 5 !== 1) { ok = false; break; } }
            if (ok) pinOK++; else { pinBad++; out.push('# PIN-CASE-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' (some r in F not = 1 mod 5)'); }
          } else {
            n5notkNoPin++;
            const r0 = rs[0];
            const mRest = M / Math.pow(5, a5);
            const p5 = Math.pow(5, a5);
            // h0 = 1 (mod mRest), h0 = -r0^{-1} (mod 5^a5)
            const rinv5 = invmod(r0 % p5, p5);
            const h0 = crt2(1, mRest, (p5 - rinv5) % p5, p5);
            const rp = (r0 * h0) % M;
            const inF = patOf(rp) === pat;
            const minus1 = ((rp + 1) % p5) === 0;
            if (inF && minus1) constrOK++;
            else { constrBad++; out.push('# CONSTRUCTIVE-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' inF=' + inF + ' minus1=' + minus1); }
          }
        }
        if (!dead) continue;
        nDead++; dHere++;
        // witness-5 <=> tw5 (ALL deaths: Theorem C(iv) is forcing-independent)
        const wit = witnessPrimes(M, fiberClasses.get(pat), f.size);
        const has5 = wit.includes('5');
        if (has5 === tw.tw5) wit5tw5OK++; else { wit5tw5Bad++; out.push('# WIT5-TW5-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' wit5=' + has5 + ' tw5=' + tw.tw5 + (forcing ? ' (forcing)' : '')); }
        if (has5 && !tw.tw5) c5Here++;
        if (forcing) { nForcing++; fHere++; continue; }
        nStarv++; sHere++;
        const key = wit.filter(w => w !== '?').sort((a, b) => Number(a) - Number(b)).join(',');
        witDist.set(key, (witDist.get(key) || 0) + 1);
        // exact witness set == tw-set (starvation deaths)
        const expect = [];
        if (tw.tw2) expect.push('2');
        if (tw.tw3) expect.push('3');
        if (tw.tw5) expect.push('5');
        const got = wit.filter(w => w !== '?').sort((a, b) => Number(a) - Number(b));
        const eq = expect.length === got.length && expect.every((v, i) => v === got[i]);
        if (eq) jointOK++; else { jointBad++; out.push('# JOINT-WITNESS-VIOLATION k=' + k + ' ' + side + ' pat=' + pat + ' wit=[' + got + '] expect=[' + expect + ']'); }
      }
      perK.push('k=' + k + ' ' + side + ' M=' + M + ' patterns=' + fiber.size + ' dead=' + dHere + ' forcing=' + fHere + ' starvation=' + sHere + (c5Here ? ' wit5-noTw5=' + c5Here : ''));
    }
  }
  out.push(...perK);
  out.push('');
  out.push('# realized patterns: ' + nRealized + ' ; dead: ' + nDead + ' (forcing ' + nForcing + ', starvation ' + nStarv + ')');
  out.push('# Theorem C(iv) scope (5 !| k, 5 | M): ' + n5notk + ' patterns (pin-at-5 ' + n5notkPin + ', no-pin ' + n5notkNoPin + ')');
  out.push('#   pin case: all r in F = 1 (mod 5): ' + pinOK + ' OK, ' + pinBad + ' VIOLATIONS');
  out.push('#   no-pin case: constructed r*h0 = -1 (mod 5^a5) inside F: ' + constrOK + ' OK, ' + constrBad + ' VIOLATIONS');
  out.push('# witness-5 <=> tw5 (all deaths): ' + wit5tw5OK + ' OK, ' + wit5tw5Bad + ' VIOLATIONS');
  out.push('# starvation witness set == {2:tw2, 3:tw3, 5:tw5} exactly: ' + jointOK + ' OK, ' + jointBad + ' VIOLATIONS');
  out.push('# starvation witness-set distribution: ' + [...witDist.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => '{' + w + '}:' + c).join(' '));
  return out.join('\n') + '\n';
}

const mode = process.argv[2];
if (mode === 'wit5') process.stdout.write(runWit5(Number(process.argv[3] || 4), Number(process.argv[4] || 36)));
else { console.error('usage: node w103.js wit5 [kmin] [kmax]'); process.exit(1); }
