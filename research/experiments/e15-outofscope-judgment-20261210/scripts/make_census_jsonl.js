#!/usr/bin/env node
// Convert wave-5 probe logs (runs/probe-*.log) into the kit-style census jsonl
// (same row shape as data/wave4-cycle-census.jsonl).
// Usage: node make_census_jsonl.js <probe1.log> <probe2.log> ... > out.jsonl
// Per branch (per log), the "P <key> CENSUS [...]" array line is preferred;
// if a branch has no CENSUS line (probe killed or aborted before DONE), the
// per-cycle progress lines "P <key> cycle#N: lam=..." are used instead.
// Rows: {"branch":"<p,q>","cycle":N,"lam":L,"events":E,"groups":G,"classes":C}
// Aborted-cap cycles keep the probe's marker convention (lam=-1 plus
// "lamGT":<cap>). Summary/DONE lines are not emitted (the wave-4 census jsonl
// carries per-cycle rows only; completeness is documented in the README).
const fs = require('fs');
const args = process.argv.slice(2);
if (args.length === 0) {
  console.error('usage: node make_census_jsonl.js <probe.log> [...]');
  process.exit(1);
}
const censusRe = /^P (pos|neg)\((\d+),(\d+)\) CENSUS (\[.*\])$/;
const cycleRe = /^P (pos|neg)\((\d+),(\d+)\) cycle#(\d+): lam=(\d+) events=(\d+) groups=(\d+) classes=(\d+) \(cum/;
let n = 0;
for (const path of args) {
  const log = fs.readFileSync(path, 'utf8');
  const census = new Map(); // branch -> rows
  const progress = new Map(); // branch -> rows
  const order = [];
  for (const line of log.split('\n')) {
    let m = line.match(censusRe);
    if (m) {
      const branch = `${m[2]},${m[3]}`;
      if (!order.includes(branch)) order.push(branch);
      census.set(branch, JSON.parse(m[4]).map((c) => Object.assign({ branch }, c)));
      continue;
    }
    m = line.match(cycleRe);
    if (m) {
      const branch = `${m[2]},${m[3]}`;
      if (!order.includes(branch)) order.push(branch);
      if (!progress.has(branch)) progress.set(branch, []);
      progress.get(branch).push({
        branch,
        cycle: +m[4],
        lam: +m[5],
        events: +m[6],
        groups: +m[7],
        classes: +m[8],
      });
    }
  }
  for (const branch of order) {
    const rows = census.get(branch) || progress.get(branch) || [];
    for (const row of rows) {
      console.log(JSON.stringify(row));
      n++;
    }
  }
}
console.error(`emitted ${n} cycle rows from ${args.length} logs`);
