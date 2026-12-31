#!/usr/bin/env node
// K8267 central verifier: comp2 = 72*sum_{k in K_true, k<=m-1} mult(k)*(m-k)
// Independent prediction from the Diophantine parameterization
// (u | a2^2+4, a1=(a2-u)/2, s=a2+(v-u)/2), checked against raw counter output.
// Usage: node verify_diophantine_identity.js <jsonl>... 
// Each jsonl line: {"m":..,"comp2":..,"C":..,"spans":[{"span":..,"inst":..,"classes":..}]}
const fs = require('fs');

// --- Diophantine span set with multiplicities, for spans <= S ---
function diophantineSpans(S) {
  const sols = new Map(); // s -> [{a1,a2,u,v}]
  const a2max = 2 * S + 10;
  for (let a2 = 1; a2 <= a2max; a2++) {
    const n = a2 * a2 + 4;
    for (let u = 1; u <= a2; u++) {
      if (n % u !== 0) continue;
      if ((u - a2) % 2 !== 0) continue;
      const v = n / u;
      if ((v - u) % 2 !== 0) continue;
      const a1 = (a2 - u) / 2;
      const s = a2 + (v - u) / 2;
      if (s < 3 || 2 * a2 >= s || 2 * a1 >= s || s > S) continue;
      if (!sols.has(s)) sols.set(s, []);
      sols.get(s).push({ a1, a2, u, v });
    }
  }
  return sols;
}

// --- published reference C(m) values (round2_identity_check.txt, K2068 kit) ---
const REF_C = { 4: 2, 5: 4, 6: 6, 7: 8, 8: 10, 9: 12, 10: 16, 11: 20, 12: 24, 13: 28, 14: 32, 15: 36, 16: 42, 17: 48, 18: 54, 19: 60, 20: 68, 21: 76, 22: 86, 23: 96, 24: 106, 25: 118, 26: 130, 27: 142, 28: 154, 29: 166, 30: 178 };

const files = process.argv.slice(2);
const records = [];
for (const f of files) {
  for (const line of fs.readFileSync(f, 'utf8').split('\n')) {
    if (!line.trim()) continue;
    const r = JSON.parse(line);
    if (typeof r.m === 'number' && typeof r.C === 'number') records.push(r);
  }
}
records.sort((a, b) => a.m - b.m);
const S = Math.max(...records.map(r => r.m)) + 1;
const sols = diophantineSpans(S);
const spans = [...sols.keys()].sort((a, b) => a - b);

function predC(m) {
  let sum = 0;
  for (const k of spans) {
    if (k > m - 1) break;
    sum += sols.get(k).length * (m - k);
  }
  return 2 * sum;
}

let pass = 0, fail = 0;
console.log('# K8267 Diophantine identity check (comp2 = 72*sum mult(k)*(m-k))');
console.log('# spans(S=' + S + '): ' + JSON.stringify(spans));
console.log('# mult>1: ' + JSON.stringify(spans.filter(s => sols.get(s).length > 1).map(s => s + ':' + sols.get(s).length)));
for (const r of records) {
  const pc = predC(r.m);
  const ok = (pc === r.C);
  // also check comp2 = 72*sum/... : C = comp2/36
  const okComp = (r.comp2 !== undefined) ? (r.comp2 === 36 * r.C) : true;
  // per-span checks: classes == 72*mult, inst == classes*(m-span)
  let spanOk = true;
  const spanDetail = [];
  for (const sp of r.spans || []) {
    const mult = sols.get(sp.span)?.length;
    const expClasses = 72 * mult;
    const expInst = expClasses * (r.m - sp.span);
    if (sp.classes !== expClasses || sp.inst !== expInst) spanOk = false;
    spanDetail.push(sp.span + ':' + sp.classes + '/' + expClasses);
  }
  const refOk = (REF_C[r.m] !== undefined) ? (REF_C[r.m] === r.C) : true;
  const status = (ok && okComp && spanOk && refOk) ? 'PASS' : 'FAIL';
  if (status === 'PASS') pass++; else fail++;
  console.log('m=' + r.m + ' C=' + r.C + ' pred=' + pc + ' comp2ok=' + okComp + ' refOk=' + (REF_C[r.m] !== undefined ? refOk : 'n/a') + ' spansOk=' + spanOk + ' [' + spanDetail.join(',') + '] ' + status);
}
console.log('# ' + pass + ' PASS, ' + fail + ' FAIL');
// Report observed span set vs predicted
const obsSpans = new Set();
for (const r of records) for (const sp of r.spans || []) obsSpans.add(sp.span);
const obsArr = [...obsSpans].sort((a,b)=>a-b);
const maxObs = Math.max(...records.map(r=>r.m)) - 1;
const predInRange = spans.filter(s => s <= maxObs);
const missing = predInRange.filter(s => !obsSpans.has(s));
const extra = obsArr.filter(s => !sols.has(s));
console.log('# observed spans: ' + JSON.stringify(obsArr));
console.log('# predicted spans <= ' + maxObs + ': ' + JSON.stringify(predInRange));
console.log('# missing (predicted but not observed): ' + JSON.stringify(missing));
console.log('# extra (observed but not predicted): ' + JSON.stringify(extra));
process.exit(fail === 0 && missing.length === 0 && extra.length === 0 ? 0 : 1);
