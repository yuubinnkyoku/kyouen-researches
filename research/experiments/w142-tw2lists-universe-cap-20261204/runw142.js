#!/usr/bin/env node
// runw142.js — regression battery: 8 modes x (old, new) engine, k=4..57.
// Claim under test: for v2(f) <= 3 the removed `d <= 57` cap is INERT
// (depth2 = v2(f)+2 <= 5, so 2^depth2 <= 32 < 64 <= the first capped coordinate),
// hence old and new outputs must be byte-identical in the old k<=57 universe.
// Crash-safe: skips pairs whose two outputs already exist.
'use strict';
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const HERE = __dirname;
const OUT = path.join(HERE, 'outputs');
fs.mkdirSync(OUT, { recursive: true });

const MODES = ['d16', 'd32', 'd48', 'd64', 'd80', 'd96', 'd11', 'd34'];
const ENGINES = { old: 'w132-repaired.js', new: 'w142-fixed.js' };

for (const mode of MODES) {
  for (const [tag, eng] of Object.entries(ENGINES)) {
    const out = path.join(OUT, `w142-reg-${mode}-${tag}.txt`);
    if (fs.existsSync(out)) { console.log(`skip ${mode} ${tag} (exists)`); continue; }
    const t0 = Date.now();
    const stdout = execFileSync('node', [path.join(HERE, eng), mode, '4', '57'],
      { maxBuffer: 1 << 28, stdio: ['ignore', 'pipe', 'ignore'] });
    fs.writeFileSync(out, stdout);
    console.log(`done ${mode} ${tag}: ${stdout.length} bytes in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  }
}
console.log('reg battery complete');
