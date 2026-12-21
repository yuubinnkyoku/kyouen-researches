// fourthrank.js — 第四値 (4th distinct achieved box value) の構造: 閉形式・達成族・block containment・系FOURTH
// epSign 規約は thirdrank.js (K2687 kit) と同一: Re(z^s) < 0 → ep=+1 (doc-ep>0)。
// 依存: Node.js BigInt 標準のみ + model.js (2150z kit verbatim)。
const { model_points, box5, cipow } = require('./model.js');
const fs = require('fs');

function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
function epSign(A, B, s) {
  const re = cipow([BigInt(A), BigInt(B)], s)[0];
  if (re === 0n) throw new Error('ep=0 impossible (Niven)');
  return re < 0n ? 1 : -1;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function forms(A, B, s, k) {
  const N = BigInt(A * A + B * B), Ab = BigInt(A), Bb = BigInt(B);
  const AA = BigInt(A * A), BB = BigInt(B * B);
  const [reSp2, imSp2] = cipow([Ab, Bb], s + 2);
  const g1int = N ** BigInt(k - 1) * (AA - BB + 2n * Ab * Bb);
  const ep = epSign(A, B, s);
  const out = { ep };
  if (ep > 0) { out.box = 2n * imSp2; out.minV = -2n * reSp2; }
  else { out.box = reSp2 + imSp2 + g1int; out.minV = 2n * cipow([Ab, Bb], s - 2)[0] * N ** 2n; }
  const [reSm2, imSm2] = cipow([Ab, Bb], s - 2);
  if (ep > 0) {
    out.F4 = 4n * Ab * Bb * N * (reSm2 + imSm2);
    out.X = out.F4;
  } else {
    out.F4 = 2n * (Ab + Bb) * N ** 2n * cipow([Ab, Bb], s - 3)[0];
    out.X = 2n * N * (AA + 2n * Ab * Bb - BB) * reSm2;
  }
  return out;
}

// 第四値閉形式 (第四値法則):
//   s>=8 (Y family):  ep>0: N^2*[Re+Im](z^{s-2}) - N^3*[Im-Re](z^{s-4})
//                     ep<0: [Im-Re](z^{s+2})   - N^3*[Im-Re](z^{s-4})
//     = M * [ g((s+2)φ は ep<0, g((s-2)φ は ep>0) ... 両分支とも max 原子 = g(2φ-e), min 原子 = f((s-4)φ)
//     すなわち Fourth = M * [ g(2φ-e) - f((s-4)φ) ]
//   s=6 (apex family): ep>0: fourth = box_q0 = 2*Im(z^{s+2})  (q0 rank = 4 exactly, 系THIRD sharp)
//                      ep<0: fourth = 2*N^2*Im(z^{s-2}) = 2M sin((s-2)φ)
function fourthCF(A, B, s, k, ep) {
  const N = BigInt(A * A + B * B), Ab = BigInt(A), Bb = BigInt(B);
  if (s === 6) {
    if (ep > 0) return 2n * cipow([Ab, Bb], s + 2)[1];
    return 2n * N ** 2n * cipow([Ab, Bb], s - 2)[1];
  }
  const [reSm2, imSm2] = cipow([Ab, Bb], s - 2);
  const [reSm4, imSm4] = cipow([Ab, Bb], s - 4);
  const t = N ** 3n * (imSm4 - reSm4); // = M * f((s-4)φ)
  if (ep > 0) return N ** 2n * (reSm2 + imSm2) - t;               // = M * g((s-2)φ) - t
  return (cipow([Ab, Bb], s + 2)[1] - cipow([Ab, Bb], s + 2)[0]) - t; // = M * g(2φ-e) - t
}

// canonical 第四値達成集合 (index: apex 0,1; rung r: a=4r-2, b=4r-1, c=4r, d=4r+1)
function fourthSets(k, ep) {
  if (k < 4) throw new Error('k>=4 required');
  if (k === 4) { // s=6 apex family
    return ep > 0
      ? [[0, 2, 4, 15, 17], [1, 3, 5, 14, 16]]
      : [[0, 2, 4, 6, 8], [1, 3, 5, 7, 9]];
  }
  return ep > 0
    ? [[4*(k-3)-2, 4*(k-2)-2, 4*(k-2)-1, 4*(k-1)-2, 4*(k-1)-1]]
    : [[4*(k-3)-2, 4*(k-2)-2, 4*(k-1)-2, 4*(k-1)-1, 4*k-2]];
}
function blockIdx(k) { const o = []; for (let r = k - 3; r <= k; r++) o.push(4*r-2, 4*r-1); return o; }
function mirrorIdx(idx) { return idx.map(i => (i < 2 ? i : i + 2)); } // x-mirror: a<->c, b<->d (+2), apex 不変

// ---------------- enum ----------------
function enumRun(s) {
  const dom = s===6 ? [40,400] : s===8 ? [40,400] : s===10 ? [25,250] : [12,120];
  const Bmax = dom[0], Amax = dom[1];
  const res = { s, spots: 0, epP: 0, epN: 0, fourthLaw: 0, achCountOK: 0, achInBlock: 0, achExact: 0,
    containOK: 0, boxGtFourth: 0, boxEqFourth: 0, rank5: 0, rank4exact: 0, thirdLtFourth: 0,
    secondLaw: 0, thirdLaw: 0 };
  for (let B = 1; B <= Bmax; B++) for (let A = B + 1; A <= Amax; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== s) continue;
    const k = s / 2 + 1;
    const f = forms(A, B, s, k);
    const pts = model_points(k, A, B);
    const n = pts.length;
    const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
    const counts = new Map(), ach4 = [];
    for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
      for (let c = b + 1; c < n - 2; c++) for (let d = c + 1; d < n - 1; d++)
        for (let e2 = d + 1; e2 < n; e2++) {
          let ulo = U[a], uhi = ulo, vlo = V[a], vhi = vlo;
          for (const i of [b, c, d, e2]) {
            if (U[i] < ulo) ulo = U[i]; else if (U[i] > uhi) uhi = U[i];
            if (V[i] < vlo) vlo = V[i]; else if (V[i] > vhi) vhi = V[i];
          }
          const us = uhi - ulo, vs = vhi - vlo, bx = us > vs ? us : vs;
          counts.set(bx, (counts.get(bx) || 0) + 1);
          ach4.push([bx, [a, b, c, d, e2]]);
        }
    const vals = [...counts.keys()].sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
    const D = vals[0], second = vals[1], third = vals[2], fourth = vals[3];
    const cf = fourthCF(A, B, s, k, f.ep);
    res.spots++;
    if (f.ep > 0) res.epP++; else res.epN++;
    if (fourth === cf) res.fourthLaw++;
    const secondExpect = f.F4 < f.minV ? f.F4 : f.minV;
    if (second === secondExpect) res.secondLaw++;
    const thirdExpect = f.ep > 0 ? (f.F4 > f.minV ? f.F4 : f.minV) : (f.F4 < f.X ? f.F4 : f.X);
    if (third === thirdExpect) res.thirdLaw++;
    if (third < fourth) res.thirdLtFourth++;
    const got = ach4.filter(([v]) => v === fourth).map(([, idx]) => idx);
    const expectN = s === 6 ? 2 : 16;
    if (got.length === expectN) res.achCountOK++;
    const sig = ix => ix.slice().sort((x, y) => x - y).join(',');
    if (s >= 8) {
      const bl = blockIdx(k), blm = bl.map(i => i + 2);
      if (got.every(ix => ix.every(i => bl.includes(i) || blm.includes(i)))) res.achInBlock++;
      const canon = fourthSets(k, f.ep)[0];
      const gotSigs = new Set(got.map(sig));
      if (gotSigs.has(sig(canon)) && gotSigs.has(sig(mirrorIdx(canon)))) res.achExact++;
    } else {
      const gotSigs = got.map(sig).sort();
      const expSigs = fourthSets(k, f.ep).map(ix => sig(ix)).sort();
      if (gotSigs.length === expSigs.length && gotSigs.every((x, i) => x === expSigs[i])) { res.achExact++; res.achInBlock++; }
    }
    // block containment
    const bvals = new Set();
    const bl = blockIdx(k);
    for (let m = 0; m < 256; m++) {
      const sel = []; let mm = m;
      for (let i = 0; i < 8; i++) { if (mm & 1) sel.push(bl[i]); mm >>= 1; }
      if (sel.length !== 5) continue;
      bvals.add(box5(pts, sel));
    }
    const bkeys = [...bvals].sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
    let ok = true;
    const nCont = s >= 8 ? 4 : 3;
    for (let i = 0; i < nCont; i++) if (vals[i] !== bkeys[i]) ok = false;
    if (s === 6 && bvals.has(fourth)) ok = false; // s=6: 第四値 (apex) は block 値ではない
    if (ok) res.containOK++;
    const below = vals.filter(v => v < f.box).length;
    if (below >= 4) res.rank5++;
    if (below === 3) res.rank4exact++;
    if (s === 6 && f.ep > 0) { if (fourth === f.box) res.boxEqFourth++; }
    else { if (f.box > fourth) res.boxGtFourth++; }
  }
  res.allOK = res.spots > 0 && res.fourthLaw === res.spots && res.achCountOK === res.spots
    && res.achInBlock === res.spots && res.achExact === res.spots && res.containOK === res.spots
    && res.thirdLtFourth === res.spots && res.secondLaw === res.spots && res.thirdLaw === res.spots
    && res.boxGtFourth + res.boxEqFourth === res.spots
    && (s >= 8 ? res.rank5 === res.spots
               : (res.rank4exact === res.epP && res.rank5 === res.epN && res.boxEqFourth === res.epP));
  return res;
}

// ---------------- sweep ----------------
function sweep() {
  const stats = { n: 0, pin: 0, q0pin: 0, thirdLtFourth: 0, boxGtFourth: 0, boxEqFourth: 0,
    minMargin: null, minMarginSpot: null, byS: {} };
  for (let B = 1; B <= 60; B++) for (let A = B + 1; A <= 1200; A++) {
    if (gcd(A, B) !== 1) continue;
    const s = sOf(A, B);
    if (s < 6 || s > 30 || s % 2 !== 0) continue;
    const k = s / 2 + 1;
    const f = forms(A, B, s, k);
    const pts = model_points(k, A, B);
    const cf = fourthCF(A, B, s, k, f.ep);
    const canon = fourthSets(k, f.ep)[0];
    if (box5(pts, canon) === cf) stats.pin++;
    // s=6 のみ: apex set {apex, a(k-3), c(k-3), b(k), d(k)} が box_q0 を達成 (q0 族の s=6 における index 特定)
    // s>=8 ではこの集合は box_q0 を達成しない (別構造, 本項の対象外)
    if (s === 6) {
      const q0set = [0, 4*(k-3)-2, 4*(k-3), 4*k-1, 4*k+1];
      if (box5(pts, q0set) === f.box) stats.q0pin++;
    }
    const thirdCand = f.ep > 0 ? (f.F4 > f.minV ? f.F4 : f.minV) : (f.F4 < f.X ? f.F4 : f.X);
    if (thirdCand < cf) stats.thirdLtFourth++;
    if (s === 6 && f.ep > 0) { if (f.box === cf) stats.boxEqFourth++; }
    else if (f.box > cf) {
      stats.boxGtFourth++;
      const m = f.box - cf;
      if (stats.minMargin === null || m < stats.minMargin) { stats.minMargin = m; stats.minMarginSpot = [s, A, B]; }
    }
    stats.n++;
    const key = 's' + s;
    stats.byS[key] = stats.byS[key] || { n: 0, epP: 0, epN: 0 };
    stats.byS[key].n++;
    if (f.ep > 0) stats.byS[key].epP++; else stats.byS[key].epN++;
  }
  stats.allOK = stats.n > 0 && stats.pin === stats.n && stats.q0pin === (stats.byS.s6 ? stats.byS.s6.n : 0)
    && stats.thirdLtFourth === stats.n && stats.boxGtFourth + stats.boxEqFourth === stats.n;
  return stats;
}

// ---------------- factor (float 十字: span 恒等式の独立確認) ----------------
function factor() {
  const out = { points: 0, spanOK: 0, uvOK: 0, minMargins: {} };
  const g = x => Math.sin(x) + Math.cos(x), fn = x => Math.sin(x) - Math.cos(x);
  for (let s = 8; s <= 30; s += 2) {
    const key = 's' + s; out.minMargins[key] = {};
    for (let i = 0; i <= 24; i++) {
      for (const branch of [1, -1]) {
        let phi;
        if (branch > 0) phi = Math.PI / (2 * s) + (i / 24) * (Math.PI / (2 * s - 1) - Math.PI / (2 * s));
        else phi = Math.PI / (2 * s + 1) + (i / 24) * (Math.PI / (2 * s) - Math.PI / (2 * s + 1));
        const e = Math.abs(s * phi - Math.PI / 2);
        if (e === 0) continue;
        const ep = s * phi > Math.PI / 2 ? 1 : -1;
        if (ep !== branch) continue;
        const cfF = g(2 * phi - e) - fn((s - 4) * phi); // = g((s∓2)φ) - f((s-4)φ) 統一形
        let vatoms, uatoms;
        if (ep > 0) {
          vatoms = [-fn((s-4)*phi), -fn((s-2)*phi), -g((s-2)*phi), -fn(s*phi), -g(s*phi)];
          uatoms = [-g((s-4)*phi), -g((s-2)*phi), -fn((s-2)*phi), -g(s*phi), -fn(s*phi)];
        } else {
          vatoms = [-fn((s-4)*phi), -fn((s-2)*phi), -fn(s*phi), -g(s*phi), -fn((s+2)*phi)];
          uatoms = [-g((s-4)*phi), -g((s-2)*phi), -g(s*phi), -fn(s*phi), -g((s+2)*phi)];
        }
        const sp = a => Math.max(...a) - Math.min(...a);
        const vsp = sp(vatoms), usp = sp(uatoms);
        out.points++;
        if (Math.abs(Math.max(vsp, usp) - cfF) < 1e-12) out.spanOK++;
        if (vsp >= usp) out.uvOK++;
        // certify 対象の margin (float 事前確認)
        const m1 = g((s-2)*phi) + Math.cos(s*phi) - Math.sin(s*phi);                    // I1: Y-F4 (ep>0)
        const m2 = g((s-2)*phi) - fn((s-4)*phi) + 2*Math.cos((s+2)*phi);                // I2: Y-minV (ep>0)
        const m3 = 2*Math.sin((s+2)*phi) - g((s-2)*phi) + fn((s-4)*phi);                // I3: box_q0-Y (ep>0)
        const m4 = g((s+2)*phi) + g(2*phi) - fn((s+2)*phi) + fn((s-4)*phi);            // I4: box_q0-Y (ep<0)
        const mm = ep > 0 ? Math.min(m1, m2, m3) : m4;
        const bkey = ep > 0 ? 'epP' : 'epN';
        if (out.minMargins[key][bkey] === undefined || mm < out.minMargins[key][bkey]) out.minMargins[key][bkey] = mm;
      }
    }
  }
  // s=6 ep<0 (apex chain)
  out.s6epN = {};
  for (let i = 0; i <= 48; i++) {
    const phi = Math.PI / 13 + (i / 48) * (Math.PI / 12 - Math.PI / 13);
    const e = Math.PI / 2 - 6 * phi;
    if (e <= 0) continue;
    const I6 = Math.sin(4*phi) - 0.5*Math.sin(6*phi) + 0.5*Math.sin(2*phi) - 0.5*Math.cos(6*phi) - 0.5*Math.cos(2*phi);
    const I7 = Math.sin(8*phi) + Math.cos(8*phi) + Math.sin(2*phi) + Math.cos(2*phi) - 2*Math.sin(4*phi);
    const b = 'i' + i;
    out.s6epN[b] = { I6, I7 };
  }
  out.allOK = out.points > 0 && out.spanOK === out.points && out.uvOK === out.points;
  return out;
}

// ---------------- certify (厳密有理数区間認証) ----------------
// 有理数 = [n, d] (BigInt, d > 0, 正規化)
function fgcd(a, b) { a = a < 0n ? -a : a; while (b) { const t = a % b; a = b; b = t; } return a; }
const F = (n, d = 1n) => { if (d < 0n) { n = -n; d = -d; } const c = fgcd(n, d) || 1n; return [n / c, d / c]; };
const fAdd = (a, b) => F(a[0] * b[1] + b[0] * a[1], a[1] * b[1]);
const fSub = (a, b) => F(a[0] * b[1] - b[0] * a[1], a[1] * b[1]);
const fMul = (a, b) => F(a[0] * b[0], a[1] * b[1]);
const fDiv = (a, b) => F(a[0] * b[1], a[1] * b[0]);
const fNeg = a => [-a[0], a[1]];
const fCmp = (a, b) => { const l = a[0] * b[1], r = b[0] * a[1]; return l < r ? -1 : l > r ? 1 : 0; };
const PI_LO = F(333n, 106n), PI_HI = F(355n, 113n);
function fact(n) { let r = 1n; for (let i = 2n; i <= n; i++) r *= i; return r; }
// sin/cos の厳密区間 (x ∈ [x0, x1] ⊆ [0, 9/4], 有理数):
//   S_n(x) = Σ_{j<=n} (∓...) x^j/j! を各単項の区間で評価し、剰余 |R| <= x1^{n+1}/(n+1)! を加える。
//   (Leibniz 型不要: |f - S_n| <= 次項 が n>=2, x <= 9/4 で成立)
const TAYLOR_N = 10n;
function sinInterval(x0, x1) {
  let lo = F(0n), hi = F(0n);
  for (let j = 1n; j <= TAYLOR_N; j += 2n) {
    // 単項 x^j/j! の区間: x ∈ [x0,x1] (x>=0) → [x0^j, x1^j]/j!
    const p0 = F(x0[0] ** j, x0[1] ** j * fact(j));
    const p1 = F(x1[0] ** j, x1[1] ** j * fact(j));
    const sgn = ((j - 1n) / 2n) % 2n === 0n ? 1n : -1n;
    if (sgn > 0n) { hi = fAdd(hi, p1); lo = fAdd(lo, p0); }
    else { lo = fSub(lo, p1); hi = fSub(hi, p0); }
  }
  const R = F(x1[0] ** (TAYLOR_N + 2n), x1[1] ** (TAYLOR_N + 2n) * fact(TAYLOR_N + 2n));
  return [fSub(lo, R), fAdd(hi, R)];
}
function cosInterval(x0, x1) {
  let lo = F(0n), hi = F(0n);
  for (let j = 0n; j <= TAYLOR_N; j += 2n) {
    const p0 = F(x0[0] ** j, x0[1] ** j * fact(j));
    const p1 = F(x1[0] ** j, x1[1] ** j * fact(j));
    const sgn = (j / 2n) % 2n === 0n ? 1n : -1n;
    if (sgn > 0n) { hi = fAdd(hi, p1); lo = fAdd(lo, p0); }
    else { lo = fSub(lo, p1); hi = fSub(hi, p0); }
  }
  const R = F(x1[0] ** (TAYLOR_N + 1n), x1[1] ** (TAYLOR_N + 1n) * fact(TAYLOR_N + 1n));
  return [fSub(lo, R), fAdd(hi, R)];
}
// term = {c: frac, a: BigInt, k: BigInt, sin: bool}: 値 = c * trig(a*φ + k*π/2), trig=sin|cos
// k mod 4 で正確簡約: sin(aφ+kπ/2), cos(aφ+kπ/2) → ±sin(aφ), ±cos(aφ)
function evalTerms(terms, p0, p1) {
  let lo = F(0n), hi = F(0n);
  for (const t of terms) {
    const a = t.a < 0n ? -t.a : t.a, as = t.a < 0n ? -1n : 1n;
    // a*φ の区間 (a >= 0)
    let x0 = F(a * p0[0], p0[1]), x1 = F(a * p1[0], p1[1]);
    if (fCmp(x0, x1) > 0) { const tmp = x0; x0 = x1; x1 = tmp; }
    const km = ((t.k % 4n) + 4n) % 4n;
    let iv;
    if (t.sin) {
      iv = km === 0n ? sinInterval(x0, x1) : km === 1n ? cosInterval(x0, x1)
        : km === 2n ? [fNeg(sinInterval(x0, x1)[1]), fNeg(sinInterval(x0, x1)[0])]
        : [fNeg(cosInterval(x0, x1)[1]), fNeg(cosInterval(x0, x1)[0])];
    } else {
      iv = km === 0n ? cosInterval(x0, x1) : km === 1n ? [fNeg(sinInterval(x0, x1)[1]), fNeg(sinInterval(x0, x1)[0])]
        : km === 2n ? [fNeg(cosInterval(x0, x1)[1]), fNeg(cosInterval(x0, x1)[0])]
        : sinInterval(x0, x1);
    }
    if (as < 0n) iv = [fNeg(iv[1]), fNeg(iv[0])];
    if (fCmp(t.c, [0n, 1n]) >= 0) { lo = fAdd(lo, fMul(t.c, iv[0])); hi = fAdd(hi, fMul(t.c, iv[1])); }
    else { lo = fAdd(lo, fMul(t.c, iv[1])); hi = fAdd(hi, fMul(t.c, iv[0])); }
  }
  return [lo, hi];
}
function certifyPositive(name, terms, wLo, wHi, maxK) {
  let K = 64;
  while (K <= (maxK || 8192)) {
    let ok = true, worst = null;
    const width = fSub(wHi, wLo);
    for (let i = 0; i < K; i++) {
      const p0 = fAdd(wLo, fMul(F(BigInt(i)), fDiv(width, F(BigInt(K)))));
      const p1 = fAdd(wLo, fMul(F(BigInt(i + 1)), fDiv(width, F(BigInt(K)))));
      const [lo] = evalTerms(terms, p0, p1);
      if (worst === null || fCmp(lo, worst) < 0) worst = lo;
      if (fCmp(lo, [0n, 1n]) <= 0) { ok = false; break; }
    }
    if (ok) return { name, ok: true, K, minLo: worst ? [worst[0].toString(), worst[1].toString()] : null };
    K *= 4;
  }
  return { name, ok: false };
}
// trig builder: g(x)=sin+cos, f(x)=sin-cos, x = a*φ + k*π/2
const SIN = (a, k = 0n) => [{ c: F(1n), a, k, sin: true }];
const COS = (a, k = 0n) => [{ c: F(1n), a, k, sin: false }];
const G = (a, k = 0n) => [...SIN(a, k), ...COS(a, k)];
const FN = (a, k = 0n) => [...SIN(a, k), ...COS(a, k).map(t => ({ ...t, c: fNeg(t.c) }))];
const addT = (...ts) => ts.flat();
const mulC = (c, ts) => ts.map(t => ({ ...t, c: fMul(c, t.c) }));

function certify() {
  const results = [];
  for (let s = 8; s <= 30; s += 2) {
    const S = BigInt(s);
    // ep>0 window: φ ∈ [π/(2s), π/(2s-1)] (e = sφ-π/2 >= 0)
    const wP = [fDiv(PI_LO, F(2n * S)), fDiv(PI_HI, F(2n * S - 1n))];
    // v-atoms: C1=f((s-4)φ), C2=f((s-2)φ), C3=g((s-2)φ), C4=f(sφ), C5=g(sφ)
    const C1 = FN(S - 4n), C2 = FN(S - 2n), C3 = G(S - 2n), C4 = FN(S), C5 = G(S);
    for (const [nm, t] of [
      ['vminC1_vs_C2', addT(C2, mulC(F(-1n), C1))],
      ['vminC1_vs_C3', addT(C3, mulC(F(-1n), C1))],
      ['vminC1_vs_C4', addT(C4, mulC(F(-1n), C1))],
      ['vminC1_vs_C5', addT(C5, mulC(F(-1n), C1))],
      ['vmaxC3_vs_C2', addT(C3, mulC(F(-1n), C2))],
      ['vmaxC3_vs_C4', addT(C3, mulC(F(-1n), C4))],
      ['vmaxC3_vs_C5', addT(C3, mulC(F(-1n), C5))],
    ]) results.push(certifyPositive(`s${s}epP_${nm}`, t, wP[0], wP[1]));
    // u-atoms: D1=g((s-4)φ), D2=g((s-2)φ), D3=f((s-2)φ), D4=g(sφ), D5=f(sφ)
    const D1 = G(S - 4n), D2 = G(S - 2n), D3 = FN(S - 2n), D4 = G(S), D5 = FN(S);
    for (const [nm, t] of [
      ['umaxD1_vs_D2', addT(D1, mulC(F(-1n), D2))],
      ['umaxD1_vs_D3', addT(D1, mulC(F(-1n), D3))],
      ['umaxD1_vs_D4', addT(D1, mulC(F(-1n), D4))],
      ['umaxD1_vs_D5', addT(D1, mulC(F(-1n), D5))],
      ['uminD3_vs_D2', addT(D2, mulC(F(-1n), D3))],
      ['uminD3_vs_D4', addT(D4, mulC(F(-1n), D3))],
      ['uminD3_vs_D5', addT(D5, mulC(F(-1n), D3))],
    ]) results.push(certifyPositive(`s${s}epP_${nm}`, t, wP[0], wP[1]));
    // vspan - uspan = [C3-C1] - [D1-D3] > 0
    const vU = addT(C3, mulC(F(-1n), C1), mulC(F(-1n), D1), D3);
    results.push(certifyPositive(`s${s}epP_v_gt_u`, vU, wP[0], wP[1]));
    // I1: Y-F4 = g((s-2)φ) + cos(sφ) - sin(sφ) > 0
    results.push(certifyPositive(`s${s}epP_I1_YgtF4`, addT(G(S - 2n), COS(S), mulC(F(-1n), SIN(S))), wP[0], wP[1]));
    // I2: Y-minV = g((s-2)φ) - f((s-4)φ) + 2cos((s+2)φ) > 0
    results.push(certifyPositive(`s${s}epP_I2_YgtMinV`, addT(G(S - 2n), mulC(F(-1n), FN(S - 4n)), mulC(F(2n), COS(S + 2n))), wP[0], wP[1]));
    // I3: box_q0-Y = 2sin((s+2)φ) - g((s-2)φ) + f((s-4)φ) > 0
    results.push(certifyPositive(`s${s}epP_I3_boxgtY`, addT(mulC(F(2n), SIN(S + 2n)), mulC(F(-1n), G(S - 2n)), FN(S - 4n)), wP[0], wP[1]));

    // ep<0 window: φ ∈ [π/(2s+1), π/(2s)] (e = π/2-sφ >= 0)
    const wN = [fDiv(PI_LO, F(2n * S + 1n)), fDiv(PI_HI, F(2n * S))];
    // v-atoms: A1=f((s-4)φ), A2=f((s-2)φ), A3=f(sφ), A4=g(sφ), A5=f((s+2)φ)
    const A1 = FN(S - 4n), A2 = FN(S - 2n), A3 = FN(S), A4 = G(S), A5 = FN(S + 2n);
    for (const [nm, t] of [
      ['vmaxA5_vs_A2', addT(A5, mulC(F(-1n), A2))],
      ['vmaxA5_vs_A3', addT(A5, mulC(F(-1n), A3))],
      ['vmaxA5_vs_A4', addT(A5, mulC(F(-1n), A4))],
      ['vmaxA5_vs_A1', addT(A5, mulC(F(-1n), A1))],
      ['vminA1_vs_A2', addT(A2, mulC(F(-1n), A1))],
      ['vminA1_vs_A3', addT(A3, mulC(F(-1n), A1))],
      ['vminA1_vs_A4', addT(A4, mulC(F(-1n), A1))],
    ]) results.push(certifyPositive(`s${s}epN_${nm}`, t, wN[0], wN[1]));
    // u-atoms: B1=g((s-4)φ), B2=g((s-2)φ), B3=g(sφ), B4=f(sφ), B5=g((s+2)φ)
    const B1 = G(S - 4n), B2 = G(S - 2n), B3 = G(S), B4 = FN(S), B5 = G(S + 2n);
    for (const [nm, t] of [
      ['umaxB1_vs_B2', addT(B1, mulC(F(-1n), B2))],
      ['umaxB1_vs_B3', addT(B1, mulC(F(-1n), B3))],
      ['umaxB1_vs_B4', addT(B1, mulC(F(-1n), B4))],
      ['umaxB1_vs_B5', addT(B1, mulC(F(-1n), B5))],
      ['uminB5_vs_B2', addT(B2, mulC(F(-1n), B5))],
      ['uminB5_vs_B3', addT(B3, mulC(F(-1n), B5))],
      ['uminB5_vs_B4', addT(B4, mulC(F(-1n), B5))],
    ]) results.push(certifyPositive(`s${s}epN_${nm}`, t, wN[0], wN[1]));
    // vspan - uspan = [A5-A1] - [B1-B5] > 0
    const vU2 = addT(A5, mulC(F(-1n), A1), mulC(F(-1n), B1), B5);
    results.push(certifyPositive(`s${s}epN_v_gt_u`, vU2, wN[0], wN[1]));
    // I4: box_q0-Y = g((s+2)φ) + g(2φ) - f((s+2)φ) + f((s-4)φ) > 0
    results.push(certifyPositive(`s${s}epN_I4_boxgtY`, addT(G(S + 2n), G(2n), mulC(F(-1n), FN(S + 2n)), FN(S - 4n)), wN[0], wN[1]));
  }
  // s=6 ep<0 (apex chain): window [π/13, π/12)
  const w6 = [fDiv(PI_LO, F(13n)), fDiv(PI_HI, F(12n))];
  // I6: apex-X = sin4φ - ½sin6φ + ½sin2φ - ½cos6φ - ½cos2φ > 0
  results.push(certifyPositive('s6epN_I6_apexgtX', addT(SIN(4n), mulC(F(-1n, 2n), SIN(6n)), mulC(F(1n, 2n), SIN(2n)),
    mulC(F(-1n, 2n), COS(6n)), mulC(F(-1n, 2n), COS(2n))), w6[0], w6[1]));
  // I7 support constants (H = ∫0^e [g(2φ-t)+2sin(2φ+t)]dt 論法):
  //  (a) g(3π/26) > 5/4  (2φ-e >= 3π/26 上の g の下界)
  //  (b) cos(π/6)-sin(π/6) > 1/3  (g' = cos-sin > 0 on (0, π/6))
  //  (c) sin(2π/3+π/26) > 0 → 2sin(2φ+t) >= 0 (2φ+t <= 2π/12+π/26 < 0.65 < π)
  const pt = (name, terms, x0, x1) => {
    const iv = evalTerms(terms, x0, x1);
    results.push({ name, ok: fCmp(iv[0], [0n, 1n]) > 0, minLo: [iv[0][0].toString(), iv[0][1].toString()] });
  };
  // 3π/26 ∈ [3*333/106/26, 3*355/113/26]
  pt('s6epN_g3pi26_gt_5q4', G(1n, 0n).map(t => ({ ...t })), fMul(F(3n), fDiv(PI_LO, F(26n))), fMul(F(3n), fDiv(PI_HI, F(26n))));
  // π/6 ∈ [333/636, 355/678]
  pt('s6epN_gprime_pi6', addT(COS(1n, 0n), mulC(F(-1n), SIN(1n, 0n))), fDiv(PI_LO, F(6n)), fDiv(PI_HI, F(6n)));
  // 0.65 rad 上の sin > 0 (2φ+t の上界 0.64438 < 0.65)
  pt('s6epN_sin_0p65_pos', SIN(1n, 0n), F(13n, 20n), F(13n, 20n));
  const allOK = results.every(r => r.ok);
  return { allOK, n: results.length, fails: results.filter(r => !r.ok).map(r => r.name),
    results: results.map(r => ({ name: r.name, ok: r.ok, K: r.K || null, minLo: r.minLo })) };
}

// ---------------- main ----------------
const mode = process.argv[2];
if (mode === 'enum') {
  const out = [];
  for (const s of [6, 8, 10, 12]) out.push(enumRun(s));
  fs.writeFileSync('outputs/fourth-enum.json', JSON.stringify({ generated: 'fourthrank.js enum', byS: out }, null, 1));
  console.log(JSON.stringify(out.map(r => ({ s: r.s, spots: r.spots, epP: r.epP, epN: r.epN, allOK: r.allOK,
    fourthLaw: r.fourthLaw, achCountOK: r.achCountOK, achExact: r.achExact, containOK: r.containOK,
    rank5: r.rank5, rank4exact: r.rank4exact, boxEqFourth: r.boxEqFourth, boxGtFourth: r.boxGtFourth }))));
} else if (mode === 'sweep') {
  const r = sweep();
  fs.writeFileSync('outputs/fourth-sweep.json', JSON.stringify(r, (k, v) => typeof v === 'bigint' ? v.toString() : v, 1));
  console.log(JSON.stringify({ n: r.n, pin: r.pin, q0pin: r.q0pin, thirdLtFourth: r.thirdLtFourth,
    boxGtFourth: r.boxGtFourth, boxEqFourth: r.boxEqFourth, allOK: r.allOK,
    minMargin: r.minMargin ? r.minMargin.toString() : null, minMarginSpot: r.minMarginSpot }));
} else if (mode === 'factor') {
  const r = factor();
  fs.writeFileSync('outputs/fourth-factor.json', JSON.stringify(r, null, 1));
  console.log(JSON.stringify({ points: r.points, spanOK: r.spanOK, uvOK: r.uvOK, allOK: r.allOK }));
} else if (mode === 'certify') {
  const r = certify();
  fs.writeFileSync('outputs/fourth-certify.json', JSON.stringify(r, null, 1));
  console.log(JSON.stringify({ allOK: r.allOK, n: r.n, fails: r.fails }));
} else {
  console.log('modes: enum | sweep | factor | certify');
}
