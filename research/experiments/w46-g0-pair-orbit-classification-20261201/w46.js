// w46: orbit classification law for the G0 (Heisenberg transvection group) action on point pairs of W(3,q)
// Verified classification: N-orbits on unordered pairs {a,b}, a,b != p0, are classified by
//   (pattern P1..P6; for P6 also t-class of gamma/(alpha*beta) up to sign, and collinear flag p0 in line(a,b)).
// Corollary: #orbits = q+4 (odd q), 2q+3 (even q). P1..P5 are single orbits; empty orbits are exactly the 2 (P1, P2).
'use strict';
const fs = require('fs');
function makeCtx(q) {
  let P, DEG, modpoly;
  if ([3,5,7,11,13,17,19,23,29,31].includes(q)) { P = q; DEG = 1; }
  else if (q === 2) { P = 2; DEG = 1; }
  else if (q === 4) { P = 2; DEG = 2, modpoly = [1,1,1]; }
  else if (q === 8) { P = 2; DEG = 3, modpoly = [1,1,0,1]; }
  else if (q === 9) { P = 3; DEG = 2, modpoly = [1,0,1]; }
  else if (q === 16) { P = 2; DEG = 4, modpoly = [1,1,0,0,1]; }
  else if (q === 25) { P = 5; DEG = 2, modpoly = [2,0,1]; }
  else if (q === 27) { P = 3; DEG = 3, modpoly = [1,2,1]; }
  else throw new Error('unsupported q ' + q);
  const digits = (x) => { const d = []; for (let i = 0; i < DEG; i++) { d.push(x % P); x = Math.floor(x / P); } return d; };
  const fromDigits = (d) => { let v = 0; for (let i = DEG - 1; i >= 0; i--) v = v * P + d[i]; return v; };
  const addT = [], subT = [], mulT = [], negT = new Array(q).fill(0), invT = new Array(q).fill(0);
  for (let a = 0; a < q; a++) { addT.push(new Array(q).fill(0)); subT.push(new Array(q).fill(0)); mulT.push(new Array(q).fill(0)); }
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
    const da = digits(a), db = digits(b);
    addT[a][b] = fromDigits(da.map((x, i) => (x + db[i]) % P));
    subT[a][b] = fromDigits(da.map((x, i) => (x - db[i] + P) % P));
  }
  for (let a = 0; a < q; a++) negT[a] = subT[0][a];
  if (DEG === 1) { for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = (a * b) % q; }
  else {
    const pmul = (a, b) => {
      const da = digits(a), db = digits(b); const r = new Array(2 * DEG).fill(0);
      for (let i = 0; i < DEG; i++) for (let j = 0; j < DEG; j++) r[i + j] = (r[i + j] + da[i] * db[j]) % P;
      for (let i = r.length - 1; i >= DEG; i--) { const c = r[i]; if (c === 0) continue; for (let j = 0; j <= DEG; j++) r[i - DEG + j] = (r[i - DEG + j] - c * modpoly[j] + c * P * P) % P; }
      return fromDigits(r.slice(0, DEG));
    };
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = pmul(a, b);
  }
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) invT[a] = b; }
  for (let a = 1; a < q; a++) if (invT[a] === 0) throw new Error('no inverse ' + a);
  const add = (a, b) => addT[a][b], sub = (a, b) => subT[a][b], mul = (a, b) => mulT[a][b], div = (a, b) => mulT[a][invT[b]], neg = (a) => negT[a];
  const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));
  const reps = [];
  { const rec = (pos, v) => { if (pos === 4) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) reps.push(v.slice()); return; } for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); } }; rec(0, [0,0,0,0]); }
  const NP = reps.length;
  if (NP !== q*q*q + q*q + q + 1) throw new Error('NP mismatch');
  const ridx = new Map();
  for (let i = 0; i < NP; i++) ridx.set(reps[i].join(','), i);
  const canonIdx = (vin) => { const v = [vin[0], vin[1], vin[2], vin[3]]; let k = 0; while (v[k] === 0) k++; if (v[k] !== 1) { const iv = invT[v[k]]; for (let i = 0; i < 4; i++) v[i] = mulT[v[i]][iv]; } return ridx.get(v.join(',')); };
  const vadd = (u, w) => [add(u[0],w[0]), add(u[1],w[1]), add(u[2],w[2]), add(u[3],w[3])];
  const vscale = (c, u) => [mul(c,u[0]), mul(c,u[1]), mul(c,u[2]), mul(c,u[3])];
  const transvectionPerm = (u) => {
    const perm = new Int32Array(NP);
    for (let i = 0; i < NP; i++) { const p = reps[i], b = Bfv(p, u); perm[i] = b === 0 ? i : canonIdx(vadd(p, vscale(b, u))); }
    return perm;
  };
  return { q, P, NP, reps, p0v: reps[0], Bfv, add, sub, mul, div, neg, canonIdx, invT, transvectionPerm };
}
function rankOf(ctx, vecs) {
  const { add, mul, sub, invT } = ctx;
  const rows = vecs.map(v => v.slice());
  let r = 0;
  for (let c = 0; c < 4 && r < rows.length; c++) {
    let piv = -1;
    for (let i = r; i < rows.length; i++) if (rows[i][c] !== 0) { piv = i; break; }
    if (piv < 0) continue;
    [rows[r], rows[piv]] = [rows[piv], rows[r]];
    const iv = invT[rows[r][c]];
    rows[r] = rows[r].map(x => mul(x, iv));
    for (let i = 0; i < rows.length; i++) if (i !== r && rows[i][c] !== 0) { const f = rows[i][c]; rows[i] = rows[i].map((x, j) => sub(x, mul(f, rows[r][j]))); }
    r++;
  }
  return r;
}
function run(q) {
  const t0 = Date.now();
  const ctx = makeCtx(q);
  const { NP, reps, p0v, Bfv, add, sub, mul, div, neg } = ctx;
  const gens = [];
  for (const u of reps) if (Bfv(p0v, u) === 0) gens.push(ctx.transvectionPerm(u));
  const nGens = gens.length;
  const label = new Int32Array(NP * NP).fill(-1);
  const pairId = (a, b) => a < b ? a * NP + b : b * NP + a;
  let nOrb = 0;
  const orbitInfo = [];
  for (let a = 1; a < NP; a++) for (let b = a + 1; b < NP; b++) {
    const id = a * NP + b;
    if (label[id] >= 0) continue;
    const lab = nOrb++;
    const stack = [id]; label[id] = lab;
    let size = 0, minA = a, minB = b;
    const ivData = classifyPair(a, b);
    while (stack.length) {
      const cur = stack.pop(); const A = (cur / NP) | 0, Bb = cur % NP;
      const aa = Math.min(A, Bb), bb = Math.max(A, Bb);
      if (aa * NP + bb < minA * NP + minB) { minA = aa; minB = bb; }
      size++;
      for (let gi = 0; gi < gens.length; gi++) {
        const g = gens[gi];
        const nid = pairId(g[A], g[Bb]);
        if (label[nid] < 0) { label[nid] = lab; stack.push(nid); }
      }
    }
    orbitInfo.push({ lab, size, minRep: [minA, minB], ...ivData });
  }
  // full classification sweep: purity + orbits-per-key + per-key size check
  const keyOrbits = new Map(), keyPairs = new Map();
  let impure = 0; const seen = new Map();
  for (let a = 1; a < NP; a++) for (let b = a + 1; b < NP; b++) {
    const lab = label[a * NP + b];
    const cl = classifyPair(a, b);
    if (!seen.has(lab)) seen.set(lab, cl.key);
    else if (seen.get(lab) !== cl.key) impure++;
    if (!keyOrbits.has(cl.key)) { keyOrbits.set(cl.key, new Set()); keyPairs.set(cl.key, 0); }
    keyOrbits.get(cl.key).add(lab); keyPairs.set(cl.key, keyPairs.get(cl.key) + 1);
  }
  const multi = [...keyOrbits.entries()].filter(([k, s]) => s.size !== 1);
  const keySizes = new Map();
  for (const o of orbitInfo) keySizes.set(o.key, (keySizes.get(o.key) || 0) + o.size);
  const sizeMismatch = [...keyPairs.entries()].filter(([k, n]) => (keySizes.get(k) || 0) !== n);
  const perPattern = {};
  for (const o of orbitInfo) { perPattern[o.pat] = perPattern[o.pat] || { orbits: 0, pairs: 0 }; perPattern[o.pat].orbits++; perPattern[o.pat].pairs += o.size; }
  const law = (q % 2 === 1) ? q + 4 : 2 * q + 3;
  const p6 = orbitInfo.filter(o => o.pat === 'P6');
  const tclasses = new Set(p6.map(o => o.tclass));
  const lines = [];
  lines.push(`q=${q} NP=${NP} gens=${nGens} pair-orbits=${nOrb} law(q${q % 2 === 1 ? 'odd' : 'even'})=${law} match=${nOrb === law} ms=${Date.now() - t0}`);
  for (const pat of ['P1','P2','P3','P4','P5','P6']) if (perPattern[pat]) lines.push(`  ${pat}: orbits=${perPattern[pat].orbits} pairs=${perPattern[pat].pairs}`);
  lines.push(`  full-sweep: impure-pairs=${impure} orbits-per-key!=1=${multi.length} size-mismatch-keys=${sizeMismatch.length}`);
  lines.push(`  P6: orbits=${p6.length} tclasses=${tclasses.size} expected=${q % 2 === 1 ? (q - 1) / 2 : q - 1}`);
  const empty = orbitInfo.filter(o => o.pat === 'P1' || o.pat === 'P2').map(o => `(${o.minRep[0]},${o.minRep[1]})`).join(' ');
  lines.push(`  empty-orbit reps: ${empty}`);
  lines.push(`  total-pairs-check: ${[...keyPairs.values()].reduce((s, v) => s + v, 0) === NP * (NP - 1) / 2 - (NP - 1)}`);
  // per-orbit table: lab, minRep, size, pattern, tclass, collinear
  for (const o of orbitInfo) lines.push(`  ORB lab=${o.lab} rep=${o.minRep[0]},${o.minRep[1]} size=${o.size} pat=${o.pat} tclass=${o.tclass} coll=${o.collinear}`);
  fs.writeFileSync(`/home/user/kfast48/outputs/w46_q${q}_orbits.txt`, lines.join('\n') + '\n');
  console.log(lines.join('\n'));
  function classifyPair(a, b) {
    const av = reps[a], bv = reps[b];
    const alpha = Bfv(p0v, av), beta = Bfv(p0v, bv), gamma = Bfv(av, bv);
    const k0 = (alpha === 0 ? 1 : 0) + (beta === 0 ? 1 : 0);
    let pat, tclass = '-', collinear = '-';
    if (k0 === 2) pat = gamma === 0 ? 'P3' : 'P2';
    else if (k0 === 1) pat = gamma === 0 ? 'P1' : 'P4';
    else pat = gamma === 0 ? 'P5' : 'P6';
    if (pat === 'P6') {
      const t = div(gamma, mul(alpha, beta)); const nt = neg(t);
      tclass = t <= nt ? t : nt;
      collinear = rankOf(ctx, [p0v, av, bv]) === 2 ? 'coll' : 'nc';
    }
    return { pat, tclass, collinear, key: pat + '|' + tclass + '|' + collinear };
  }
}
const qs = process.argv.slice(2).map(Number);
for (const q of qs) run(q);