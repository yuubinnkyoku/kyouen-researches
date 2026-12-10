// census2.js -- corrected per-class census (localKilled separated from scan
// verdicts) + D1-survivor sub-branch cross-tab for conjecture C2.
'use strict';
function gcd(a,b){while(b){const t=a%b;a=b;b=t;}return a;}
const PHI3 = Math.sqrt(9+4*Math.sqrt(5));
function slopeCase(A,B){ if(gcd(A,B)!==1) return 0; if(!(3*B<A)) return 0; if(!(B*PHI3<A)) return 0; if(A%27===0) return 2; if(B%9===0) return 3; return 0; }
const fs = require('fs');
const files = ['sweep_1000.jsonl','sweep_ext_1001_1200.jsonl','sweep_ext_1201_1400.jsonl','sweep_ext_1401_1600.jsonl','sweep_ext_1601_1800.jsonl','sweep_ext_1801_2000.jsonl'];
const rows = files.flatMap(f=>fs.readFileSync(f,'utf8').trim().split('\n').map(JSON.parse));
const verdict = new Map(rows.map(r=>[`${r.A},${r.B},${r.case}`, r.verdict]));
// late resolution of the 6 unresolved-period slopes (high-cap rescan):
const resolved = new Map();
for (const l of (fs.existsSync('resolve_unresolved.jsonl') ? fs.readFileSync('resolve_unresolved.jsonl','utf8').trim().split('\n') : [])) {
  const r = JSON.parse(l);
  resolved.set(`${r.A},${r.B},${r.case}`, r.verdict);
}
const census = {};
function bump(k, v, paperExcl) {
  if (!census[k]) census[k] = { elig: 0, paperExcl: 0, localKilled: 0, scanExcl: 0, scanExclDiv: 0, found: 0, unresolved: 0, survivors: 0 };
  const c = census[k];
  c.elig++;
  if (v === 'found') c.found++;
  else if (v === 'unresolved-period') c.unresolved++;
  else if (v === 'localKilled') c.localKilled++;
  else if (v === 'excluded-div') c.scanExclDiv++;
  else if (v === 'excluded-late') { c.scanExcl++; c.resolvedLate = (c.resolvedLate||0)+1; }
  else c.scanExcl++;
  if (paperExcl) c.paperExcl++; else c.survivors++;
}
const d1sub = {};   // sub-branch cross-tab within D1 (A' mod 8, B mod 8) -> {elig, survivors(Q=8 mod 64), found}
for (let A = 2; A <= 2000; A++) for (let B = 1; B < A; B++) {
  const c = slopeCase(A, B); if (!c) continue;
  let v = verdict.get(`${A},${B},${c}`) || 'localKilled';
  if (v === 'unresolved-period' && resolved.get(`${A},${B},${c}`) === 'excluded') v = 'excluded-late';
  if (c === 3) {
    const P = A*A - B*B;
    if (B % 18 === 0) bump('A', v, false);
    else if (A % 2 === 0) bump('C', v, false);
    else if (P % 16 === 0) bump('B1', v, P % 64 !== 16);
    else bump('B2', v, P % 64 !== 56);
  } else {
    const Ap = A / 27;
    const Q2 = 81*Ap*Ap - B*B, P2 = 729*Ap*Ap - B*B;
    if (Ap % 2 === 1 && B % 2 === 1) {
      const t4a = (Ap*Ap - B*B) % 16 !== 0;
      if (t4a) {
        bump('D1', v, Q2 % 64 !== 8);
        const key = `A'≡${Ap%8}(8),B≡${B%8}(8)`;
        if (!d1sub[key]) d1sub[key] = { elig: 0, paperSurv: 0, found: 0 };
        d1sub[key].elig++;
        if (Q2 % 64 === 8) d1sub[key].paperSurv++;
        if (v === 'found') d1sub[key].found++;
      } else bump('D2', v, P2 % 64 !== 56);
    } else bump('E', v, false);
  }
}
console.log(JSON.stringify({ census, d1sub }, null, 1));
