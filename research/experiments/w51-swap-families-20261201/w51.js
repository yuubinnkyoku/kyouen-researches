'use strict';
// w51: universal swap-element families for G0 pair keys (K1522).
// Setting identical to w50/K1521: G0 = K⋊L, l fixes e1,p0 pointwise and acts by M in SL(2,q)
// on X = <e0,e2>; kappa(c0,c2,x3): e0->e0+c0 p0, e1->e1-c2 e0+c0 e2+x3 p0, e2->e2+c2 p0.
// Swap of an unordered pair {a,b} is an element g with g(a)~b and g(b)~a.
//
// Derived families (universal, char-2 condition for P6):
//   P1, P4: no swap element (K1521 O2).
//   P2 {e2,e0}:      kappa(0,0,x3), M=[[0,b],[c,0]], bc=-1.        size q(q-1)
//   P3 {e2,e2+p0}:   kappa(c0,-1,x3), M=[[-1,0],[c,-1]].          size q^3
//   P5 {e1,e1+e2}:   kappa(-1,0,0), M=[[-1,0],[c,-1]].            size q
//   P6coll {e1,e1+t p0}:   only char 2: kappa(0,0,t), any M in SL(2,q).  size q(q^2-1)
//   P6nc {e1,e1+e2+t p0}:  only char 2: kappa(-1,0,t), M=[[-1,0],[c,-1]]. size q
// The stabilizer of the ordered pair is normal of index <= 2 in the unordered
// stabilizer, so swap in {0,fix}; with exact swap sizes and |Stab_unordered|
// (K1521) this yields ordered stabilizers as a theorem.
// Verifies per q: (1) every family element exchanges the rep pair,
// (2) full-enumeration swap count == family size (hence set equality).
// Usage: node w51.js [q ...]   (default 2 3 4 5 7 8 9 11 13)

function makeField(q) {
  let p, k, modPoly = null;
  if ([2, 3, 5, 7, 11, 13].includes(q)) { p = q; k = 1; }
  else if (q === 4) { p = 2; k = 2; modPoly = [1, 1, 1]; }
  else if (q === 8) { p = 2; k = 3; modPoly = [1, 0, 1, 1]; }
  else if (q === 9) { p = 3; k = 2; modPoly = [1, 0, 1]; }
  else throw new Error('unsupported q ' + q);
  const MUL = new Int32Array(q * q), ADD = new Int32Array(q * q), NEG = new Int32Array(q), INV = new Int32Array(q);
  if (k === 1) {
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) { MUL[a * q + b] = (a * b) % q; ADD[a * q + b] = (a + b) % q; }
    for (let a = 0; a < q; a++) NEG[a] = (q - a) % q;
  } else {
    const digits = (e) => { const d = []; for (let i = 0; i < k; i++) d.push(Math.floor(e / Math.pow(p, i)) % p); return d; };
    const pack = (d) => d.reduce((s, c, i) => s + c * Math.pow(p, i), 0);
    const polyMulMod = (a, b) => { const c = new Array(2 * k).fill(0);
      for (let i = 0; i < k; i++) for (let j = 0; j < k; j++) c[i + j] = (c[i + j] + a[i] * b[j]) % p;
      for (let d = 2 * k - 1; d >= k; d--) { const t = c[d]; c[d] = 0;
        if (t !== 0) for (let i = 0; i < k; i++) c[d - k + i] = (c[d - k + i] + t * (p - modPoly[i])) % p; }
      c.length = k; return c; };
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
      MUL[a * q + b] = pack(polyMulMod(digits(a), digits(b)));
      ADD[a * q + b] = pack(digits(a).map((d, i) => (d + digits(b)[i]) % p)); }
    for (let a = 0; a < q; a++) { let s = 0, aa = a;
      for (let i = 0; i < k; i++) { s += ((p - (aa % p)) % p) * Math.pow(p, i); aa = Math.floor(aa / p); } NEG[a] = s; }
  }
  INV[0] = 0;
  for (let a = 1; a < q; a++) for (let b = 1; b < q; b++) if (MUL[a * q + b] === 1) { INV[a] = b; break; }
  return { MUL, ADD, NEG, INV, mul: (a, b) => MUL[a * q + b], add: (a, b) => ADD[a * q + b],
    neg: (a) => NEG[a], inv: (a) => INV[a], q, p, k };
}

function runQ(q) {
  const F = makeField(q);
  const { mul, add, neg, inv } = F;
  const LOG = []; const log = (s) => LOG.push(s);
  log('q=' + q + (F.k > 1 ? ' (char ' + F.p + '^' + F.k + ')' : ' (prime)'));
  const canonV = (v) => { for (let i = 0; i < 4; i++) if (v[i] !== 0) { const iv = inv(v[i]);
    return [mul(v[0], iv), mul(v[1], iv), mul(v[2], iv), mul(v[3], iv)]; } throw new Error('zero'); };

  // reps (same as w50)
  const reps = [];
  const addRep = (name, a, b) => reps.push({ name, a, b });
  addRep('P1', canonV([0, 0, 1, 0]), canonV([0, 1, 0, 0]));
  addRep('P2', canonV([0, 0, 1, 0]), canonV([1, 0, 0, 0]));
  addRep('P3', canonV([0, 0, 1, 0]), canonV([0, 0, 1, 1]));
  addRep('P4', canonV([0, 0, 1, 0]), canonV([1, 1, 0, 0]));
  addRep('P5', canonV([0, 1, 0, 0]), canonV([0, 1, 1, 0]));
  const tclassKey = (t) => Math.min(t, F.NEG[t]) + ':' + Math.max(t, F.NEG[t]);
  const tcMap = new Map();
  for (let t = 1; t < q; t++) { const tc = tclassKey(t); if (!tcMap.has(tc)) tcMap.set(tc, t); }
  for (const [tc, t] of tcMap) {
    addRep('P6coll[t=' + tc + ']', canonV([0, 1, 0, 0]), canonV([0, 1, 0, t]));
    addRep('P6nc[t=' + tc + ']', canonV([0, 1, 0, 0]), canonV([0, 1, 1, t]));
  }
  const nR = reps.length;
  const even = (F.p === 2);
  const NM1 = F.NEG[1]; // -1

  // family generator: yields [a,b,c,d, c0,c2,x3]
  function* family(ri) {
    const r = reps[ri];
    if (r.name === 'P1' || r.name === 'P4') return;
    if (r.name === 'P2') {
      for (let b = 1; b < q; b++) { const c = F.NEG[inv(b)]; // bc = -1
        for (let x3 = 0; x3 < q; x3++) yield [0, b, c, 0, 0, 0, x3]; }
      return;
    }
    if (r.name === 'P3') {
      for (let c = 0; c < q; c++) for (let c0 = 0; c0 < q; c0++) for (let x3 = 0; x3 < q; x3++)
        yield [NM1, 0, c, NM1, c0, NM1, x3];
      return;
    }
    if (r.name === 'P5') {
      for (let c = 0; c < q; c++) yield [NM1, 0, c, NM1, NM1, 0, 0];
      return;
    }
    const m = /^P6(\w+)\[/.exec(r.name);
    const t = Number(r.name.split('=')[1].split(':')[0]);
    if (!even) return; // odd char: no swap
    if (m[1] === 'coll') {
      for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) {
        for (let dd = 0; dd < q; dd++) if (add(mul(a, dd), neg(mul(b, c))) === 1)
          yield [a, b, c, dd, 0, 0, t];
      }
      return;
    }
    for (let c = 0; c < q; c++) yield [NM1, 0, c, NM1, NM1, 0, t];
  }

  // build 4x4 g = l_M * kappa(c0,c2,x3) (row-major)
  function buildG(a, b, c, d, c0, c2, x3) {
    const L = [a, 0, b, 0, 0, 1, 0, 0, c, 0, d, 0, 0, 0, 0, 1];
    const K = [1, F.NEG[c2], 0, 0, 0, 1, 0, 0, 0, c0, 1, 0, c0, x3, c2, 1];
    const G = new Int32Array(16);
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
      let s = 0;
      for (let m2 = 0; m2 < 4; m2++) s = add(s, mul(L[i * 4 + m2], K[m2 * 4 + j]));
      G[i * 4 + j] = s;
    }
    return G;
  }
  function apply(G, v) {
    const r = [0, 0, 0, 0];
    for (let i = 0; i < 4; i++) r[i] = add(add(mul(G[i * 4], v[0]), mul(G[i * 4 + 1], v[1])),
      add(mul(G[i * 4 + 2], v[2]), mul(G[i * 4 + 3], v[3])));
    return r;
  }
  const canonArr = (v) => { const w = canonV(v); return w[0] + q * w[1] + q * q * w[2] + q * q * q * w[3]; };
  const pa = reps.map(r => canonArr(r.a)), pb = reps.map(r => canonArr(r.b));
  const paV = reps.map(r => r.a), pbV = reps.map(r => r.b);

  // (1) every family element exchanges the rep pair
  let famOK = true; const famSizes = new Int32Array(nR);
  for (let ri = 0; ri < nR; ri++) {
    let n = 0, bad = 0;
    for (const f of family(ri)) {
      n++;
      const G = buildG(f[0], f[1], f[2], f[3], f[4], f[5], f[6]);
      const sa = canonArr(apply(G, paV[ri])), sb = canonArr(apply(G, pbV[ri]));
      if (!(sa === pb[ri] && sb === pa[ri])) bad++;
    }
    famSizes[ri] = n;
    if (bad > 0) { famOK = false; log('  ' + reps[ri].name + ': family BAD ' + bad + '/' + n); }
  }

  // (2) full enumeration swap counts == family sizes
  const swapCnt = new Int32Array(nR);
  const Lflat = [];
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    if (add(mul(a, d), F.NEG[mul(b, c)]) !== 1) continue;
    Lflat.push([a, 0, b, 0, 0, 1, 0, 0, c, 0, d, 0, 0, 0, 0, 1]);
  }
  const Kflat = [];
  for (let c0 = 0; c0 < q; c0++) for (let c2 = 0; c2 < q; c2++) for (let x3 = 0; x3 < q; x3++) {
    Kflat.push([1, F.NEG[c2], 0, 0, 0, 1, 0, 0, 0, c0, 1, 0, c0, x3, c2, 1]);
  }
  const G = new Int32Array(16);
  for (const l of Lflat) for (const K of Kflat) {
    for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
      let s = 0;
      for (let m2 = 0; m2 < 4; m2++) s = add(s, mul(l[i * 4 + m2], K[m2 * 4 + j]));
      G[i * 4 + j] = s;
    }
    for (let ri = 0; ri < nR; ri++) {
      const sa = canonArr(apply(G, paV[ri])), sb = canonArr(apply(G, pbV[ri]));
      if (sa === pb[ri] && sb === pa[ri]) swapCnt[ri]++;
    }
  }
  let allOK = famOK;
  for (let ri = 0; ri < nR; ri++) {
    const ok = swapCnt[ri] === famSizes[ri];
    if (!ok) allOK = false;
    log('  ' + reps[ri].name + ': enumerated swap=' + swapCnt[ri] + ' family size=' + famSizes[ri] + (ok ? ' OK' : ' **FAIL**'));
  }
  log('  SWAPFAM=' + (allOK ? 'PASS' : 'FAIL'));
  return LOG.join('\n');
}

const qs = (process.argv.length > 2 ? process.argv.slice(2).map(Number) : [2, 3, 4, 5, 7, 8, 9, 11, 13]);
for (const q of qs) console.log(runQ(q) + '\n');
