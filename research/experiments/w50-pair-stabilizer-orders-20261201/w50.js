'use strict';
// w50: per-key pair-stabilizer orders of G0 = P0 = K semidirect L on W(3,q) pencil-family pairs.
// Kit for K1521. Setting follows K1505/K1507/K1511/K1516(w49):
//   B(u,w) = u0*w2 + u1*w3 - u2*w0 - u3*w1, p0 = e3,
//   G0 = N = P0 = K⋊L (K1516-w49, universal), |G0| = q^4(q^2-1),
//   K = {kappa(c0,c2,x3)} (|K| = q^3), L = {liftL(M) : M in SL(2,q)} (|L| = q(q^2-1)).
// Every element of G0 is uniquely l*kappa (|K cap L| = 1, w49).
// Verifies for each key (P1..P6 with t-class/collinear split, K1507 conventions):
//   |Stab_G0({a,b})| of one representative unordered pair, split into fix/swap counts;
//   point stabilizers Stab(e2), Stab(e1), Stab(p0);
//   the global identity  sum_keys |G0|/|Stab| = C(q^3+q^2+q, 2);
//   the empirical swap law: swap in {0, fix}.
// Closed forms checked (K1521 corollary):
//   P1: q(q-1), P2: 2q(q-1), P3: 2q^3, P4: q, P5: 2q,
//   P6coll: q(q^2-1) (odd q) / 2q(q^2-1) (even q), P6nc: q (odd) / 2q (even).
// Usage: node w50.js [q ...]   (default: 2 3 4 5 7 8 9 11)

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
  { let bad = 0;
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) { if (add(a, neg(a)) !== 0) bad++; if (a !== 0 && mul(a, inv(a)) !== 1) bad++; }
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) {
      if (mul(a, add(b, c)) !== add(mul(a, b), mul(a, c))) bad++; }
    log('  field axioms (assoc/distrib/neg/inv): ' + (bad === 0 ? 'OK' : bad + ' FAILS')); }
  const canonP = (v) => { for (let i = 0; i < 4; i++) if (v[i] !== 0) { const iv = inv(v[i]);
    return mul(v[0], iv) + q * mul(v[1], iv) + q * q * mul(v[2], iv) + q * q * q * mul(v[3], iv); } throw new Error('zero'); };
  const E1 = [0, 1, 0, 0], E2 = [0, 0, 1, 0], P0v = [0, 0, 0, 1];
  const reps = [];
  const addRep = (name, a, b, pred) => reps.push({ name, a, b: canonP(b), pred });
  addRep('P1', canonP(E2), E1, q * (q - 1));
  addRep('P2', canonP(E2), [1, 0, 0, 0], 2 * q * (q - 1));
  addRep('P3', canonP(E2), [0, 0, 1, 1], 2 * q * q * q);
  addRep('P4', canonP(E2), [1, 1, 0, 0], q);
  addRep('P5', canonP(E1), [0, 1, 1, 0], 2 * q);
  const tclassKey = (t) => Math.min(t, F.NEG[t]) + ':' + Math.max(t, F.NEG[t]);
  const tcMap = new Map();
  for (let t = 1; t < q; t++) { const tc = tclassKey(t); if (!tcMap.has(tc)) tcMap.set(tc, t); }
  const even = (F.p === 2);
  const predColl = even ? 2 * q * (q * q - 1) : q * (q * q - 1);
  const predNc = even ? 2 * q : q;
  for (const [tc, t] of tcMap) {
    addRep('P6coll[t=' + tc + ']', canonP(E1), [0, 1, 0, t], predColl);
    addRep('P6nc[t=' + tc + ']', canonP(E1), [0, 1, 1, t], predNc); }
  const nR = reps.length;
  log('  keys=' + (5 + 2 * tcMap.size) + ' (orbit-count law ' + (even ? '2q+3' : 'q+4') + ' expect ' + (even ? 2 * q + 3 : q + 4) + ') tclasses=' + tcMap.size);
  const repA = reps.map(r => r.a), repB = reps.map(r => r.b);
  const fixCnt = new Int32Array(nR), swapCnt = new Int32Array(nR);
  const ptA = [canonP(E2), canonP(E1), canonP(P0v)];
  const ptFix = new Int32Array(3);
  const Lflat = [];
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) for (let c = 0; c < q; c++) for (let d = 0; d < q; d++) {
    if (add(mul(a, d), F.NEG[mul(b, c)]) !== 1) continue;
    const f = new Int32Array(16);
    const cols = [[a, 0, c, 0], [0, 1, 0, 0], [b, 0, d, 0], [0, 0, 0, 1]];
    for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) f[i * 4 + j] = cols[j][i];
    Lflat.push(f);
  }
  log('  |L|=' + Lflat.length + ' expect q(q^2-1)=' + (q * (q * q - 1)));
  const Kflat = [];
  for (let c0 = 0; c0 < q; c0++) for (let c2 = 0; c2 < q; c2++) for (let x3 = 0; x3 < q; x3++) {
    const f = new Int32Array(16);
    const cols = [[1, 0, 0, c0], [F.NEG[c2], 1, c0, x3], [0, 0, 1, c2], [0, 0, 0, 1]];
    for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) f[i * 4 + j] = cols[j][i];
    Kflat.push(f);
  }
  log('  |K|=' + Kflat.length + ' expect q^3=' + (q * q * q));
  const expG = q * q * q * q * (q * q - 1);
  const NP = q * q * q + q * q + q;
  let gcount = 0;
  const G = new Int32Array(16);
  const unp = (pa) => [pa % q, Math.floor(pa / q) % q, Math.floor(pa / (q * q)) % q, Math.floor(pa / (q * q * q)) % q];
  const repAV = [], repBV = [];
  for (let ri = 0; ri < nR; ri++) { repAV.push(unp(repA[ri])); repBV.push(unp(repB[ri])); }
  const ptAV = [unp(ptA[0]), unp(ptA[1]), unp(ptA[2])];
  for (const l of Lflat) {
    for (const kf of Kflat) {
      for (let i = 0; i < 4; i++) {
        const l0 = l[i * 4], l1 = l[i * 4 + 1], l2 = l[i * 4 + 2], l3 = l[i * 4 + 3];
        G[i * 4] = add(add(mul(l0, kf[0]), mul(l1, kf[4])), add(mul(l2, kf[8]), mul(l3, kf[12])));
        G[i * 4 + 1] = add(add(mul(l0, kf[1]), mul(l1, kf[5])), add(mul(l2, kf[9]), mul(l3, kf[13])));
        G[i * 4 + 2] = add(add(mul(l0, kf[2]), mul(l1, kf[6])), add(mul(l2, kf[10]), mul(l3, kf[14])));
        G[i * 4 + 3] = add(add(mul(l0, kf[3]), mul(l1, kf[7])), add(mul(l2, kf[11]), mul(l3, kf[15])));
      }
      gcount++;
      for (let ri = 0; ri < nR; ri++) {
        const pa = repA[ri], pb = repB[ri], av = repAV[ri], bv = repBV[ri];
        let r0 = add(add(mul(G[0], av[0]), mul(G[1], av[1])), add(mul(G[2], av[2]), mul(G[3], av[3])));
        let r1 = add(add(mul(G[4], av[0]), mul(G[5], av[1])), add(mul(G[6], av[2]), mul(G[7], av[3])));
        let r2 = add(add(mul(G[8], av[0]), mul(G[9], av[1])), add(mul(G[10], av[2]), mul(G[11], av[3])));
        let r3 = add(add(mul(G[12], av[0]), mul(G[13], av[1])), add(mul(G[14], av[2]), mul(G[15], av[3])));
        let s = 0; { const arr = [r0, r1, r2, r3]; for (let i = 0; i < 4; i++) if (arr[i] !== 0) {
          const iv = inv(arr[i]); s = mul(r0, iv) + q * mul(r1, iv) + q * q * mul(r2, iv) + q * q * q * mul(r3, iv); break; } }
        r0 = add(add(mul(G[0], bv[0]), mul(G[1], bv[1])), add(mul(G[2], bv[2]), mul(G[3], bv[3])));
        r1 = add(add(mul(G[4], bv[0]), mul(G[5], bv[1])), add(mul(G[6], bv[2]), mul(G[7], bv[3])));
        r2 = add(add(mul(G[8], bv[0]), mul(G[9], bv[1])), add(mul(G[10], bv[2]), mul(G[11], bv[3])));
        r3 = add(add(mul(G[12], bv[0]), mul(G[13], bv[1])), add(mul(G[14], bv[2]), mul(G[15], bv[3])));
        let s2 = 0; { const arr = [r0, r1, r2, r3]; for (let i = 0; i < 4; i++) if (arr[i] !== 0) {
          const iv = inv(arr[i]); s2 = mul(r0, iv) + q * mul(r1, iv) + q * q * mul(r2, iv) + q * q * q * mul(r3, iv); break; } }
        if (s === pa && s2 === pb) fixCnt[ri]++;
        else if (s === pb && s2 === pa) swapCnt[ri]++;
      }
      for (let pi = 0; pi < 3; pi++) {
        const pa = ptA[pi], av = ptAV[pi];
        const r0 = add(add(mul(G[0], av[0]), mul(G[1], av[1])), add(mul(G[2], av[2]), mul(G[3], av[3])));
        const r1 = add(add(mul(G[4], av[0]), mul(G[5], av[1])), add(mul(G[6], av[2]), mul(G[7], av[3])));
        const r2 = add(add(mul(G[8], av[0]), mul(G[9], av[1])), add(mul(G[10], av[2]), mul(G[11], av[3])));
        const r3 = add(add(mul(G[12], av[0]), mul(G[13], av[1])), add(mul(G[14], av[2]), mul(G[15], av[3])));
        let s = 0; { const arr = [r0, r1, r2, r3]; for (let i = 0; i < 4; i++) if (arr[i] !== 0) {
          const iv = inv(arr[i]); s = mul(r0, iv) + q * mul(r1, iv) + q * q * mul(r2, iv) + q * q * q * mul(r3, iv); break; } }
        if (s === pa) ptFix[pi]++;
      }
    }
  }
  log('  enumerated g=l*kappa count=' + gcount + ' expect q^4(q^2-1)=' + expG + (gcount === expG ? ' OK' : ' FAIL') + ' (uniqueness l*k: w49 |K cap L|=1)');
  let sumSizes = 0, allOK = true, swapLawOK = true, orbCount = 0;
  for (let ri = 0; ri < nR; ri++) {
    const r = reps[ri];
    const stab = fixCnt[ri] + swapCnt[ri];
    const size = expG / stab;
    const ok = stab === r.pred;
    if (!ok) allOK = false;
    if (!(swapCnt[ri] === 0 || swapCnt[ri] === fixCnt[ri])) swapLawOK = false;
    sumSizes += size; orbCount++;
    log('  ' + r.name + ': |Stab|=' + stab + ' (pred ' + r.pred + (ok ? ' OK' : ' **FAIL**') + ') fix=' + fixCnt[ri] + ' swap=' + swapCnt[ri] + ' orbit=|G0|/|Stab|=' + size + ' ordered-stab=fix');
  }
  const total = NP * (NP - 1) / 2;
  log('  orbit count=' + orbCount + ' sum of orbit sizes=' + sumSizes + ' C(NP,2)=' + total + (sumSizes === total ? ' OK' : ' FAIL'));
  log('  swap in {0,fix} law: ' + (swapLawOK ? 'all OK' : 'FAIL'));
  const ptPred = [q * q * q * (q - 1), q * (q * q - 1), expG];
  const ptNames = ['e2', 'e1', 'p0'];
  let ptOK = true;
  for (let pi = 0; pi < 3; pi++) {
    log('  Stab(' + ptNames[pi] + ')=' + ptFix[pi] + ' pred ' + ptPred[pi] + (ptFix[pi] === ptPred[pi] ? ' OK' : ' **FAIL**'));
    if (ptFix[pi] !== ptPred[pi]) ptOK = false; }
  log('  ALLSTAB=' + (allOK && ptOK ? 'PASS' : 'FAIL'));
  return LOG.join('\n');
}

const qs = (process.argv.length > 2 ? process.argv.slice(2).map(Number) : [2, 3, 4, 5, 7, 8, 9, 11]);
for (const q of qs) console.log(runQ(q) + '\n');