#!/bin/sh
# Generates per-law census/check/oos/faroos scripts for (law, kappa, D, smin):
#   def5d6: kappa=5 D=6 smin=11   def4d4: kappa=4 D=4 smin=8   def5d3: kappa=5 D=3 smin=8
set -e
gen() {
  law=$1; kap=$2; d=$3; smin=$4
  cat > census_${law}.js <<EOJS
'use strict';
// Census dump for ${law}: H(s-${kap}, X, s-${kap}-${d}), s=${smin}..24 (JSONL: s,X,v).
const { H } = require('./engine.js');
const fs = require('fs');
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
const out = fs.createWriteStream('census_${law}_s${smin}_24.jsonl');
let n = 0;
for (let s = ${smin}; s <= 24; s++) {
  for (const X of partitions(s)) {
    out.write(JSON.stringify({ s, X: X.join(','), v: H(s - ${kap}, X, s - ${kap} - ${d}) }) + '\\n');
    n++;
  }
}
out.end();
console.log('census ${law}: s=${smin}..24 fams=' + n);
EOJS
  cat > check_${law}_census.js <<EOJS
'use strict';
// Check claims_${law} against the census dump: H(s-${kap},X,s-${kap}-${d}), s=${smin}..24.
const { ${law}claim } = require('./claims_${law}.js');
const fs = require('fs');
const file = process.argv[2];
let n = 0, bad = 0;
for (const line of fs.readFileSync(file, 'utf8').trim().split('\\n')) {
  const row = JSON.parse(line);
  const X = row.X.split(',').map(Number);
  const c = ${law}claim(row.s, X);
  n++;
  if (c !== row.v) { bad++; if (bad <= 10) console.log('BAD s=' + row.s + ' X=[' + row.X + '] engine=' + row.v + ' claim=' + c); }
}
console.log('census check: n=' + n + ' bad=' + bad);
EOJS
  cat > oos_${law}.js <<EOJS
'use strict';
// OOS check of ${law} claim vs engine: H(s-${kap}, X, s-${kap}-${d}), s=SMIN..SMAX.
const { H } = require('./engine.js');
const { ${law}claim } = require('./claims_${law}.js');
const SMIN = parseInt(process.argv[2], 10), SMAX = parseInt(process.argv[3], 10);
function partitions(s) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(s, s, []);
  return fams;
}
let n = 0, bad = 0; const badEx = [];
for (let s = SMIN; s <= SMAX; s++) {
  for (const X of partitions(s)) {
    const ev = H(s - ${kap}, X, s - ${kap} - ${d});
    const cv = ${law}claim(s, X);
    n++;
    if (ev !== cv) { bad++; if (badEx.length < 20) badEx.push(s + ':' + X.join(',') + ' engine=' + ev + ' claim=' + cv); }
  }
}
console.log('OOS s=' + SMIN + '..' + SMAX + ' n=' + n + ' bad=' + bad);
for (const e of badEx) console.log(e);
EOJS
  cat > faroos_${law}_chunk.js <<EOJS
'use strict';
// Far-OOS chunk: ${law} claim vs engine, chunk #k (1500 families) of s. Fresh process per chunk.
const { H } = require('./engine.js');
const { ${law}claim } = require('./claims_${law}.js');
const s = parseInt(process.argv[2], 10), k = parseInt(process.argv[3], 10);
function partitions(n) {
  const fams = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { fams.push(cur.slice()); return; }
    for (let x = Math.min(max, rem); x >= 1; x--) { cur.push(x); rec(rem - x, x, cur); cur.pop(); }
  })(n, n, []);
  return fams;
}
const fams = partitions(s);
const lo = k * 1500, hi = Math.min(lo + 1500, fams.length);
let n = 0, bad = 0; const badEx = [];
for (let i = lo; i < hi; i++) {
  const X = fams[i];
  const ev = H(s - ${kap}, X, s - ${kap} - ${d});
  const cv = ${law}claim(s, X);
  n++;
  if (ev !== cv) { bad++; if (badEx.length < 10) badEx.push(s + ':' + X.join(',') + ' engine=' + ev + ' claim=' + cv); }
}
console.log('CHUNK s=' + s + ' [' + lo + ',' + hi + ') n=' + n + ' bad=' + bad + (hi >= fams.length ? ' END' : ''));
for (const e of badEx) console.log(e);
EOJS
  cat > run_faroos_${law}.sh <<EOSH
#!/bin/sh
# Far-OOS s=31..34 in 1500-family chunks, fresh node per chunk.
for s in 31 32 33 34; do
  k=0
  while :; do
    out=\\$(node --max-old-space-size=1536 faroos_${law}_chunk.js \\$s \\$k)
    echo \"\\$out\"
    case \"\\$out\" in
      *\" END\") break;;
    esac
    case \"\\$out\" in
      *\"bad=0\") :;;
      *) echo \"BAD DETECTED\"; exit 1;;
    esac
    k=\\$((k+1))
  done
done
echo FAROOS_ALL_DONE
EOSH
}
gen def5d6 5 6 11
gen def4d4 4 4 8
gen def5d3 5 3 8
echo GENERATED
