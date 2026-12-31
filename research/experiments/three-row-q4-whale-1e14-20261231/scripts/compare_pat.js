const fs = require('fs');
const refFile = process.argv[2], patFile = process.argv[3];
const mults = process.argv[4].split(',').map(Number);
const ref = new Map(); const v17 = new Map();
for (const line of fs.readFileSync(refFile, 'utf8').split('\n').slice(1)) {
  if (!line) continue;
  const [s, mult, D, S, fac] = line.split('\t');
  if (!mults.includes(Number(mult))) continue;
  const tok = fac.split(' * ').find(t => t === '17' || t.startsWith('17^'));
  let e17 = 0; if (tok) e17 = tok === '17' ? 1 : Number(tok.slice(3));
  if (e17 >= 6) { ref.set(BigInt(s), Number(mult)); v17.set(BigInt(s), e17); }
}
const pat = new Map();
for (const line of fs.readFileSync(patFile, 'utf8').split('\n').slice(1)) {
  if (!line) continue;
  const [s, mult] = line.split('\t');
  if (!mults.includes(Number(mult))) continue;
  pat.set(BigInt(s), Number(mult));
}
let both = 0, onlyRef = [], onlyPat = [], multMismatch = [];
for (const [s, m] of ref) {
  if (pat.has(s)) { both++; if (pat.get(s) !== m) multMismatch.push([s, m, pat.get(s)]); }
  else onlyRef.push([s, m, v17.get(s)]);
}
for (const [s, m] of pat) if (!ref.has(s)) onlyPat.push([s, m]);
console.log(`ref rows (mult in {${mults}}, v17>=6): ${ref.size}; pattern found: ${pat.size}; both: ${both}`);
console.log(`only in ref: ${onlyRef.length}${onlyRef.length ? ' EXAMPLES: ' + onlyRef.slice(0, 5).map(x => x[0] + '(mult=' + x[1] + ',v17=' + x[2] + ')').join(', ') : ''}`);
console.log(`only in pattern: ${onlyPat.length}${onlyPat.length ? ' EXAMPLES: ' + onlyPat.slice(0, 5).map(x => x[0] + '(mult=' + x[1] + ')').join(', ') : ''}`);
console.log(`mult mismatches: ${multMismatch.length}`);
if (onlyRef.length === 0 && onlyPat.length === 0 && multMismatch.length === 0) console.log('EXACT MATCH: pattern enumeration == engine reference');
else process.exit(1);
