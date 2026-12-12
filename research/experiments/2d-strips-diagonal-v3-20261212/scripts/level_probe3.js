// level_probe3.js — level_probe on the v3 engine (sound masks). — run capacity2d from an explicit startT (safety is downward-
// closed: UNSAT@T implies UNSAT for all T'>=T, so probing T=cap+1 suffices).
'use strict';
const fs = require('fs');
const { capacity2d } = require('./twod_capacity3.js');
const a = +process.argv[2], b = +process.argv[3], startT = +process.argv[4];
const maxsec = +(process.argv[5] || 280);
const out = process.argv[6] || null;
const res = capacity2d(a, b, Date.now() + maxsec * 1000, startT, null);
console.log(`(${a},${b}) startT=${startT}: capacity=${res.capacity} levels=` +
  res.levels.map(l => `${l.T}:${l.status}(${l.nodes}n,${l.ms}ms)`).join(' '));
if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
