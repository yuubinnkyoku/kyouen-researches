const fs = require('fs');
const recs = fs.readFileSync(process.argv[2], 'utf8').split('\n').filter(t => t.trim()).map(t => JSON.parse(t));
const splitMap = new Map(), doneSet = new Set();
for (const r of recs) { if (r.type === 'split') splitMap.set(r.slice, { c0: BigInt(r.c0), c1: BigInt(r.c1) }); else if (r.type === 'done' && r.complete) doneSet.add(r.slice); }
const stack = [{ s: '', c: BigInt(process.argv[3]) }]; const leaves = [];
while (stack.length) { const w = stack.pop();
  if (doneSet.has(w.s)) continue;
  if (splitMap.has(w.s)) { const cc = splitMap.get(w.s); stack.push({ s: w.s + '0', c: cc.c0 }, { s: w.s + '1', c: cc.c1 }); continue; }
  if (w.c > 0n) leaves.push({ s: w.s, c: w.c });
}
const mid = leaves.filter(x => x.c >= 2500000000n && x.c < 5000000000n);
mid.sort((a, b) => Number(b.c - a.c));
const pick = [mid[0], mid[Math.floor(mid.length/4)], mid[Math.floor(mid.length/2)]];
console.log(JSON.stringify(pick.map(x => ({ c: x.c.toString() }))));
fs.writeFileSync(process.argv[4], pick.map(x => x.s).join('\n') + '\n');
