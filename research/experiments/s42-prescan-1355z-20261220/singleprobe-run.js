'use strict';
// singleprobe-run.js — regenerate outputs/singleprobe-1355z.json
// Runs singleprobe.js on the window-edge spots + the k=20 ep+ transition grid.
// SECTION=spots | bisect | all (default all).
const { execFileSync } = require('child_process');
function probe(K, A, B) {
  const out = execFileSync('node', ['singleprobe.js'], { env: { ...process.env, PK: String(K), PA: String(A), PB: String(B) } });
  const o = JSON.parse(out.toString());
  return { K, A, B, t: o.t, n: o.singleAtomAchieved, list: o.list };
}
function classify(r, k) {
  // G-pattern: has +2g_{2k-2}; F-pattern: has +2f_{2k-2} instead
  const gTop = '+2g' + (2 * k - 2), fTop = '+2f' + (2 * k - 2);
  if (r.list.includes(gTop) && !r.list.includes(fTop)) return 'G';
  if (r.list.includes(fTop) && !r.list.includes(gTop)) return 'F';
  return 'MIXED';
}
const spots = [
  // k=20 (s=38): ep- edge+mid, ep+ edges + near-hi-boundary
  [20, 266, 11], [20, 293, 12], [20, 465, 19],
  [20, 358, 15], [20, 411, 17], [20, 387, 16],
  // k=21 (s=40): ep- edges, ep+ edges
  [21, 280, 11], [21, 335, 13], [21, 377, 15], [21, 509, 20],
  // k=22 (s=42): ep- first/mid/last, ep+ first/mid/last
  [22, 294, 11], [22, 188, 7], [22, 27, 1],
  [22, 449, 17], [22, 186, 7], [22, 481, 18],
];
// k=20 ep+ transition bisection grid (t = PA/PB, exact decimals)
const grid = [
  [241770, 10000], [241775, 10000], [2417760, 100000], [2417765, 100000],
  [2417770, 100000], [2417775, 100000], [24177762, 1000000], [24177768, 1000000],
  [24177772, 1000000], [24177775, 1000000], [2417778, 1000000], [2417779, 1000000],
  [241778, 10000], [241779, 10000], [241782, 10000], [241784, 10000], [241786, 10000],
];
const SECTION = process.env.SECTION || 'all';
const results = [];
if (SECTION === 'all' || SECTION === 'spots')
  for (const [K, A, B] of spots) { const r = probe(K, A, B); results.push({ ...r, pattern: classify(r, K) }); }
const bisect = [];
if (SECTION === 'all' || SECTION === 'bisect')
  for (const [A, B] of grid) { const r = probe(20, A, B); bisect.push({ A, B, t: r.t, pattern: classify(r, 20) }); }
const summary = {
  script: 'singleprobe-run.js', generated: '2026-12-20 1355z session (s42-prescan kit)',
  tool: 'singleprobe.js (standalone: model.js box5, full 5-subset enumeration, no B<=20 limit)',
  law: {
    epminus: '{+2g_2r : r=1..k-1} U {+2f_2k} (count k) — uniform on all probed spots k=20,21,22',
    epplus: '{+2g_2r : r=1..k-2} U {+2f_2k, +2f_2k-2} (count k) — uniform k=21,22; k=20 has internal transition',
  },
  k20epPlusTransition: {
    bracket: [24.177768, 24.177772],
    note: 'F below, G above on all 17 grid probes (monotone on grid); B<=20 spot grid has no spot inside (24.176471, 24.1875) so the published s38 prescan cannot see it; 387/16 (t=24.1875) sits in the thin G-layer near hi bound cot(pi/76)=24.1889',
  },
  spots: results, bisect,
};
console.log(JSON.stringify(summary));
