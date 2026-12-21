// dispersion_analysis.js: D(X) - H(X) dispersion analysis for the template
// equation x^2+y^2+4 = u^2 (K2073 next-task 3 / K2085 next-task 3).
//
// Published anchors (density_analysis.js / K2073):
//   D(1000)=247, D(20000)=4949 (byte-exact vs K2070 solution file),
//   D(100000)=24808, D(1000000)=247880, D(3000000)=744191,
//   D(10000000)=2479507 (odd=991755 even=1487752),
//   H/X = 0.246724 / 0.247918 / 0.247975 / 0.247973 / 0.247974,
//   D-H = -93 (10^6), -230 (10^7).
//
// This script recomputes D(X) EXACTLY by an independent method:
//   per (d, root-class) term, count = floor((hi-c)/m) - floor((lo-1-c)/m)
//   with exact integer square roots for the window bounds
//   (float sqrt + exact correction; all quantities < 2^53 so r*r is exact).
// H(X) uses the same integer-window definition as the published script
// (H += rho(d)*(yMax-yMin+1)/(2d) etc.), so the per-term error
//   eps = count - L/m
// is a pure phase-rounding error in (-1, 1): eps = frac(a) - frac(a+f)
// with a = (yMin-1-c)/m, f = frac(L/m); Var over uniform phase = f(1-f).
//
// Diagnostics accumulated per X:
//   D, H, D-H (total and per parity), number of terms N and of d-levels Nd,
//   V  = sum f(1-f)            (independent-phase model variance),
//   S2 = sum eps^2, S3, S4     (empirical moments of eps),
//   W  = sum over d of E_d^2   (E_d = sum of eps over classes of d;
//                               classes of one d share the window, hence the
//                               phase relation, so E_d is the natural unit).
// Growth hypotheses under test: |D-H| ~ X^{1/2} (rounding-noise RMS) vs
// X^{1/4} vs X^{1/2}/log^{1/4}X.  The published constant is
//   c = 5*asinh(1)/(4*sqrt(2)*pi) = 0.2479734441.
'use strict';

// ---------- exact integer helpers ----------
function isqrt(n) { // exact floor(sqrt(n)) for 0 <= n < 2^53
  if (n < 0) return -1;
  let r = Math.floor(Math.sqrt(n));
  while (r > 0 && r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r;
}
function spfSieve(n) {
  const spf = new Int32Array(n + 1);
  for (let i = 2; i <= n; i++) {
    if (!spf[i]) { for (let j = i; j <= n; j += i) if (!spf[j]) spf[j] = i; }
  }
  return spf;
}
function powMod(b, e, m) { let r = 1; b %= m; while (e > 0) { if (e & 1) r = r * b % m; b = b * b % m; e >>= 1; } return r; }
function invMod(a, m) { let [old_r, r] = [a, m], [old_s, s] = [1, 0]; while (r) { const q = Math.floor(old_r / r); [old_r, r] = [r, old_r - q * r]; [old_s, s] = [s, old_s - q * s]; } return ((old_s % m) + m) % m; }
function sqrtModP(a, p) { // a root of t^2 = a mod p (odd p); returns [] or [r]
  a = ((a % p) + p) % p;
  if (a === 0) return [0];
  if (powMod(a, (p - 1) / 2, p) !== 1) return [];
  let q = p - 1, s = 0;
  while (q % 2 === 0) { q /= 2; s++; }
  let z = 2;
  while (powMod(z, (p - 1) / 2, p) !== p - 1) z++;
  let m = s, c = powMod(z, q, p), t = powMod(a, q, p), r = powMod(a, (q + 1) / 2, p);
  while (t !== 1) {
    let i = 0, t2 = t;
    while (t2 !== 1) { t2 = t2 * t2 % p; i++; }
    const b = powMod(c, 1 << (m - i - 1), p);
    m = i; c = b * b % p; t = t * c % p; r = r * b % p;
  }
  return r * r % p === a ? [r] : [];
}
function hensel(r, a, pk, p) { // lift root of t^2=a mod pk to mod p*pk
  const fr = ((r * r - a) % (pk * p) + pk * p) % (pk * p);
  const inv2r = invMod((2 * r) % p, p);
  const j = ((p - ((fr / pk) * inv2r) % p) % p + p) % p;
  return (r + pk * j) % (pk * p);
}
// roots of t^2 = a (mod n) for ODD n, with prime-power root cache
function rootsModN(a, n, spf, cache) {
  if (n === 1) return [0];
  const fac = [];
  let m = n;
  while (m > 1) { const p = spf[m]; let pk = 1; while (m % p === 0) { m /= p; pk *= p; } fac.push([p, pk]); }
  const per = [];
  for (const [p, pk] of fac) {
    if (p % 4 !== 1) return [];
    let rootsPk = cache.get(pk);
    if (rootsPk === undefined) {
      const r0 = sqrtModP(a, p);
      if (r0.length === 0) { cache.set(pk, []); return []; }
      let r = r0[0];
      let cur = p;
      while (cur < pk) { r = hensel(r, a, cur, p); cur *= p; }
      r %= pk;
      rootsPk = r === 0 ? [0] : [r, pk - r];
      cache.set(pk, rootsPk);
    }
    if (rootsPk.length === 0) return [];
    per.push([rootsPk, pk]);
  }
  let roots = [0];
  let mod = 1;
  for (const [rlist, pk] of per) {
    const nr = [];
    for (const c of roots) {
      for (const r of rlist) {
        const t = ((r - c) % pk + pk) % pk * invMod(mod % pk, pk) % pk;
        nr.push(c + t * mod);
      }
    }
    roots = nr;
    mod *= pk;
  }
  return roots;
}

// ---------- published point-loop reference counter (verbatim algorithm) ----------
function refCountSolutions(X, spf, wantHeuristic) {
  const DmaxOdd = Math.floor((Math.SQRT2 - 1) * X / 2) + 2;
  let count = 0, H = 0;
  for (let d = 1; d <= DmaxOdd; d += 2) {
    const yMin = (2 * d * d - 4 > 0) ? Math.floor(d + Math.sqrt(2 * d * d - 4)) + 1 : 1;
    const yMax = Math.floor(-d + Math.sqrt(2 * d * d + 2 * d * X - 4));
    if (yMax < yMin) continue;
    if (d === 1) {
      let c = 0; for (let y = (yMin % 2 === 1 ? yMin : yMin + 1); y <= yMax; y += 2) c++;
      count += c; H += (yMax - yMin + 1) / 2; continue;
    }
    const roots = rootsModN(-4, d, spf, new Map());
    if (wantHeuristic) H += roots.length * (yMax - yMin + 1) / (2 * d);
    let c = 0;
    for (const r of roots) {
      let y = ((r % d) + d) % d; if (y === 0) y = d;
      while (y < yMin) y += d;
      if (y % 2 === 0) y += d;
      for (; y <= yMax; y += 2 * d) c++;
    }
    count += c;
  }
  const oddCount = count, Hodd = H;
  const DmaxE = Math.floor((Math.SQRT2 - 1) * X / 4) + 2;
  let ecount = 0, Hex = 0;
  for (let d = 1; d <= DmaxE; d++) {
    const zMin = Math.floor(d + Math.sqrt(2 * d * d - 1)) + 1;
    const zMax = Math.floor(-d + Math.sqrt(2 * d * d + d * X - 1));
    if (zMax < zMin) continue;
    if (d === 1) { ecount += Math.max(0, zMax - zMin + 1); Hex += (zMax - zMin + 1); continue; }
    let roots;
    if (d % 2 === 0) {
      const dd = d / 2;
      if (dd === 1) { roots = [1]; }
      else {
        const r2 = rootsModN(-1, dd, spf, new Map());
        if (r2.length === 0) continue;
        roots = [];
        for (const r of r2) { const cand = (r % 2 === 1) ? r : r + dd; roots.push(cand % 2 === 1 ? cand : cand + dd); }
      }
      if (wantHeuristic) Hex += roots.length * (zMax - zMin + 1) / d;
      let c = 0;
      for (const r0 of roots) {
        let z = ((r0 % d) + d) % d; if (z === 0) z = d;
        while (z < zMin) z += d;
        for (; z <= zMax; z += d) c++;
      }
      ecount += c; continue;
    }
    roots = rootsModN(-1, d, spf, new Map());
    if (wantHeuristic) Hex += roots.length * (zMax - zMin + 1) / d;
    let c = 0;
    for (const r of roots) {
      let z = ((r % d) + d) % d; if (z === 0) z = d;
      while (z < zMin) z += d;
      for (; z <= zMax; z += d) c++;
    }
    ecount += c;
  }
  return { odd: oddCount, even: ecount, total: oddCount + ecount, H: Hodd + Hex, Hodd, Hex };
}

// ---------- precompute class tables for XMAX ----------
// odd side: d odd in [3, DmaxO]; classes c in [1, 2d-1] odd (c = r if r odd else r+d), m = 2d
// even side: dp in [2, DmaxE]; dp odd -> classes r in [1, dp-1] (m = dp);
//            dp = 2*dd (dd odd) -> classes c odd in [1, dp-1] (m = dp); dp = 0 mod 4 -> none.
function precompute(Xmax) {
  const DmaxO = Math.floor((Math.SQRT2 - 1) * Xmax / 2) + 2;
  const DmaxE = Math.floor((Math.SQRT2 - 1) * Xmax / 4) + 2;
  const spf = spfSieve(Math.max(DmaxO, DmaxE) + 1);
  const cache4 = new Map(), cache1 = new Map();
  const clsO = [];
  const offO = new Int32Array(DmaxO + 4); // offO[d] = start index (odd d), end = offO[d+2]
  for (let d = 3; d <= DmaxO; d += 2) {
    offO[d] = clsO.length;
    const roots = rootsModN(-4, d, spf, cache4);
    for (const r of roots) clsO.push(r % 2 === 1 ? r : r + d);
  }
  offO[DmaxO + 2] = clsO.length; // if DmaxO+2 even this slot is unused; set anyway below
  // set the end marker at the largest odd d + 2 (works because loop below reads offO[d+2] only for odd d <= DmaxO)
  if ((DmaxO & 1) === 0) offO[DmaxO + 2] = clsO.length; else offO[DmaxO + 2] = clsO.length;
  const clsE = [];
  const offE = new Int32Array(DmaxE + 2); // offE[dp] = start, end = offE[dp+1]
  for (let dp = 2; dp <= DmaxE; dp++) {
    offE[dp] = clsE.length;
    if (dp % 2 === 1) {
      const roots = rootsModN(-1, dp, spf, cache1);
      for (const r of roots) clsE.push(r); // r in [1, dp-1]
    } else {
      const dd = dp / 2;
      if (dd % 2 === 0) continue; // dp = 0 mod 4: no roots
      if (dd === 1) { clsE.push(1); continue; } // dp = 2: class 1 mod 2
      const roots = rootsModN(-1, dd, spf, cache1);
      for (const r of roots) clsE.push(r % 2 === 1 ? r : r + dd);
    }
  }
  offE[DmaxE + 1] = clsE.length;
  return { spf, DmaxO, DmaxE, clsO: Int32Array.from(clsO), offO, clsE: Int32Array.from(clsE), offE };
}

// ---------- fast exact evaluation ----------
function evaluate(X, pre) {
  const { clsO, offO, clsE, offE } = pre;
  const DmaxO = Math.floor((Math.SQRT2 - 1) * X / 2) + 2;
  const DmaxE = Math.floor((Math.SQRT2 - 1) * X / 4) + 2;
  let D = 0, Do = 0, De = 0, H = 0, Ho = 0, He = 0;
  let N = 0, No = 0, Ne = 0;          // terms (d, class)
  let Nd = 0, Ndo = 0, Nde = 0;       // d-levels with nonempty window
  let V = 0, Vo = 0, Ve = 0;          // sum f(1-f)  (independent-phase model)
  let S2 = 0, S3 = 0, S4 = 0;        // moments of eps
  let W = 0, Wo = 0, We = 0;          // sum over d of E_d^2
  let maxAbs = 0;
  // ---- odd side ----
  for (let d = 1; d <= DmaxO; d += 2) {
    const yMin = (2 * d * d - 4 > 0) ? (d + isqrt(2 * d * d - 4)) + 1 : 1;
    const yMax = -d + isqrt(2 * d * d + 2 * d * X - 4);
    if (yMax < yMin) continue;
    const L = yMax - yMin + 1;
    Ndo++;
    if (d === 1) {
      const cnt = Math.floor((yMax + 1) / 2) - Math.floor(yMin / 2); // odd y in [yMin, yMax]
      const exp = L / 2;
      const eps = cnt - exp;
      D += cnt; Do += cnt; H += exp; Ho += exp;
      N++; No++;
      const f = exp - Math.floor(exp);
      V += f * (1 - f); Vo += f * (1 - f);
      S2 += eps * eps; S3 += eps * eps * eps; S4 += eps * eps * eps * eps;
      if (Math.abs(eps) > maxAbs) maxAbs = Math.abs(eps);
      W += eps * eps; Wo += eps * eps; // single-class d: E_d = eps
      continue;
    }
    const m = 2 * d;
    const expEach = L / m;
    const f = expEach - Math.floor(expEach);
    const fv = f * (1 - f);
    let Ed = 0, cntd = 0;
    const s = offO[d], e = offO[d + 2];
    for (let i = s; i < e; i++) {
      const c = clsO[i];
      const cnt = Math.floor((yMax - c) / m) - Math.floor((yMin - 1 - c) / m);
      const eps = cnt - expEach;
      Ed += eps; cntd += cnt;
      N++; No++;
      V += fv; Vo += fv;
      S2 += eps * eps; S3 += eps * eps * eps; S4 += eps * eps * eps * eps;
      const ae = eps < 0 ? -eps : eps;
      if (ae > maxAbs) maxAbs = ae;
    }
    D += cntd; Do += cntd;
    H += (e - s) * expEach; Ho += (e - s) * expEach;
    W += Ed * Ed; Wo += Ed * Ed;
  }
  // ---- even side ----
  for (let dp = 1; dp <= DmaxE; dp++) {
    const zMin = (dp + isqrt(2 * dp * dp - 1)) + 1;
    const zMax = -dp + isqrt(2 * dp * dp + dp * X - 1);
    if (zMax < zMin) continue;
    const L = zMax - zMin + 1;
    Nde++;
    if (dp === 1) {
      const cnt = L; // every z qualifies (d' = 1)
      const exp = L;
      const eps = 0;
      D += cnt; De += cnt; H += exp; He += exp;
      N++; Ne++;
      W += 0; // eps = 0 exactly
      continue;
    }
    const m = dp;
    const expEach = L / m;
    const f = expEach - Math.floor(expEach);
    const fv = f * (1 - f);
    let Ed = 0, cntd = 0;
    const s = offE[dp], e = offE[dp + 1];
    for (let i = s; i < e; i++) {
      const c = clsE[i];
      const cnt = Math.floor((zMax - c) / m) - Math.floor((zMin - 1 - c) / m);
      const eps = cnt - expEach;
      Ed += eps; cntd += cnt;
      N++; Ne++;
      V += fv; Ve += fv;
      S2 += eps * eps; S3 += eps * eps * eps; S4 += eps * eps * eps * eps;
      const ae = eps < 0 ? -eps : eps;
      if (ae > maxAbs) maxAbs = ae;
    }
    D += cntd; De += cntd;
    H += (e - s) * expEach; He += (e - s) * expEach;
    W += Ed * Ed; We += Ed * Ed;
  }
  Nd = Ndo + Nde;
  return { D, Do, De, H, Ho, He, N, No, Ne, Nd, Ndo, Nde, V, Vo, Ve, S2, S3, S4, W, Wo, We, maxAbs };
}

const C_AN = 5 * Math.asinh(1) / (4 * Math.SQRT2 * Math.PI);
const fmt = (x) => x.toFixed(4);

// ---------- main ----------
function main() {
  const t00 = Date.now();
  const ladder = (process.env.LADDER || '10000,15000,20000,30000,40000,60000,100000,150000,200000,300000,400000,600000,1000000,1500000,2000000,3000000,4000000,6000000,10000000').split(',').map(Number);
  const fine = process.env.FINE || ''; // "from:to:step"
  const Xmax = Math.max(...ladder, ...(fine ? fine.split(/[:,]/).map(Number) : [0]));
  console.log(`# dispersion_analysis.js: D(X) exact (floor-count, exact isqrt) vs H(X) (integer-window heuristic)`);
  console.log(`# c = 5*asinh(1)/(4*sqrt(2)*pi) = ${C_AN.toFixed(10)};  eps = count - L/m;  V = sum f(1-f);  W = sum_d E_d^2`);
  console.log(`# precompute for Xmax=${Xmax}`);
  const pre = precompute(Xmax);
  console.log(`# precompute done in ${((Date.now() - t00) / 1000).toFixed(1)}s (clsO=${pre.clsO.length} clsE=${pre.clsE.length})`);

  // regression anchors + reference cross-check at small X
  const anchors = { 1000: 247, 20000: 4949, 100000: 24808, 1000000: 247880, 3000000: 744191, 10000000: 2479507 };
  let anchorOK = true;
  for (const X of [1000, 20000, 100000]) {
    const r = evaluate(X, pre);
    const ok = r.D === anchors[X];
    if (!ok) anchorOK = false;
    console.log(`# anchor X=${X}: D=${r.D} expected=${anchors[X]} ${ok ? 'OK' : 'MISMATCH'}`);
    // reference point-loop counter (published algorithm, fresh spf)
    const DmaxRef = Math.floor((Math.SQRT2 - 1) * X / 2) + 2;
    const spfRef = spfSieve(DmaxRef + 1);
    const rr = refCountSolutions(X, spfRef, true);
    const dOk = rr.total === r.D && rr.odd === r.Do && rr.even === r.De;
    const hDiff = Math.abs(rr.H - r.H);
    console.log(`#   ref(point-loop): D=${rr.total} (o=${rr.odd} e=${rr.even}) ${dOk ? 'D-OK' : 'D-MISMATCH'} |H_ref-H_fast|=${hDiff.toExponential(2)}`);
    if (!dOk) anchorOK = false;
  }
  console.log(`# anchors+ref: ${anchorOK ? 'ALL OK' : 'FAILURE - aborting'}`);
  if (!anchorOK) process.exit(1);

  console.log(`# X: D (o e) D/X H/X D-H (o e) N (o e) Nd rmsV rmsW |DH|/rmsW W/X S2/V skew kurt maxAbs`);
  for (const X of ladder) {
    const t0 = Date.now();
    const r = evaluate(X, pre);
    const DH = r.D - r.H;
    const rmsV = Math.sqrt(r.V), rmsW = Math.sqrt(r.W);
    const skew = r.S3 / Math.pow(r.S2, 1.5);
    const kurt = r.S4 / (r.S2 * r.S2);
    console.log(`X=${X}: D=${r.D} (o=${r.Do} e=${r.De}) D/X=${(r.D / X).toFixed(6)} H/X=${(r.H / X).toFixed(6)} D-H=${fmt(DH)} (o=${fmt(r.Do - r.Ho)} e=${fmt(r.De - r.He)}) N=${r.N} (o=${r.No} e=${r.Ne}) Nd=${r.Nd} rmsV=${rmsV.toFixed(2)} rmsW=${rmsW.toFixed(2)} |DH|/rmsW=${(Math.abs(DH) / rmsW).toFixed(3)} W/X=${(r.W / X).toExponential(3)} S2/V=${(r.S2 / r.V).toFixed(3)} skew=${skew.toFixed(3)} kurt=${kurt.toFixed(3)} maxAbs=${r.maxAbs.toFixed(3)} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
    if (anchors[X] !== undefined && r.D !== anchors[X]) { console.log(`# ANCHOR MISMATCH at X=${X}`); process.exit(1); }
    if (X === 10000000) {
      console.log(`# 10^7 parity check: odd=${r.Do} (expect 991755) even=${r.De} (expect 1487752) Hodd/X=${(r.Ho / X).toFixed(7)} (expect 0.0991896) Hex/X=${(r.He / X).toFixed(7)} (expect 0.1487839)`);
    }
  }
  if (fine) {
    for (const range of fine.split(',')) {
      const [a, b, st] = range.split(':').map(Number);
      console.log(`# fine grid ${a}..${b} step ${st}`);
      const vals = [], zs = [], os = [], es = [], ws = [];
      for (let X = a; X <= b; X += st) {
        const r = evaluate(X, pre);
        const DH = r.D - r.H;
        vals.push(DH); zs.push(DH / Math.sqrt(r.W)); os.push(r.Do - r.Ho); es.push(r.De - r.He); ws.push(Math.sqrt(r.W));
        console.log(`F X=${X}: D-H=${fmt(DH)} (o=${fmt(r.Do - r.Ho)} e=${fmt(r.De - r.He)}) rmsW=${Math.sqrt(r.W).toFixed(2)} z=${(DH / Math.sqrt(r.W)).toFixed(3)}`);
      }
      // marginal statistics of the D-H process on this stretch
      const n = vals.length;
      const mean = vals.reduce((s, v) => s + v, 0) / n;
      const varr = vals.reduce((s, v) => s + (v - mean) * (v - mean), 0) / (n - 1);
      const sd = Math.sqrt(varr);
      const meanW = ws.reduce((s, v) => s + v, 0) / n;
      const ac = (lag) => {
        let num = 0, den = 0;
        for (let i = 0; i + lag < n; i++) { num += (vals[i] - mean) * (vals[i + lag] - mean); den += (vals[i] - mean) ** 2; }
        return den > 0 ? num / den : 0;
      };
      const meanO = os.reduce((s, v) => s + v, 0) / n, meanE = es.reduce((s, v) => s + v, 0) / n;
      let covOE = 0;
      for (let i = 0; i < n; i++) covOE += (os[i] - meanO) * (es[i] - meanE);
      covOE /= (n - 1);
      console.log(`S range=${a}..${b} n=${n} mean=${fmt(mean)} sd=${sd.toFixed(2)} meanRmsW=${meanW.toFixed(2)} sd/meanRmsW=${(sd / meanW).toFixed(3)} ac1=${ac(1).toFixed(3)} ac2=${ac(2).toFixed(3)} ac3=${ac(3).toFixed(3)} covOE=${covOE.toFixed(1)} (sdO=${Math.sqrt(os.reduce((s, v) => s + (v - meanO) ** 2, 0) / (n - 1)).toFixed(1)} sdE=${Math.sqrt(es.reduce((s, v) => s + (v - meanE) ** 2, 0) / (n - 1)).toFixed(1)})`);
    }
  }
  // optional independent cross-check of NEW large-X values with the published
  // point-loop algorithm (float sqrt): REF_X=30000000,100000000
  if (process.env.REF_X) {
    for (const X of process.env.REF_X.split(',').map(Number)) {
      const t0 = Date.now();
      const DmaxRef = Math.floor((Math.SQRT2 - 1) * X / 2) + 2;
      const spfRef = spfSieve(DmaxRef + 1);
      const rr = refCountSolutions(X, spfRef, true);
      const r = evaluate(X, pre);
      const dOk = rr.total === r.D && rr.odd === r.Do && rr.even === r.De;
      console.log(`R X=${X}: ref(point-loop,float-sqrt) D=${rr.total} (o=${rr.odd} e=${rr.even}) vs fast D=${r.D} (o=${r.Do} e=${r.De}) ${dOk ? 'MATCH' : 'MISMATCH'} |dH|=${Math.abs(rr.H - r.H).toFixed(4)} [${((Date.now() - t0) / 1000).toFixed(1)}s]`);
    }
  }

  console.log(`# total ${((Date.now() - t00) / 1000).toFixed(1)}s`);
}
main();
