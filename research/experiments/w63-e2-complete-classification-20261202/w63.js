// w63: E2 complete classification — sector invariant + orbit sizes (K1535).
// Setting identical to w61/w62/w62b: V=F_q^4, alternating B (B(e0,e2)=1, B(e1,p0)=1),
// p0=e3, H=p0^perp (projective x1=0, |H|=q^2+q+1), G0=Sp(4,q)_{p0}, |G0|=q^4(q^2-1).
// E2 triple = unordered {a,b external (lifts x1=1), z in H (incl. p0)}.
//
// Claim verified here (universal claim proven in w63-PROOF.md; this is the finite machine check):
//   (I)   G0-orbits of E2 triples <-> (pair class (tp, +-c), sector), where the sector is the
//         Stab_unord(class-rep pair)-orbit of z transported to the rep frame.
//   (II)  orbit size of the triple = |G0| * |sector| / |Stab_unord(pair)|, with per-class-type
//         sector size multisets:
//           L1 (tp=1):            {1 x1, (q+1) x1, (q^2-1) x1}
//           L0 c!=0 odd:         {q x q, 1 x (q+1)}
//           L0 c=0  odd:         {q x1, 2q x (q-1)/2, 1 x2, 2 x (q-1)/2}
//           L0 any c char 2:     {2q x q/2, 1 x (q+1)}
//         and |Stab_unord| = q(q^2-1) [L1 odd] / 2q(q^2-1) [L1 char2] / q [L0 c!=0 odd] / 2q [else].
//
// Part 1 (all q in {2,3,4,5,7,8,9,11,13}): builds the w62b explicit Stab families, enumerates the
//   whole Stab_unord group, checks every element is symplectic, fixes p0, stabilizes the rep pair
//   setwise (lifts), decomposes H into sectors, compares with the predicted multiset, and counts
//   |Stab(triple)| for a representative z of each sector (= |Stab_unord|/|sector|, and the
//   predicted triple orbit size is then |G0| / that).
// Part 2 (--bfs or q<=9): full E2 triple orbit decomposition under G0 (w61 machinery), assigns
//   each orbit to a pair class via the complete pair invariant (tp, +-c), and compares the
//   per-class orbit-size multisets and orbit counts against the predictions (fully independent
//   of the explicit families).
// Usage: node w63.js <q> [--bfs] [--nobfs]
'use strict';
const fs = require('fs');
const path = require('path');
const q = parseInt(process.argv[2], 10);
const FLAGS = new Set(process.argv.slice(3));
if (isNaN(q)) { console.error('usage: node w63.js <q> [--bfs] [--nobfs]'); process.exit(1); }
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
  throw new Error('unsupported q ' + q);
}
({ P, DEG, modpoly } = fieldSpec(q));
const isChar2 = (P === 2);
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
  if (DEG === 1) { for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = (a * b) % q; }
  else {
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
}
const add = (a, b) => addT[a][b];
const sub = (a, b) => subT[a][b];
const mul = (a, b) => mulT[a][b];
const div = (a, b) => mulT[a][invT[b]];
const neg = (a) => negT[a];
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const scl = (u, a) => [mul(a, u[0]), mul(a, u[1]), mul(a, u[2]), mul(a, u[3])];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));
const veq = (u, w) => u[0] === w[0] && u[1] === w[1] && u[2] === w[2] && u[3] === w[3];
const p0v = [0, 0, 0, 1];
const e0v = [1, 0, 0, 0], e1v = [0, 1, 0, 0], e2v = [0, 0, 1, 0];
const basis = [e0v, e1v, e2v, p0v];
const G0ORDER = BigInt(q) ** 4n * (BigInt(q) ** 2n - 1n);

// ---- H projective points ----
const hPts = [];
{
  const rec = (pos, v) => {
    if (pos === 4) { if (v[1] !== 0) return; let k = 0; while (v[k] === 0) k++; if (v[k] === 1) hPts.push(v.slice()); return; }
    for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); }
  };
  rec(0, [0, 0, 0, 0]);
  if (hPts.length !== q * q + q + 1) throw new Error('hPts mismatch');
}
const NH = hPts.length;
const hIndex = new Map(); hPts.forEach((h, i) => hIndex.set(h.join(), i));
function canon(v) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) return v.slice(); const iv = invT[v[k]]; return v.map((x) => mul(x, iv)); }

// ---- matrices ----
function matFromCols(cols) {
  const M = new Int32Array(16);
  for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) M[i * 4 + j] = cols[j][i];
  return M;
}
function mmul(A, Bm) {
  const r = new Int32Array(16);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    let s = 0;
    for (let k = 0; k < 4; k++) s = add(s, mul(A[i * 4 + k], Bm[k * 4 + j]));
    r[i * 4 + j] = s;
  }
  return r;
}
function mvec(A, x) {
  const r = new Array(4).fill(0);
  for (let i = 0; i < 4; i++) {
    let s = 0;
    for (let k = 0; k < 4; k++) s = add(s, mul(A[i * 4 + k], x[k]));
    r[i] = s;
  }
  return r;
}
function mkey(A) { let s = ''; for (let i = 0; i < 16; i++) s += A[i] + ','; return s; }
const IDENT = matFromCols(basis.map((b) => b.slice()));
function checkSymplecticP0(M) {
  const cols = basis.map((b) => mvec(M, b));
  if (!veq(cols[3], p0v)) return 'not fixing p0';
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    if (Bfv(basis[i], basis[j]) !== Bfv(cols[i], cols[j])) return 'B(' + i + ',' + j + ') mismatch';
  }
  return null;
}

// ---- w62b explicit families ----
const s_t = (t) => matFromCols([e0v, e1v, vadd(e2v, scl(e0v, t)), p0v]);
const l_t = (t) => matFromCols([vadd(e0v, scl(e2v, t)), e1v, e2v, p0v]);
const flipL0c0 = () => matFromCols([scl(e0v, negT[1]), vadd(e1v, e0v), vadd(vadd(scl(e0v, negT[1]), scl(e2v, negT[1])), p0v), p0v]);
const flipL0c_char2 = (c) => matFromCols([e0v, vadd(vadd(e1v, e0v), scl(p0v, c)), vadd(vadd(e0v, e2v), p0v), p0v]);
const flipL1_char2 = (c) => matFromCols([e0v, vadd(e1v, scl(p0v, c)), e2v, p0v]);
const Ufam = Array.from({ length: q }, (_, t) => s_t(t));
const Sfam = [];
for (let t = 0; t < q; t++) { Sfam.push(s_t(t)); Sfam.push(l_t(t)); }

// ---- predicted classification data ----
// returns { stab: number, sectors: [{sz, n}], type }
function predicted(type) {
  if (type === 'L1') {
    return { stab: q * (q * q - 1) * (isChar2 ? 2 : 1), sectors: [{ sz: 1, n: 1 }, { sz: q + 1, n: 1 }, { sz: q * q - 1, n: 1 }], nP: 3 };
  }
  if (type === 'L0cX') {
    if (!isChar2) return { stab: q, sectors: [{ sz: q, n: q }, { sz: 1, n: q + 1 }], nP: 2 * q + 1 };
    return { stab: 2 * q, sectors: [{ sz: 2 * q, n: q / 2 }, { sz: 1, n: q + 1 }], nP: (3 * q + 2) / 2 };
  }
  // L0c0
  if (!isChar2) return { stab: 2 * q, sectors: [{ sz: q, n: 1 }, { sz: 2 * q, n: (q - 1) / 2 }, { sz: 1, n: 2 }, { sz: 2, n: (q - 1) / 2 }], nP: q + 2 };
  return { stab: 2 * q, sectors: [{ sz: 2 * q, n: q / 2 }, { sz: 1, n: q + 1 }], nP: (3 * q + 2) / 2 };
}
function predictedOrbitSizes(type) {
  const pr = predicted(type);
  const G0 = q * q * q * q * (q * q - 1);
  const out = [];
  for (const sec of pr.sectors) {
    const osz = G0 * sec.sz / pr.stab;
    if (!Number.isInteger(osz)) throw new Error('non-integer orbit size ' + type + ' q=' + q);
    if (G0 % osz !== 0) throw new Error('orbit size does not divide |G0| ' + type);
    for (let i = 0; i < sec.n; i++) out.push(osz);
  }
  return { sizes: out, nP: pr.nP, stab: pr.stab };
}

// ---- Part 1: explicit family -> sectors ----
function enumerateGroup(gens) {
  const seen = new Map([[mkey(IDENT), IDENT]]);
  const queue = [IDENT];
  while (queue.length) {
    const A = queue.pop();
    for (const G of gens) {
      for (const R of [mmul(G, A), mmul(A, G)]) {
        const k = mkey(R);
        if (!seen.has(k)) { seen.set(k, R); queue.push(R); }
      }
    }
    if (seen.size > 200000) throw new Error('group too big');
  }
  return [...seen.values()];
}
function runClass(name, type, aL, bL, gens) {
  const fails = [];
  const elems = enumerateGroup(gens);
  const pr = predicted(type);
  if (elems.length !== pr.stab) fails.push('|Stab|=' + elems.length + ' expected ' + pr.stab);
  for (const M of elems) {
    const err = checkSymplecticP0(M);
    if (err) { fails.push('element not symplectic: ' + err); break; }
    const ga = mvec(M, aL), gb = mvec(M, bL);
    if (!((veq(ga, aL) && veq(gb, bL)) || (veq(ga, bL) && veq(gb, aL)))) { fails.push('element does not stabilize pair set'); break; }
  }
  // sector decomposition on H
  const label = new Int32Array(NH).fill(-1);
  const sectors = []; // {rep, size}
  for (let i = 0; i < NH; i++) {
    if (label[i] >= 0) continue;
    const id = sectors.length;
    const comp = [i];
    label[i] = id;
    for (let ci = 0; ci < comp.length; ci++) {
      const y = hPts[comp[ci]];
      for (const M of elems) {
        const gy = canon(mvec(M, y));
        const j = hIndex.get(gy.join());
        if (label[j] < 0) { label[j] = id; comp.push(j); }
      }
    }
    sectors.push({ rep: i, size: comp.length });
  }
  // compare sector multiset
  const got = sectors.map(s => s.size).sort((x, y) => x - y).join(',');
  const exp = predicted(type).sectors.flatMap(s => Array(s.n).fill(s.sz)).sort((x, y) => x - y).join(',');
  if (got !== exp) fails.push('sector multiset [' + got + '] expected [' + exp + ']');
  if (sectors.length !== pr.nP) fails.push('n_P=' + sectors.length + ' expected ' + pr.nP);
  // per-sector triple stabilizer check: |{g in Stab: g z ~ z}| = |Stab|/|sector|
  const G0 = q * q * q * q * (q * q - 1);
  const sizeLines = [];
  for (const s of sectors) {
    let cnt = 0;
    const z = hPts[s.rep];
    for (const M of elems) if (veq(canon(mvec(M, z)), z)) cnt++;
    const expStabT = elems.length / s.size;
    if (!Number.isInteger(expStabT)) fails.push('non-integer |Stab(T)| for sector size ' + s.size);
    if (cnt !== expStabT) fails.push('|Stab(T)|=' + cnt + ' expected ' + expStabT + ' (sector size ' + s.size + ')');
    const osz = G0 * s.size / elems.length;
    if (!Number.isInteger(osz) || G0 % osz !== 0) fails.push('orbit size bad ' + osz);
    sizeLines.push('sector size ' + s.size + ' -> |Stab(T)|=' + cnt + ' triple orbit size=' + osz);
  }
  // sum check: total triples in this class fiber = (|G0|/|Stab|)*(q^2+q+1)
  const sumOrb = sectors.reduce((a, s) => a + G0 * s.size / elems.length, 0);
  const sumExp = (G0 / elems.length) * NH;
  if (sumOrb !== sumExp) fails.push('fiber sum ' + sumOrb + ' != ' + sumExp);
  return { fails, sectors, elems: elems.length, sizeLines, sum: sumExp };
}

const OUT = [];
const say = (s) => { OUT.push(s); console.log(s); };
say('w63 q=' + q + ' char=' + (isChar2 ? 2 : 'odd') + ' NH=' + NH + ' |G0|=' + G0ORDER);
let allPass = true;
const cVals = [];
if (isChar2) { for (let c = 1; c < q; c++) cVals.push(c); }
else { for (let c = 1; c <= (q - 1) / 2; c++) cVals.push(c); }

const classResults = [];
for (const c of cVals) {
  const gens = Sfam.slice();
  if (isChar2) gens.push(flipL1_char2(c));
  const r = runClass('L1_c' + c, 'L1', e1v, vadd(e1v, scl(p0v, c)), gens);
  classResults.push(['L1', c, r]);
  if (r.fails.length) { allPass = false; say('FAIL L1_c' + c + ': ' + r.fails.join('; ')); }
  else say('PASS L1_c' + c + ': |Stab|=' + r.elems + ' nP=' + r.sectors.length + ' | ' + r.sizeLines.join(' | '));
}
{
  const r = runClass('L0_c0', 'L0c0', e1v, vadd(e1v, e0v), Ufam.concat([flipL0c0()]));
  classResults.push(['L0c0', 0, r]);
  if (r.fails.length) { allPass = false; say('FAIL L0_c0: ' + r.fails.join('; ')); }
  else say('PASS L0_c0: |Stab|=' + r.elems + ' nP=' + r.sectors.length + ' | ' + r.sizeLines.join(' | '));
}
for (const c of cVals) {
  const gens = Ufam.slice();
  if (isChar2) gens.push(flipL0c_char2(c));
  const r = runClass('L0_c' + c, 'L0cX', e1v, vadd(vadd(e1v, e0v), scl(p0v, c)), gens);
  classResults.push(['L0cX', c, r]);
  if (r.fails.length) { allPass = false; say('FAIL L0_c' + c + ': ' + r.fails.join('; ')); }
  else say('PASS L0_c' + c + ': |Stab|=' + r.elems + ' nP=' + r.sectors.length + ' | ' + r.sizeLines.join(' | '));
}
say('PART1 ' + (allPass ? 'ALL PASS' : 'FAIL') + ' (' + (2 * cVals.length + 1) + ' classes)');

// ---- Part 2: full triple BFS under G0 (independent of the families) ----
function pairClassOf(a, b) {
  // a,b external indices; returns {onLine, c, cc} using lifts
  const u = extLift[a], v = extLift[b];
  const onLine = u[0] === v[0] && u[2] === v[2] ? 1 : 0;
  const c = Bfv(u, v);
  const cc = Math.min(c, negT[c]);
  return { onLine, c, cc };
}
let extLift = null, NX = 0;
function part2() {
  const t0 = Date.now();
  // projective points + G0 perms (w61 machinery)
  const reps = [];
  {
    const rec = (pos, v) => {
      if (pos === 4) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) reps.push(v.slice()); return; }
      for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); }
    };
    rec(0, [0, 0, 0, 0]);
  }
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
  function transvectionPerm(u) {
    const perm = new Int32Array(NP);
    for (let i = 0; i < NP; i++) {
      const p = reps[i], b = Bfv(p, u);
      perm[i] = b === 0 ? i : canonIdx(vadd(p, [mul(b, u[0]), mul(b, u[1]), mul(b, u[2]), mul(b, u[3])]));
    }
    return perm;
  }
  const gens = [];
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) gens.push(transvectionPerm(reps[i]));
  // external indices + lifts
  const extIdx = [];
  for (let i = 0; i < NP; i++) if (reps[i][1] !== 0) extIdx.push(i);
  extLift = [];
  for (const i of extIdx) {
    const r = reps[i], iv = invT[r[1]];
    extLift.push([mul(r[0], iv), 1, mul(r[2], iv), mul(r[3], iv)]);
  }
  NX = extIdx.length;
  if (NX !== q * q * q) throw new Error('NX mismatch');
  const hPtsIdx = [];
  const g2h = new Int32Array(NP).fill(-1);
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) { g2h[i] = hPtsIdx.length; hPtsIdx.push(i); }
  if (hPtsIdx.length !== NH) throw new Error('NH mismatch (perm)');
  // minimal generators spanning F_q over prime field (w60 lesson)
  const genByPt = new Map();
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) genByPt.set(i, gens[genByPt.size]);
  const cand = [];
  const want = (v) => { let gi = -1; for (let i = 0; i < NP; i++) if (veq(reps[i], v)) gi = i; if (gi < 0 || !genByPt.has(gi)) throw new Error('gen vec'); cand.push(genByPt.get(gi)); };
  want([1, 0, 0, 0]); want([0, 0, 1, 0]); want([0, 0, 0, 1]);
  for (let j = 0; j < DEG; j++) {
    const lam = Math.pow(P, j);
    want([1, 0, 0, invT[lam]]);
    if (lam !== 1) want([1, 0, lam, 0]);
  }
  function schreierSimsOrder(gensArr, n) {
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
    levels.push(buildLevel(gensArr.slice()));
    const queue = [];
    function pushSchreiers(i) {
      const L = levels[i];
      if (!L || L.base < 0) return;
      for (const [x] of L.orbit) for (const g of L.gens) {
        const y = g[x];
        queue.push([i + 1, permComp(permInv(L.trans.get(y)), permComp(g, L.trans.get(x)))]);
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
  let minGens = cand;
  if (schreierSimsOrder(cand, NP).order !== G0ORDER) {
    minGens = [gens[0]];
    for (const g of gens) { if (schreierSimsOrder(minGens, NP).order === G0ORDER) break; minGens.push(g); }
    if (schreierSimsOrder(minGens, NP).order !== G0ORDER) throw new Error('min gens fail');
  }
  const g2ext = new Int32Array(NP).fill(-1);
  extIdx.forEach((gi, X) => { g2ext[gi] = X; });
  const ePermArr = minGens.map((g) => { const r = new Int32Array(NX); for (let X = 0; X < NX; X++) r[X] = g2ext[g[extIdx[X]]]; return r; });
  const hPermArr = minGens.map((g) => { const r = new Int32Array(NH); for (let Y = 0; Y < NH; Y++) r[Y] = g2h[g[hPtsIdx[Y]]]; return r; });
  // BFS over all E2 triples
  const C2 = new Float64Array(NX + 1);
  for (let n = 0; n <= NX; n++) C2[n] = n * (n - 1) / 2;
  const NTOT = C2[NX] * NH;
  const visited = new Uint8Array(NTOT);
  let stack = new Int32Array(1 << 20);
  const NG = ePermArr.length;
  const perClass = new Map(); // key type|cc -> {sizes:[], orbits:0}
  let totalOrbits = 0, totalTriples = 0, warns = 0;
  for (let r0 = 0; r0 < NTOT; r0++) {
    if (visited[r0]) continue;
    let lo = 0, hi = NX;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C2[mid] * NH <= r0) lo = mid; else hi = mid - 1; }
    const b00 = lo;
    let rem = r0 - C2[b00] * NH;
    const hy0 = rem % NH;
    const a00 = (rem - hy0) / NH;
    if (a00 >= b00) throw new Error('unrank bad');
    let sp = 0, count = 0;
    visited[r0] = 1; stack[sp++] = r0; stack[sp++] = a00; stack[sp++] = b00; stack[sp++] = hy0;
    while (sp) {
      sp -= 4;
      const a = stack[sp + 1], b = stack[sp + 2], hy = stack[sp + 3];
      count++;
      for (let gi = 0; gi < NG; gi++) {
        const eP = ePermArr[gi], hP = hPermArr[gi];
        let a2 = eP[a], b2 = eP[b], t;
        if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
        const nid = (C2[b2] + a2) * NH + hP[hy];
        if (!visited[nid]) {
          visited[nid] = 1;
          if (sp + 4 > stack.length) { const ns = new Int32Array(stack.length * 2); ns.set(stack); stack = ns; }
          stack[sp++] = nid; stack[sp++] = a2; stack[sp++] = b2; stack[sp++] = hP[hy];
        }
      }
    }
    totalOrbits++; totalTriples += count;
    const pc = pairClassOf(a00, b00);
    if (pc.onLine && pc.c === 0) { say('WARN onLine pair with c=0'); warns++; }
    const type = pc.onLine ? 'L1' : (pc.c === 0 ? 'L0c0' : 'L0cX');
    const key = type + '|' + pc.cc;
    let e = perClass.get(key);
    if (!e) { e = { sizes: [], orbits: 0 }; perClass.set(key, e); }
    e.sizes.push(count); e.orbits++;
    if (G0ORDER % BigInt(count) !== 0n) { say('WARN orbit size ' + count + ' not dividing |G0|'); warns++; }
  }
  say('PART2 total triples=' + totalTriples + ' expected=' + NTOT + ' ok=' + (totalTriples === NTOT));
  say('PART2 total orbits=' + totalOrbits);
  // compare per class
  let p2pass = (totalTriples === NTOT) && warns === 0;
  const expOrbitTotal = isChar2 ? (3 * q * q + 8 * q - 6) / 2 : q * (q + 2);
  if (totalOrbits !== expOrbitTotal) { p2pass = false; say('FAIL total orbits ' + totalOrbits + ' expected ' + expOrbitTotal); }
  for (const [key, e] of [...perClass.entries()].sort()) {
    const type = key.split('|')[0];
    const pred = predictedOrbitSizes(type);
    const gotS = e.sizes.slice().sort((x, y) => x - y).join(',');
    const expS = pred.sizes.slice().sort((x, y) => x - y).join(',');
    const ok = gotS === expS && e.orbits === pred.nP;
    if (!ok) { p2pass = false; }
    say((ok ? 'PASS' : 'FAIL') + ' class ' + key + ': orbits=' + e.orbits + ' (exp ' + pred.nP + ') sizes=[' + gotS + ']' + (ok ? '' : ' exp=[' + expS + ']'));
  }
  const expClasses = { L1: cVals.length, L0cX: cVals.length, L0c0: 1 };
  const seenCount = {};
  for (const key of perClass.keys()) { const t = key.split('|')[0]; seenCount[t] = (seenCount[t] || 0) + 1; }
  for (const t of Object.keys(expClasses)) {
    if ((seenCount[t] || 0) !== expClasses[t]) { p2pass = false; say('FAIL class count ' + t + ' ' + (seenCount[t] || 0) + ' expected ' + expClasses[t]); }
  }
  say('PART2 ' + (p2pass ? 'ALL PASS' : 'FAIL') + ' ms=' + (Date.now() - t0));
  return p2pass;
}

let p2 = null;
const runBfs = FLAGS.has('--bfs') || (!FLAGS.has('--nobfs') && q <= 9);
if (runBfs) p2 = part2();
say('RESULT w63 q=' + q + ': PART1=' + (allPass ? 'PASS' : 'FAIL') + (p2 === null ? '' : ' PART2=' + (p2 ? 'PASS' : 'FAIL')) + ' overall=' + (allPass && (p2 === null || p2) ? 'ALL PASS' : 'FAIL'));
fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
fs.writeFileSync(path.join(__dirname, 'outputs', 'w63_q' + q + '.txt'), OUT.join('\n') + '\n');