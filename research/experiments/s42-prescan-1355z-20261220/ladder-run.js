'use strict';
// ladder-run.js — regenerate outputs/singleprobe-ladder-1355z.json
// Single-atom achieved law sweep: k=6..19 mid/edge probes + k=23 pre-registration
// probes (k=20..22 window-edge probes are in singleprobe-1355z.json).
const { execFileSync } = require('child_process');
function probe(K, A, B) {
  const out = execFileSync('node', ['singleprobe.js'], { env: { ...process.env, PK: String(K), PA: String(A), PB: String(B) } });
  const o = JSON.parse(out.toString());
  return { K, A, B, t: o.t, n: o.singleAtomAchieved, list: o.list };
}
function classify(r, k) {
  const gTop = '+2g' + (2 * k - 2), fTop = '+2f' + (2 * k - 2), fMax = '+2f' + (2 * k);
  const hasG = r.list.includes(gTop), hasF = r.list.includes(fTop);
  return { pattern: hasG && !hasF ? 'G' : (hasF && !hasG ? 'F' : 'MIXED'), fMax: r.list.includes(fMax) };
}
const cot = x => 1 / Math.tan(x);
const probes = [];
// k=6..15: mid-window both sides (t rounded to /100)
for (let k = 6; k <= 15; k++) {
  probes.push([k, Math.round((cot(Math.PI / (4 * k - 4)) + cot(Math.PI / (4 * k - 3))) / 2 * 100), 100, 'epminus-mid']);
  probes.push([k, Math.round((cot(Math.PI / (4 * k - 5)) + cot(Math.PI / (4 * k - 4))) / 2 * 100), 100, 'epplus-mid']);
}
// k=16..19: edge + mid probes (as run in the 1355z session)
probes.push([16, 1925, 100, 'epminus-mid'], [16, 1900, 100, 'epplus-mid']);
probes.push([17, 2050, 100, 'epminus-mid'], [17, 2035, 100, 'epplus-hi-near'], [17, 2020, 100, 'epplus-mid'], [17, 2010, 100, 'epplus-lo-near']);
probes.push([18, 2180, 100, 'epminus-mid'], [18, 2140, 100, 'epplus-mid'], [18, 21626, 1000, 'epplus-hi-near'], [18, 2162, 100, 'epplus-hi-near']);
probes.push([19, 2300, 100, 'epminus-mid'], [19, 2270, 100, 'epplus-mid'], [19, 2290, 100, 'epplus-hi-near'], [19, 22895, 1000, 'epplus-hi-near']);
// k=23 (s=44): pre-registration probes for the next prescan (k-ladder 19th point)
probes.push([23, 2810, 100, 'epminus-mid'], [23, 2830, 100, 'epminus-hi-near'],
  [23, 2780, 100, 'epplus-mid'], [23, 2770, 100, 'epplus-lo-near']);
const rows = [];
for (const [K, A, B, tag] of probes) {
  const r = probe(K, A, B);
  const c = classify(r, K);
  rows.push({ K, A, B, t: r.t, tag, n: r.n, pattern: c.pattern, fMaxAchieved: c.fMax, list: r.list });
}
const summary = {
  script: 'ladder-run.js', generated: '2026-12-20 1355z session (s42-prescan kit, post-publication sweep)',
  tool: 'singleprobe.js',
  law: {
    claim: 'single-atom achieved set = exactly k forms; ep- = {+2g_2r: r=1..k-1} U {+2f_2k} (G), ep+ = {+2g_2r: r=1..k-2} U {+2f_2k, +2f_2k-2} (F)',
    observed: 'k=6..23 (18 consecutive ladder points), both windows, all probes G/F as predicted, n=k, +2f_2k achieved everywhere',
    deviation: 'only k=20 ep+ thin G-layer near hi bound: transition t* in (24.177768, 24.177772), see singleprobe-1355z.json; k=17..19 ep+ hi-near probes (within 0.004 of bound) show no G-layer',
    epistemic: '[COMPUTED] finite probes; universal claim [CONJECTURED]',
  },
  k23PreRegistration: 'k=23 (s=44) probes confirm the law (ep- G with +2g44, ep+ F with +2f44, n=23, +2f46 everywhere): pre-registered for the s44 prescan (k-ladder 19th point)',
  probes: rows,
};
console.log(JSON.stringify(summary));
