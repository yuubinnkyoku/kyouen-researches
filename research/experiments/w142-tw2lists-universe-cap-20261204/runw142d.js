#!/usr/bin/env node
// runw142d.js — a=8 extension battery (w142-fixed.js vs w132-repaired.js).
//
// Purpose: extend the finite confirmation of the K1639 general firing law
//   "old-engine residual class m=2^a fires iff depth2 >= a AND k mod 2^a in {0,1,2}"
// from a in {6,7} to a=8.
//
// Prediction (registered BEFORE the runs, 2026-12-04):
//   mode d64 (f=64, v2(f)=6, depth2=8), k=256 (k mod 2^a = 0 for a=6,7,8):
//   - old engine: m=64, m=128 AND m=256 sigma=1 residuals ALL fire
//     (first appearance of the m=2^8 class).
//   - new engine: fully clean; truth invariant.
//
// Measured outcome: CONFIRMED (old: m=64 x2 + m=128 x2 + m=256 x2,
// 6 FORM64 violations; new: 0 violations; realized/dead identical).
//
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
for (const [tag, eng] of Object.entries(ENGINES))
  JOBS.push({ mode: 'd64', k: 256, tag, eng, out: `w142-t4-d64-k256-${tag}.txt` });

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
console.log('t4 battery complete');
