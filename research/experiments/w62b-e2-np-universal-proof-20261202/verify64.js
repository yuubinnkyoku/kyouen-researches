// verify64: universal-proof verifier for the per-pair-class n_P rule (K1534).
// For each external-pair class representative, constructs the EXPLICIT
// stabilizer families claimed in the proof, checks
//   (a) every generator is symplectic (pairwise B on basis images) and fixes p0,
//   (b) every generator stabilizes the rep pair {a~, b~} (setwise, lifts),
//   (c) the generated group's order equals the K1532 published |Stab_unord|,
//   (d) the generated group's orbit count on the projective points of H
//       equals the claimed n_P (3 / q+2 / 2q+1 / (3q+2)/2),
// and reports ALL PASS / FAIL per q. No G0 enumeration, no triple BFS:
// this verifies the proof's explicit families directly, for q up to 13.
// Class reps (lifts, x1=1) and claimed families:
//   L1 c:   a~=e1, b~=e1+c p0.        Stab: S=SL(2,q) on W' (e0,e2), any c.
//          char2 adds flip tau_c: e0->e0, e1->e1+c p0, e2->e2, p0->p0 (c=1 rep;
//          general c uses tau: e1->e1+c p0) with H-action = identity.
//   L0 c=0: a~=e1, b~=e1+e0.         Stab: U={M_t} plus flip
//          g: e0->-e0, e1->e1+e0, e2->-e0-e2+p0, p0->p0 (all characteristics).
//   L0 c!=0 odd: a~=e1, b~=e1+e0+c p0. Stab: U only (no flip).
//   L0 c!=0 char2: U plus flip g_c: e0->e0, e1->e1+e0+c p0, e2->e0+e2+p0, p0->p0.
// U = {s_t}: e0->e0, e1->e1, e2->t e0+e2, p0->p0 (t in F_q).
// S generators: s_t (upper) and lower l_t: e0->e0+t e2, e1->e1, e2->e2, p0->p0.
// Usage: node verify64.js <q>
'use strict';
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
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));
const p0v = [0, 0, 0, 1];
const e0v = [1, 0, 0, 0], e1v = [0, 1, 0, 0], e2v = [0, 0, 1, 0];
const basis = [e0v, e1v, e2v, p0v];

// matrix from images of basis vectors: M columns = images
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
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const scl = (u, a) => [mul(a, u[0]), mul(a, u[1]), mul(a, u[2]), mul(a, u[3])];

function checkSymplecticAndP0(M, tag, fails) {
  const cols = basis.map((b) => mvec(M, b));
  if (cols[3].join() !== p0v.join()) { fails.push(tag + ': does not fix p0'); return; }
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const bij = Bfv(basis[i], basis[j]);
    const cij = Bfv(cols[i], cols[j]);
    if (bij !== cij) fails.push(tag + ': B(g' + i + ',g' + j + ')=' + cij + ' != B(' + i + ',' + j + ')=' + bij);
  }
}

// H projective points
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

function groupOrder(gens) {
  const I = matFromCols(basis.map((b) => b.slice()));
  const seen = new Set([mkey(I)]);
  const queue = [I];
  while (queue.length) {
    const A = queue.pop();
    for (const G of gens) {
      const R = mmul(G, A);
      const k = mkey(R);
      if (!seen.has(k)) { seen.add(k); queue.push(R); }
    }
    if (seen.size > 60000) throw new Error('group too big');
  }
  return seen.size;
}
function orbitsOnH(gens) {
  const label = new Int32Array(NH).fill(-1);
  let nOrb = 0;
  for (let i = 0; i < NH; i++) {
    if (label[i] >= 0) continue;
    const id = nOrb++;
    const comp = [i];
    label[i] = id;
    for (let ci = 0; ci < comp.length; ci++) {
      const y = hPts[comp[ci]];
      for (const M of gens) {
        const gy = canon(mvec(M, y));
        const j = hIndex.get(gy.join());
        if (label[j] < 0) { label[j] = id; comp.push(j); }
      }
    }
  }
  return nOrb;
}

const isChar2 = (P === 2);
const OUT = [];
const say = (s) => { OUT.push(s); console.log(s); };
say('verify64 q=' + q + ' char=' + (isChar2 ? 2 : 'odd') + ' NH=' + NH);
let allPass = true;

function runClass(name, aL, bL, gens, stabOrderExpected, nPExpected) {
  const fails = [];
  gens.forEach((M, i) => {
    checkSymplecticAndP0(M, name + '.gen' + i, fails);
    const ga = mvec(M, aL).join(), gb = mvec(M, bL).join();
    const ok = (ga === aL.join() && gb === bL.join()) || (ga === bL.join() && gb === aL.join());
    if (!ok) fails.push(name + '.gen' + i + ': does not stabilize pair set');
  });
  if (fails.length) { allPass = false; say('FAIL ' + name + ': ' + fails.join('; ')); return; }
  const ord = groupOrder(gens);
  const nP = orbitsOnH(gens);
  const ok = (ord === stabOrderExpected) && (nP === nPExpected);
  if (!ok) allPass = false;
  say((ok ? 'PASS' : 'FAIL') + ' ' + name + ': |gen group|=' + ord + ' (exp ' + stabOrderExpected + ') nP=' + nP + ' (exp ' + nPExpected + ')');
}

// family matrices
const s_t = (t) => matFromCols([e0v, e1v, vadd(e2v, scl(e0v, t)), p0v]);        // U upper
const l_t = (t) => matFromCols([vadd(e0v, scl(e2v, t)), e1v, e2v, p0v]);        // S lower
const flipL0c0 = () => matFromCols([scl(e0v, negT[1]), vadd(e1v, e0v), vadd(vadd(scl(e0v, negT[1]), scl(e2v, negT[1])), p0v), p0v]);
const flipL0c_char2 = (c) => matFromCols([e0v, vadd(vadd(e1v, e0v), scl(p0v, c)), vadd(vadd(e0v, e2v), p0v), p0v]);
const flipL1_char2 = (c) => matFromCols([e0v, vadd(e1v, scl(p0v, c)), e2v, p0v]);

// class c values: L1 and L0c!=0 need per-class checks. c classes:
//   odd: {c,-c} -> reps c=1..(q-1)/2 ; char2: c=1..q-1 (each own class).
const cVals = [];
if (isChar2) { for (let c = 1; c < q; c++) cVals.push(c); }
else { for (let c = 1; 2 * c < q + 1 && c <= (q - 1) / 2; c++) cVals.push(c); }

const Sgens = [];
{
  const ts = [];
  for (let t = 0; t < q; t++) { ts.push(t); }
  for (const t of ts) { Sgens.push(s_t(t)); Sgens.push(l_t(t)); }
}
// L1: rep (e1, e1+c p0)
for (const c of cVals) {
  const aL = e1v, bL = vadd(e1v, scl(p0v, c));
  const gens = Sgens.slice();
  const stabExp = q * (q * q - 1) * (isChar2 ? 2 : 1);
  if (isChar2) gens.push(flipL1_char2(c));
  runClass('L1_c' + c, aL, bL, gens, stabExp, 3);
}
// L0 c=0: rep (e1, e1+e0)
runClass('L0_c0', e1v, vadd(e1v, e0v), Array.from({ length: q }, (_, t) => s_t(t)).concat([flipL0c0()]), 2 * q, isChar2 ? (3 * q + 2) / 2 : q + 2);
{
  // full U family check for c=0 (order 2q via U + flip): also verify U alone has order q
  const Uq = groupOrder(Array.from({ length: q }, (_, t) => s_t(t)));
  if (Uq !== q) { allPass = false; say('FAIL U family order ' + Uq); } else say('PASS U family order q=' + q);
}
// L0 c!=0: rep (e1, e1+e0+c p0)
for (const c of cVals) {
  const aL = e1v, bL = vadd(vadd(e1v, e0v), scl(p0v, c));
  const gens = Array.from({ length: q }, (_, t) => s_t(t));
  if (isChar2) gens.push(flipL0c_char2(c));
  runClass('L0_c' + c, aL, bL, gens, isChar2 ? 2 * q : q, isChar2 ? (3 * q + 2) / 2 : 2 * q + 1);
}
say('RESULT verify64 q=' + q + ': ' + (allPass ? 'ALL PASS' : 'FAIL'));
const fs = require('fs'), path = require('path');
fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
fs.writeFileSync(path.join(__dirname, 'outputs', 'verify64_q' + q + '.txt'), OUT.join('\n') + '\n');