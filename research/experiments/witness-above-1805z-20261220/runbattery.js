// runbattery.js — driver for the K2741 out-of-sample battery.
// Runs ooscheck.js and pincheck.js over the published prescan corpus
// (files must be present locally, fetched verbatim from the published kits)
// and writes outputs/oos-battery.json + outputs/pincheck-battery.json.
'use strict';
const fs = require('fs');
const { execSync } = require('child_process');

const FILES = ['prescan12','prescan14','prescan16','prescan18','prescan20','prescan22',
  'prescan24','prescan26','prescan28','prescan30','prescan32','prescan34','prescan36',
  'prescan38','prescan40','prescan42','prescan48','prescan50'];

function battery(scriptName, purpose) {
  const files = [];
  let allOK = true, totalSpots = 0, totalViol = 0;
  for (const f of FILES) {
    const r = JSON.parse(execSync('node ' + scriptName + ' ' + f + '.json', { encoding: 'utf8' }));
    files.push(r);
    if (!r.allOK) allOK = false;
    for (const win of ['epminus', 'epplus']) {
      totalSpots += r.windows[win].spotsChecked;
      totalViol += r.windows[win].neverBelowViolations;
    }
  }
  return {
    script: scriptName + ' (battery)',
    generated: '2026-12-20 1805z session (K2741 kit)',
    purpose,
    kReadFrom: 'file k field (authoritative; kit names do not map uniformly to k)',
    sources: FILES.map(f => 'published prescan ' + f + '.json (kits s12..s50, produced by earlier sessions before K2741)'),
    files,
    totalSpots,
    totalNeverBelowViolations: totalViol,
    allOK
  };
}

const oos = battery('ooscheck.js',
  'K2741 WITNESS-ABOVE never-below out-of-sample check + K2736 achievement consistency over the published prescan corpus');
fs.writeFileSync('outputs/oos-battery.json', JSON.stringify(oos));
console.log('oos-battery: allOK=' + oos.allOK + ' spots=' + oos.totalSpots + ' violations=' + oos.totalNeverBelowViolations);

const pin = battery('pincheck.js',
  'verify published belowForms data is consistent with the TRUE box_q0 pin (K2685 QG) - validates the oos battery and diagnoses the prescan30/32 label anomaly as cosmetic');
fs.writeFileSync('outputs/pincheck-battery.json', JSON.stringify(pin));
console.log('pincheck-battery: allOK=' + pin.allOK);
