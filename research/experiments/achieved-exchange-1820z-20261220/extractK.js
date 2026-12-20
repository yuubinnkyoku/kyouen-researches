'use strict';
// extractK.js — k-parameterized achieved-form set extractor (EK env var; default 24).
// For one spot, enumerate all C(102,5) 5-subsets (BigInt exact, same
// incremental min/max 5-fold loop as prescan44.js spotScan), collect the
// set of distinct box5 values, and identify the achieved universe forms
// (51 atoms, 5304 forms). Usage: node extract25.js A B > out.json
const fs = require('fs');
const { model_points } = require('./model.js');
const K = Number(process.env.EK || 24);
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const z = [BigInt(A), BigInt(B)]; let x = 1n, y = 0n;
    for (let i = 0; i < 2 * r; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; }
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (y - x));
    names.push('g' + (2 * r)); vals.push(np * (y + x));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}
function atomName(i) { return i === 2 * K ? '1' : (i % 2 === 0 ? 'f' : 'g') + (2 * (Math.floor(i / 2) + 1)); }
function universe() {
  const forms = [];
  for (let i = 0; i <= 2 * K; i++) {
    for (const s of [1, -1]) {
      forms.push({ i, j: -1, si: s, sj: 0, single: true, coef: 1 });
      forms.push({ i, j: i, si: s, sj: s, single: true, coef: 2 });
    }
  }
  for (let i = 0; i <= 2 * K; i++) for (let j = i + 1; j <= 2 * K; j++) {
    for (const [si, sj] of [[1, 1], [1, -1], [-1, 1], [-1, -1]])
      forms.push({ i, j, si, sj, single: false, coef: 0 });
  }
  return forms;
}
function formName(f, names) {
  if (f.single && f.coef === 1) return (f.si > 0 ? '+' : '-') + names[f.i];
  if (f.single && f.coef === 2) return (f.si > 0 ? '+' : '-') + '2' + names[f.i];
  return (f.si > 0 ? '+' : '-') + names[f.i] + (f.sj > 0 ? '+' : '-') + names[f.j];
}
const [A, B] = [Number(process.argv[2]), Number(process.argv[3])];
const pts = model_points(K, A, B);
const at = atoms(A, B);
const U = pts.map(p => p[0] - p[1]);
const V = pts.map(p => p[0] + p[1]);
const n = 4 * K + 2; // 102
const values = new Set();
const u = U, v = V;
for (let a = 0; a < n - 4; a++) { const ua0 = u[a], va0 = v[a];
  for (let b = a + 1; b < n - 3; b++) { const ub = u[b], vb = v[b];
    const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub;
    const vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
    for (let c = b + 1; c < n - 2; c++) { const uc = u[c], vc = v[c];
      const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc;
      const vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
      for (let d = c + 1; d < n - 1; d++) { const ud = u[d], vd = v[d];
        const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud;
        const vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
        for (let e = d + 1; e < n; e++) { const ue = u[e], ve = v[e];
          const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue;
          const vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
          const us = uh - ul, vs = vh - vl;
          values.add(us > vs ? us : vs);
        } } } } }
const forms = universe();
const achieved = [];
let miss = 0;
for (const f of forms) {
  const val = at.vals[f.i] * BigInt(f.si) +
    (f.j >= 0 && f.j !== f.i ? at.vals[f.j] * BigInt(f.sj) :
      (f.j === f.i ? at.vals[f.i] * BigInt(f.sj) : 0n));
  if (values.has(val)) achieved.push(formName(f, at.names));
  else miss++;
}
achieved.sort();
const out = { A, B, K, distinctValues: values.size, achievedCount: achieved.length, unachievedCount: miss, achievedForms: achieved };
console.log(JSON.stringify(out));
