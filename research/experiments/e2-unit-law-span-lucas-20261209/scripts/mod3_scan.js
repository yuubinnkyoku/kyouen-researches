// mod3_scan.js: structural mod-3 census of E2 branch fields.
// S1: raw-level theorem check D_raw = A*B != 2 (mod 3) over all pos/neg(p,q), q <= p <= N (default 300).
// S2: primitive D = (A/g)(B/g) mod 3 census over the same range (primitive division can change the class).
// S3: for every scanned branch with primitive D = 2 (mod 3) (if any): brute-force branch solutions
//     a w^2 - b r^2 = c with |w|,|r| <= W (default 3000, mod prefilter) and report which have solutions,
//     and whether any solution reconstructs (t = tau*(r+3w) integer + parity + Dfun).
'use strict';
const C = require('./common.js');
const B = BigInt;
const N = Number(process.argv[2] || 300);
const W = B(process.argv[3] || 3000);
const log = [];
const L = s => log.push(s);
let BAD = 0;
const bad = m => { BAD++; log.push('!!! BAD: ' + m); };

L(`# mod3_scan: raw-level D mod 3 theorem check + primitive D mod 3 census over pos/neg(p,q), q<=p<=${N}`);
let raw2 = 0, raw0 = 0, raw1 = 0;
const primC = new Map([[0, 0], [1, 0], [2, 0]]);
const d2Branches = [];
for (let p = 1; p <= N; p++) for (let q = 1; q <= p; q++) for (const type of ['pos', 'neg']) {
  const [A, Bb, Cc] = C.rawBranch(type, B(p), B(q));
  const r3 = ((A * Bb % 3n) + 3n) % 3n;
  if (r3 === 2n) { bad(`raw D=2 mod 3 at ${type}(${p},${q})`); raw2++; }
  else if (r3 === 0n) raw0++; else raw1++;
  const [a, b, c] = C.primitive(A, Bb, Cc);
  if (a + c !== 9n * b) { bad(`${type}(${p},${q}): a+c!=9b`); continue; }
  const cl = ((a * b % 3n) + 3n) % 3n;
  primC.set(Number(cl), primC.get(Number(cl)) + 1);
  if (cl === 2n) d2Branches.push({ type, p: B(p), q: B(q), a, b, c, D: a * b });
}
const tot = 2 * N * (N + 1) / 2;
L(`S1: raw-level D mod 3 over ${tot} raw branches: mod3=0: ${raw0}, mod3=1: ${raw1}, mod3=2: ${raw2} (theorem: 0)`);
L(`S2: primitive-level D mod 3 over ${tot} branches: mod3=0: ${primC.get(0)}, mod3=1: ${primC.get(1)}, mod3=2: ${primC.get(2)}`);
L(`S3: branches with primitive D = 2 (mod 3): ${d2Branches.length}${d2Branches.length ? ' - brute-forcing |w|,|r| <= ' + W : ''}`);
const withSol = [], withoutSol = [];
for (const br of d2Branches.slice(0, 200)) {
  const tau = C.tauOf(br.a, br.b, br.p, br.q);
  let sol = null, rec = null;
  for (let w = 1; w <= Number(W) && !sol; w++) {
    const aw2 = br.a * B(w) * B(w);
    for (let sr of [1, -1]) {
      // r^2 = (a w^2 - c)/b must be a perfect square
      const num = aw2 - br.c;
      if (num % br.b !== 0n) continue;
      const v = num / br.b;
      if (v < 0n) continue;
      const s = C.isqrtB(v);
      if (s * s !== v) continue;
      const r = sr * s;
      if (C.absB(r) > W) continue;
      sol = [B(w), r];
      // reconstruction check
      const tF = C.fMul(tau, C.frac(r + 3n * B(w), 1n));
      if (tF[1] === 1n && (r - B(w) + tF[0]) % 2n === 0n) {
        const d2 = (r - B(w) + tF[0]) / 2n, d1 = d2 + B(w);
        if (C.Dfun(d1, d2, r) === 0n) rec = [d1, d2, r];
      }
      break;
    }
  }
  const name = `${br.type}(${br.p},${br.q})`;
  if (sol) withSol.push(`${name}: smallest |w| solution (w,r)=(${sol[0]},${sol[1]})${rec ? ' reconstructs (t integral)' : ' NO reconstruction at smallest solution'}`);
  else withoutSol.push(name);
}
if (d2Branches.length) {
  L(`S3: with branch solution (|w|<=${W}): ${withSol.length}${withSol.length ? '' : ' (NONE)'}`);
  for (const s of withSol.slice(0, 40)) L('  ' + s);
  L(`S3: without any branch solution in box: ${withoutSol.length}${withoutSol.length ? ': ' + withoutSol.slice(0, 40).join(', ') : ''}`);
  L(`S3 note: box search |w|,|r| <= ${W} is a finite check only (non-solvability beyond box NOT claimed)`);
}
L(`===== TOTAL_BAD = ${BAD} =====`);
require('fs').writeFileSync(__dirname + '/../output/mod3_scan.log', log.join('\n') + '\n');
console.error('mod3_scan done BAD=' + BAD + ' d2branches=' + d2Branches.length + ' withSol=' + withSol.length);
if (BAD > 0) process.exitCode = 1;
