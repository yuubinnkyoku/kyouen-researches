// dump_catalog_node.js — dump the Node circle catalog (generateCircles from
// search_mu411.js, sandboxed verbatim) as sorted point sets for independent
// comparison with the Python Fraction circumcenter catalog.
// Points are cell indices k = y*m + x; dumped as [x, y] pairs.
//   node dump_catalog_node.js <m> <outfile>
'use strict';
const fs = require('fs');
const src = fs.readFileSync(__dirname + '/search_mu411.js', 'utf8');
const mod = src.split("const mode = process.argv[2];")[0];
const sandbox = {};
(new Function('module', 'exports', mod + '\nmodule.exports = { generateCircles };'))(sandbox, sandbox);
const { generateCircles } = sandbox.exports;
const m = parseInt(process.argv[2]);
const out = process.argv[3];
const cs = generateCircles(m);
const sets = cs.map(c => c.points.map(k => [k % m, Math.floor(k / m)]).sort((a, b) => a[1] - b[1] || a[0] - b[0]));
fs.writeFileSync(out, JSON.stringify({ m, circles: sets.length, sets }));
console.log(JSON.stringify({ m, circles: sets.length, written: out }));
