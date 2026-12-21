#!/usr/bin/env node
// compare_100.js — 本実装の UV=100 掃引が K2146 出版の selfseed_sweep_100.json と
// 全 valid 候補で（A,B,Dpp,localOK,solvable,kmin,T に関して）完全一致するか検証する。
const fs = require('fs');
const pub = JSON.parse(fs.readFileSync(process.argv[2] || '/home/user/kyouen_selfseed_ext/published/selfseed_sweep_100.json', 'utf8'));
const mine = JSON.parse(fs.readFileSync(process.argv[3] || '/home/user/kyouen_selfseed_ext/output/sweep_100.json', 'utf8'));
const pubMap = new Map();
for (const e of pub.valid) pubMap.set(e.u + ',' + e.v + ',' + e.case, e);
const myMap = new Map();
for (const e of mine.valid) myMap.set(e.u + ',' + e.v + ',' + e.case, e);
let bad = 0;
const keysOnlyPub = [], keysOnlyMine = [];
for (const [k, e] of pubMap) {
  const m = myMap.get(k);
  if (!m) { keysOnlyPub.push(k); continue; }
  for (const f of ['A', 'B', 'Dpp', 'localOK', 'solvable', 'kmin', 'T']) {
    if ((e[f] ?? null) !== (m[f] ?? null)) { bad++; console.log('DIFF ' + k + ' field ' + f + ': pub=' + e[f] + ' mine=' + m[f]); }
  }
}
for (const k of myMap.keys()) if (!pubMap.has(k)) keysOnlyMine.push(k);
console.log('pub valid=' + pubMap.size + '  mine valid=' + myMap.size);
console.log('onlyInPub=' + keysOnlyPub.length + ' onlyInMine=' + keysOnlyMine.length);
if (keysOnlyPub.length) console.log('onlyInPub sample: ' + keysOnlyPub.slice(0, 20).join(' | '));
if (keysOnlyMine.length) console.log('onlyInMine sample: ' + keysOnlyMine.slice(0, 20).join(' | '));
console.log('fieldDiffs=' + bad);
console.log('pub solvable count=' + pub.valid.filter(e => e.solvable).length + '  mine=' + mine.valid.filter(e => e.solvable).length);
console.log('pub localOK count=' + pub.valid.filter(e => e.localOK).length + '  mine=' + mine.valid.filter(e => e.localOK).length);
console.log(bad === 0 && keysOnlyPub.length === 0 && keysOnlyMine.length === 0 ? 'REPRODUCTION: EXACT MATCH' : 'REPRODUCTION: FAILED');
process.exit(bad === 0 && keysOnlyPub.length === 0 && keysOnlyMine.length === 0 ? 0 : 1);
