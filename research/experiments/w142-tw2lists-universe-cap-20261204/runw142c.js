#!/usr/bin/env node
// runw142c.js — cycle-2 + negative-control battery (w142-fixed.js vs w132-repaired.js).
//
// Purpose: strengthen the finite confirmation of the K1639 firing condition
//   "old-engine m=64 sigma=1 residuals fire iff v2(f) >= 4 AND k mod 64 in {0,1,2}"
// beyond the first cycle (k=64,65,66) and k=256.
//
// Predictions (registered BEFORE the runs):
//   (i) negative control d16 k=100 (100 mod 64 = 36, outside {0,1,2}):
//       old engine CLEAN (0 violations), old == new byte-identical
//       (the npgl cap is inert when d=64 is not a firing coordinate).
//  (ii) cycle-2 rows d16/d32 k=128,129,130 (k mod 64 in {0,1,2}):
//       old engine fires the standard m=64 sigma=1 signature
//       (FORM*-VIOLATION + NAIVE-MISS + KILLER-STRUCT-FAIL m=64 only);
//       new engine fully clean; truth invariant (same realized/dead counts).
// (iii) d32 k=128: NO m=128 residuals (d=128 split coordinate first enters
//       at k=256; at k=128 only the m=64 class can fire).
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
for (const mode of ['d16'])
  for (const k of [100, 128, 129, 130])
    for (const [tag, eng] of Object.entries(ENGINES))
      JOBS.push({ mode, k, tag, eng, out: `w142-t3-${mode}-k${k}-${tag}.txt` });
for (const mode of ['d32'])
  for (const k of [128, 129, 130])
    for (const [tag, eng] of Object.entries(ENGINES))
      JOBS.push({ mode, k, tag, eng, out: `w142-t3-${mode}-k${k}-${tag}.txt` });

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
console.log('t3 battery complete');
