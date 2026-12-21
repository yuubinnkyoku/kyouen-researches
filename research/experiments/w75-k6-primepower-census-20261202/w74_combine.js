const fs = require('fs');
const all = [];
for (const q of [5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,49]) {
  all.push(JSON.parse(fs.readFileSync(`outputs/w74_census_q${q}.json`,'utf8')));
}
fs.writeFileSync('outputs/w74_census.json', JSON.stringify(all, null, 1));
console.log('combined', all.length);
// checks summary
let bad = 0;
for (const r of all) if (r.burnsideCheck !== 'OK' || r.sumCheck !== 'OK' || (r.p !== 2 && r.pslCheck !== 'OK' && r.pslCheck !== 'trivial(PGL=PSL)')) { bad++; console.log('BAD', r.q, r.burnsideCheck, r.sumCheck, r.pslCheck); }
console.log(bad === 0 ? 'ALL CHECKS OK' : 'FAILURES');