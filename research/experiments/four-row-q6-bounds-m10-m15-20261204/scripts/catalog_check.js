// standalone calibration of generateCircles against the published census
const src = require('fs').readFileSync('q48_q6_exclusion.js', 'utf8');
// extract generateCircles + gcd2 by eval'ing the file in a sandbox without main()
const mod = src.replace(/\/\/ ---------- main ----------[\s\S]*$/, '');
const sandbox = {};
(new Function('module', 'exports', mod + '\nmodule.exports = { generateCircles, gcd2 };'))(sandbox, sandbox);
const { generateCircles } = sandbox.exports;
const expect = {6:17,7:24,8:35,9:46,10:61,11:76,12:95,13:114,14:137,15:162,16:191};
let ok = true;
for (const [mm, e] of Object.entries(expect)) {
  const cs = generateCircles(+mm);
  // also breakdown by point count
  const byK = {};
  for (const c of cs) byK[c.points.length] = (byK[c.points.length]||0)+1;
  const pass = cs.length === e;
  if (!pass) ok = false;
  console.log(`m=${mm}: circles=${cs.length} expect=${e} ${pass?'PASS':'FAIL'} byK=${JSON.stringify(byK)}`);
}
console.log(ok ? 'CATALOG CALIBRATION: ALL PASS' : 'CATALOG CALIBRATION: FAIL');