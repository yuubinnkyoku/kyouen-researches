'use strict';
// Scope battery for s in {15..18} (the 0445z Scope Theorem range): PRE-MERGE COMPLETE law
//   row s == PM(s,R) for all R, except value 2 at R=M+2k for k=1..K(s,min(X)),
//   M=q(s+1), K=floor((min+(s%2)-1)/2);
// plus the far-zone law (far-2 <=> rho(R-1)===(s-1)%2 at odd R>=M+2; no even-R deviation).
// Usage: node census-ext.js <s>   (deterministic; one process per s keeps memory bounded)
// Cross-check vs 0445z D3: 1-free multisets s<=18 total 367, with >=1 far-2: 231.
const { H } = require('./engine.js');
const { q } = require('./vtoken.js');

function multisets(s, minLen) {
  const out = [];
  function rec(rem, maxT, acc) {
    if (rem === 0) { if (acc.length >= minLen) out.push(acc.slice()); return; }
    for (let t = Math.min(maxT, rem); t >= 1; t--) { acc.push(t); rec(rem - t, t, acc); acc.pop(); }
  }
  rec(s, s, []);
  return out;
}
function PMv(s, R) { const M = q(s + 1); if (R % 2 === 1 && R <= M) return 2; if (R % 2 === 0 && R <= M) return 0; return s % 2; }
function Kcount(s, m) { return Math.floor((m + (s % 2) - 1) / 2); }

const s = parseInt(process.argv[2], 10);
let totalChecks = 0, bad = 0;
let freeWithFar2 = 0, freeTotal = 0, has1Total = 0;
const failures = [];
const Rmax = 2 * s + 30;
const M = q(s + 1);
const ms = multisets(s, 2);
for (const X of ms) {
  const m = Math.min(...X);
  const K = Kcount(s, m);
  const rowS = []; const rho = [];
  for (let R = 0; R <= Rmax; R++) { rowS.push(H(R, X.slice(), s)); rho.push(H(R, X.slice(), s - 1)); }
  if (X.includes(1)) has1Total++; else freeTotal++;
  for (let R = 0; R <= Rmax; R++) {
    totalChecks++;
    const expect = (R % 2 === 1 && R >= M + 2 && R <= M + 2 * K) ? 2 : PMv(s, R);
    if (rowS[R] !== expect) { bad++; if (failures.length < 10) failures.push({ X: X.join(','), R, got: rowS[R], expect, K, m }); }
  }
  for (let R = M + 2; R <= Rmax; R += 2) {
    totalChecks++;
    if ((rowS[R] === 2) !== (rho[R - 1] === (s - 1) % 2)) bad++;
    totalChecks++;
    if (rowS[R - 1] !== PMv(s, R - 1)) bad++;
  }
  if (!X.includes(1)) { let f = false; for (let R = M + 2; R <= Rmax; R += 2) if (rowS[R] === 2) f = true; if (f) freeWithFar2++; }
}
const audit = { s, multisets: ms.length, checks: totalChecks, bad, freeTotal, freeWithFar2, has1Total, all: bad === 0 ? 'PASS' : 'FAIL', failures };
console.log(JSON.stringify(audit, null, 1));
if (bad) process.exit(1);
