#!/usr/bin/env node
'use strict';
// proj_consts.js — constants-only rederivation of the n=66..62 projection
// contexts from the XCOUNT engine internals (0145z lane), for independent
// crosscheck of the 0045z TABLE (K2550 kit, commit 64250259).
// Loads n67_precompute.js as a module (main67() call stripped).
const fs = require('fs');
const path = require('path');
const src = fs.readFileSync(path.join(__dirname, 'n67_precompute.js'), 'utf8')
  .replace(/main67\(\);\s*$/, '\nmodule.exports = { ctxN, PLO12B, bfloor, subcaseContextsN, isqrt24, PRIM2, prim2CompleteCount };\n');
const modPath = '/tmp/n67mod_' + process.pid + '.js';
fs.writeFileSync(modPath, src);
const M = require(modPath);
fs.unlinkSync(modPath);

const out = { meta: { mode: 'proj-consts', generated: new Date().toISOString(), prim2Complete: M.prim2CompleteCount() }, n: {} };
let pass = 0, fail = 0;
function chk(name, cond, detail) {
  if (cond) { pass++; }
  else { fail++; console.error(' FAIL ' + name + ' ' + JSON.stringify(detail)); }
}
for (let n = 66; n >= 62; n--) {
  const ctx = M.ctxN('PROJ' + n);
  const bud = { 2: M.bfloor(n, 2), 3: M.bfloor(n, 3), 4: M.bfloor(n, 4) };
  const P = {}; for (let m = n - 1; m <= n + 3; m++) P[m] = M.PLO12B[m];
  const win = { 4: bud[4] - M.PLO12B[n], 3: bud[3] - M.PLO12B[n], 2: bud[2] - M.PLO12B[n] };
  const lmax = bud[2] - M.PLO12B[n - 1];
  // budget-window m: smallest m>n with P(m) <= BUD_2; first excluded: smallest m with P(m) > BUD_2
  let needM = -1, firstExcl = -1;
  for (let m = n + 1; m <= n + 6; m++) { if (M.PLO12B[m] <= bud[2]) { needM = m; break; } }
  for (let m = n + 1; m <= n + 6; m++) { if (M.PLO12B[m] > bud[2]) { firstExcl = m; break; } }
  const rec = {
    n, P, BUD: bud, windows: win, lmax, cut: ctx.cut, floCut: M.isqrt24(ctx.cut),
    nextL2: ctx.nextL2, floNext: M.isqrt24(ctx.nextL2), NP: ctx.NP, csize: ctx.csize,
    TOT: ctx.TOT, needMClosure: needM, firstExcluded: firstExcl,
    margin: M.PLO12B[firstExcl] - bud[2],
    k: {}
  };
  for (const k of [4, 3, 2]) {
    // subcase builds are memory-heavy; the published run derives them for
    // n=66/65 only (heavier builds: scripts/subcase_counts.js, one per process).
    const subFeasible = n >= 65;
    if (!subFeasible) { rec.k[k] = { skipped: "subcase build too large for this driver (see scripts/subcase_counts.js)" }; continue; }
    try {
      if (typeof global.gc === 'function') global.gc(); // run with --expose-gc: release the previous build before the next
      const { live, vacuous } = M.subcaseContextsN(ctx, k);
      rec.k[k] = { live: live.length, vacuous: vacuous.length, nAssigns: live.reduce((a, s) => a + s.nAssigns, 0) };
    } catch (e) { rec.k[k] = { error: 'oom' }; }
  }
  out.n[n] = rec;
  chk('n=' + n + ' flo(next) > Lmax', rec.floNext > lmax, { floNext: rec.floNext, lmax });
  console.log(`n=${n}: cut=${rec.cut} NP=${rec.NP} csize=${rec.csize} TOT=${rec.TOT} Lmax=${lmax} needM=${needM} firstExcl=${firstExcl}(${rec.margin}) win=${JSON.stringify(win)} k=${JSON.stringify(rec.k)}`);
}
fs.mkdirSync(path.join(__dirname, '..', 'output'), { recursive: true });
fs.writeFileSync(path.join(__dirname, '..', 'output', 'proj-consts.json'), JSON.stringify(out, null, 1) + '\n');
console.log(`proj-consts: pass=${pass} fail=${fail}`);

// ---------- crosscheck vs the 0045z TABLE (K2550 kit, commit 64250259) ----------
// reference values transcribed from
// research/experiments/circle-67-direction-window-closure-0045z-20261217/output/table-n67-n62.log
const REF = {
  66: { P: { 65: 244377301020121n, 66: 250208252914966n, 67: 256039204809811n, 68: 261870156704656n, 69: 267701108599501n }, BUD: { 2: 258828431372549n, 3: 258242647058823n, 4: 257656862745098n }, w: { 4: 7448609830132n, 3: 8034394143857n, 2: 8620178457583n }, Lmax: 14451130352428n, cut: 205, floCut: 14317821063276n, nextL2: 218, floNext: 14764823060233n, NP: 416, csize: 350, TOT: 4063567290781308n, firstExcl: 68, margin: 3041725332107n, subs: [279, 394, 569] },
  65: { P: { 64: 238546349125276n, 65: 244377301020121n, 66: 250208252914966n, 67: 256039204809811n, 68: 261870156704656n }, BUD: { 2: 254828431372549n, 3: 254242647058823n, 4: 253656862745098n }, w: { 4: 9279561724977n, 3: 9865346038702n, 2: 10451130352428n }, Lmax: 16282082247273n, cut: 265, floCut: 16278820596099n, nextL2: 269, floNext: 16401219466856n, NP: 504, csize: 439, TOT: 5422381403879828n, firstExcl: 67, margin: 1210773437262n },
  64: { P: { 63: 233161184318142n, 64: 238546349125276n, 65: 244377301020121n, 66: 250208252914966n, 67: 256039204809811n }, BUD: { 2: 250828431372549n, 3: 250242647058823n, 4: 249656862745098n }, w: { 4: 11110513619822n, 3: 11696297933547n, 2: 12282082247273n }, Lmax: 17667247054407n, cut: 305, floCut: 17464249196572n, nextL2: 313, floNext: 17691806012954n, NP: 592, csize: 528, TOT: 6916203218365316n, firstExcl: 67, margin: 5210773437262n },
  63: { P: { 62: 227776019511008n, 63: 233161184318142n, 64: 238546349125276n, 65: 244377301020121n, 66: 250208252914966n }, BUD: { 2: 246828431372549n, 3: 246242647058823n, 4: 245656862745098n }, w: { 4: 12495678426956n, 3: 13081462740681n, 2: 13667247054407n }, Lmax: 19052411861541n, cut: 362, floCut: 19026297590440n, nextL2: 365, floNext: 19104973174542n, NP: 680, csize: 617, TOT: 8525094438677812n, firstExcl: 66, margin: 3379821542417n },
  62: { P: { 61: 222390854703874n, 62: 227776019511008n, 63: 233161184318142n, 64: 238546349125276n, 65: 244377301020121n }, BUD: { 2: 242828431372549n, 3: 242242647058823n, 4: 241656862745098n }, w: { 4: 13880843234090n, 3: 14466627547815n, 2: 15052411861541n }, Lmax: 20437576668675n, cut: 410, floCut: 20248456731316n, nextL2: 421, floNext: 20518284528683n, NP: 800, csize: 738, TOT: 10882828855106568n, firstExcl: 65, margin: 1548869647572n }
};
let xpass = 0, xfail = 0; const xfails = [];
function xeq(name, a, b) { const ok = String(a) === String(b); if (ok) xpass++; else { xfail++; xfails.push(name + ': ' + a + ' vs ' + b); } }
for (let n = 66; n >= 62; n--) {
  const r = out.n[n], q = REF[n];
  for (let m = n - 1; m <= n + 3; m++) xeq('n' + n + ' P' + m, r.P[m], q.P[m]);
  for (const k of [2, 3, 4]) xeq('n' + n + ' BUD' + k, r.BUD[k], q.BUD[k]);
  for (const k of [2, 3, 4]) xeq('n' + n + ' w' + k, r.windows[k], q.w[k]);
  xeq('n' + n + ' Lmax', r.lmax, q.Lmax);
  xeq('n' + n + ' cut', r.cut, q.cut);
  xeq('n' + n + ' floCut', r.floCut, q.floCut);
  xeq('n' + n + ' nextL2', r.nextL2, q.nextL2);
  xeq('n' + n + ' floNext', r.floNext, q.floNext);
  xeq('n' + n + ' NP', r.NP, q.NP);
  xeq('n' + n + ' csize', r.csize, q.csize);
  xeq('n' + n + ' TOT', r.TOT, q.TOT);
  xeq('n' + n + ' firstExcl', r.firstExcluded, q.firstExcl);
  xeq('n' + n + ' margin', r.margin, q.margin);
  xeq('n' + n + ' floNext>Lmax', r.floNext > r.lmax, true);
  if (n === 66) { xeq('n66 needM', r.needMClosure, 67); xeq('n65 needM', out.n[65].needMClosure, 66); }
  if (n === 66) for (let i = 0; i < 3; i++) xeq('n66 subs k' + [4, 3, 2][i], r.k[[4, 3, 2][i]].live + r.k[[4, 3, 2][i]].vacuous, q.subs[i]);
}
console.log(`TABLE crosscheck vs 0045z (64250259): pass=${xpass} fail=${xfail}`);
if (xfails.length) { console.error(xfails.join('\n')); process.exitCode = 1; }
fs.writeFileSync(path.join(__dirname, '..', 'output', 'proj-consts-crosscheck.json'), JSON.stringify({
  meta: { mode: 'proj-consts-crosscheck', generated: new Date().toISOString(), reference: '0045z TABLE n=67..62 (commit 64250259, output/table-n67-n62.log)' },
  checked: xpass + xfail, pass: xpass, fail: xfail, allMatch: xfail === 0, failures: xfails
}, null, 1) + '\n');
