// validate-predictk.js — compare predictk.js output against a published
// prescan file's conditionalCandidates (set + belowAt counts).
// Usage: node validate-predictk.js <predict.json> <prescan.json>
'use strict';
const fs = require('fs');
const [predPath, scanPath] = process.argv.slice(2);
const p = JSON.parse(fs.readFileSync(predPath, 'utf8'));
const d = JSON.parse(fs.readFileSync(scanPath, 'utf8'));
let allMatch = true, cntMatch = true;
for (const win of ['epminus', 'epplus']) {
  const pub = d.windows[win].conditionalCandidates.map(c => c.form).sort();
  const mine = p.windows[win].conditional.map(c => c.form).sort();
  if (JSON.stringify(pub) !== JSON.stringify(mine)) {
    allMatch = false;
    console.log(win + ' SET DIFF');
    console.log('  pub : ' + pub.join(' '));
    console.log('  mine: ' + mine.join(' '));
  }
  for (const c of d.windows[win].conditionalCandidates) {
    const m = p.windows[win].conditional.find(x => x.form === c.form);
    if (!m) { cntMatch = false; console.log(win + ' missing: ' + c.form); }
    else if (m.belowAt !== c.belowAt) { cntMatch = false; console.log(win + ' ' + c.form + ' belowAt pub=' + c.belowAt + ' mine=' + m.belowAt); }
  }
}
console.log('k=' + p.k + ' setMatch=' + allMatch + ' belowAtMatch=' + cntMatch +
  ' (pub ' + d.windows.epminus.conditionalCandidates.length + '/' + d.windows.epplus.conditionalCandidates.length +
  ' vs mine ' + p.windows.epminus.conditionalCount + '/' + p.windows.epplus.conditionalCount + ')');
process.exit(allMatch && cntMatch ? 0 : 1);
