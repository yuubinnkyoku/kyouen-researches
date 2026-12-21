#!/usr/bin/env node
// makemanifest.js — git blob sha1 + byte size of every w142 output.
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const files = [];
const walk = (d) => {
  for (const f of fs.readdirSync(d)) {
    const p = path.join(d, f);
    if (fs.statSync(p).isDirectory()) walk(p);
    else files.push(p);
  }
};
walk(path.join(__dirname, 'outputs'));
files.sort();
const lines = [
  '# w142 MANIFEST — git blob sha1 + byte size of every w142 output',
  '# (regenerable: node w142patch.js && node runw142.js && node runw142b.js && node runw142c.js && node runw142d.js && node w142check.js)',
  '',
];
for (const p of files) {
  const b = fs.readFileSync(p);
  const h = crypto.createHash('sha1');
  h.update('blob ' + b.length + '\0');
  h.update(b);
  lines.push(h.digest('hex') + ' ' + String(b.length).padStart(7) + ' ' + p.replace(/\\/g, '/'));
}
fs.writeFileSync(path.join(__dirname, 'outputs', 'w142-manifest.txt'), lines.join('\n') + '\n');
console.log('total files:', files.length);
