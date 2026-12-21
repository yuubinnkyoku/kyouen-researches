// diag63: per-pair-class Stab_unord(P) extraction and its H-orbit structure.
// Universal-proof companion to w62/K1534. For each external-pair class rep
//   L1 c=1:   lifts (e1, e1+p0)
//   L0 c=0:   lifts (e1, e1+e0)
//   L0 c=1:   lifts (e1, e1+e0+p0)
// we enumerate ALL of G0 (matrix BFS from minimal transvection generators),
// extract Stab_unord(P) = {g: {g a~, g b~} = {a~, b~}}, and compute its
// orbits on the projective points of H. Reports: |Stab|, swap count,
// n_P (vs w62 observed closed forms), orbit size histogram, and the swap
// elements' action on the s = h/beta invariant of H points in the basis
// (w=e0, u=e2, p0). Independent of w62's triple BFS (different method).
// Usage: node diag63.js <q>   q in {2,3,4,5,7,8,9}
'use strict';
const q = parseInt(process.argv[2], 10);
let P, DEG, modpoly;
function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1 };
  if (q === 3) return { P: 3, DEG: 1 };
  if (q === 5) return { P: 5, DEG: 1 };
  if (q === 7) return { P: 7, DEG: 1 };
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

// matrices: Int32Array(16), row-major; g(x) rows dot x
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
function transvectionMatrix(u) {
  // tau_u(x) = x + B(x,u) u ; B(x,u) = x0u2+x1u3-x2u0-x3u1
  const v = [u[2], u[3], negT[u[0]], negT[u[1]]];
  const M = new Int32Array(16);
  for (let i = 0; i < 4; i++) M[i * 4 + i] = 1;
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) M[i * 4 + j] = add(M[i * 4 + j], mul(u[i], v[j]));
  return M;
}
// H canonical reps (projective points of H, first nonzero = 1)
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
function canon(v) { // canonical rep (first nonzero = 1) of projective vector
  let k = 0; while (v[k] === 0) k++;
  if (v[k] === 1) return v.slice();
  const iv = invT[v[k]];
  return v.map((x) => mul(x, iv));
}

// minimal generators (same recipe as w60/w61/w62), with fallback to full
// H-transvection set if the recipe subset does not span G0 (w60 lesson 4).
const genVecs = [[1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]];
for (let j = 0; j < DEG; j++) {
  const lam = Math.pow(P, j);
  genVecs.push([1, 0, 0, invT[lam]]);
  if (lam !== 1) genVecs.push([1, 0, lam, 0]);
}
let genMats = genVecs.map(transvectionMatrix);
{
  const EXPECT0 = q ** 4 * (q * q - 1);
  const probe = (mats) => {
    const seen = new Set(['0:0:0:0,']);
    // cheap order probe via BFS is expensive; instead just try the real BFS below
    return null;
  };
  // build the full H transvection list once for fallback
  const allHVecs = [];
  {
    const rec = (pos, v) => {
      if (pos === 4) { if (v[1] !== 0) return; let k = 0; while (v[k] === 0) k++; if (v[k] === 1) allHVecs.push(v.slice()); return; }
      for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); }
    };
    rec(0, [0, 0, 0, 0]);
  }
  const tryBfs = (mats) => {
    const seen = new Set();
    const I = new Int32Array(16); for (let i = 0; i < 4; i++) I[i * 4 + i] = 1;
    seen.add(mkey(I));
    const queue = [I];
    while (queue.length) {
      const A = queue.pop();
      for (const G of mats) {
        const R = mmul(G, A);
        const k = mkey(R);
        if (!seen.has(k)) { seen.add(k); queue.push(R); }
      }
    }
    return seen.size;
  };
  let ord = (q >= 9) ? 0 : tryBfs(genMats);
  const EXPECT = q ** 4 * (q * q - 1);
  if (ord !== EXPECT) {
    if (q >= 9) { genMats = allHVecs.map(transvectionMatrix); ord = tryBfs(genMats); }
    console.log('recipe gens insufficient (order ' + ord + '), adding H transvections');
    for (const u of allHVecs) {
      genMats.push(transvectionMatrix(u));
      ord = tryBfs(genMats);
      if (ord === EXPECT) break;
    }
    if (ord !== EXPECT) throw new Error('cannot generate G0');
  }
}
// sanity: transvection matrices fix p0 and preserve B
for (const M of genMats) {
  const gp = mvec(M, p0v);
  if (gp.join() !== p0v.join()) throw new Error('gen does not fix p0');
}

// enumerate G0
const t0 = Date.now();
const seen = new Set();
const elements = [];
{
  const I = new Int32Array(16); for (let i = 0; i < 4; i++) I[i * 4 + i] = 1;
  const keyI = mkey(I);
  seen.add(keyI); elements.push(I);
  const queue = [I];
  const EXPECT = q ** 4 * (q * q - 1);
  while (queue.length) {
    const A = queue.shift();
    for (const G of genMats) {
      const R = mmul(G, A);
      const k = mkey(R);
      if (!seen.has(k)) { seen.add(k); elements.push(R); queue.push(R); }
    }
  }
  if (elements.length !== EXPECT) throw new Error('|G0| mismatch ' + elements.length + ' vs ' + EXPECT);
}
console.log('q=' + q + ' |G0|=' + elements.length + ' gens=' + genMats.length + ' ms=' + (Date.now() - t0));

// pair class reps (lifts)
const E1L = [0, 1, 0, 0];
const classes = [
  { name: 'L1_c1', a: E1L, b: [0, 1, 0, 1], expect: 3 },
  { name: 'L0_c0', a: E1L, b: [1, 1, 0, 0], expect: (P === 2) ? (3 * q + 2) / 2 : q + 2 },
  { name: 'L0_c1', a: E1L, b: [1, 1, 0, 1], expect: (P === 2) ? (3 * q + 2) / 2 : 2 * q + 1 },
];
for (const cls of classes) {
  // verify lifts are external + class data
  if (Bfv(p0v, cls.a) !== negT[1] || Bfv(p0v, cls.b) !== negT[1]) throw new Error('not external lifts');
  const c = Bfv(cls.a, cls.b);
  const onLine = (cls.a[0] === cls.b[0] && cls.a[2] === cls.b[2]) ? 1 : 0;
  // stabilizer
  const stab = [];
  let swaps = 0;
  for (const M of elements) {
    const ga = mvec(M, cls.a), gb = mvec(M, cls.b);
    const fa = (ga.join() === cls.a.join()), fb = (gb.join() === cls.b.join());
    const sa = (ga.join() === cls.b.join()), sb = (gb.join() === cls.a.join());
    if ((fa && fb) || (sa && sb)) { stab.push(M); if (sa) swaps++; }
  }
  // orbits on H
  const label = new Int32Array(NH).fill(-1);
  let nOrb = 0;
  const hist = new Map();
  const hIndex = new Map(); hPts.forEach((h, i) => hIndex.set(h.join(), i));
  for (let i = 0; i < NH; i++) {
    if (label[i] >= 0) continue;
    const id = nOrb++;
    const comp = [i];
    label[i] = id;
    for (let ci = 0; ci < comp.length; ci++) {
      const y = hPts[comp[ci]];
      for (const M of stab) {
        const gy = canon(mvec(M, y));
        const j = hIndex.get(gy.join());
        if (label[j] < 0) { label[j] = id; comp.push(j); }
      }
    }
    hist.set(comp.length, (hist.get(comp.length) || 0) + 1);
  }
  const hsize = [...hist.entries()].sort((x, y) => x[0] - y[0]).map(([sz, n]) => sz + 'x' + n).join(' ');
  // swap action on s = h/beta invariant (beta = y2, h = y3 in basis e0,e2,p0)
  let swapInfo = '';
  if (swaps > 0) {
    let cnt = 0, minusCnt = 0, sameCnt = 0, otherCnt = 0;
    const samples = [];
    for (const M of stab) {
      const ga = mvec(M, cls.a);
      if (ga.join() !== cls.b.join()) continue; // only swap elements
      const rows = [];
      for (let i = 0; i < 4; i++) rows.push(M[i * 4] + ',' + M[i * 4 + 1] + ',' + M[i * 4 + 2] + ',' + M[i * 4 + 3]);
      console.log('  swap matrix (' + cls.name + '):');
      for (const r of rows) console.log('    [' + r + ']');
      for (const y of hPts) {
        if (y[2] === 0) continue; // need beta != 0
        const gy = canon(mvec(M, y));
        const s = div(y[3], y[2]);
        if (gy[2] === 0) { otherCnt++; continue; }
        const s2 = div(gy[3], gy[2]);
        cnt++;
        if (s2 === negT[s]) minusCnt++;
        else if (s2 === s) sameCnt++;
        else otherCnt++;
        if (samples.length < 12 && s !== 0) samples.push(s + '->' + s2);
      }
      swapInfo = ' swap s-action: samples=' + cnt + ' s->-s:' + minusCnt + ' s->s:' + sameCnt + ' other:' + otherCnt + ' | ' + samples.join(' ');
      break; // one swap element is enough for the diagnostic
    }
  }
  console.log(cls.name + ' c=' + c + ' onLine=' + onLine + ' |Stab|=' + stab.length + ' swaps=' + swaps +
    ' nP=' + nOrb + ' expect=' + cls.expect + ' ' + (nOrb === cls.expect ? 'OK' : 'MISMATCH') +
    ' orbitSizes: ' + hsize + swapInfo);
}
console.log('diag63 q=' + q + ' done ms=' + (Date.now() - t0));