// rebuild_done.js — 公刊compact表からcanon-run65のresume用doneファイルを再構築する。
//
// 使い方:
//   node rebuild_done.js --plan plan65.jsonl \
//     --compact run65-tier1-compact.jsonl.part-0,run65-tier1-compact.jsonl.part-1,... \
//     --donerows <完了済みplan先頭行数> \
//     --out run65-out.jsonl
//
// 意味論:
//   - plan65.jsonl はe昇順。canon-run65 はplan順に処理し、完了recordは
//     常に「plan先頭行の連続prefix」になる（prefix ''全走査のみで運用した場合）。
//   - --donerows N: plan先頭N行が完了済みであることを表す。
//     tier-1完走時は N=69329（e<=1e8の全軌道）。
//   - compact表は closed>0 のrepのみ収録（{i,c,m,l}）。それ以外の完了repは
//     closed=closedMultSum=0。cyclicは公刊記録では全0（非0のときはcompactに
//     別途記録されるべきで、このスクリプトの対象外）。
//   - 再構築recordは {rep,k,extras,h,e,prefix:"",leaves,closed,closedMultSum,cyclic:0,nodes:0,complete:true}。
//     canon-run65のresume判定は rep|prefix キーと complete のみを見るため
//     nodes=0はresume動作に影響しない。集計値は公刊summaryを権威とすること。
'use strict';
const fs = require('fs');
const args = process.argv.slice(2);
function opt(name, dflt) {
  const i = args.indexOf(name);
  return i >= 0 ? args[i + 1] : dflt;
}
const planPath = opt('--plan');
const compactPaths = (opt('--compact', '')).split(',').filter(Boolean);
const doneRows = Number(opt('--donerows'));
const outPath = opt('--out');
if (!planPath || !outPath || !(doneRows > 0)) {
  console.error('--plan, --out, --donerows required'); process.exit(2);
}
const plan = fs.readFileSync(planPath, 'utf8').split('\n').filter(t => t.trim()).map(l => JSON.parse(l));
if (doneRows > plan.length) { console.error('doneRows > plan length'); process.exit(2); }
const nz = new Map();
for (const p of compactPaths) {
  for (const l of fs.readFileSync(p, 'utf8').split('\n')) {
    const t = l.trim(); if (!t) continue;
    const r = JSON.parse(t);
    if (nz.has(r.i)) throw new Error('duplicate rep in compact: ' + r.i);
    nz.set(r.i, r);
  }
}
const out = [];
let sumC = 0, sumM = 0, nzc = 0;
for (let i = 0; i < doneRows; i++) {
  const row = plan[i];
  const c = nz.get(row.rep);
  if (c) { sumC += c.c; sumM += c.m; nzc++; }
  out.push({ rep: row.rep, k: row.k, extras: row.extras, h: row.h, e: row.e, prefix: '',
    leaves: c ? c.l : 0, closed: c ? c.c : 0, closedMultSum: c ? c.m : 0, cyclic: 0,
    nodes: 0, complete: true });
}
fs.writeFileSync(outPath, out.map(r => JSON.stringify(r)).join('\n') + '\n');
console.log(JSON.stringify({ mode: 'rebuild_done', doneRows, written: out.length,
  nonzeroInCompactUsed: nzc, rebuiltSumClosed: sumC, rebuiltSumMult: sumM }));
