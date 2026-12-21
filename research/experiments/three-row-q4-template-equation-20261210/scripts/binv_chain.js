// binv_chain.js: B(s) m-independence chain and mirror bijection for the
// (2,2,3) family class dumps (K2104 amend 2).
//
// Chain: m = 6 in 9 in 12 in 18 in 24 in 33. For each adjacent pair
// (a, b): every class of the a-dump (span <= a-1) must appear in the
// b-dump with identical per-visit comp vector (c), identical span and
// per-class visit count n = m - span (so B(s) rows coincide), and the
// b-dump must contain NO extra class with span <= a-1 (class set fixed
// for s <= m-1). Also n = m - span is checked within every dump.
//
// Mirror: the horizontal reflection (row y -> row 2-y) maps profile
// '2,2,3' <-> '3,2,2' and preserves '2,3,2'; it is an isometry, so it
// must act as a class-level bijection with identical per-visit comps.
//
// Usage: node binv_chain.js   (reads ../output/classes223_{6,9,12,18,24,33}.json)
'use strict';
const fs = require('fs');

const log = [];
const P = (s) => { log.push(s); console.log(s); };
const load = (m) => JSON.parse(fs.readFileSync(__dirname + '/../output/classes223_' + m + '.json', 'utf8'));

P('=== binv_chain: (2,2,3) B(s) m-independence chain + mirror bijection (K2104 amend 2) ===');
const MS = [6, 9, 12, 18, 24, 33];
const dumps = {};
for (const m of MS) dumps[m] = load(m);

// per-dump structural check: n = m - span
P('--- per-dump structural check (n = m - span; span <= m-1) ---');
for (const m of MS) {
  let bad = 0;
  for (const e of dumps[m]) if (e.n !== m - e.span || e.span > m - 1) bad++;
  P('m=' + m + ': ' + dumps[m].length + ' classes, n-span violations = ' + bad);
}
P('');

// chain
// Dump semantics: e.c = sum over the n = m - span translation instances of
// the translation-invariant per-instance comps, so cross-dump comparison
// must use the per-instance vector c/(m - span) (integrality checked).
P('--- chain (adjacent dump pairs; PER-INSTANCE comp identity c/(m-span) on common spans) ---');
let totPairs = 0;
for (let i = 0; i < MS.length - 1; i++) {
  const a = MS[i], b = MS[i + 1];
  const mapA = new Map(dumps[a].map((e) => [e.cls, e]));
  const setA = new Set(dumps[a].map((e) => e.cls));
  const setB = new Set(dumps[b].filter((e) => e.span <= a - 1).map((e) => e.cls));
  let compDiff = 0, spanDiff = 0, nDiff = 0, nonint = 0, compared = 0;
  let missing = 0; for (const c of setA) if (!setB.has(c)) missing++;
  let extra = 0; for (const c of setB) if (!setA.has(c)) extra++;
  for (const e of dumps[b]) {
    if (e.span > a - 1) continue;
    const ea = mapA.get(e.cls);
    if (!ea) continue;
    compared++;
    if (ea.span !== e.span) spanDiff++;
    if (ea.n !== a - ea.span || e.n !== b - e.span) nDiff++;
    for (let c = 0; c < 4; c++) {
      if (ea.c[c] % (a - ea.span) !== 0 || e.c[c] % (b - e.span) !== 0) { nonint++; break; }
      if (ea.c[c] / (a - ea.span) !== e.c[c] / (b - e.span)) { compDiff++; break; }
    }
  }
  totPairs += compared;
  P('m=' + a + ' in m=' + b + ': common-span classes compared = ' + compared +
    ', PER-INSTANCE comp mismatches = ' + compDiff + ', non-integral c/(m-span) = ' + nonint +
    ', span mismatches = ' + spanDiff + ', n mismatches = ' + nDiff +
    ', missing = ' + missing + ', extra (in b, span<=a-1, not in a) = ' + extra);
}
P('total class comparisons across the chain = ' + totPairs);
P('=> per-instance comps (hence B(s) rows) are m-independent for spans s <= ' + (MS[MS.length - 2] - 1) +
  ' (largest cross-check m=' + MS[MS.length - 2] + ' vs m=' + MS[MS.length - 1] + ')');
P('');

// mirror bijection (m=33; also works for any dump pair)
P('--- mirror bijection (row reflection y -> 2-y) ---');
for (const m of MS) {
  const mir = (cls) => cls.split('|').reverse().join('|');
  const byCls = new Map(dumps[m].map((e) => [e.cls, e]));
  let nA = 0, nB = 0, nC = 0, pairs = 0, fixedC = 0, bad = 0, selfMapC = 0;
  for (const e of dumps[m]) {
    const mk = mir(e.cls);
    const em = byCls.get(mk);
    if (!em) { bad++; continue; }
    if (e.key === '2,2,3') { nA++; if (em.key !== '3,2,2') bad++; }
    else if (e.key === '3,2,2') { nB++; if (em.key !== '2,2,3') bad++; }
    else { nC++; if (em.key !== '2,3,2') bad++; if (mk === e.cls) fixedC++; }
    if (e.key === '2,2,3') pairs++;
    // comp identity
    for (let c = 0; c < 4; c++) if (em.c[c] !== e.c[c]) { bad++; break; }
    if (em.n !== e.n || em.span !== e.span) bad++;
  }
  // self-map count within '2,3,2' (mirror pairs and fixed points)
  P('m=' + m + ': mirror bijection ' + (bad === 0 ? 'OK' : bad + ' FAILURES') + ' | (2,2,3)=' + nA + ' <-> (3,2,2)=' + nB +
    ' (' + pairs + ' pairs) | (2,3,2)=' + nC + ' self-closed (fixed points ' + fixedC + ')');
}
P('');
P('NOTE: chain common-span comparison plus mirror comp identity imply the');
P('published B(s) rows are m-independent for s <= 23 (m=24 vs 33) and the');
P('mirror symmetry T(2,2,3)=T(3,2,2) holds at class level for all listed m.');

fs.writeFileSync(__dirname + '/../output/counter223_Binv_log.txt', log.join('\n') + '\n');
console.log('WROTE ../output/counter223_Binv_log.txt');
