#!/usr/bin/env node
'use strict';
// driver67.js — validation and production driver for the class-state profile
// engine (profile67.js).
const fs = require('fs');
const C = require('./closure_core.js');
const { PLO12, bfloor, buildCtx, buildCtxCap, subcaseContextsSafe, isqrt24,
  budgetNum, E12 } = C;
const { ClassFramework, runAssignment } = require('./profile67.js');

let PASS = 0, BAD = 0;
function report(name, ok, detail) {
  console.log(`${ok ? 'PASS' : 'FAIL'} ${name}: ${detail}`);
  ok ? PASS++ : BAD++;
}

// closed count of one subcase = sum over assignments (counting mode)
function subcaseClosed(fw, sc, opts) {
  let closed = 0, visited = 0;
  for (const a of sc.assigns) {
    const r = runAssignment(fw, sc, a, opts || {});
    closed += r.closed; visited += r.visited;
    if (r.cyclic) return { closed, cyclic: r.cyclic, visited };
  }
  return { closed, cyclic: 0, visited };
}

function reg70() {
  const ctx = buildCtxCap(70, 70, 50);
  if (ctx.NP !== 96 || ctx.csize !== 26) { report('REG70 domain', false, `NP=${ctx.NP}`); return; }
  const fw = new ClassFramework(ctx);
  const expect = [[4, 't1', 4], [3, 't1', 28], [2, 't1', 184], [2, 'u2', 0]];
  for (const [k, label, cl] of expect) {
    const { subs } = subcaseContextsSafe(ctx, k);
    const sc = subs.find(s => s.label === label);
    const r = subcaseClosed(fw, sc);
    report(`REG70 ${k}|${label}`, r.closed === cl && r.cyclic === 0, `closed=${r.closed} (expect ${cl})`);
  }
}

function reg69() {
  const ctx = buildCtx(69, 69);
  if (ctx.NP !== 152 || ctx.csize !== 83) { report('REG69 domain', false, `NP=${ctx.NP} csize=${ctx.csize}`); return; }
  const fw = new ClassFramework(ctx);
  // published 2105z xcheck table (closed values)
  const expect = {
    '4|t1': 3496, '4|u2': 240, '4|d2': 8,
    '3|t1': 25488, '3|u2': 2248, '3|d2': 264,
    '3|q2': 24, '3|u2+d2': 0, '3|u2+u2': 24, '3|u3': 40,
    '2|t1': 159424, '2|u2': 22760, '2|d2': 3880,
    '2|d2+d2': 0, '2|d3': 0, '2|q2': 104,
    '2|u2+d2': 72, '2|u2+u2': 408, '2|u2+u2+u2': 0,
    '2|u2+u3': 0, '2|u3': 256, '2|u4': 0,
  };
  let n = 0;
  for (const k of [4, 3, 2]) {
    const { subs } = subcaseContextsSafe(ctx, k);
    for (const sc of subs) {
      const key = k + '|' + sc.label;
      const ex = expect[key];
      if (!ex && ex !== 0) { report(`REG69 ${key}`, false, 'UNEXPECTED SUBCASE'); continue; }
      const r = subcaseClosed(fw, sc);
      report(`REG69 ${key}`, r.closed === ex && r.cyclic === 0, `closed=${r.closed} (expect ${ex})`);
      n++;
    }
  }
  report('REG69 coverage', n === Object.keys(expect).length, `${n} subcases`);
}

function reg68() {
  const ctx = buildCtx(68, 68);
  if (ctx.NP !== 224 || ctx.csize !== 156) { report('REG68 domain', false, `NP=${ctx.NP} csize=${ctx.csize}`); return; }
  const fw = new ClassFramework(ctx);
  const targets = JSON.parse(fs.readFileSync(__dirname + '/k2545_targets.json', 'utf8'));
  let n = 0, totClosed = 0;
  const t0 = Date.now();
  for (const k of [4, 3, 2]) {
    const { subs } = subcaseContextsSafe(ctx, k);
    for (const sc of subs) {
      const key = k + '|' + sc.label;
      const ex = targets[key];
      if (!ex) { report(`REG68 ${key}`, false, 'UNEXPECTED SUBCASE'); continue; }
      const r = subcaseClosed(fw, sc);
      totClosed += r.closed;
      report(`REG68 ${key}`, r.closed === ex.closed && r.cyclic === 0,
        `closed=${r.closed.toLocaleString('en-US')} (expect ${ex.closed.toLocaleString('en-US')})`);
      n++;
    }
  }
  console.error(`[REG68 ${((Date.now() - t0) / 1000).toFixed(1)}s]`);
  report('REG68 coverage', n === 94, `${n} subcases, total closed=${totClosed.toLocaleString('en-US')} (expect 41,604,752)`);
}

function control() {
  // C1: n=4, m=8, k=4, t1 — the s=3 chopped square must be detected
  const ctx1 = buildCtxCap(4, 8, 2);
  const fw1 = new ClassFramework(ctx1);
  const { subs: subs1 } = subcaseContextsSafe(ctx1, 4);
  const sc1 = subs1.find(s => s.label === 't1');
  const r1 = runAssignment(fw1, sc1, sc1.assigns[0], { materialize: true });
  const oct3 = [[1, 0], [2, 0], [3, 1], [3, 2], [2, 3], [1, 3], [0, 2], [0, 1]];
  const ok1 = r1.closed === 1 && r1.cyclic === 1 && canonEq(cycVerts(r1.cycHits[0].W, ctx1, sc1.assigns[0].jmap), oct3);
  report('CONTROL C1 (n=4,m=8,k=4,t1)', ok1, `closed=${r1.closed} cyclic=${r1.cyclic}`);
  // C2: n=6, m=8, k=4, u3x4 — through the multi-term assignment machinery
  const ctx2 = buildCtxCap(6, 8, 2);
  const fw2 = new ClassFramework(ctx2);
  const sub = [[2, 1], [2, 1], [2, 1], [2, 1]];
  const extraLo = 8 * E12;
  const bound = Math.floor((budgetNum(6, 4) * E12 - 408 * extraLo) / 408);
  const req = ctx2.TOT - bound;
  const { buildAssignments } = C;
  const assigns = buildAssignments(ctx2, sub);
  const sc2 = { k: 4, label: 'u3x4', sub, extraLo, bound, req, assigns, nAssigns: assigns.length };
  const r2 = runAssignment(fw2, sc2, assigns[0], { materialize: true });
  const oct5 = [[1, 0], [4, 0], [5, 1], [5, 4], [4, 5], [1, 5], [0, 4], [0, 1]];
  const ok2 = r2.closed === 1 && r2.cyclic === 1 && canonEq(cycVerts(r2.cycHits[0].W, ctx2, assigns[0].jmap), oct5);
  report('CONTROL C2 (n=6,m=8,k=4,u3x4)', ok2, `closed=${r2.closed} cyclic=${r2.cyclic}`);
}

function cycVerts(W, ctx, jmap) {
  const inWset = new Set(W);
  let x = 0, y = 0;
  const verts = [[0, 0]];
  for (const idx of ctx.ANGLE) {
    if (!inWset.has(idx)) continue;
    const mult = jmap.has(idx) ? jmap.get(idx) + 1 : 1;
    x += mult * ctx.DOM[idx][0]; y += mult * ctx.DOM[idx][1];
    verts.push([x, y]);
  }
  return verts.slice(0, -1);
}
function canon(verts) {
  const mx = Math.min(...verts.map(p => p[0]));
  const my = Math.min(...verts.map(p => p[1]));
  return verts.map(p => [p[0] - mx, p[1] - my]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
}
function canonEq(a, b) {
  const ca = canon(a), cb = canon(b);
  return ca.length === cb.length && ca.every((p, i) => p[0] === cb[i][0] && p[1] === cb[i][1]);
}

function count67() {
  const out = { meta: { kit: 'n67-profile-probe', n: 67 }, m68: {}, m67: {} };
  let grand = 0;
  for (const M of [68, 67]) {
    const ctx = buildCtx(67, M);
    const fw = new ClassFramework(ctx);
    console.log(`--- m=${M}: NP=${ctx.NP} csize=${ctx.csize} ---`);
    for (const k of [4, 3, 2]) {
      const win = bfloor(67, k) - PLO12[M];
      if (win < 0) { console.log(`k=${k}: window negative (${win}) — excluded by budget`); continue; }
      const { subs, vacuous } = subcaseContextsSafe(ctx, k);
      const t0 = Date.now();
      let kClosed = 0, kSubs = 0;
      for (const sc of subs) {
        const r = subcaseClosed(fw, sc);
        kClosed += r.closed; kSubs++;
        const key = `${k}|${sc.label}`;
        const entry = { closed: r.closed, nAssigns: sc.nAssigns };
        if (r.cyclic) entry.cyclicCounting = r.cyclic;
        out[M === 68 ? 'm68' : 'm67'][key] = entry;
        if (r.closed > 0 || sc.label === 't1')
          console.log(`  ${key}: closed=${r.closed.toLocaleString('en-US')} (${sc.nAssigns} assigns)`);
      }
      grand += kClosed;
      console.log(`k=${k}: ${kSubs} subcases, closed=${kClosed.toLocaleString('en-US')}, vacuous=${vacuous.length}, ${((Date.now() - t0) / 1000).toFixed(1)}s`);
      out[M === 68 ? 'm68' : 'm67'][`_k${k}_meta`] = { subcases: kSubs, closed: kClosed, vacuous: vacuous.map(v => v.label) };
    }
  }
  out.grandClosed = grand;
  fs.writeFileSync(__dirname + '/n67_closed_counts.json', JSON.stringify(out, null, 1) + '\n');
  console.log(`GRAND closed (m=68 + m=67) = ${grand.toLocaleString('en-US')}`);
}

function runM68() {
  // n=67 board, m=68: k=4 excluded by budget (P(68) > BUD_4(67));
  // k=3 and k=2 windows < 1e12 => t1-only. Materialize all closed sets and
  // apply the published integer circumcircle cyclicity test.
  const consts = [];
  const eq = (name, a, b) => { consts.push([name, a === b, a, b]); };
  const ctx = buildCtx(67, 68);
  eq('P(67)', PLO12[67], 256039204809811);
  eq('P(68)', PLO12[68], 261870156704656);
  eq('P(69)', PLO12[69], 267701108599501);
  eq('BUD_2(67)', bfloor(67, 2), 262828431372549);
  eq('BUD_3(67)', bfloor(67, 3), 262242647058823);
  eq('BUD_4(67)', bfloor(67, 4), 261656862745098);
  eq('m>=69 excluded (P(69) > BUD_2)', PLO12[69] > bfloor(67, 2), true);
  eq('m=68 k=4 excluded (P(68) > BUD_4)', PLO12[68] > bfloor(67, 4), true);
  eq('m=68 k=3 window < 1e12 (t1 only)', bfloor(67, 3) - PLO12[68] < 1e12, true);
  eq('m=68 k=2 window < 1e12 (t1 only)', bfloor(67, 2) - PLO12[68] < 1e12, true);
  eq('domain NP=88', ctx.NP, 88);
  eq('csize=20', ctx.csize, 20);
  eq('Lmax = BUD_2 - P(67)', ctx.lmax, 6789226562738);
  for (const [name, ok, a, b] of consts) report(`M68CONST ${name}`, ok, `${a}${ok ? '' : ' (expect ' + b + ')'}`);
  const fw = new ClassFramework(ctx);
  const out = { subcases: {} };
  let totClosed = 0, totCyclic = 0;
  for (const k of [3, 2]) {
    const { subs } = subcaseContextsSafe(ctx, k);
    if (subs.length !== 1 || subs[0].label !== 't1') { report(`M68 k=${k} subcases`, false, 'expected single t1'); continue; }
    const sc = subs[0];
    const r = runAssignment(fw, sc, sc.assigns[0], { materialize: true });
    totClosed += r.closed; totCyclic += r.cyclic;
    out.subcases[k + '|t1'] = {
      closed: r.closed, cyclic: r.cyclic, degenerate: r.degenerate,
      closedSets: r.cycHits.length ? undefined : undefined,
    };
    report(`M68 ${k}|t1 materialize+cyclic`, r.cyclic === 0, `closed=${r.closed} cyclic=${r.cyclic} deg=${r.degenerate}`);
    // counting cross-check
    const rc = runAssignment(fw, sc, sc.assigns[0], {});
    report(`M68 ${k}|t1 counting cross`, rc.closed === r.closed, `counting closed=${rc.closed} materialized=${r.closed}`);
  }
  report('M68 conclusion', totCyclic === 0 && totClosed === 48,
    `total closed=${totClosed} cyclic=${totCyclic} => maxCircle(67) <= 67 (m=67 still open)`);
  out.totalClosed = totClosed; out.totalCyclic = totCyclic;
  out.conclusion = totCyclic === 0 ? 'maxCircle(67) <= 67 (m=68 excluded; m=67 open)' : 'CYCLIC CANDIDATE FOUND';
  fs.writeFileSync(__dirname + '/n67_m68_closure.json', JSON.stringify(out, null, 1) + '\n');
}

const mode = process.argv[2] || 'REG70';
const modes = { REG70: reg70, REG69: reg69, REG68: reg68, CONTROL: control, COUNT67: count67, RUNM68: runM68 };
if (modes[mode]) {
  modes[mode]();
  console.log(`${mode}: pass=${PASS} bad=${BAD}`);
  process.exitCode = BAD ? 1 : 0;
} else {
  console.error('unknown mode ' + mode);
  process.exitCode = 2;
}
