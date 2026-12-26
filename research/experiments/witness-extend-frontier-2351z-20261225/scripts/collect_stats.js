'use strict';
// Collect all taskLines from output/*.jsonl into one summary JSON.
const fs = require('fs');
const dir = 'ext6-root/output';
const out = [];
for (const f of fs.readdirSync(dir).filter(n => n.endsWith('.jsonl')).sort()) {
  for (const line of fs.readFileSync(dir + '/' + f, 'utf8').split('\n')) {
    if (!line.trim()) continue;
    let d; try { d = JSON.parse(line); } catch (e) { continue; }
    if (d.taskLine) out.push({ file: f, ...d.taskLine });
  }
}
fs.writeFileSync('ext6-root/output/task-stats-summary.json', JSON.stringify(out, null, 1));
// compact table
for (const t of out) {
  const s = t.stats;
  console.log([t.file, `w${t.task.w}q${t.task.q}`, `${t.task.baseM}->${t.task.targetM}`, `off${t.task.off}`, `rmax${t.task.rmax}`, `base=${t.task.base}`, `leaves=${s.leaves}`, `subsets=${s.subsets}`, `uOv=${s.uOverflow}`, `u2531=${s.u2531 || 0}`, `cand=${s.candPass}`, `wit=${t.witnesses}`, s.subCapHit ? 'SUBCAP-HIT' : ''].join(' '));
}
// witness count per file
console.log('---');
for (const f of fs.readdirSync(dir).filter(n => n.endsWith('.jsonl')).sort()) {
  const lines = fs.readFileSync(dir + '/' + f, 'utf8').split('\n').filter(l => l.trim());
  const wit = lines.filter(l => l.includes('"witness":{')).length;
  const task = lines.filter(l => l.includes('"taskLine":')).length;
  console.log(`${f}: ${wit} witnesses, ${task} taskLines`);
}
