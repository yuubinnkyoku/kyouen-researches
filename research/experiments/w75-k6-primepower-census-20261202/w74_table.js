const fs = require('fs');
const oprof = orders => { const m = new Map(); for (const o of orders) m.set(o,(m.get(o)||0)+1); return [...m.entries()].sort((a,b)=>a[0]-b[0]).map(([o,c])=>`${o}x${c}`).join(','); };
const lines = [];
for (const q of [5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,49]) {
  const r = JSON.parse(fs.readFileSync(`outputs/w74_census_q${q}.json`,'utf8'));
  lines.push(`q=${q} p=${r.p} n=${r.n} |G|=${r.groupOrder} sets=${r.total} N=${r.nOrbits} N_PSL=${r.N_PSL} split=${r.splitOrbits} burnside=${r.burnsideCheck} sum=${r.sumCheck} ${r.elapsed_ms}ms`);
  for (const t of r.types) lines.push(`  stab=${t.stabOrder} orders=[${oprof(t.orders)}] part=${t.part.join('+')} n=${t.count} stabInPSL=${t.split}`);
  if (r.sublineInfo) { const ins = r.sublineInfo.filter(s=>s.inside); lines.push(`  sublineInside: ${ins.map(s=>`stab${s.stabOrder} rep[${s.repF.join(',')}]`).join(' ; ')}`); }
}
fs.writeFileSync('outputs/w74_table.txt', lines.join('\n') + '\n');
console.log('written');