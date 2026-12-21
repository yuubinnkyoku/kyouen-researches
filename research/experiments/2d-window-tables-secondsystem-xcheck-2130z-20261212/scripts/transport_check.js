#!/usr/bin/env node
// transport_check.js — recompute git blob SHA-1 of each fetched witness file
// and compare with the repo directory-listing SHAs (X1 axis).
// Expects: /home/user/work/{swfaces64,swfaces67,swfaces68,swfaces69}/fw_*.json
// and list_swfaces{64,67,68,69}_sha.txt ("name sha size" lines).
'use strict';
const fs = require('fs'), crypto = require('crypto');
const dirs = { swfaces64: 'list_swfaces64_sha.txt', swfaces67: 'list_swfaces67_sha.txt', swfaces68: 'list_swfaces68_sha.txt', swfaces69: 'list_swfaces69_sha.txt' };
let n = 0, ok = 0, bad = 0; const badList = [];
for (const [d, lf] of Object.entries(dirs)) {
  const lines = fs.readFileSync('/home/user/work/' + lf, 'utf8').split('\n').filter(x => x.trim());
  for (const line of lines) {
    const [name, sha] = line.split(' ');
    const p = '/home/user/work/' + d + '/' + name;
    if (!fs.existsSync(p)) continue; // swfaces64: only the 196 fetched are local
    n++;
    const buf = fs.readFileSync(p);
    const got = crypto.createHash('sha1').update('blob ' + buf.length + '\0').update(buf).digest('hex');
    if (got === sha) ok++; else { bad++; badList.push(name); }
  }
}
console.log(JSON.stringify({ checked: n, ok, bad, badList: badList.slice(0, 5) }));
