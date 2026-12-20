// runcrossroots.js — driver: run crossroots.js over the published prescan
// corpus and write outputs/crossroots-battery.json.
'use strict';
const fs = require('fs');
const { execSync } = require('child_process');

const FILES = ['prescan12','prescan14','prescan16','prescan18','prescan20','prescan22',
  'prescan24','prescan26','prescan28','prescan30','prescan32','prescan34','prescan36',
  'prescan38','prescan40','prescan42','prescan48','prescan50'];

const files = [];
let allOK = true, totalForms = 0, totalRoots = 0, totalSpotChecks = 0, totalMismatches = 0;
for (const f of FILES) {
  const r = JSON.parse(execSync('node crossroots.js ' + f + '.json', { encoding: 'utf8' }));
  files.push(r);
  if (!r.allOK) allOK = false;
  for (const win of ['epminus', 'epplus']) {
    for (const x of r.windows[win].forms || []) {
      totalForms++;
      totalRoots += x.rootCount;
      totalSpotChecks += x.spotVerify.spots;
      totalMismatches += x.spotVerify.mismatches;
    }
  }
}
const out = {
  script: 'crossroots.js (battery, driver runcrossroots.js)',
  generated: '2026-12-20 1805z session',
  purpose: 'compute all below-cross roots of conditional forms over the published prescan corpus; resolve the simultaneous-cross question (shared root vs distinct roots)',
  sources: FILES.map(f => 'published prescan ' + f + '.json (kits s12..s50)'),
  method: 'window scan 20000 points + 200-step bisection on h(theta) = val(F,theta) - box_q0(theta); verification: published per-spot belowForms membership must equal sign(h) with convention below <=> h<0',
  files,
  totals: { conditionalForms: totalForms, roots: totalRoots, spotChecks: totalSpotChecks, mismatches: totalMismatches },
  allOK
};
fs.writeFileSync('outputs/crossroots-battery.json', JSON.stringify(out));
console.log('crossroots-battery: allOK=' + allOK + ' forms=' + totalForms + ' roots=' + totalRoots + ' spotChecks=' + totalSpotChecks + ' mismatches=' + totalMismatches);
