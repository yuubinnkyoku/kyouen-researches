// w60: E3 external triples — complete G0-orbit classification verifier (K1533, successor of w59/K1532).
// Setting identical to w57/w58/w59: V=F_q^4, B alternating, p0=e3, H=p0^perp, G0=Sp(4,q)_{p0}, |G0|=q^4(q^2-1).
// Usage: node w60.js <q>
//   (1) param-space class census per family (L3/M/C/P/V) via the 6 relabeling maps + closed forms;
//   (2) labeling-independence spot checks over random triples;
//   (3) full BFS orbit decomposition over unordered external triples:
//       orbit count/size/stabilizer predictions, class<->orbit bijection, per-family triple counts.
// Key correctness points (w60):
//   - transported-frame c-values are B-VALUES B(x~i,x~j), not differences of p0-coordinates;
//   - the M-family shape carries position (M2/M3), otherwise the S-orbit invariant is incomplete;
//   - P-family Burnside: fixes only from (12)/(13)/(23), each q-1; (123)/(132) fix nothing;
//   - generator vectors must span F_q over the prime field (0/1-only vectors give |G0(F_p)|-subgroups).
'use strict';
const fs = require('fs');
const path = require('path');
const q = parseInt(process.argv[2], 10);
let P, DEG, modpoly;
function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1 };
  if (q === 3) return { P: 3, DEG: 1 };
  if (q === 5) return { P: 5, DEG: 1 };
  if (q === 7) return { P: 7, DEG: 1 };
  if (q === 11) return { P: 11, DEG: 1 };
  if (q === 13) return { P: 13, DEG: 1 };
  if (q === 4) return { P: 2, DEG: 2, modpoly: [1, 1, 1] };
  if (q === 8) return { P: 2, DEG: 3, modpoly: [1, 1, 0, 1] };
  if (q === 9) return { P: 3, DEG: 2, modpoly: [1, 0, 1] };
  if (q === 16) return { P: 2, DEG: 4, modpoly: [1, 1, 0, 0, 1] };
  if (q === 25) return { P: 5, DEG: 2, modpoly: [2, 0, 1] };
  if (q === 27) return { P: 3, DEG: 3, modpoly: [1, 2, 0, 1] };
  throw new Error('unsupported q ' + q);
}
({ P, DEG, modpoly } = fieldSpec(q));
const digits = (x) => { const d = []; for (let i = 0; i < DEG; i++) { d.push(x % P); x = Math.floor(x / P); } return d; };
const fromDigits = (d) => { let v = 0; for (let i = DEG - 1; i >= 0; i--) v = v * P + d[i]; return v; };
const addT = [], subT = [], mulT = [], negT = new Array(q).fill(0), invT = new Array(q).fill(0);
for (let a = 0; a < q; a++) { addT.push(new Array(q).fill(0)); subT.push(new Array(q).fill(0)); mulT.push(new Array(q).fill(0)); }
{
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
    const da = digits(a), db = digits(b);
    addT[a][b] = fromDigits(da.map((x, i) => (x + db[i]) % P));
    subT[a][b] = fromDigits(da.map((x, i) => (x - db[i] + P) % P));
  }
  for (let a = 0; a < q; a++) negT[a] = subT[0][a];
  if (DEG === 1) {
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = (a * b) % q;
  } else {
    const pmul = (a, b) => {
      const da = digits(a), db = digits(b);
      const r = new Array(2 * DEG).fill(0);
      for (let i = 0; i < DEG; i++) for (let j = 0; j < DEG; j++) r[i + j] = (r[i + j] + da[i] * db[j]) % P;
      for (let i = r.length - 1; i >= DEG; i--) {
        const c = r[i]; if (c === 0) continue;
        for (let j = 0; j <= DEG; j++) r[i - DEG + j] = (r[i - DEG + j] - c * modpoly[j] + c * P * P) % P;
      }
      return fromDigits(r.slice(0, DEG));
    };
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = pmul(a, b);
  }
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) invT[a] = b; }
  for (let a = 1; a < q; a++) if (invT[a] === 0) throw new Error('no inverse ' + a);
  if (mulT[1][1] !== 1 || addT[0][1] !== 1) throw new Error('field identity broken');
}
const add = (a, b) => addT[a][b];
const sub = (a, b) => subT[a][b];
const mul = (a, b) => mulT[a][b];
const div = (a, b) => mulT[a][invT[b]];
const neg = (a) => negT[a];
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const vsub = (u, w) => [sub(u[0], w[0]), sub(u[1], w[1]), sub(u[2], w[2]), sub(u[3], w[3])];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));
const veq = (u, w) => u[0] === w[0] && u[1] === w[1] && u[2] === w[2] && u[3] === w[3];
const p0v = [0, 0, 0, 1];

// ---------- projective points ----------
function buildPoints() {
  const reps = [];
  const rec = (pos, v) => {
    if (pos === 4) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) reps.push(v.slice()); return; }
    for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); }
  };
  rec(0, [0, 0, 0, 0]);
  const NP = reps.length;
  if (NP !== q * q * q + q * q + q + 1) throw new Error('NP mismatch');
  const ridx = new Map();
  for (let i = 0; i < NP; i++) ridx.set(reps[i].join(','), i);
  const canonIdx = (vin) => {
    const v = [vin[0], vin[1], vin[2], vin[3]];
    let k = 0; while (v[k] === 0) k++;
    if (v[k] !== 1) { const iv = invT[v[k]]; for (let i = 0; i < 4; i++) v[i] = mulT[v[i]][iv]; }
    return ridx.get(v.join(','));
  };
  return { reps, NP, canonIdx };
}
function transvectionPerm(u, reps, NP, canonIdx) {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    const p = reps[i], b = Bfv(p, u);
    perm[i] = b === 0 ? i : canonIdx(vadd(p, [mul(b, u[0]), mul(b, u[1]), mul(b, u[2]), mul(b, u[3])]));
  }
  return perm;
}
// G0 generators: transvections tau_u for all projective u in H (B(p0,u)=0).
function g0Gens(reps, NP, canonIdx) {
  const gens = [];
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) gens.push(transvectionPerm(reps[i], reps, NP, canonIdx));
  return gens;
}

// ---------- Schreier-Sims order (deterministic, from w58) ----------
function schreierSimsOrder(gens, n) {
  const levels = [];
  const identity = new Int32Array(n); for (let x = 0; x < n; x++) identity[x] = x;
  const permComp = (f, g) => { const r = new Int32Array(n); for (let x = 0; x < n; x++) r[x] = f[g[x]]; return r; };
  const permInv = (f) => { const r = new Int32Array(n); for (let x = 0; x < n; x++) r[f[x]] = x; return r; };
  const permEq = (f, g) => { for (let x = 0; x < n; x++) if (f[x] !== g[x]) return false; return true; };
  function buildLevel(gs) {
    let base = -1;
    outer: for (let x = 0; x < n; x++) { for (const g of gs) if (g[x] !== x) { base = x; break outer; } }
    if (base < 0) return { base: -1, gens: gs, orbit: null, trans: null };
    const orbit = new Map(); const trans = new Map();
    orbit.set(base, true); trans.set(base, identity);
    const queue = [base];
    while (queue.length) {
      const x = queue.shift();
      for (const g of gs) {
        const y = g[x];
        if (!orbit.has(y)) { orbit.set(y, true); trans.set(y, permComp(g, trans.get(x))); queue.push(y); }
      }
    }
    return { base, gens: gs, orbit, trans };
  }
  levels.push(buildLevel(gens.slice()));
  const queue = [];
  function pushSchreiers(i) {
    const L = levels[i];
    if (!L || L.base < 0) return;
    for (const [x] of L.orbit) {
      for (const g of L.gens) {
        const y = g[x];
        const ux = L.trans.get(x), uy = L.trans.get(y);
        queue.push([i + 1, permComp(permInv(uy), permComp(g, ux))]);
      }
    }
  }
  pushSchreiers(0);
  let ops = 0;
  while (queue.length) {
    const [startLevel, h] = queue.shift();
    if (++ops > 50000000) throw new Error('ss ops guard');
    let cur = h, failLevel = -1;
    for (let l = startLevel; l < levels.length; l++) {
      const L = levels[l];
      if (!L || L.base < 0) break;
      const y = cur[L.base];
      if (!L.orbit.has(y)) { failLevel = l; break; }
      cur = permComp(permInv(L.trans.get(y)), cur);
    }
    if (failLevel < 0 && permEq(cur, identity)) continue;
    const lv = failLevel < 0 ? levels.length : failLevel;
    while (levels.length < lv) levels.push(null);
    const oldGens = (levels[lv] && levels[lv].gens) ? levels[lv].gens.slice() : [];
    levels[lv] = buildLevel(oldGens.concat([cur]));
    levels.length = lv + 1;
    for (let qi = queue.length - 1; qi >= 0; qi--) if (queue[qi][0] > lv + 1) queue.splice(qi, 1);
    pushSchreiers(lv);
  }
  let order = 1n;
  for (const L of levels) { if (!L || L.base < 0) continue; order = order * BigInt(L.orbit.size); }
  return { order };
}

// ---------- shared setup ----------
const { reps, NP, canonIdx } = buildPoints();
const gens = g0Gens(reps, NP, canonIdx);
const G0ORDER = schreierSimsOrder(gens, NP).order;
const EXPECT = BigInt(q) ** 4n * (BigInt(q) ** 2n - 1n);
if (G0ORDER !== EXPECT) throw new Error('|G0| mismatch ' + G0ORDER);
// ---------- external lifts (normalized: x1 = 1, B(p0,x~) = -1) ----------
const extIdx = [];
const g2ext = new Int32Array(NP).fill(-1);
const extLift = [];
for (let i = 0; i < NP; i++) if (reps[i][1] !== 0) { g2ext[i] = extIdx.length; extIdx.push(i); extLift.push(null); }
for (let X = 0; X < extIdx.length; X++) {
  const r = reps[extIdx[X]];
  const iv = invT[r[1]];
  extLift[X] = [mul(r[0], iv), 1, mul(r[2], iv), mul(r[3], iv)];
}
const NX = extIdx.length;
if (NX !== q * q * q) throw new Error('NX mismatch');
const p0i = (() => { for (let i = 0; i < NP; i++) if (veq(reps[i], p0v)) return i; throw new Error('p0'); })();

// minimal generator subset: H-transvections whose vectors span F_q over the prime field.
// (0/1-only vectors generate just the prime-field subgroup inside G0 for extension fields:
//  the old 5-candidate set has order 48 = |G0(F_2)| inside G0(F_8), which caused the
//  minGens=27/66 blowups at q=8/9.)
let minGens = null;
{
  const cand = [];
  const genByPt = new Map();
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) genByPt.set(i, gens[genByPt.size]);
  const want = (v) => { const gi = (() => { for (let i = 0; i < NP; i++) if (veq(reps[i], v)) return i; return -1; })(); if (gi < 0 || !genByPt.has(gi)) throw new Error('gen vec ' + v); cand.push(genByPt.get(gi)); };
  want([1, 0, 0, 0]);      // e0
  want([0, 0, 1, 0]);      // e2
  want([0, 0, 0, 1]);      // p0
  for (let j = 0; j < DEG; j++) {
    const lam = Math.pow(P, j);
    want([1, 0, 0, invT[lam]]);        // projective class of p0 + lam*e0
    if (lam !== 1) want([1, 0, lam, 0]); // e0 + lam*e2
  }
  if (schreierSimsOrder(cand, NP).order === EXPECT) { minGens = cand; }
  else {
    const cur = [gens[0]];
    for (const g of gens) {
      if (schreierSimsOrder(cur, NP).order === EXPECT) break;
      cur.push(g);
    }
    if (schreierSimsOrder(cur, NP).order !== EXPECT) throw new Error('min gens fail');
    minGens = cur;
  }
}
// ext-local perms for minGens
const ePermArr = minGens.map((g) => { const r = new Int32Array(NX); for (let X = 0; X < NX; X++) r[X] = g2ext[g[extIdx[X]]]; return r; });

// ---------- structural helpers ----------
function matRank(vs) {
  const m = vs.map((v) => v.slice());
  const n = m.length;
  let rank = 0;
  for (let col = 0; col < 4 && rank < n; col++) {
    let piv = -1;
    for (let r = rank; r < n; r++) if (m[r][col] !== 0) { piv = r; break; }
    if (piv < 0) continue;
    const t = m[rank]; m[rank] = m[piv]; m[piv] = t;
    const iv = invT[m[rank][col]];
    m[rank] = m[rank].map((x) => mul(x, iv));
    for (let r = 0; r < n; r++) if (r !== rank && m[r][col] !== 0) {
      const f = m[r][col];
      m[r] = m[r].map((x, j) => sub(x, mul(f, m[rank][j])));
    }
    rank++;
  }
  return rank;
}
function pairOnP0Line(i, j) {
  const u = extLift[i], v = extLift[j];
  return u[0] === v[0] && u[2] === v[2];
}
function familyOf(t) {
  const [a, b, c] = t;
  const L01 = pairOnP0Line(a, b), L02 = pairOnP0Line(a, c), L12 = pairOnP0Line(b, c);
  const nL = (L01 ? 1 : 0) + (L02 ? 1 : 0) + (L12 ? 1 : 0);
  if (nL === 3) return 'L3';
  if (nL === 1) return 'M';
  if (nL > 1) throw new Error('nL=2 impossible');
  const dim = matRank([extLift[a], extLift[b], extLift[c]]);
  if (dim === 2) return 'C';
  const dimP = matRank([extLift[a], extLift[b], extLift[c], p0v]);
  return dimP === dim ? 'P' : 'V';
}
// labeled-config invariants for labeling (xi transported first, then xj, xk):
//   c2 = B(x~i,x~j), c3 = B(x~i,x~k), b3 = B(x~j,x~k) — G0-invariant b-values,
//   w2, w3 = W'-parts of x~j - x~i, x~k - x~i (defined up to the SL(2,q) freedom of the transport).
// Correctness note (w60 fix): the transported-frame c-values are B-VALUES, not differences of
// p0-coordinates (the transport is linear, not a translation).
function relCfg(xi, xj, xk) {
  const u = extLift[xi], v = extLift[xj], w = extLift[xk];
  return {
    w2: [sub(v[0], u[0]), sub(v[2], u[2])],
    w3: [sub(w[0], u[0]), sub(w[2], u[2])],
    c2: Bfv(u, v), c3: Bfv(u, w), b3: Bfv(v, w),
  };
}
const S3 = [[0, 1, 2], [1, 0, 2], [0, 2, 1], [2, 1, 0], [1, 2, 0], [2, 0, 1]];
function relabelCfg(cfg, s) {
  const W = [[0, 0], cfg.w2, cfg.w3];
  const Bv = [[0, cfg.c2, cfg.c3], [neg(cfg.c2), 0, cfg.b3], [neg(cfg.c3), neg(cfg.b3), 0]];
  return {
    w2: [sub(W[s[1]][0], W[s[0]][0]), sub(W[s[1]][1], W[s[0]][1])],
    w3: [sub(W[s[2]][0], W[s[0]][0]), sub(W[s[2]][1], W[s[0]][1])],
    c2: Bv[s[0]][s[1]], c3: Bv[s[0]][s[2]], b3: Bv[s[1]][s[2]],
  };
}
const isZeroW = (w) => w[0] === 0 && w[1] === 0;
function detW(u, v) { return sub(mul(u[0], v[1]), mul(u[1], v[0])); }
// shape of a labeled config: {shape, param}
// L3: [c2,c3]; M2/M3: [c_on,c_off] (shape records WHICH of the 2nd/3rd points is on the
//   p0-line — required for a complete S-orbit invariant); C: [c2,a]; P: [c2,c3,a]
//   (a=1 => M-family out-of-form labeling); V: [b1,b2,b3].
function shapeOf(cfg) {
  const z2 = isZeroW(cfg.w2), z3 = isZeroW(cfg.w3);
  if (z2 && z3) return { shape: 'L3', param: [cfg.c2, cfg.c3] };
  if (z2) return { shape: 'M2', param: [cfg.c2, cfg.c3] };
  if (z3) return { shape: 'M3', param: [cfg.c3, cfg.c2] };
  const d = detW(cfg.w2, cfg.w3);
  if (d === 0) {
    let a;
    if (cfg.w2[0] !== 0) a = div(cfg.w3[0], cfg.w2[0]);
    else a = div(cfg.w3[1], cfg.w2[1]);
    if (a === 1) return { shape: 'P', param: [cfg.c2, cfg.c3, 1] }; // M-family seen from the off point
    if (mul(a, cfg.c2) === cfg.c3) return { shape: 'C', param: [cfg.c2, a] };
    return { shape: 'P', param: [cfg.c2, cfg.c3, a] };
  }
  return { shape: 'V', param: [cfg.c2, cfg.c3, cfg.b3] };
}
function cmpParam(a, b) {
  if (a.length !== b.length) throw new Error('param len');
  for (let i = 0; i < a.length; i++) { if (a[i] < b[i]) return -1; if (a[i] > b[i]) return 1; }
  return 0;
}
function cmpCls(a, b) {
  if (a.shape !== b.shape) return a.shape < b.shape ? -1 : 1;
  return cmpParam(a.param, b.param);
}
const clsKey = (c) => c.shape + '|' + c.param.join(',');
function famShapes(family) { return family === 'M' ? ['M2', 'M3'] : [family]; }
// class + s from a labeled cfg of a known family:
// class = lexicographic min in-form (shape,param) over the 6 relabelings (labeling-independent);
// s = #{sigma : sigma·cfg ~ cfg} = #{sigma : same shape as the reference AND equal param}.
function classOfCfg(cfg, family) {
  const ref = shapeOf(cfg);
  const famSh = famShapes(family);
  let cls = null, s = 0;
  for (const sg of S3) {
    const im = shapeOf(relabelCfg(cfg, sg));
    if (famSh.indexOf(im.shape) >= 0 && (cls === null || cmpCls(im, cls) < 0)) cls = im;
    if (im.shape === ref.shape && cmpParam(im.param, ref.param) === 0) s++;
  }
  if (cls === null) throw new Error('no in-form relabeling, family ' + family);
  if (s === 0) throw new Error('s=0');
  return { family, class: cls, s };
}
function classData(x1, x2, x3) {
  const family = familyOf([x1, x2, x3]);
  const cfg = relCfg(x1, x2, x3);
  const ref = shapeOf(cfg);
  if (family === 'M') {
    const ok = ref.shape === 'M2' || ref.shape === 'M3' || (ref.shape === 'P' && ref.param[2] === 1);
    if (!ok) throw new Error('M-family ref shape ' + ref.shape);
  } else if (ref.shape !== family) throw new Error('family/shape mismatch ' + family + '/' + ref.shape);
  return classOfCfg(cfg, family);
}
// stabilizer-labeled order m_F (pointwise stabilizer of an in-form labeled config, inside S = SL(2,q)):
// L3: all of S; M/C/P: stab of a vector in SL(2,q); V: trivial (w-basis pinned).
function mOf(f) { return f === 'L3' ? q * (q * q - 1) : (f === 'V' ? 1 : q); }

// ---------- closed forms ----------
function n3Count() { let n = 0; for (let a = 1; a < q; a++) if (add(sub(mul(a, a), a), 1) === 0) n++; return n; }
function burnsideForms() {
  const odd = q % 2 === 1, char3 = q % 3 === 0, n3 = n3Count();
  const f = {};
  f.L3 = char3 ? q * (q - 1) / 6 : (q - 1) * (q - 2) / 6;
  f.M = q * (q - 1) / 2;
  if (char3) f.C = (q * q + 3) / 6;
  else if (odd) f.C = (q * (q - 2) + 3 + 2 * n3) / 6;
  else f.C = (q * (q - 2) + 2 * n3) / 6;
  // P: fixes only from (12)/(13)/(23), each q-1 (the constraint c3 != a*c2 removes one);
  // (123)/(132) fix nothing (a^2-a+1 roots force c2=c3=0, violating c3 != a*c2).
  if (odd) f.P = (q - 1) * (q * (q - 2) + 3) / 6;
  else f.P = q * (q - 1) * (q - 2) / 6;
  if (char3) f.V = q * q * (q - 1) / 6;
  else if (odd) f.V = (q - 1) * (q * q + 2) / 6;
  else f.V = (q - 1) * (q + 1) * (q + 2) / 6;
  return f;
}
function famCounts() {
  const C2 = (n) => n * (n - 1) / 2, C3 = (n) => n * (n - 1) * (n - 2) / 6;
  return {
    L3: q * q * C3(q),
    M: q * q * C2(q) * (q * q * q - q),
    C: q * q * q * (q + 1) * C3(q),
    P: q * q * q * q * (q * q - 1) * (q - 1) * (q - 2) / 6,
    V: q * q * q * q * q * q * (q * q - 1) * (q - 1) / 6,
  };
}

// ---------- main ----------
function main() {
  const t0 = Date.now();
  const OUT = [];
  const say = (s) => { OUT.push(s); console.log(s); };
  say('w60 E3 q=' + q + ' NX=' + NX + ' |G0|=' + G0ORDER + ' minGens=' + minGens.length);
  // (1) param-space class census
  const classInfo = { L3: new Map(), M: new Map(), C: new Map(), P: new Map(), V: new Map() };
  function addSynth(family, cfg) {
    const cd = classOfCfg(cfg, family);
    const key = clsKey(cd.class);
    const prev = classInfo[family].get(key);
    if (!prev) classInfo[family].set(key, { s: cd.s });
    else if (prev.s !== cd.s) throw new Error('s inconsistent for class ' + family + '|' + key);
  }
  for (let c2 = 1; c2 < q; c2++) for (let c3 = 1; c3 < q; c3++) if (c2 !== c3)
    addSynth('L3', { w2: [0, 0], w3: [0, 0], c2, c3, b3: sub(c3, c2) });
  for (let co = 1; co < q; co++) for (let cf = 0; cf < q; cf++)
    addSynth('M', { w2: [0, 0], w3: [1, 0], c2: co, c3: cf, b3: sub(cf, co) });
  for (let c2 = 0; c2 < q; c2++) for (let a = 1; a < q; a++) if (a !== 1)
    addSynth('C', { w2: [1, 0], w3: [a, 0], c2, c3: mul(a, c2), b3: sub(mul(a, c2), c2) });
  for (let c2 = 0; c2 < q; c2++) for (let a = 2; a < q; a++) for (let c3 = 0; c3 < q; c3++)
    if (c3 !== mul(a, c2))
      addSynth('P', { w2: [1, 0], w3: [a, 0], c2, c3, b3: sub(c3, c2) });
  for (let b1 = 0; b1 < q; b1++) for (let b2 = 0; b2 < q; b2++) for (let b3 = 0; b3 < q; b3++)
    if (add(b1, sub(b3, b2)) !== 0)
      addSynth('V', { w2: [1, 0], w3: [0, 1], c2: b1, c3: b2, b3 });
  const classCounts = {}; for (const f of Object.keys(classInfo)) classCounts[f] = classInfo[f].size;
  const bf = burnsideForms();
  let burnOK = true;
  for (const f of Object.keys(bf)) {
    const ok = classCounts[f] === bf[f];
    if (!ok) burnOK = false;
    say('family ' + f + ': classes=' + classCounts[f] + ' closed-form=' + bf[f] + (ok ? ' OK' : ' MISMATCH'));
  }
  say('n3(x^2-x+1 roots in F_q*)=' + n3Count());
  // (1b) labeling-independence spot check
  {
    let lerr = 0;
    const NR = Math.min(500, (NX * (NX - 1) * (NX - 2)) / 6);
    for (let t = 0; t < NR; t++) {
      const X1 = (t * 7919) % NX, X2 = (t * 104729 + 3) % NX, X3 = (t * 15485863 + 7) % NX;
      if (X1 === X2 || X2 === X3 || X1 === X3) continue;
      const base = classData(X1, X2, X3);
      for (const sg of S3) {
        const pts = [X1, X2, X3];
        const cd = classData(pts[sg[0]], pts[sg[1]], pts[sg[2]]);
        if (clsKey(cd.class) !== clsKey(base.class) || cd.s !== base.s || cd.family !== base.family) {
          lerr++;
          say('LABEL-INDEPENDENCE FAIL ' + [X1, X2, X3] + ' sg=' + sg + ' base=' + clsKey(base.class) + '/' + base.s + ' got=' + clsKey(cd.class) + '/' + cd.s);
        }
      }
    }
    say('labeling-independence spot checks done, failures=' + lerr);
    if (lerr) burnOK = false;
  }
  // (2) BFS orbit decomposition over unordered triples (combination rank, (a,b,c) kept on the stack)
  const N3 = NX * (NX - 1) * (NX - 2) / 6;
  const C3t = new Float64Array(NX + 1), C2t = new Float64Array(NX + 1);
  for (let n = 0; n <= NX; n++) { C3t[n] = n * (n - 1) * (n - 2) / 6; C2t[n] = n * (n - 1) / 2; }
  const visited = new Uint8Array(N3);
  const orbits = [];
  let stack = new Int32Array(1 << 20); // stride 4: rank, a, b, c
  let allOK = burnOK;
  const fc = famCounts();
  let totalCheck = 0;
  for (let r0 = 0; r0 < N3; r0++) {
    if (visited[r0]) continue;
    // unrank r0 by binary search on the monotone tables
    let lo = 0, hi = NX;            // largest a with C3t[a] <= r0
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C3t[mid] <= r0) lo = mid; else hi = mid - 1; }
    const X1 = lo; let rem = r0 - C3t[X1];
    lo = 0; hi = NX;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C2t[mid] <= rem) lo = mid; else hi = mid - 1; }
    const X2 = lo; rem -= C2t[X2];
    const X3 = rem;
    // BFS
    let sp = 0, count = 0;
    visited[r0] = 1; stack[sp++] = r0; stack[sp++] = X1; stack[sp++] = X2; stack[sp++] = X3;
    const NG = ePermArr.length;
    while (sp) {
      sp -= 4;
      const a = stack[sp + 1], b = stack[sp + 2], c = stack[sp + 3];
      count++;
      for (let gi = 0; gi < NG; gi++) {
        const eP = ePermArr[gi];
        let a2 = eP[a], b2 = eP[b], c2 = eP[c], t;
        if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
        if (b2 > c2) { t = b2; b2 = c2; c2 = t; }
        if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
        const nid = C3t[c2] + C2t[b2] + a2;
        if (!visited[nid]) {
          visited[nid] = 1;
          if (sp + 4 > stack.length) { const ns = new Int32Array(stack.length * 2); ns.set(stack); stack = ns; }
          stack[sp++] = nid; stack[sp++] = a2; stack[sp++] = b2; stack[sp++] = c2;
        }
      }
    }
    // representative data
    const cd = classData(X1, X2, X3);
    const fam = cd.family;
    const predSize = Number(G0ORDER) / (mOf(fam) * cd.s);
    const ok = predSize === count;
    if (!ok) { allOK = false; say("ORBIT SIZE MISMATCH fam=" + fam + " cls=" + clsKey(cd.class) + " s=" + cd.s + " pred=" + predSize + " actual=" + count); }
    orbits.push({ size: count, family: fam, cls: clsKey(cd.class), s: cd.s, pred: predSize });
    totalCheck += count;
    const key = clsKey(cd.class);
    const ci = classInfo[fam].get(key);
    if (!ci) { say('ORBIT CLASS NOT IN CENSUS ' + fam + '|' + key); allOK = false; }
    else {
      ci.orbits = (ci.orbits || 0) + 1;
      if (ci.s !== cd.s) { say('S MISMATCH census vs orbit ' + fam + '|' + key); allOK = false; }
    }
    {
      const cd2 = classData(X2, X3, X1);
      if (clsKey(cd2.class) !== key || cd2.s !== cd.s) { say('REPLABEL MISMATCH ' + key + ' vs ' + clsKey(cd2.class)); allOK = false; }
    }
  }
  for (const f of Object.keys(classInfo)) for (const [k, v] of classInfo[f]) {
    if (!v.orbits) { say('UNMATCHED CLASS in ' + f + ': ' + k); allOK = false; }
    else if (v.orbits !== 1) { say('CLASS HIT ' + v.orbits + 'x in ' + f + ': ' + k); allOK = false; }
  }
  const agg = {};
  for (const o of orbits) {
    const k = o.family;
    if (!agg[k]) agg[k] = { n: 0, total: 0, sizes: {} };
    agg[k].n++; agg[k].total += o.size;
    const sk = o.size + (o.s > 1 ? '(s=' + o.s + ')' : '');
    agg[k].sizes[sk] = (agg[k].sizes[sk] || 0) + 1;
  }
  for (const f of ['L3', 'M', 'C', 'P', 'V']) {
    const a = agg[f] || { n: 0, total: 0, sizes: {} };
    const okN = a.n === bf[f], okT = a.total === (fc[f] || 0);
    if (!okN || !okT) allOK = false;
    say('family ' + f + ': orbits=' + a.n + ' (closed ' + bf[f] + (okN ? ' OK' : ' MISMATCH') + ') triples=' + a.total + ' (closed ' + (fc[f] || 0) + (okT ? ' OK' : ' MISMATCH') + ') sizes=' + JSON.stringify(a.sizes));
  }
  const totalTriples = N3;
  say('BFS total=' + totalCheck + ' expected=' + totalTriples + ' ok=' + (totalCheck === totalTriples));
  if (totalCheck !== totalTriples) allOK = false;
  const totalOrbits = orbits.length;
  say('total E3 orbits=' + totalOrbits + ' (sum of closed forms=' + (bf.L3 + bf.M + bf.C + bf.P + bf.V) + ')');
  if (totalOrbits !== bf.L3 + bf.M + bf.C + bf.P + bf.V) allOK = false;
  say('RESULT w60 q=' + q + ': ' + (allOK ? 'ALL PASS' : 'FAIL') + ' ms=' + (Date.now() - t0));
  if (!allOK) process.exitCode = 1;
  fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w60_q' + q + '.txt'), OUT.join('\n') + '\n');
}
main();
