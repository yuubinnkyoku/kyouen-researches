'use strict';
// Summarize mutation spot checks (m2 / m3odd) vs baseline for o199m-r0 / o191m-r0.
const fs = require('fs');
function load(p) { return JSON.parse(fs.readFileSync(p, 'utf8')); }
const out = { battery: [], all_kill: true };
for (const tag of ['o199m-r0', 'o191m-r0']) {
  const base = load(`chunks/${tag}.json`);
  for (const mut of ['m2', 'm3']) {
    const fp = `chunks/${tag}-${mut}.json`;
    if (!fs.existsSync(fp)) { out.battery.push({ tag, mut, status: 'NOT_RUN' }); continue; }
    const m = load(fp);
    const bc = base.circles, mc = m.circles;
    // pair up by g
    const map = new Map(bc.map(c => [`${c.g[0]},${c.g[1]}`, c]));
    let nSame = 0, nPlus1 = 0, nOther = 0;
    for (const c of mc) {
      const b = map.get(`${c.g[0]},${c.g[1]}`);
      if (!b) { nOther++; continue; }
      const d = c.minSpan5 - b.minSpan5;
      if (d === 0) nSame++;
      else if (d === 1) nPlus1++;
      else nOther++;
    }
    const kill = mut === 'm2'
      ? (mc.length === bc.length && nPlus1 === mc.length)
      : (mc.length > bc.length * 10);
    out.battery.push({
      tag, mut, baseCircles: bc.length, mutCircles: mc.length,
      baseMin: bc.reduce((a, c) => Math.min(a, c.minSpan5), Infinity),
      mutMin: mc.reduce((a, c) => Math.min(a, c.minSpan5), Infinity),
      nSame, nPlus1, nOther, kill
    });
    if (!kill) out.all_kill = false;
  }
}
fs.writeFileSync('outputs/mut-odd4-spot.json', JSON.stringify(out, null, 1));
console.log(JSON.stringify(out, null, 1));
