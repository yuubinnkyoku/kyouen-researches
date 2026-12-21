'use strict';
// always-increment.js — k=25 (K2740 published) vs k=26 always-below set diff analysis.
// Universe atoms are named absolutely (f2..f2k, g2..g2k, '1'), so sets are
// comparable by name. New atoms at k=26: f52, g52. Categories:
//  A) new-always forms using a new atom (f52/g52)
//  B) new-always forms already in the k=25 universe (shifted into always)
//  C) k=25 always forms that dropped out at k=26 (count reported)
const fs = require('fs');
const p25 = JSON.parse(fs.readFileSync('prescan50-published.json', 'utf8'));
const p26 = JSON.parse(fs.readFileSync('outputs/prescan52.json', 'utf8'));
for (const wname of ['epminus', 'epplus']) {
  const a25 = new Set(p25.windows[wname].alwaysBelow);
  const a26 = new Set(p26.windows[wname].alwaysBelow);
  const gained = [...a26].filter(x => !a25.has(x));
  const lost = [...a25].filter(x => !a26.has(x));
  const usesNew = gained.filter(f => f.includes('f52') || f.includes('g52'));
  const oldUniverse = gained.filter(f => !f.includes('f52') && !f.includes('g52'));
  console.log('=== ' + wname + ' ===');
  console.log('always k=25:', a25.size, 'k=26:', a26.size, 'net:', a26.size - a25.size);
  console.log('gained:', gained.length, 'lost:', lost.length);
  console.log('gained-with-f52/g52:', usesNew.length, JSON.stringify(usesNew));
  console.log('gained-from-old-universe:', oldUniverse.length, JSON.stringify(oldUniverse));
  if (lost.length) console.log('LOST:', JSON.stringify(lost));
}
