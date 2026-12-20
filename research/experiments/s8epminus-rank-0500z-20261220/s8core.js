// s8core.js — R16-18-UNIV 証明コア (s=8, ep<0)
// scaled BigInt (2^256) 区間演算 + Maclaurin 厳密区間 + F4 = Q(√2,α,β) 体演算 (strip 用)
const SH = 256n;
const SC = 1n << SH;
const ONE = SC;
function smulLo(a, b) { return (a * b) >> SH; }
function smulHi(a, b) { const p = a * b; return (p % SC === 0n) ? (p >> SH) : ((p >> SH) + 1n); }
function sdivLo(a, b) { return (a << SH) / b; }
function sdivHi(a, b) { const p = (a << SH); const q = p / b; return (p % b === 0n) ? q : q + 1n; }
function sdivSLo(a, b) { return a / b; }
function sdivSHi(a, b) { return (a % b === 0n) ? (a / b) : (a / b + 1n); }
function sabs(a) { return a < 0n ? -a : a; }

// ---------------- Maclaurin 厳密区間 ----------------
const FACT = [1n];
for (let i = 1n; i <= 46n; i++) FACT.push(FACT[Number(i) - 1] * i);
function powEnc(xlo, xhi, k) {
  let lo = ONE, hi = ONE;
  for (let i = 0; i < k; i++) { lo = smulLo(lo, xlo); hi = smulHi(hi, xhi); }
  return { lo, hi };
}
function altSeriesEnc(xlo, xhi, nterms, off) {
  let lo = 0n, hi = 0n;
  for (let k = 0; k < nterms; k++) {
    const p = powEnc(xlo, xhi, 2 * k + off);
    const d = FACT[2 * k + off];
    const tlo = sdivSLo(p.lo, d), thi = sdivSHi(p.hi, d);
    if (k % 2 === 0) { lo += tlo; hi += thi; } else { lo -= thi; hi -= tlo; }
  }
  const rem = sdivSHi(powEnc(xlo, xhi, 2 * nterms + off).hi, FACT[2 * nterms + off]);
  return { lo: lo - rem, hi: hi + rem };
}
function sinEnc(xlo, xhi) { return altSeriesEnc(xlo, xhi, 15, 1); }
function cosEnc(xlo, xhi) { return altSeriesEnc(xlo, xhi, 15, 0); }
function atanEnc(x, nterms) {
  let lo = 0n, hi = 0n;
  for (let k = 0; k < nterms; k++) {
    const p = powEnc(x, x, 2 * k + 1);
    const d = BigInt(2 * k + 1);
    const tlo = sdivSLo(p.lo, d), thi = sdivSHi(p.hi, d);
    if (k % 2 === 0) { lo += tlo; hi += thi; } else { lo -= thi; hi -= tlo; }
  }
  const rem = sdivSHi(powEnc(x, x, 2 * nterms + 1).hi, BigInt(2 * nterms + 1));
  return { lo: lo - rem, hi: hi + rem };
}

// ---------------- F4 = Q(√2, α, β) 厳密演算 ----------------
// 要素: {n: [n0,n1,n2,n3] (BigInt), d: BigInt>0} = (n0 + n1√2 + n2α + n3β)/d
// α = √(2−√2), β = √(2+√2); αβ = √2, √2α = β−α, √2β = α+β, α² = 2−√2, β² = 2+√2
function f4make(n0, n1, n2, n3, d) { return { n: [BigInt(n0), BigInt(n1), BigInt(n2), BigInt(n3)], d: BigInt(d) }; }
const F4ZERO = () => f4make(0, 0, 0, 0, 1);
function f4add(a, b) {
  const d = a.d * b.d;
  return { n: a.n.map((x, i) => x * b.d + b.n[i] * a.d), d };
}
function f4sub(a, b) {
  const d = a.d * b.d;
  return { n: a.n.map((x, i) => x * b.d - b.n[i] * a.d), d };
}
function f4neg(a) { return { n: a.n.map(x => -x), d: a.d }; }
function f4smul(a, k) { return { n: a.n.map(x => x * BigInt(k)), d: a.d }; }
function f4mul(a, b) {
  const x = a.n, y = b.n, d = a.d * b.d;
  return {
    n: [
      x[0] * y[0] + 2n * x[1] * y[1] + 2n * x[2] * y[2] + 2n * x[3] * y[3],
      x[0] * y[1] + x[1] * y[0] + x[2] * (y[3] - y[2]) + x[3] * (y[2] + y[3]),
      x[0] * y[2] + x[1] * (y[3] - y[2]) + x[2] * (y[0] - y[1]) + x[3] * y[1],
      x[0] * y[3] + x[1] * (y[2] + y[3]) + x[2] * y[1] + x[3] * (y[0] + y[1]),
    ], d,
  };
}
function f4conj(a) { return { n: [a.n[0], a.n[1], -a.n[2], -a.n[3]], d: a.d }; }        // α,β → −α,−β
function f4sigma(a) { return { n: [a.n[0], -a.n[1], -a.n[3], a.n[2]], d: a.d }; }        // √2→−√2, α→β, β→−α
function f4sigmatau(a) { return { n: [a.n[0], -a.n[1], a.n[3], -a.n[2]], d: a.d }; }     // √2→−√2, α→−β, β→α
let SQ2 = null, AL = null, BE = null; // scaled 厳密区間
function sqrtScaledLo(v) { let lo = 0n, hi = 2n * SC; while (lo + 1n < hi) { const mid = (lo + hi) / 2n; if (smulLo(mid, mid) <= v) lo = mid; else hi = mid; } return lo; }
function sqrtScaledHi(v) { let lo = 0n, hi = 2n * SC; while (lo + 1n < hi) { const mid = (lo + hi) / 2n; if (smulLo(mid, mid) <= v) lo = mid; else hi = mid; } return hi; }
function initIrrBounds() {
  SQ2 = { lo: sqrtScaledLo(2n * SC), hi: sqrtScaledHi(2n * SC) };
  const aLo = 2n * SC - SQ2.hi, aHi = 2n * SC - SQ2.lo;
  const bLo = 2n * SC + SQ2.lo, bHi = 2n * SC + SQ2.hi;
  AL = { lo: sqrtScaledLo(aLo), hi: sqrtScaledHi(aHi) };
  BE = { lo: sqrtScaledLo(bLo), hi: sqrtScaledHi(bHi) };
}
function f4interval(a) {
  let lo = 0n, hi = 0n;
  const bs = [{ b: { lo: ONE, hi: ONE }, i: 0 }, { b: SQ2, i: 1 }, { b: AL, i: 2 }, { b: BE, i: 3 }];
  for (const { b, i } of bs) {
    const num = a.n[i];
    if (num === 0n) continue;
    let tlo, thi;
    if (num > 0n) { tlo = (b.lo * num) / a.d; thi = (b.hi * num + a.d - 1n) / a.d; }
    else { thi = (b.lo * num) / a.d; tlo = -((b.hi * (-num) + a.d - 1n) / a.d); }
    lo += tlo; hi += thi;
  }
  return { lo, hi };
}
function f4norm(a) { // [num, den]
  const t = f4mul(f4mul(a, f4conj(a)), f4mul(f4sigma(a), f4sigmatau(a)));
  if (t.n[1] !== 0n || t.n[2] !== 0n || t.n[3] !== 0n) throw new Error('norm not rational');
  return [t.n[0], t.d];
}
function f4absUpper(a) { const iv = f4interval(a); return (sabs(iv.lo) > iv.hi ? sabs(iv.lo) : iv.hi); }
function f4sign(a) {
  const iv = f4interval(a);
  if (iv.hi < 0n) return -1;
  if (iv.lo > 0n) return 1;
  const [nn, nd] = f4norm(a);
  if (nn === 0n) return 0;
  const L = sdivLo(sabs(nn) * SC * SC * SC, f4absUpper(f4conj(a)) * f4absUpper(f4sigma(a)) * f4absUpper(f4sigmatau(a)) * nd);
  if (L === 0n) throw new Error('f4sign: lower bound 0');
  if (iv.hi < L) return -1;
  if (iv.lo > -L) return 1;
  throw new Error('f4sign: indeterminate');
}
function f4posLowerScaled(a) {
  const [nn, nd] = f4norm(a);
  if (nn === 0n) return 0n;
  return sdivLo(sabs(nn) * SC * SC * SC, f4absUpper(f4conj(a)) * f4absUpper(f4sigma(a)) * f4absUpper(f4sigmatau(a)) * nd);
}
function f4absUpperScaled(a) { return f4absUpper(a); }
function f4toFloat(a) { const iv = f4interval(a); return (Number(iv.lo) + Number(iv.hi)) / 2 / Number(ONE); }

// ---------------- 原子・値 ----------------
// atom idx: 0:f2 1:g2 2:f4 3:g4 4:f6 5:g6 6:f8 7:g8 8:f10 9:g10 10:const1
const ATOM_A = [2, 2, 4, 4, 6, 6, 8, 8, 10, 10, 0];
// φ0 = π/16 での正確値 (Q(α) ⊂ F4)
const VAL0 = [
  f4make(0, 0, 1, -1, 2),   // f2 = (α−β)/2
  f4make(0, 0, 1, 1, 2),    // g2 = (α+β)/2
  f4make(0, 0, 0, 0, 1),    // f4 = 0
  f4make(0, 1, 0, 0, 1),    // g4 = √2
  f4make(0, 0, -1, 1, 2),   // f6 = (β−α)/2
  f4make(0, 0, 1, 1, 2),    // g6 = (α+β)/2
  f4make(1, 0, 0, 0, 1),    // f8 = 1
  f4make(1, 0, 0, 0, 1),    // g8 = 1
  f4make(0, 0, 1, 1, 2),    // f10 = (α+β)/2
  f4make(0, 0, -1, 1, 2),   // g10 = (β−α)/2
  f4make(1, 0, 0, 0, 1),    // const1
];
// 1 階導関数 (φ0): d f_a/dφ = a·g_a, d g_a/dφ = −a·f_a
const DER0 = [
  f4make(0, 0, 1, 1, 1),    // f2' = α+β
  f4make(0, 0, -1, 1, 1),   // g2' = β−α
  f4make(0, 4, 0, 0, 1),    // f4' = 4√2
  f4make(0, 0, 0, 0, 1),    // g4' = 0
  f4make(0, 0, 3, 3, 1),    // f6' = 3(α+β)
  f4make(0, 0, 3, -3, 1),   // g6' = 3(α−β)
  f4make(8, 0, 0, 0, 1),    // f8' = 8
  f4make(-8, 0, 0, 0, 1),   // g8' = −8
  f4make(0, 0, -5, 5, 1),   // f10' = 5(β−α)
  f4make(0, 0, -5, -5, 1),  // g10' = −5(α+β)
  f4make(0, 0, 0, 0, 1),    // const' = 0
];
// 3 階導関数 (φ0): f''' = −a³ g, g''' = +a³ f
const THR0 = [
  f4make(0, 0, -4, -4, 1),    // f2''' = −4(α+β)
  f4make(0, 0, 4, -4, 1),     // g2''' = 4(α−β)
  f4make(0, -64, 0, 0, 1),    // f4''' = −64√2
  f4make(0, 0, 0, 0, 1),      // g4''' = 0
  f4make(0, 0, -108, -108, 1),// f6''' = −108(α+β)
  f4make(0, 0, -108, 108, 1), // g6''' = 108(β−α)
  f4make(-512, 0, 0, 0, 1),   // f8''' = −512
  f4make(512, 0, 0, 0, 1),    // g8''' = 512
  f4make(0, 0, 500, -500, 1), // f10''' = −500(β−α)
  f4make(0, 0, 500, 500, 1),  // g10''' = 500(α+β)
  f4make(0, 0, 0, 0, 1),
];
const BOUNDS = {
  f10f6: [0, 0, 0, 0, -1, 0, 0, 0, 1, 0, 0],
  minV:  [0, 0, 0, 0, -1, 1, 0, 0, 0, 0, 0],
  X:     [0, 0, -1, 0, 0, 0, 0, 1, 0, 0, 0],
  Y:     [0, 0, -1, 0, 0, 0, 0, 0, 1, 0, 0],
  far:   [0, 0, -1, 0, 0, 1, 0, 0, 0, 0, 0],
  apex2: [0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0],
  sr2:   [0, 0, -1, 1, 0, 0, 0, 0, 0, 0, 0],
  Ef8:   [-1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
  Eg8:   [-1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
  crossG:[0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
  Gg2:   [0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0],
  apexB: [0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0],
  near:  [-1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
  sr1:   [-1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  Gg6:   [-1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
  candA: [0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0],
  crossF:[0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
  boxq0: [0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0],
  D:     [0, 0, 0, 0, 0, 1, 0, 0, 0, -1, 0],
};
const BOUND_LIST = ['f10f6', 'minV', 'X', 'Y', 'far', 'apex2', 'sr2', 'Ef8', 'Eg8', 'crossG', 'Gg2', 'apexB', 'near', 'sr1', 'Gg6', 'candA', 'crossF', 'boxq0'];

function exprF4(c, table) {
  let v = F4ZERO();
  for (let k = 0; k < 11; k++) {
    if (c[k] === 0) continue;
    if (c[k] > 0) { for (let i = 0; i < c[k]; i++) v = f4add(v, table[k]); }
    else { for (let i = 0; i < -c[k]; i++) v = f4sub(v, table[k]); }
  }
  return v;
}
function exprBScaled(c) { let s = 0n; for (let k = 0; k < 10; k++) s += BigInt(Math.abs(c[k])) * BigInt(ATOM_A[k] * ATOM_A[k]); return sdivHi(s * 142n, 100n); }
function exprB3Scaled(c) { let s = 0n; for (let k = 0; k < 10; k++) s += BigInt(Math.abs(c[k])) * BigInt(ATOM_A[k] ** 3); return sdivHi(s * 142n, 100n); }
function exprB4Scaled(c) { let s = 0n; for (let k = 0; k < 10; k++) s += BigInt(Math.abs(c[k])) * BigInt(ATOM_A[k] ** 4); return sdivHi(s * 142n, 100n); }
function derivCoeff(c) { // d/dφ: f_a → a·g_a, g_a → −a·f_a
  const d = new Array(11).fill(0);
  for (let k = 0; k < 10; k += 2) {
    const a = ATOM_A[k];
    d[k + 1] += c[k] * a;   // f_a の寄与 → g_a
    d[k] -= c[k + 1] * a;   // g_a の寄与 → f_a (−a)
  }
  return d;
}

// ---------------- 点・型 ----------------
// 22 点 (model_points(5,A,B) の順序と一致): 0:apex+ 1:apex− 2..5:a,b,c,d(1φ) 6..9:(2φ) 10..13:(4φ) 14..17:(6φ) 18..21:(8φ)
function pointVT(i) {
  if (i === 0) return [20, 21]; // apex+: u=−1·(f10係数)? → 実装: v = 2*atomIdx + (0:−,1:+)
  if (i === 1) return [21, 20];
  const r = Math.floor((i + 2) / 4), t = i - (4 * r - 2);
  const fa = (r - 1) * 2, ga = fa + 1;
  switch (t) {
    case 0: return [2 * ga, 2 * fa];
    case 1: return [2 * fa, 2 * ga];
    case 2: return [2 * fa + 1, 2 * ga + 1];
    case 3: return [2 * ga + 1, 2 * fa + 1];
  }
}
function vtCoeff(v) {
  const c = new Array(11).fill(0);
  c[Math.floor(v / 2)] = (v % 2 === 0) ? -1 : 1;
  return c;
}
function diffCoeff(vi, vj) { const a = vtCoeff(vi), b = vtCoeff(vj); return a.map((x, k) => x - b[k]); }
function setPairCVs(idx) {
  const cvs = [];
  for (let ci = 0; ci < 5; ci++) for (let cj = 0; cj < 5; cj++) {
    if (ci === cj) continue;
    const [ui, vi] = pointVT(idx[ci]), [uj, vj] = pointVT(idx[cj]);
    cvs.push(diffCoeff(ui, uj));
    cvs.push(diffCoeff(vi, vj));
  }
  return cvs;
}
const TYPES = [];
{
  const seen = new Map();
  for (let a = 0; a < 18; a++) for (let b = a + 1; b < 19; b++)
    for (let c = b + 1; c < 20; c++) for (let d = c + 1; d < 21; d++)
      for (let e = d + 1; e < 22; e++) {
        const idx = [a, b, c, d, e];
        const cvs = setPairCVs(idx);
        const key = [...new Set(cvs.map(v => v.join(',')))].sort().join(';');
        if (!seen.has(key)) { seen.set(key, TYPES.length); TYPES.push({ idx, pairCVs: cvs, count: 0 }); }
        TYPES[seen.get(key)].count++;
      }
}
for (const t of TYPES) { t.dcvs = [...new Map(t.pairCVs.map(v => [v.join(','), v])).values()]; }
const NSETS = TYPES.reduce((s, t) => s + t.count, 0);

// FAM (68 spot (B≤25) で core 一致確認済; candA は famcand で core34+extra24 分離)
const FAM_RAW = require('./fam.json');
const FAM = {};
for (const nm of Object.keys(FAM_RAW)) FAM[nm] = FAM_RAW[nm].map(s => s.split(',').map(Number));
const CANDA_EXTRA = ['0,2,6,12,19', '0,2,8,10,21', '0,4,6,12,19', '0,4,8,10,21', '0,6,10,12,19', '0,8,10,12,21',
  '1,3,7,13,18', '1,3,9,11,20', '1,5,7,13,18', '1,5,9,11,20', '1,7,11,13,18', '1,9,11,13,20',
  '2,4,6,12,19', '2,4,8,10,21', '2,6,10,12,19', '2,8,10,12,21', '3,5,7,13,18', '3,5,9,11,20',
  '3,7,11,13,18', '3,9,11,13,20', '4,6,10,12,19', '4,8,10,12,21', '5,7,11,13,18', '5,9,11,13,20'].map(s => s.split(',').map(Number));

// ---------------- 窓・定数 ----------------
let PIe = null, PHI0e = null, Le = null, Wsc = 0n;
function initConstants() {
  initIrrBounds();
  const a12 = atanEnc(ONE / 2n, 160);
  const a13 = atanEnc(ONE / 3n, 110);
  PIe = { lo: (a12.lo + a13.lo) * 4n, hi: (a12.hi + a13.hi) * 4n };
  PHI0e = { lo: sdivSLo(PIe.lo, 16n), hi: sdivSHi(PIe.hi, 16n) };
  Le = { lo: sdivSLo(PIe.lo, 17n), hi: sdivSHi(PIe.hi, 17n) };
  Wsc = PHI0e.lo - Le.hi;
}

// ---------------- interval phase ----------------
const nodeCache = new Map();
function nodeAtoms(lo, hi) {
  const key = lo.toString() + ':' + hi.toString();
  let e = nodeCache.get(key);
  if (e) return e;
  const atoms = [];
  for (let k = 0; k < 10; k += 2) {
    const av = BigInt(ATOM_A[k]);
    const alo = av * lo, ahi = av * hi;
    const s = sinEnc(alo, ahi), c = cosEnc(alo, ahi);
    atoms[k] = { lo: s.lo - c.hi, hi: s.hi - c.lo };
    atoms[k + 1] = { lo: s.lo + c.lo, hi: s.hi + c.hi };
  }
  atoms[10] = { lo: ONE, hi: ONE };
  const bounds = {};
  for (const bn of BOUND_LIST) {
    const c = BOUNDS[bn];
    let blo = 0n, bhi = 0n;
    for (let k = 0; k < 11; k++) {
      if (c[k] === 0) continue;
      if (c[k] > 0) { blo += atoms[k].lo; bhi += atoms[k].hi; }
      else { blo -= atoms[k].hi; bhi -= atoms[k].lo; }
    }
    bounds[bn] = { lo: blo, hi: bhi };
  }
  e = { atoms, bounds };
  nodeCache.set(key, e);
  return e;
}
function cvInterval(cv, atoms) {
  let lo = 0n, hi = 0n;
  for (let k = 0; k < 11; k++) {
    if (cv[k] === 0) continue;
    if (cv[k] > 0) { lo += atoms[k].lo; hi += atoms[k].hi; }
    else { lo -= atoms[k].hi; hi -= atoms[k].lo; }
  }
  return { lo, hi };
}
function nodeCertGE(cv, bn, lo, hi) {
  const bc = BOUNDS[bn];
  let same = true;
  for (let k = 0; k < 11; k++) if (cv[k] !== bc[k]) { same = false; break; }
  if (same) return true;
  const { atoms, bounds } = nodeAtoms(lo, hi);
  const d = cvInterval(cv, atoms);
  return d.lo >= bounds[bn].hi;
}
function nodeCertLE(cv, bn, lo, hi) {
  const bc = BOUNDS[bn];
  let same = true;
  for (let k = 0; k < 11; k++) if (cv[k] !== bc[k]) { same = false; break; }
  if (same) return true;
  const { atoms, bounds } = nodeAtoms(lo, hi);
  const d = cvInterval(cv, atoms);
  return d.hi <= bounds[bn].lo;
}
function exprPosOn(lo, hi, c, depth) {
  const { atoms } = nodeAtoms(lo, hi);
  let dlo = 0n;
  for (let k = 0; k < 11; k++) {
    if (c[k] === 0) continue;
    if (c[k] > 0) dlo += atoms[k].lo; else dlo -= atoms[k].hi;
  }
  if (dlo > 0n) return true;
  if ((depth || 0) >= 46) return false;
  const mid = (lo + hi) / 2n;
  return exprPosOn(lo, mid, c, (depth || 0) + 1) && exprPosOn(mid, hi, c, (depth || 0) + 1);
}
function exprNegOn(lo, hi, c, depth) {
  const { atoms } = nodeAtoms(lo, hi);
  let dhi = 0n;
  for (let k = 0; k < 11; k++) {
    if (c[k] === 0) continue;
    if (c[k] > 0) dhi += atoms[k].hi; else dhi -= atoms[k].lo;
  }
  if (dhi < 0n) return true;
  if ((depth || 0) >= 46) return false;
  const mid = (lo + hi) / 2n;
  return exprNegOn(lo, mid, c, (depth || 0) + 1) && exprNegOn(mid, hi, c, (depth || 0) + 1);
}
function exprSignAtPoint(x, c) { // 点での符号 (0 のとき 0)
  const { atoms } = nodeAtoms(x, x);
  const iv = cvInterval(c, atoms);
  if (iv.hi < 0n) return -1;
  if (iv.lo > 0n) return 1;
  return 0;
}
function exprMagAtPoint(x, c) { // 点での |h| の保証下界 (符号不定なら 0)
  const { atoms } = nodeAtoms(x, x);
  const iv = cvInterval(c, atoms);
  if (iv.lo > 0n) return iv.lo;
  if (iv.hi < 0n) return -iv.hi;
  return 0n;
}

// ---------------- strip (右端 φ0 = π/16, 左からのテイラー; F4 体) ----------------
const stripCache = new Map();
function stripCert(cv, boundName, dir) {
  const key = cv.join(',') + '|' + boundName + '|' + dir;
  let out = stripCache.get(key);
  if (out) return out;
  const bc = BOUNDS[boundName];
  const c = cv.map((x, k) => x - bc[k]);
  if (c.every(x => x === 0)) {
    out = { identity: true, eps0: Wsc, how: 'identity' };
  } else {
    const C0 = exprF4(c, VAL0), C1 = exprF4(c, DER0);
    const B = exprBScaled(c);
    const s0 = f4sign(C0), s1 = f4sign(C1);
    let eps0 = 0n, how = 'none';
    if (dir === 'GE') {
      if (s0 > 0) {
        const r0 = f4posLowerScaled(C0);
        const c1hi = f4absUpperScaled(C1);
        if (2n * c1hi + B === 0n) { eps0 = Wsc; how = 'C0>0,const'; }
        else { eps0 = sdivLo(r0, 2n * c1hi + B); how = 'C0>0'; }
      } else if (s0 === 0 && s1 < 0) {
        if (B === 0n) { eps0 = Wsc; how = 'C0=0,C1<0,lin'; }
        else { eps0 = sdivLo(f4posLowerScaled(f4neg(C1)), B); how = 'C0=0,C1<0'; }
      } else if (s0 === 0 && s1 === 0) {
        const c2v = []; for (let k = 0; k < 11; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
        const C2 = exprF4(c2v, VAL0);
        if (f4sign(C2) > 0) {
          const B3 = exprB3Scaled(c);
          eps0 = sdivLo(f4posLowerScaled(C2) * 3n, 2n * B3);
          how = 'C0=C1=0,C2>0';
        } else if (f4sign(C2) === 0) {
          const C3 = exprF4(c, THR0);
          if (f4sign(C3) < 0) {
            const B4 = exprB4Scaled(c);
            eps0 = sdivLo(f4posLowerScaled(f4neg(C3)) * 4n, B4);
            how = 'C0=C1=C2=0,C3<0';
          }
        }
      }
    } else { // LE
      if (s0 < 0) {
        const r0 = f4posLowerScaled(f4neg(C0));
        const c1hi = f4absUpperScaled(C1);
        if (2n * c1hi + B === 0n) { eps0 = Wsc; how = 'C0<0,const'; }
        else { eps0 = sdivLo(r0, 2n * c1hi + B); how = 'C0<0'; }
      } else if (s0 === 0 && s1 > 0) {
        if (B === 0n) { eps0 = Wsc; how = 'C0=0,C1>0,lin'; }
        else { eps0 = sdivLo(f4posLowerScaled(C1), B); how = 'C0=0,C1>0'; }
      } else if (s0 === 0 && s1 === 0) {
        const c2v = []; for (let k = 0; k < 11; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
        const C2 = exprF4(c2v, VAL0);
        if (f4sign(C2) < 0) {
          const B3 = exprB3Scaled(c);
          eps0 = sdivLo(f4posLowerScaled(f4neg(C2)) * 3n, 2n * B3);
          how = 'C0=C1=0,C2<0';
        } else if (f4sign(C2) === 0) {
          const C3 = exprF4(c, THR0);
          if (f4sign(C3) > 0) {
            const B4 = exprB4Scaled(c);
            eps0 = sdivLo(f4posLowerScaled(C3) * 4n, B4);
            how = 'C0=C1=C2=0,C3>0';
          }
        }
      }
    }
    if (eps0 > Wsc) eps0 = Wsc;
    out = { identity: false, eps0, how };
  }
  stripCache.set(key, out);
  return out;
}
// 値不等式用: expr c > 0 (or < 0) on (φ0−ε0, φ0) の ε0
function stripSignEps0(c, want) { // want: 'POS' | 'NEG'
  const C0 = exprF4(c, VAL0), C1 = exprF4(c, DER0);
  const B = exprBScaled(c);
  const s0 = f4sign(C0), s1 = f4sign(C1);
  let eps0 = 0n, how = 'none';
  const posCase = (s0, s1) => {
    if (s0 > 0) {
      const r0 = f4posLowerScaled(C0);
      const c1hi = f4absUpperScaled(C1);
      if (2n * c1hi + B === 0n) return { eps0: Wsc, how: 'C0>0,const' };
      return { eps0: sdivLo(r0, 2n * c1hi + B), how: 'C0>0' };
    }
    if (s0 === 0 && s1 < 0) {
      if (B === 0n) return { eps0: Wsc, how: 'C0=0,C1<0,lin' };
      return { eps0: sdivLo(f4posLowerScaled(f4neg(C1)), B), how: 'C0=0,C1<0' };
    }
    if (s0 === 0 && s1 === 0) {
      const c2v = []; for (let k = 0; k < 11; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
      const C2 = exprF4(c2v, VAL0);
      if (f4sign(C2) > 0) {
        const B3 = exprB3Scaled(c);
        return { eps0: sdivLo(f4posLowerScaled(C2) * 3n, 2n * B3), how: 'C0=C1=0,C2>0' };
      }
      if (f4sign(C2) === 0) {
        const C3 = exprF4(c, THR0);
        if (f4sign(C3) < 0) {
          const B4 = exprB4Scaled(c);
          return { eps0: sdivLo(f4posLowerScaled(f4neg(C3)) * 4n, B4), how: 'C0=C1=C2=0,C3<0' };
        }
      }
    }
    return { eps0: 0n, how: 'none' };
  };
  if (want === 'POS') { const r = posCase(s0, s1); eps0 = r.eps0; how = r.how; }
  else {
    const r = posCase(-s0, -s1); // 対称
    // NEG ケースは自前実装 (C0<0 / C1>0 / C2<0 / C3>0)
    if (s0 < 0) {
      const r0 = f4posLowerScaled(f4neg(C0));
      const c1hi = f4absUpperScaled(C1);
      if (2n * c1hi + B === 0n) { eps0 = Wsc; how = 'C0<0,const'; }
      else { eps0 = sdivLo(r0, 2n * c1hi + B); how = 'C0<0'; }
    } else if (s0 === 0 && s1 > 0) {
      if (B === 0n) { eps0 = Wsc; how = 'C0=0,C1>0,lin'; }
      else { eps0 = sdivLo(f4posLowerScaled(C1), B); how = 'C0=0,C1>0'; }
    } else if (s0 === 0 && s1 === 0) {
      const c2v = []; for (let k = 0; k < 11; k++) c2v.push(-c[k] * ATOM_A[k] * ATOM_A[k]);
      const C2 = exprF4(c2v, VAL0);
      if (f4sign(C2) < 0) {
        const B3 = exprB3Scaled(c);
        eps0 = sdivLo(f4posLowerScaled(f4neg(C2)) * 3n, 2n * B3);
        how = 'C0=C1=0,C2<0';
      } else if (f4sign(C2) === 0) {
        const C3 = exprF4(c, THR0);
        if (f4sign(C3) > 0) {
          const B4 = exprB4Scaled(c);
          eps0 = sdivLo(f4posLowerScaled(C3) * 4n, B4);
          how = 'C0=C1=C2=0,C3>0';
        }
      }
    }
  }
  if (eps0 > Wsc) eps0 = Wsc;
  return { eps0, how };
}

module.exports = {
  SH, SC, ONE, smulLo, smulHi, sdivLo, sdivHi, sdivSLo, sdivSHi, sabs,
  FACT, sinEnc, cosEnc, atanEnc,
  f4make, F4ZERO, f4add, f4sub, f4neg, f4smul, f4mul, f4conj, f4sigma, f4sigmatau,
  f4interval, f4norm, f4sign, f4posLowerScaled, f4absUpperScaled, f4toFloat, initIrrBounds,
  ATOM_A, VAL0, DER0, THR0, BOUNDS, BOUND_LIST, exprF4, exprBScaled, exprB3Scaled, exprB4Scaled, derivCoeff,
  pointVT, vtCoeff, diffCoeff, setPairCVs, TYPES, NSETS, FAM, FAM_RAW, CANDA_EXTRA,
  initConstants, getPI: () => PIe, getPHI0: () => PHI0e, getL: () => Le, getWsc: () => Wsc,
  nodeAtoms, cvInterval, nodeCertGE, nodeCertLE, exprPosOn, exprNegOn, exprSignAtPoint, exprMagAtPoint,
  stripCert, stripSignEps0,
};
