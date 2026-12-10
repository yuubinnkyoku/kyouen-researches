// span100_check.js: verify classes_M.json (profile_counter DUMP=1) against
// the surface class tables, span by span, for ALL spans <= 99.
//   (1,2,2)/(2,2,1): Pell surface K^2+W^2 = 2u^2-8 (surface_unify.js
//     enumeration), per-U comp split (4,6) forced.
//   (2,1,2): template k-table (b^2-kb+2a(k-a)+2=0, non-degenerate,
//     template_equation2.js parametrization). LAW (established by the
//     m=30/50/54 dumps as "span set = template span set" + span
//     coefficients (16,24), confirmed per-class at m=76 and m=100):
//     4 classes per template solution, each per-U (4,6).
//   (2,2,2) template (c[3]>0): 2 classes per template solution,
//     per-U (196,162,36,1) structure theorem (K2070).
//   (2,2,2) f' family (c[3]=0): Type M (rows 0,2 identical pairs) vs
//     fprime_enumerate2 surface (1 class per signed set {K,W}), Type O
//     (single equal pair) vs 2 classes per (D,u,d) solution, per-U (0,1);
//     plus the 2 published explicit exception classes (span 2, per-U (1,0)).
// Also checks n === M - span for every class and reconstructs
// T(1,2,2)/T(2,1,2)/f'/C/comp0/comp2 from the dump alone vs published.
// Usage: node span100_check.js <classes_M.json> [M]
'use strict';
const fs = require('fs');

// ---------- surface tables ----------
function surf122(UMAX) { // span -> #classes (K=0 -> 1, else 2 for +-K)
  const cls = new Map();
  for (let u = 1; u <= UMAX; u++) for (let K = 0; K <= 2 * UMAX; K++) {
    if ((K - u) % 2 !== 0) continue;
    const W2 = 2 * u * u - 8 - K * K;
    if (W2 <= 0) continue;
    const W = Math.round(Math.sqrt(W2));
    if (W * W !== W2 || (W - u) % 2 !== 0 || W === 0) continue;
    const Mp = Math.max(K, u, W), Mm = Math.max(-K, u, W);
    const sp = (Mp + Mm) / 2;
    if (!Number.isInteger(sp)) continue;
    cls.set(sp, (cls.get(sp) || 0) + (K === 0 ? 1 : 2));
  }
  return cls;
}
function surfM(UMAX) { // span -> #classes (1 per unordered signed set {K,W})
  const cls = new Map();
  for (let u = 1; u <= UMAX; u++) for (let K = -2 * UMAX; K <= 2 * UMAX; K++) {
    if (Math.abs(K - u) % 2 !== 0) continue;
    const W2 = 2 * u * u - 8 - K * K;
    if (W2 < 0) continue;
    const W0 = Math.round(Math.sqrt(W2));
    if (W0 * W0 !== W2) continue;
    for (const W of (W0 === 0 ? [0] : [W0, -W0])) {
      if ((W - u) % 2 !== 0) continue;
      if (K === W || K + W === 0) continue;
      if (K > W) continue;
      const Mp = Math.max(K, W, u), Mm = Math.max(-K, -W, u);
      const sp = (Mp + Mm) / 2;
      if (!Number.isInteger(sp)) continue;
      cls.set(sp, (cls.get(sp) || 0) + 1);
    }
  }
  return cls;
}
function surfO(UMAX) { // span -> #solutions (2 classes each)
  const cls = new Map();
  for (let d = 1; d <= UMAX; d++) for (let u = 1; u <= 2 * UMAX; u++) {
    const D2 = u * u + 8 * d * d + 8;
    const D = Math.round(Math.sqrt(D2));
    if (D * D !== D2) continue;
    for (const Ds of [D, -D]) {
      if ((Ds + u) % 2 !== 0) continue;
      const g = (4 * d - Ds - u) / 2;
      if (!Number.isInteger(g)) continue;
      const span = Math.max(4 * d, g + u) - Math.min(0, g);
      cls.set(span, (cls.get(span) || 0) + 1);
    }
  }
  return cls;
}
function ktable(KMAX) { // k -> #non-degenerate template solutions
  // template_equation2.js logic (verbatim parametrization): u = k-2a > 0,
  // 2u^2 >= k^2+8, w = k-2b, w^2 = 2u^2-k^2-8, w != 0 (non-degenerate).
  const s = new Map();
  for (let k = 3; k <= KMAX; k++) {
    const umin0 = Math.ceil(Math.sqrt((k * k + 8) / 2));
    const umin = (umin0 + k) % 2 !== 0 ? umin0 + 1 : umin0;
    for (let u = umin; u <= k; u += 2) {
      const a = (k - u) / 2;
      if (a < 0) break;
      const D = 2 * u * u - k * k - 8;
      if (D < 0) continue;
      const w = Math.round(Math.sqrt(D));
      if (w * w !== D) continue;
      if ((k - w) % 2 !== 0) continue;
      const b = (k - w) / 2;
      if (b < 0 || 2 * b > k) continue;
      if (w === 0) continue; // degenerate
      s.set(k, (s.get(k) || 0) + 1);
    }
  }
  return s;
}

// ---------- published tables ----------
const pub122 = { 3:4, 8:3, 9:2, 13:2, 15:2, 17:2, 18:2, 19:2, 21:4, 24:2, 30:2, 31:2, 32:2, 33:2, 35:2, 37:2, 43:2, 46:2, 47:4, 48:3, 50:2, 51:2, 53:2, 55:4, 57:4, 63:4, 68:2, 72:2, 73:4, 75:2, 76:2, 80:2, 81:2, 83:2, 87:2, 89:2, 91:2, 93:2, 96:2, 98:2, 99:6 };
const pubConst = { 76: { C: 1266, fp: 6476, T122: 27900 }, 100: { C: 2220, fp: 11416, T122: 48720 } };

// ---------- build surfaces with generous bounds + stability ----------
const s122 = surf122(300), sM = surfM(300), sO = surfO(300);
const s122b = surf122(130), sMb = surfM(130), sOb = surfO(130);
let stable = true;
for (const s of Array.from(new Set([...s122.keys(), ...s122b.keys()])).filter(x => x <= 99))
  if ((s122.get(s) || 0) !== (s122b.get(s) || 0)) stable = false;
for (const s of Array.from(new Set([...sM.keys(), ...sMb.keys()])).filter(x => x <= 99))
  if ((sM.get(s) || 0) !== (sMb.get(s) || 0)) stable = false;
for (const s of Array.from(new Set([...sO.keys(), ...sOb.keys()])).filter(x => x <= 99))
  if ((sO.get(s) || 0) !== (sOb.get(s) || 0)) stable = false;
console.log('surface tables UMAX=300 vs 130 stable <=99: ' + (stable ? 'PASS' : 'FAIL'));
let pubOk = true;
for (let s = 1; s <= 99; s++) if ((s122.get(s) || 0) !== (pub122[s] || 0)) { pubOk = false; console.log('  122 surface vs published MISMATCH at span ' + s); }
console.log('(1,2,2) surface <=99 vs published 41-span table: ' + (pubOk ? 'PASS' : 'FAIL'));
const sK = ktable(99);
let csum = 0; for (const [k, v] of sK) csum += v * (100 - k);
console.log('k-table: k entries=' + sK.size + ' total solutions=' + [...sK.values()].reduce((a, b) => a + b, 0) + ' 2*sum s(k)(100-k)=' + 2 * csum + ' (C(100)=2220 published: ' + (2 * csum === 2220 ? 'PASS' : 'FAIL') + ')');

// ---------- load dump ----------
const M = parseInt(process.argv[3] || process.argv[2].match(/classes_(\d+)/)?.[1] || '100', 10);
const d = JSON.parse(fs.readFileSync(process.argv[2] || 'output/classes_100.json', 'utf8'));
console.log('dump: classes_' + M + '.json entries=' + d.length);
let nOk = true;
for (const e of d) if (e.n !== M - e.span) { nOk = false; console.log('  n != ' + M + '-span at cls ' + e.cls + ' n=' + e.n + ' span=' + e.span); }
console.log('n === ' + M + ' - span for every class: ' + (nOk ? 'PASS (' + d.length + ')' : 'FAIL'));

// group
const g = { '1,2,2': new Map(), '2,2,1': new Map(), '2,1,2': new Map(), tpl: new Map(), M: new Map(), O: new Map(), exc: [] };
let perU_bad = [];
for (const e of d) {
  const rows = e.cls.split('|');
  const prof = rows.map(r => r.length ? r.split(',').length : 0).join(',');
  const rr = rows.map(r => r.split(',').map(Number));
  const perU = e.c.map(c => e.n === 0 ? -1 : c / e.n);
  if (prof === '1,2,2' || prof === '2,2,1') {
    g[prof].set(e.span, (g[prof].get(e.span) || 0) + 1);
    if (!(perU[0] === 4 && perU[1] === 6 && perU[2] === 0 && perU[3] === 0)) perU_bad.push(prof + ' ' + e.cls + ' perU=' + perU.join(','));
  } else if (prof === '2,1,2') {
    g['2,1,2'].set(e.span, (g['2,1,2'].get(e.span) || 0) + 1);
    if (!(perU[0] === 4 && perU[1] === 6 && perU[2] === 0 && perU[3] === 0)) perU_bad.push('2,1,2 ' + e.cls + ' perU=' + perU.join(','));
  } else if (prof === '2,2,2') {
    if (e.c[3] > 0) {
      g.tpl.set(e.span, (g.tpl.get(e.span) || 0) + 1);
      if (!(perU[0] === 196 && perU[1] === 162 && perU[2] === 36 && perU[3] === 1)) perU_bad.push('TPL ' + e.cls + ' perU=' + perU.join(','));
    } else {
      const S = rr.map(p => p[0] + p[1]);
      const eqs = [[0, 1], [0, 2], [1, 2]].filter(([i, j]) => S[i] === S[j]);
      if (eqs.length === 1 && eqs[0][0] === 0 && eqs[0][1] === 2 && rr[0].join() === rr[2].join()) {
        g.M.set(e.span, (g.M.get(e.span) || 0) + 1);
        if (!(perU[0] === 0 && perU[1] === 1 && perU[2] === 0)) perU_bad.push('M ' + e.cls + ' perU=' + perU.join(','));
      } else if (eqs.length === 1) {
        g.O.set(e.span, (g.O.get(e.span) || 0) + 1);
        if (!(perU[0] === 0 && perU[1] === 1 && perU[2] === 0)) perU_bad.push('O ' + e.cls + ' perU=' + perU.join(','));
      } else {
        g.exc.push(e.cls + ' span=' + e.span + ' perU=' + perU.join(','));
        if (!(perU[0] === 1 && perU[1] === 0 && perU[2] === 0 && perU[3] === 0)) perU_bad.push('EXC ' + e.cls + ' perU=' + perU.join(','));
      }
    }
  } else perU_bad.push('UNKNOWN PROF ' + e.cls);
}

// ---------- span table comparisons (spans <= min(99, M-1): a class with span s needs M >= s+1) ----------
const HI = Math.min(99, M - 1);
function cmp(name, dumpMap, pred, lo, hi) {
  let bad = 0, checked = 0;
  for (let s = lo; s <= hi; s++) {
    const p = pred(s), q = dumpMap.get(s) || 0;
    if (p === 0 && q === 0) continue;
    checked++;
    if (p !== q) { bad++; console.log('  ' + name + ' span ' + s + ': surface=' + p + ' dump=' + q + ' MISMATCH'); }
  }
  console.log(name + ' span table ' + lo + '..' + hi + ': ' + (bad === 0 ? 'PASS (' + checked + ' spans)' : 'FAIL(' + bad + ')'));
  return bad === 0;
}
let allOk = true;
allOk = cmp('(1,2,2)', g['1,2,2'], s => s122.get(s) || 0, 1, HI) && allOk;
allOk = cmp('(2,2,1)', g['2,2,1'], s => s122.get(s) || 0, 1, HI) && allOk;
allOk = cmp('(2,1,2)', g['2,1,2'], s => 4 * (sK.get(s) || 0), 1, HI) && allOk;
allOk = cmp('template(2,2,2)', g.tpl, s => 2 * (sK.get(s) || 0), 1, HI) && allOk;
allOk = cmp('Type M', g.M, s => sM.get(s) || 0, 1, HI) && allOk;
allOk = cmp('Type O', g.O, s => 2 * (sO.get(s) || 0), 1, HI) && allOk;
console.log('explicit exceptions: ' + g.exc.length + ' (' + (g.exc.length === 2 ? 'PASS' : 'CHECK') + ') -> ' + g.exc.join(' ; '));
console.log('per-U structure violations: ' + (perU_bad.length === 0 ? '0 PASS' : perU_bad.length + ' FAIL'));
for (const b of perU_bad.slice(0, 10)) console.log('  ' + b);

// ---------- reconstruction of published totals from dump alone ----------
let T122 = 0, T221 = 0, T212 = 0, fp = 0, c36 = 0, comp0_222 = 0;
for (const e of d) {
  const rows = e.cls.split('|');
  const prof = rows.map(r => r.length ? r.split(',').length : 0).join(',');
  if (prof === '1,2,2') T122 += e.c[0] + e.c[1];
  if (prof === '2,2,1') T221 += e.c[0] + e.c[1];
  if (prof === '2,1,2') T212 += e.c[0] + e.c[1];
  if (prof === '2,2,2') { comp0_222 += e.c[0]; if (e.c[3] === 0) fp += e.c[1]; c36 += e.c[2]; }
}
const pc = pubConst[M];
if (pc) {
  console.log('reconstruction from dump: T(1,2,2)=' + T122 + ' (pub ' + pc.T122 + ' ' + (T122 === pc.T122 ? 'PASS' : 'FAIL') + ')'
    + ' T(2,2,1)=' + T221 + ' (' + (T221 === T122 ? '=T122 PASS' : 'FAIL') + ')'
    + ' T(2,1,2)=' + T212 + ' (=20C=' + 20 * pc.C + ' ' + (T212 === 20 * pc.C ? 'PASS' : 'FAIL') + ')');
  console.log("f'=" + fp + ' (pub ' + pc.fp + ' ' + (fp === pc.fp ? 'PASS' : 'FAIL') + ')'
    + ' comp2(2,2,2)=' + c36 + ' (=36C=' + 36 * pc.C + ' ' + (c36 === 36 * pc.C ? 'PASS' : 'FAIL') + ')'
    + ' comp0(2,2,2)=' + comp0_222 + ' (=196C+2(M-2)=' + (196 * pc.C + 2 * (M - 2)) + ' ' + (comp0_222 === 196 * pc.C + 2 * (M - 2) ? 'PASS' : 'FAIL') + ')');
}
console.log('OVERALL: ' + (allOk && perU_bad.length === 0 && nOk && stable ? 'ALL PASS' : 'SEE ABOVE'));
