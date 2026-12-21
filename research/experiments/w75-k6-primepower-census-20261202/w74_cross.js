// w73 cross-check: compare per-prime-q type multisets (stabOrder, order profile, part, split)
const fs = require('fs');
const w73 = JSON.parse(fs.readFileSync('w73_census.json','utf8'));
const oprof = orders => { const m = new Map(); for (const o of orders) m.set(o,(m.get(o)||0)+1); return [...m.entries()].sort((a,b)=>a[0]-b[0]).map(([o,c])=>`${o}x${c}`).join(','); };
let allOK = true;
for (const e of w73) {
  const f = `outputs/w74_census_q${e.q}.json`;
  if (!fs.existsSync(f)) { console.log(`q=${e.q}: no w74 file`); continue; }
  const w74 = JSON.parse(fs.readFileSync(f,'utf8'));
  const problems = [];
  if (w74.nOrbits !== e.N) problems.push(`N: ${w74.nOrbits} vs ${e.N}`);
  if (w74.splitOrbits !== e.nSplit) problems.push(`split: ${w74.splitOrbits} vs ${e.nSplit}`);
  // type multiset
  const key = t => `${t.stabOrder}|${oprof(t.orders)}|${t.part.join('+')}`;
  const a = new Map(); for (const t of e.types) a.set(t.sig, t.n); // w73 sig includes gfprof; rebuild from fields
  const b = new Map(); for (const t of w74.types) b.set(`${t.stabOrder}|${oprof(t.orders)}|${t.part.join('+')}`, t.count);
  // compare using stabOrder|oprof|part only (drop gfprof from w73 sig)
  const a2 = new Map();
  for (const t of e.types) {
    const sig = `${t.stabOrder}|${t.oprof}|${t.part}`;
    a2.set(sig, (a2.get(sig)||0) + t.n);
  }
  const sigs = new Set([...a2.keys(), ...b.keys()]);
  for (const s of sigs) {
    if ((a2.get(s)||0) !== (b.get(s)||0)) problems.push(`type ${s}: ${a2.get(s)||0} vs ${b.get(s)||0}`);
  }
  if (problems.length) { allOK = false; console.log(`q=${e.q} MISMATCH: ${problems.join('; ')}`); }
  else console.log(`q=${e.q} OK (N=${e.N} types=${a2.size})`);
}
console.log(allOK ? 'ALL OK' : 'FAILURES PRESENT');