'use strict';
// singleprobe-run52.js — regenerate outputs/singleprobe-0010z.json (k=26, s=52)
// Runs singleprobe.js on the k=26 window-edge + pin spots (law check, K2736).
const { execFileSync } = require('child_process');
function probe(K, A, B) {
  const out = execFileSync('node', ['singleprobe.js'], { env: { ...process.env, PK: String(K), PA: String(A), PB: String(B) } });
  const o = JSON.parse(out.toString());
  return { K, A, B, t: o.t, n: o.singleAtomAchieved, list: o.list };
}
function classify(r, k) {
  const gTop = '+2g' + (2 * k - 2), fTop = '+2f' + (2 * k - 2);
  if (r.list.includes(gTop) && !r.list.includes(fTop)) return 'G';
  if (r.list.includes(fTop) && !r.list.includes(gTop)) return 'F';
  return 'MIXED';
}
function expectedLaw(k, win) {
  // K2736 Corollary 1 (universal): ep- G-pattern, ep+ F-pattern, n = k
  const list = [];
  const gMax = win === 'epminus' ? k - 1 : k - 2;
  for (let r = 1; r <= gMax; r++) list.push('+2g' + (2 * r));
  list.push('+2f' + (2 * k));
  if (win === 'epplus') list.push('+2f' + (2 * k - 2));
  return list.sort();
}
const spots = [
  // k=26 (s=52): ep- lo edge / pin / hi edge, ep+ lo edge / pin / hi edge
  [26, 541, 17, 'epminus'], [26, 575, 18, 'epminus'], [26, 482, 15, 'epminus'],
  [26, 599, 19, 'epplus'], [26, 633, 20, 'epplus'], [26, 350, 11, 'epplus'],
];
const results = [];
let allOK = true;
for (const [K, A, B, win] of spots) {
  const r = probe(K, A, B);
  const pattern = classify(r, K);
  const exp = expectedLaw(K, win);
  const lawMatch = r.n === K && r.list.length === exp.length && r.list.every((x, i) => x === exp[i]);
  if (!lawMatch || pattern !== (win === 'epminus' ? 'G' : 'F')) allOK = false;
  results.push({ ...r, window: win, pattern, lawMatch });
}
const summary = {
  script: 'singleprobe-run52.js', generated: '2026-12-21 0010z session (s52-prescan kit)',
  tool: 'singleprobe.js (standalone: model.js box5, full 5-subset enumeration, no B<=20 limit)',
  law: {
    source: 'K2736 RUNG-WITNESS (universal, PROVED): ep- {+2g_2r : r=1..k-1} U {+2f_2k}, ep+ {+2g_2r : r=1..k-2} U {+2f_2k, +2f_2k-2}, n=k, +2f_2k always achieved',
    k26_epminus: '{+2g_2r : r=1..25} U {+2f52} (26 forms, G-pattern)',
    k26_epplus: '{+2g_2r : r=1..24} U {+2f50, +2f52} (26 forms, F-pattern)',
  },
  allOK, spots: results,
};
console.log(JSON.stringify(summary));
