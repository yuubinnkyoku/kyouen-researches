// gates_11.js — external gates for scan_4@1e11 (fast lane 0950z).
// G5: census cross (K8281, independent engine): 29 first occurrences,
//     in-hits iff maxf >= 4, mult exact.
// G5b: K_min=4 census mults {5,7,10,15,20,30}: hits count at s<=1e9 == census multCounts.
// G3neg: max maxf in hits <= 9 (published hits_10@1e17 has 0 rows <= 1e11,
//     re-verified firsthand in-session); Pell k<=14 spans (all maxf<=2) and s=1 absent.
// G7: published hits_4@1e10 (28,592 rows) is a row-for-row subset of hits_4@1e11.
// G8: 12 known first occurrences (all K_min>=4 mults with FO <= 1e11) == min-hit.
// G6: sortedness + target outcome table.
'use strict';
const fs = require('fs');
const { factorSBig } = require('./ladder_scan_1e11.js');

const WORK = process.env.LADDER_WORK || '.';
const HITS = WORK + '/hits_4_100000000000.txt';
const HITS10 = process.env.HITS10E10 || '/home/user/work-fl0930z/kit/output/hits_4_10000000000.txt';
const hits = fs.readFileSync(HITS, 'utf8').trim().split('\n').slice(1)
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

// ---- G5 ----
const censusFO = [[1,3],[2,63],[3,915],[4,309],[5,6984],[6,11319],[7,73923069],[8,14487],[9,149365],[10,2248083],[12,32031],[13,63977712],[14,146335776],[15,21123829],[16,103465],[18,2416377],[20,3250335],[24,1352568],[27,355174883],[30,817162480],[32,912597],[36,14323659],[40,64888833],[48,20227929],[54,916452765],[64,29624367],[72,377204775],[96,340313347],[128,771252495]];
{
  let miss = 0, fp = 0, checked = 0;
  for (const [m, s] of censusFO) {
    const r = factorSBig(BigInt(s), 401);
    const inHits = hitMap.has(String(s));
    if (r.kind !== 'span') { if (inHits) { fp++; console.log('  G5 FP (reject in hits) s=' + s); } continue; }
    if (r.mult !== m) { miss++; console.log('  G5 ENGINE MISMATCH s=' + s); continue; }
    const mf = maxfOfFac(r.fac.map(([p, e]) => p + (e > 1 ? '^' + e : '')).join(' * '));
    checked++;
    if (mf >= 4 && !inHits) { miss++; console.log('  G5 MISS s=' + s + ' mult=' + m); }
    if (mf < 4 && inHits) { fp++; console.log('  G5 FP s=' + s + ' mult=' + m); }
  }
  gate('G5-census-cross', miss === 0 && fp === 0, 'spans=' + censusFO.length + ' factored=' + checked);
}

// ---- G5b ----
{
  const censusCounts = { 5: 1410, 7: 3, 10: 1177, 15: 8, 20: 331, 30: 2 };
  const cnt = new Map();
  for (const h of hits) if (h.s <= 1000000000n) cnt.set(h.mult, (cnt.get(h.mult) || 0) + 1);
  let bad = 0;
  for (const [m, c] of Object.entries(censusCounts)) if ((cnt.get(Number(m)) || 0) !== c) { bad++; console.log('  G5b mult=' + m); }
  gate('G5b-quantitative-Kmin4', bad === 0, JSON.stringify(censusCounts));
}

// ---- G3neg ----
{
  let big = 0, maxMaxf = 0;
  for (const h of hits) { const mf = maxfOfFac(h.fac); if (mf > maxMaxf) maxMaxf = mf; if (mf >= 10) { big++; console.log('  G3neg maxf>=10 s=' + h.s); } }
  gate('G3neg-maxf-le9', big === 0, 'max maxf = ' + maxMaxf + ' (hits_10@1e17 has 0 rows <= 1e11, firsthand)');
  const pell14 = ['8','48','280','1632','9512','55440','323128','1883328','10976840','63977712','372889432','2173358880','12667263848','73996144912'];
  let fp = 0;
  for (const s of pell14) if (hitMap.has(s)) { fp++; console.log('  G3neg Pell in hits s=' + s); }
  if (hitMap.has('1')) { fp++; console.log('  G3neg s=1 in hits'); }
  gate('G3neg-pell14-and-s1', fp === 0, 'pell14=' + pell14.length + ' spans (k<=14, s_14=7.4e10<=1e11)');
}

// ---- G7: 1e10 hits row-for-row subset ----
{
  const small = fs.readFileSync(HITS10, 'utf8').trim().split('\n');
  const bigSet = new Set(fs.readFileSync(HITS, 'utf8').trim().split('\n'));
  let miss = 0;
  for (const l of small) if (!bigSet.has(l)) { miss++; if (miss <= 3) console.log('  G7 MISSING ' + l.slice(0, 60)); }
  gate('G7-subset-1e10', miss === 0, small.length + ' lines (incl header) checked, miss=' + miss);
}

// ---- G8: known FOs == min-hit ----
{
  const known = {5:'6984',7:'73923069',10:'2248083',14:'146335776',15:'21123829',20:'3250335',21:'14749565021',28:'1953632727',30:'817162480',56:'9098353151',80:'1217826685',84:'90831182509'};
  const minHit = new Map();
  for (const h of hits) if (!minHit.has(h.mult)) minHit.set(h.mult, h.s.toString());
  let bad = 0;
  for (const [m, s] of Object.entries(known)) if (minHit.get(Number(m)) !== s) { bad++; console.log('  G8 mult=' + m + ' got=' + minHit.get(Number(m)) + ' expect=' + s); }
  gate('G8-known-FOs', bad === 0, '12 FOs (incl 84@90831182509 in (1e10,1e11])');
}

// ---- G6 ----
{
  let sortedOk = true;
  for (let i = 1; i < hits.length; i++) if (hits[i].s < hits[i - 1].s) { sortedOk = false; break; }
  gate('G6-sorted', sortedOk, 'rows=' + hits.length);
  const targets = [25,37,45,50,60,62,67,75,80,90,100,112,120,125,135,150,160,180,187,200];
  const minHit2 = new Map();
  for (const h of hits) if (targets.includes(h.mult) && !minHit2.has(h.mult)) minHit2.set(h.mult, h);
  const absent = targets.filter(m => !minHit2.has(m));
  console.log('targets absent <= 1e11 (' + absent.length + '): ' + absent.join(','));
  for (const [m, h] of [...minHit2.entries()].sort((a, b) => a[0] - b[0])) console.log('target FOUND mult=' + m + ' first=' + h.s + ' D=' + h.D + ' S=' + h.S);
  gate('G6-targets', true, 'absent=' + absent.length + ' found=' + minHit2.size);
}

console.log(pass ? 'ALL EXTERNAL GATES PASS' : 'EXTERNAL GATES FAIL');
process.exit(pass ? 0 : 1);
