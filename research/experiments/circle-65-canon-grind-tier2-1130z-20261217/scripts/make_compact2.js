// make_compact2.js — run65-out.jsonl（done records）から compact表 {i,c,m,l}（closed>0行）を
// 生成し、byteバランス4分割する。出力: <outprefix>-part-00..（1行1JSON・末尾改行）。
// 意味論は 0930z kit の compact と同一: compactに現れないdone軌道は closed=closedMultSum=0。
// cyclicは全done軌道で0（非0を検出した場合は即時に別記録が必要で本スクリプトの対象外）。
'use strict';
const fs = require('fs');
const args = process.argv.slice(2);
function opt(name, dflt) { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : dflt; }
const runPath = opt('--run');
const outPrefix = opt('--outprefix');
const nParts = Number(opt('--parts', '4'));
if (!runPath || !outPrefix) { console.error('--run, --outprefix required'); process.exit(2); }
const rows = [];
let done = 0, nz = 0, sumC = 0, sumM = 0, cy = 0;
for (const l of fs.readFileSync(runPath, 'utf8').split('\n')) {
  const t = l.trim(); if (!t) continue;
  const r = JSON.parse(t);
  if (!(r.complete && r.prefix === '')) continue;
  done++;
  sumC += r.closed; sumM += r.closedMultSum; cy += r.cyclic;
  if (r.closed > 0) { rows.push(JSON.stringify({ i: r.rep, c: r.closed, m: r.closedMultSum, l: r.leaves })); nz++; }
}
const totalBytes = rows.reduce((a, s) => a + s.length + 1, 0);
const per = Math.ceil(totalBytes / nParts);
let pi = 0, cur = [], curB = 0; const written = [];
for (const s of rows) {
  cur.push(s); curB += s.length + 1;
  if (curB >= per && pi < nParts - 1) {
    fs.writeFileSync(`${outPrefix}-part-0${pi}`, cur.join('\n') + '\n');
    written.push({ part: pi, rows: cur.length, bytes: curB });
    pi++; cur = []; curB = 0;
  }
}
if (cur.length) { fs.writeFileSync(`${outPrefix}-part-0${pi}`, cur.join('\n') + '\n'); written.push({ part: pi, rows: cur.length, bytes: curB }); }
console.log(JSON.stringify({ mode: 'make_compact2', doneRows: done, nonzero: nz, sumClosed: sumC, sumClosedMultSum: sumM, sumCyclic: cy, parts: written }));
