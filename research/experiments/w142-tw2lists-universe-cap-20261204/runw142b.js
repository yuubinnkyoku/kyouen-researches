#!/usr/bin/env node
// runw142b.js — threshold + 2^7-coordinate batteries (w142-fixed.js vs w132-repaired.js).
//
// th battery: f in {16,32,48,80} (v2(f) = 4..6? no: 4,5,4,4 -> depth2 = 6,7,6,6),
//   k in {64,65,66} = the first k outside the old k<=57 universe with a split
//   coordinate d=64 (k mod 64 in {0,1,2}). Prediction (registered before the
//   runs, refining w140 (d)): the old engine's m=64 sigma=1 residuals first
//   fire exactly when 2^depth2 >= 64, i.e. v2(f) >= 4; the new engine is clean.
// t2 battery: k=256 (first k with a d=128 split coordinate, k mod 128 = 0).
//   Differential: m=128 residuals appear in the old engine only when
//   2^depth2 >= 128, i.e. v2(f) >= 5 (f=32 yes, f=16 no). m=64 co-fires
//   whenever m=128 fires (k mod 128 in {0,1,2} => k mod 64 in {0,1,2}).
// Crash-safe: skips runs whose output file already exists.
'use strict';
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const HERE = __dirname;
const OUT = path.join(HERE, 'outputs');
fs.mkdirSync(OUT, { recursive: true });

const ENGINES = { old: 'w132-repaired.js', new: 'w142-fixed.js' };
const JOBS = [];
for (const mode of ['d16', 'd32', 'd48', 'd80'])
  for (const k of [64, 65, 66])
    for (const [tag, eng] of Object.entries(ENGINES))
      JOBS.push({ mode, k, tag, eng, out: `w142-th-${mode}-k${k}-${tag}.txt` });
for (const mode of ['d16', 'd32'])
  for (const k of [256])
    for (const [tag, eng] of Object.entries(ENGINES))
      JOBS.push({ mode, k, tag, eng, out: `w142-t2-${mode}-k${k}-${tag}.txt` });

for (const j of JOBS) {
  const out = path.join(OUT, j.out);
  if (fs.existsSync(out)) { console.log(`skip ${j.out} (exists)`); continue; }
  const t0 = Date.now();
  try {
    const stdout = execFileSync('node', [path.join(HERE, j.eng), j.mode, String(j.k), String(j.k)],
      { maxBuffer: 1 << 28, stdio: ['ignore', 'pipe', 'ignore'] });
    fs.writeFileSync(out, stdout);
    console.log(`done ${j.out}: ${stdout.length} bytes in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  } catch (e) {
    const msg = `# RUN-FAILED mode=${j.mode} k=${j.k} engine=${j.tag} at ${new Date().toISOString()}\n# code=${e.status ?? 'signal'} signal=${JSON.stringify(e.signal ?? null)}\n# likely host OOM (cgroup ~1.04 GiB); recorded for a host with more memory\n`;
    fs.writeFileSync(out + '.FAILED', msg);
    console.log(`FAILED ${j.out}: ${e.signal ?? e.status ?? e.message}`);
  }
}
console.log('th/t2 battery complete');
