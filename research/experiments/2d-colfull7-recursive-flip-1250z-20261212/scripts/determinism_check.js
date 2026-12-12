// determinism_check.js — compare two battery output dirs, all JSON fields except ms
'use strict';
const fs = require('fs');
const path = require('path');
const dir1 = process.argv[2], dir2 = process.argv[3];
const files = fs.readdirSync(dir1).filter(f => f.endsWith('.json')).sort();
let ok = 0, bad = 0;
for (const f of files) {
  const a = JSON.parse(fs.readFileSync(path.join(dir1, f), 'utf8'));
  const b = JSON.parse(fs.readFileSync(path.join(dir2, f), 'utf8'));
  delete a.ms; delete b.ms;
  const sa = JSON.stringify(a), sb = JSON.stringify(b);
  if (sa === sb) ok++; else { bad++; console.log(`MISMATCH ${f}`); }
}
console.log(`DETERMINISM_OK=${ok} BAD=${bad}`);
process.exit(bad ? 1 : 0);
