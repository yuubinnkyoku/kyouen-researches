// K1429 kit: pinned-expectation checker. Reads out/*.json and asserts every value that the
// declaration (K1429-declaration.md) pre-registered. Writes out/summary.json.
'use strict';
const fs = require('fs');
const read = f => JSON.parse(fs.readFileSync(__dirname + '/../out/' + f, 'utf8'));
const checks = [];
function chk(name, cond, detail) { checks.push({check: name, pass: !!cond, detail: detail || null}); }

// 1. conic census (Node gradient method) q=4,8,16
{
  const cc = read('conic_census.json').conic_census;
  const exp = {4:[288,240,480], 8:[12544,4032,16128], 16:[460800,65280,522240]};
  for (const r of cc) {
    chk('conic_census_q'+r.q, r.ok && [r.N0,r.N1,r.N2].every((v,i)=>v===exp[r.q][i]),
      {N:[r.N0,r.N1,r.N2], total: r.nonsing});
  }
}
// 2. AG cap census q=4 (size 0..6), q=8 (size 0..10)
{
  const c = read('cap_census.json').census;
  const c4 = c.find(r=>r.q===4), c8 = c.find(r=>r.q===8);
  chk('cap_census_q4', JSON.stringify(c4.counts)===JSON.stringify([1,16,120,480,840,288,48]), {counts: c4.counts});
  chk('cap_census_q8', JSON.stringify(c8.counts)===JSON.stringify([1,64,2016,37632,404544,2145024,4158336,1666560,584640,125440,12544]), {counts: c8.counts});
  chk('q4_pred345', c4.pred3===480 && c4.pred4===840 && c4.pred5===288, {pred3:c4.pred3, pred4:c4.pred4, pred5:c4.pred5});
  chk('q8_pred345_conic6', c8.pred3===37632 && c8.pred4===404544 && c8.pred5===2145024 && c8.conic6===1279488, {pred3:c8.pred3, pred4:c8.pred4, pred5:c8.pred5, conic6:c8.conic6});
}
// 3. multiplicity uniformity
{
  const m = read('mult_check.json').mult_check;
  const m4 = m.find(r=>r.q===4), m8 = m.find(r=>r.q===8);
  chk('mult_q4', m4.ok, m4.expected);
  chk('mult_q8', m8.ok, m8.expected);
  chk('mult_q8_sizes', m8.sizes[3].caps===37632 && m8.sizes[4].caps===404544 && m8.sizes[5].caps===2145024, null);
}
// 4. normal forms
{
  const nf = read('normal_forms.json').normal_forms;
  for (const r of nf) chk('normal_forms_q'+r.q, r.n1_ok && r.n2_ok && r.N0_ok, {N:[r.N0_total,r.N1_total,r.N2_total]});
}
// 5. classify6 q=4: hyperovals 168, all 48 caps6 hyperoval-contained
{
  const r = read('classify6_q4.json').classify6_q4;
  chk('q4_hyperovals_168', r.hyperovals_pg===168, {hyperovals_pg: r.hyperovals_pg});
  chk('q4_caps6_all_hyperoval', r.caps6===48 && r.hyperovalContained===48, {caps6: r.caps6, hyperovalContained: r.hyperovalContained});
}
// 6. classify6 q=8: exhaustive 6-cap trichotomy
{
  const r = read('classify6_q8.json').classify6_q8, c = r.counts;
  chk('q8_6cap_total', c.total===4158336, {total: c.total});
  chk('q8_6cap_conic', c.conic===1279488, {conic: c.conic});
  chk('q8_6cap_hyperoval', c.hyperoval===1919232, {hyperoval: c.hyperoval});
  chk('q8_6cap_intermediate_zero', r.intermediate===0, {inter7: c.inter7, inter8: c.inter8, inter9: c.inter9});
  chk('q8_6cap_complete', c.complete6===959616, {complete6: c.complete6});
  chk('q8_6cap_complete_agmax', c.complete6_agmax===959616 && c.complete6_notagmax===0, {agmax: c.complete6_agmax, notagmax: c.complete6_notagmax});
  chk('q8_witnesses_ok', r.witnessesOk, r.witnessChecks);
}
// 7. sample heuristic
{
  const s = read('sample_q8.json').sample_q8;
  chk('sample_q8_binary', s.n===10000 && s.binaryOnly && s.maxArcHist['6']===3341 && s.maxArcHist['10']===6659, s.maxArcHist);
}
// 8. Python independent verifier
{
  const v = read('verify_k1429.json');
  chk('py_V1', v.V1.every(r=>r.ok), v.V1.map(r=>({q:r.q, N:[r.N0,r.N1,r.N2]})));
  chk('py_V2', v.V2.ok, v.V2.census);
  chk('py_V3', v.V3.ok, v.V3.sizes);
  chk('py_V4', v.V4.ok, {caps3: v.V4.caps3_direct, caps4: v.V4.caps4_direct, nLines: v.V4.nLines});
  chk('py_V5', v.V5.ok, v.V5.witnesses.length);
}
const failed = checks.filter(c=>!c.pass);
const summary = {all_pass: failed.length===0, total: checks.length, failed: failed.length, checks};
fs.writeFileSync(__dirname + '/../out/summary.json', JSON.stringify(summary, null, 1) + '\n');
process.stdout.write(JSON.stringify({all_pass: summary.all_pass, total: checks.total, failed: summary.failed}) + '\n');
if (failed.length) process.exitCode = 1;
