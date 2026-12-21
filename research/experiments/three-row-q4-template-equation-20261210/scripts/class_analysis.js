// class_analysis.js
// Analyzes per-class dumps (classes_<m>.json from profile_counter.js DUMP=1):
//   1. completeness: sum of per-class counts == profile totals from a
//      counter run log (given as arg).
//   2. (2,2,2) per-span table: comp2 vs 72*(m-k) for template spans,
//      comp0 vs 392*(m-k) + [span==2 ? 2*(m-2) : 0], comp1 vs 324*(m-k).
//   3. span lists per profile family; class-list comparison across m.
// Usage: node class_analysis.js classes_50.json classes_54.json ...
'use strict';
const fs = require('fs');

function load(f) { return JSON.parse(fs.readFileSync(f, 'utf8')); }

function spanTable(arr, prof) {
  const bySpan = new Map();
  for (const e of arr) {
    const rows = e.cls.split('|');
    const p = rows.map(r => r.length ? r.split(',').length : 0).join(',');
    if (p !== prof) continue;
    let o = bySpan.get(e.span);
    if (!o) { o = { classes: 0, U: 0, c: [0, 0, 0, 0] }; bySpan.set(e.span, o); }
    o.classes++; o.U += e.n;
    for (let i = 0; i < 4; i++) o.c[i] += e.c[i];
  }
  return bySpan;
}

function main() {
  const files = process.argv.slice(2);
  const all = files.map(f => ({ m: parseInt(f.match(/classes_(\d+)/)[1], 10), arr: load(f) }));
  for (const { m, arr } of all) {
    console.log('=== m=' + m + ' classes=' + arr.length);
    // completeness vs profile totals
    const tot = { '2,2,2': [0, 0, 0, 0], '1,2,2': [0, 0, 0, 0], '2,1,2': [0, 0, 0, 0], '2,2,1': [0, 0, 0, 0] };
    for (const e of arr) {
      const rows = e.cls.split('|');
      const p = rows.map(r => r.length ? r.split(',').length : 0).join(',');
      for (let i = 0; i < 4; i++) tot[p][i] += e.c[i];
    }
    console.log('dump totals: ' + JSON.stringify(tot));
    // (2,2,2) span table
    const t222 = spanTable(arr, '2,2,2');
    const spans = Array.from(t222.keys()).sort((a, b) => a - b);
    console.log('(2,2,2) spans: ' + spans.join(' '));
    let ok72 = true, okC0 = true;
    for (const s of spans) {
      const o = t222.get(s);
      const isTpl = o.c[2] > 0;
      const pred2 = 72 * (m - s);
      const pred0 = 392 * (m - s) + (s === 2 ? 2 * (m - 2) : 0);
      const c2ok = !isTpl || o.c[2] === pred2;
      const c0ok = o.c[0] === pred0;
      if (isTpl && !c2ok) ok72 = false;
      if (!c0ok) okC0 = false;
      console.log('  span' + s + ' cls=' + o.classes + ' U=' + o.U + ' c=' + o.c.join(',') +
        (isTpl ? ' [tpl: comp2 ' + (c2ok ? '== 72(m-k)' : '!= 72(m-k) exp ' + pred2) + '; comp0 ' + (c0ok ? '== 392(m-k)' : '!= exp ' + pred0) + ']' : ' [comp0 ' + (c0ok ? '== 2(m-2)' : '!= exp ' + pred0) + ']'));
    }
    console.log('  per-span comp2==72(m-k) on template spans: ' + ok72 + '; comp0==392(m-k)+2(m-2)[span2]: ' + okC0);
    // (1,2,2) and (2,1,2) span lists
    for (const prof of ['1,2,2', '2,1,2']) {
      const t = spanTable(arr, prof);
      const sp = Array.from(t.keys()).sort((a, b) => a - b);
      let sum = 0;
      for (const o of t.values()) sum += o.c[0] + o.c[1];
      console.log('(' + prof + ') spans: ' + sp.join(' ') + ' total=' + sum);
    }
  }
  // class list comparison
  if (all.length >= 2) {
    const sets = all.map(({ m, arr }) => ({ m, s: new Set(arr.map(e => e.cls)) }));
    for (let i = 1; i < sets.length; i++) {
      const a = sets[i - 1], b = sets[i];
      const onlyB = Array.from(b.s).filter(x => !a.s.has(x));
      const onlyA = Array.from(a.s).filter(x => !b.s.has(x));
      console.log('classes only in m=' + b.m + ' (not in m=' + a.m + '): ' + onlyB.length);
      for (const c of onlyB.slice(0, 40)) console.log('  + ' + c);
      if (onlyB.length > 40) console.log('  ... +' + (onlyB.length - 40) + ' more');
      console.log('classes only in m=' + a.m + ' (not in m=' + b.m + '): ' + onlyA.length);
      for (const c of onlyA.slice(0, 20)) console.log('  - ' + c);
    }
  }
}
main();
