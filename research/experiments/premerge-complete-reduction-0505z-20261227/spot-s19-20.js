'use strict';
// Spot-check the PRE-MERGE COMPLETE count rule beyond the 0445z scope (s=19,20), 2-token + min-2 cases.
const { H } = require('./engine.js');
const { q } = require('./vtoken.js');
function PMv(s, R) { const M = q(s + 1); if (R % 2 === 1 && R <= M) return 2; if (R % 2 === 0 && R <= M) return 0; return s % 2; }
function Kcount(s, m) { return Math.floor((m + (s % 2) - 1) / 2); }

const cases = [
  [10, 9], [17, 2], [15, 4], [13, 6], [11, 8],   // s=19 (odd): K = floor(m/2)
  [10, 10], [18, 2], [16, 4], [14, 6], [12, 8],  // s=20 (even): K = floor((m-1)/2)
  [15, 3, 1], [14, 5],                          // s=18/19 extras
];
let bad = 0, pts = 0;
for (const X of cases) {
  const s = X.reduce((a, b) => a + b, 0);
  const m = Math.min(...X);
  const M = q(s + 1);
  const K = Kcount(s, m);
  const Rmax = M + 2 * K + 12;
  const far2 = [];
  for (let R = M + 2; R <= Rmax; R += 2) if (H(R, X.slice(), s) === 2) far2.push(R);
  const expect = []; for (let k = 1; k <= K; k++) expect.push(M + 2 * k);
  const okNear = (() => { for (let R = 0; R <= M; R++) { pts++; if (H(R, X.slice(), s) !== PMv(s, R)) return false; } return true; })();
  pts++;
  const okFar = far2.join('/') === expect.join('/');
  if (!okFar || !okNear) bad++;
  console.log(`X=(${X.join(',')}) s=${s} m=${m} K=${K} far2=[${far2.join('/')}] expect=[${expect.join('/')}] nearOK=${okNear} farOK=${okFar}`);
}
console.log(`SPOT bad=${bad} pts=${pts}`);
if (bad) process.exit(1);
