// gamma_reconstruct.js: reconstruct all profile comp splits for m=31..54 from
// the universal gamma table (derived from dumps at m=30,50,54) + span lists,
// under the hypothesis: class list at m = all classes with span <= m-1.
// Verify against counter_31_60.log ground truth.
'use strict';
const fs = require('fs');
// Build gamma + full class list from the m=54 dump (largest span coverage),
// plus check m=30/50 class sets are subsets.
const ms = [30, 50, 54];
const dumps = {};
for (const m of ms) dumps[m] = JSON.parse(fs.readFileSync(`output/classes_${m}.json`, 'utf8'));
const keyOf = e => e.cls;
const sets = {};
for (const m of ms) sets[m] = new Set(dumps[m].map(keyOf));
// subset check: classes of smaller m must appear in larger m dumps
for (const [a, b] of [[30, 50], [50, 54], [30, 54]]) {
  const missing = dumps[a].filter(e => !sets[b].has(e.cls));
  console.log(`classes in m=${a} missing from m=${b}: ${missing.length}${missing.length ? ' -> ' + missing.map(e => e.cls).join(' ; ') : ''}`);
}
// gamma per (prof,span) from m=54 (largest); cross-checked vs 30/50 in coef_extract
const gamma = {}; // gamma[prof][span] = [c0,c1,c2,c3] per-U totals
for (const e of dumps[54]) {
  const prof = e.cls.split('|').map(r => r.length ? r.split(',').length : 0).join(',');
  const g = e.c.map(x => x / e.n);
  const G = gamma[prof] || (gamma[prof] = {});
  if (!G[e.span]) G[e.span] = [0, 0, 0, 0];
  for (let i = 0; i < 4; i++) G[e.span][i] += g[i];
}
// reconstruct(m): for each (prof,span) with span <= m-1: add gamma*(m-span)
function reconstruct(m) {
  const out = {};
  for (const prof of Object.keys(gamma)) {
    const c = [0, 0, 0, 0];
    for (const s of Object.keys(gamma[prof])) {
      const sp = Number(s);
      if (sp <= m - 1) for (let i = 0; i < 4; i++) c[i] += gamma[prof][s][i] * (m - sp);
    }
    out[prof] = c;
  }
  return out;
}
// ground truth from counter_31_60.log
const gt = {};
for (const line of fs.readFileSync('../output/counter_31_60.log', 'utf8').split('\n')) {
  if (!line.startsWith('{')) continue;
  const r = JSON.parse(line);
  gt[r.m] = r.profiles;
}
let allOK = true, nchk = 0;
for (let m = 31; m <= 54; m++) {
  if (!gt[m]) { console.log(`m=${m}: no ground truth`); continue; }
  const rec = reconstruct(m);
  let ok = true;
  for (const prof of ['2,2,2', '1,2,2', '2,1,2', '2,2,1']) {
    const t = gt[m][prof] || [0, 0, 0, 0];
    const r = rec[prof] || [0, 0, 0, 0];
    // note: (2,2,2) comp3 in gt is partial (c3p) — skip comp3 for 2,2,2
    const lim = prof === '2,2,2' ? 3 : 4;
    for (let i = 0; i < lim; i++) if (t[i] !== r[i]) { ok = false; console.log(`m=${m} ${prof} c${i}: gt=${t[i]} rec=${r[i]}`); }
  }
  nchk++;
  if (!ok) allOK = false;
}
console.log(`reconstruction check m=31..54: ${nchk} points, ${allOK ? 'ALL PASS' : 'FAIL'}`);
// also verify the dumped ms themselves
for (const m of [30, 50, 54]) {
  const rec = reconstruct(m);
  const tot = {};
  for (const e of dumps[m]) {
    const prof = e.cls.split('|').map(r => r.length ? r.split(',').length : 0).join(',');
    const t = tot[prof] || (tot[prof] = [0, 0, 0, 0]);
    for (let i = 0; i < 4; i++) t[i] += e.c[i];
  }
  let ok = true;
  for (const prof of Object.keys(tot)) {
    const r = rec[prof] || [0, 0, 0, 0];
    for (let i = 0; i < 4; i++) if (tot[prof][i] !== r[i]) { ok = false; console.log(`selfcheck m=${m} ${prof} c${i}: dump=${tot[prof][i]} rec=${r[i]}`); }
  }
  console.log(`selfcheck m=${m}: ${ok ? 'PASS' : 'FAIL'}`);
}
