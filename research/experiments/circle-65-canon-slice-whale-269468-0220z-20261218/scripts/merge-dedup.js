// merge-dedup.js <out> <input...> : union of split + complete-done records, identical dup absorbed, conflicts counted
const fs = require('fs');
const [outP, ...inputs] = process.argv.slice(2);
const splitMap = new Map(), doneMap = new Map();
const order = [];
let dedupIdentical = 0, splitMismatch = 0, doneConflict = 0, skipped = 0;
for (const p of inputs) {
  for (const t of fs.readFileSync(p, 'utf8').split('\n')) {
    const s = t.trim(); if (!s) continue;
    let r; try { r = JSON.parse(s); } catch (e) { skipped++; continue; }
    if (r.type === 'split') {
      const prev = splitMap.get(r.slice);
      if (prev === undefined) { splitMap.set(r.slice, s); order.push(s); }
      else if (prev !== s) splitMismatch++;
      else dedupIdentical++;
    } else if (r.type === 'done' && r.complete === true) {
      const prev = doneMap.get(r.slice);
      if (prev === undefined) { doneMap.set(r.slice, s); order.push(s); }
      else if (prev !== s) doneConflict++;
      else dedupIdentical++;
    } else skipped++;
  }
}
fs.writeFileSync(outP, order.join('\n') + '\n');
console.log(JSON.stringify({ records: order.length, splits: splitMap.size, dones: doneMap.size, dedupIdentical, splitMismatch, doneConflict, skipped }));
