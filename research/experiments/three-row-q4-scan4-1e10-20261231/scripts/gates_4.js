// gates_4.js — external gates for scan_4@1e10 (fast lane 0930z).
// G5: census cross (independent engine census_v3.js, K8281): every census
//     first-occurrence span must be in hits iff its maxf >= 4, with exact mult.
// G5b: quantitative — for K_min=4 census mults {5,7,10,15,20,30}, scan_4 hits
//     with s <= 1e9 must number exactly the census multCounts.
// G3neg: (a) no hit with maxf >= 10 (published hits_10@1e17 has 0 rows <= 1e10,
//     exhaustive for maxf >= 10 <= 1e17); (b) Pell k <= 12 spans (all maxf = 2)
//     must not appear; (c) s = 1 must not appear.
// G6: sortedness of hits (candidates ascending) and absence/found table for the
//     20 open K_min=4 targets.
'use strict';
const fs = require('fs');
const { factorSBig } = require('./ladder_scan.js');

const WORK = process.env.LADDER_WORK || '.';
const hits = fs.readFileSync(WORK + '/hits_4_10000000000.txt', 'utf8').trim().split('\n').slice(1)
  .map(l => { const [s, mult, D, S, fac] = l.split('\t'); return { s: BigInt(s), mult: Number(mult), D: Number(D), S: Number(S), fac }; });
const hitMap = new Map(hits.map(h => [h.s.toString(), h]));

function maxfOfFac(fac) {
  let maxf = 0;
  for (const t of fac.split(' * ')) {
    const m = t.match(/^(\d+)\^(\d+)$/);
    const p = BigInt(m ? m[1] : t);
    const e = m ? Number(m[2]) : 1;
    if (p !== 2n && p % 8n === 1n && e > maxf) maxf = e;
  }
  return maxf;
}

let pass = true;
function gate(name, ok, detail) {
  console.log((ok ? 'PASS' : 'FAIL') + ' ' + name + (detail ? ' — ' + detail : ''));
  if (!ok) pass = false;
}

// ---- G5: census first occurrences (K8281 census_1e9) ----
const censusFO = [[1,3],[2,63],[3,915],[4,309],[5,6984],[6,11319],[7,73923069],[8,14487],[9,149365],[10,2248083],[12,32031],[13,63977712],[14,146335776],[15,21123829],[16,103465],[18,2416377],[20,3250335],[24,1352568],[27,355174883],[30,817162480],[32,912597],[36,14323659],[40,64888833],[48,20227929],[54,916452765],[64,29624367],[72,377204775],[96,340313347],[128,771252495]];
{
  let miss = 0, fp = 0, checked = 0;
  for (const [m, s] of censusFO) {
    const r = factorSBig(BigInt(s), 401);
    const inHits = hitMap.has(String(s));
    if (r.kind !== 'span') {
      if (inHits) { fp++; console.log('  G5 FALSE POSITIVE (reject in hits) s=' + s); }
      continue;
    }
    if (r.mult !== m) { console.log('  G5 ENGINE MISMATCH s=' + s + ' census mult=' + m + ' engine mult=' + r.mult); miss++; continue; }
    const mf = maxfOfFac(r.fac.map(([p, e]) => p + (e > 1 ? '^' + e : '')).join(' * '));
    checked++;
    if (mf >= 4 && !inHits) { miss++; console.log('  G5 MISS s=' + s + ' mult=' + m + ' maxf=' + mf); }
    if (mf < 4 && inHits) { fp++; console.log('  G5 FALSE POSITIVE s=' + s + ' mult=' + m + ' maxf=' + mf); }
  }
  gate('G5-census-cross', miss === 0 && fp === 0, 'spans=' + censusFO.length + ' factored-spans=' + checked + ' miss=' + miss + ' fp=' + fp);
}

// ---- G5b: quantitative counts for K_min=4 census mults ----
{
  const censusCounts = { 5: 1410, 7: 3, 10: 1177, 15: 8, 20: 331, 30: 2 };
  let bad = 0;
  const cnt = new Map();
  for (const h of hits) if (h.s <= 1000000000n) cnt.set(h.mult, (cnt.get(h.mult) || 0) + 1);
  for (const [m, c] of Object.entries(censusCounts)) {
    const got = cnt.get(Number(m)) || 0;
    if (got !== c) { bad++; console.log('  G5b MISMATCH mult=' + m + ' census=' + c + ' scan4<1e9=' + got); }
  }
  gate('G5b-quantitative-Kmin4', bad === 0, JSON.stringify(censusCounts));
  // also: every mult present in scan_4 <= 1e9 must have census count >= scan count
  let bad2 = 0;
  const censusAll = {1:36316534,2:43752949,3:447405,4:19421793,5:1410,6:440024,7:3,8:4091770,9:1430,10:1177,12:141661,13:1,14:9,15:8,16:426866,18:1057,20:331,24:17981,27:4,30:2,32:20477,36:192,40:27,48:810,54:1,64:350,72:5,96:12,128:1};
  for (const [m, c] of cnt) {
    if (!(m in censusAll)) { bad2++; console.log('  G5b mult=' + m + ' not in census table'); continue; }
    if (c > censusAll[m]) { bad2++; console.log('  G5b mult=' + m + ' scan=' + c + ' > census=' + censusAll[m]); }
  }
  gate('G5b-subcount-all', bad2 === 0, 'mults in scan<=1e9: ' + [...cnt.keys()].sort((a,b)=>a-b).join(','));
}

// ---- G3neg ----
{
  let big = 0, maxMaxf = 0;
  for (const h of hits) { const mf = maxfOfFac(h.fac); if (mf > maxMaxf) maxMaxf = mf; if (mf >= 10) { big++; console.log('  G3neg maxf>=10 s=' + h.s + ' mf=' + mf); } }
  gate('G3neg-maxf-le9', big === 0, 'max maxf in hits = ' + maxMaxf);
  const pell12 = ['8','48','280','1632','9512','55440','323128','1883328','10976840','63977712','372889432','2173358880'];
  let fp = 0;
  for (const s of pell12) if (hitMap.has(s)) { fp++; console.log('  G3neg Pell k<=12 in hits s=' + s); }
  if (hitMap.has('1')) { fp++; console.log('  G3neg s=1 in hits'); }
  gate('G3neg-pell-and-s1', fp === 0, 'pell12=' + pell12.length + ' spans');
}

// ---- G6: sortedness + targets ----
{
  let sortedOk = true;
  for (let i = 1; i < hits.length; i++) if (hits[i].s < hits[i - 1].s) { sortedOk = false; console.log('  G6 unsorted at ' + i); break; }
  gate('G6-sorted', sortedOk, 'rows=' + hits.length);
  const targets = [25,37,45,50,60,62,67,75,80,90,100,112,120,125,135,150,160,180,187,200];
  const tset = new Set(targets);
  const found = new Map();
  for (const h of hits) if (tset.has(h.mult)) { if (!found.has(h.mult)) found.set(h.mult, h); }
  const absent = targets.filter(m => !found.has(m));
  const present = [...found.entries()].sort((a, b) => a[0] - b[0]);
  console.log('targets absent <= 1e10 (' + absent.length + '): ' + absent.join(','));
  for (const [m, h] of present) console.log('target FOUND mult=' + m + ' first=' + h.s + ' D=' + h.D + ' S=' + h.S + ' fac=' + h.fac);
  gate('G6-targets', true, 'absent=' + absent.length + ' found=' + present.length);
}

console.log(pass ? 'ALL EXTERNAL GATES PASS' : 'EXTERNAL GATES FAIL');
process.exit(pass ? 0 : 1);
