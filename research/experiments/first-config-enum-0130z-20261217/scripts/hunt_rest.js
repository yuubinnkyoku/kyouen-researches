// run remaining missing q0 (50..64) at s=100 with brackets
const { execFileSync } = require('child_process');
const fs = require('fs');
const REM = process.argv[2].split(',').map(Number);
const S = 100;
const tmp = '/tmp/huntcfg'; fs.mkdirSync(tmp, { recursive: true });
function run(q0, s) {
  const f = `${tmp}/r${q0}-s${s}.json`;
  execFileSync(process.execPath, ['config_enum.js', '--q0', String(q0), '--s', String(s), '--json', f], { stdio: ['ignore','ignore','ignore'] });
  return JSON.parse(fs.readFileSync(f, 'utf8'));
}
const rows = [];
for (const q0 of REM) {
  const j = run(q0, S);
  const row = { q0, probeS: S, verdict: j.verdict, minSpan5OverCircles: j.minSpan5OverCircles };
  if (j.verdict === 'CONFIG_FOUND') {
    let lo = 40, hi = S;
    while (hi - lo > 1) { const mid = (lo+hi)>>1; const jm = run(q0, mid); if (jm.verdict==='CONFIG_FOUND') hi = mid; else lo = mid; }
    const jc = run(q0, hi);
    row.first = hi + 1;
    row.configMSet = [...new Set(jc.configs.map(c=>c.M))].sort((a,b)=>a-b);
    row.noConfigAt = lo;
  } else row.firstLowerBound = S + 2;
  rows.push(row);
  console.log(JSON.stringify(row));
}
fs.writeFileSync(process.argv[3], JSON.stringify({ probeS: S, baseNoConfig: 40, rows }, null, 1) + '\n');
