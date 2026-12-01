#!/usr/bin/env node
// K1488 — six-transform closure attribution analysis (pure number theory mod q-1).
// Theorem 2.13 (external, cited as in K1485): the six transforms
//   {n, 1/n, 1-n, 1/(1-n), n/(n-1), (n-1)/n}  (mod q-1)
// of a hyperoval exponent are hyperoval exponents. Verified here in the form:
// each census is closed under the six transforms, and equals the closure union of
// the classical seeds (translation 2^i, Segre 6, Glynn sigma+gamma / 3*sigma+4,
// with sigma = 2^((h+1)/2), gamma = 2^(g') where 2g' = (h+1)/2 (mod h)).
'use strict';
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function inv(x, n) { x = ((x % n) + n) % n; let [oldr, r] = [x, n], [olds, s] = [1, 0]; while (r !== 0) { const q = Math.floor(oldr / r); [oldr, r] = [r, oldr - q * r]; [olds, s] = [s, olds - q * s]; } return ((olds % n) + n) % n; }
function sixClosure(d0, n) {
  const set = new Set(); const stack = [((d0 % n) + n) % n];
  while (stack.length) {
    const x = stack.pop();
    if (set.has(x) || x === 0 || gcd(x, n) !== 1) continue;
    set.add(x);
    const ix = inv(x, n); stack.push(ix);
    const omx = ((1 - x) % n + n) % n;
    if (gcd(omx, n) === 1) {
      stack.push(omx); stack.push(inv(omx, n));
      stack.push((x * inv(((x - 1) % n + n) % n, n)) % n);
      stack.push(((((x - 1) % n + n) % n) * ix) % n);
    }
  }
  return [...set].sort((a, b) => a - b);
}
function glynn(h, n) {
  const sigmaExp = (h + 1) / 2;
  let gammaExp = -1;
  for (let g = 0; g < h; g++) if ((2 * g) % h === sigmaExp % h) { gammaExp = g; break; }
  let sigma = 1; for (let k = 0; k < sigmaExp; k++) sigma = (sigma * 2) % n;
  let gamma = 1; for (let k = 0; k < gammaExp; k++) gamma = (gamma * 2) % n;
  return { sigmaExp, gammaExp, sigma, gamma, dSG: (sigma + gamma) % n, d3s4: (3 * sigma + 4) % n };
}
const CENSUS = {
  2048: [2,4,6,8,16,22,32,64,66,72,94,128,174,196,200,256,274,342,512,586,682,820,1024,1228,1366,1462,1536,1706,1774,1792,1848,1852,1874,1920,1954,1976,1982,1984,2016,2026,2032,2040,2042,2044,2046].sort((a, b) => a - b),
  4096: [2,32,128,1322,2048,2774,3968,4064,4094].sort((a, b) => a - b),
};
for (const [qs, cens] of Object.entries(CENSUS)) {
  const q = parseInt(qs, 10), n = q - 1, S = new Set(cens);
  let closed = true;
  for (const m of cens) for (const t of sixClosure(m, n)) if (!S.has(t)) { closed = false; console.log('LEAK', q, m, t); }
  console.log('q=' + q + ' six-closed=' + closed);
  if (q === 4096) {
    const cl2 = sixClosure(2, n), cl32 = sixClosure(32, n), cl128 = sixClosure(128, n);
    console.log('closure(2)=' + JSON.stringify(cl2));
    console.log('closure(32)=' + JSON.stringify(cl32));
    console.log('closure(128)==closure(32): ' + (JSON.stringify(cl32) === JSON.stringify(cl128)));
    const pred = [...new Set([...cl2, ...cl32])].sort((a, b) => a - b);
    console.log('Conjecture E (K1486) at h=12: census == {2,2048,4094} U orbit(32): ' + (JSON.stringify(pred) === JSON.stringify(cens)));
  }
  if (q === 2048) {
    const transU = new Set();
    for (let i = 1; i <= 10; i++) { if (gcd(i, 11) !== 1) continue; let e = 1; for (let k = 0; k < i; k++) e = (e * 2) % n; sixClosure(e, n).forEach(x => transU.add(x)); }
    console.log('translation union size=' + transU.size + ' (N(11)=3+6(phi(11)/2-1)=27)');
    const segre = sixClosure(6, n);
    const g = glynn(11, n);
    const clSG = sixClosure(g.dSG, n), cl3s4 = sixClosure(g.d3s4, n);
    console.log('glynn h=11: sigmaExp=' + g.sigmaExp + ' gammaExp=' + g.gammaExp + ' sigma=' + g.sigma + ' gamma=' + g.gamma + ' sigma+gamma=' + g.dSG + ' 3sigma+4=' + g.d3s4);
    console.log('closure(sigma+gamma)=' + JSON.stringify(clSG));
    console.log('closure(3sigma+4)=' + JSON.stringify(cl3s4));
    const full = [...new Set([...transU, ...segre, ...clSG, ...cl3s4])].sort((a, b) => a - b);
    console.log('attribution exact (census == translation U segre U glynn closures): ' + (JSON.stringify(full) === JSON.stringify(cens)));
  }
}
// gamma-convention cross-check against published attributions (K1481/K1485)
for (const [h, n, pubSG, pub3s4] of [[7, 127, [20, 108], [6, 22, 52, 76, 106, 122]], [9, 511, [46, 100, 160, 352, 412, 466], [46, 100, 160, 352, 412, 466]]]) {
  const g = glynn(h, n);
  const clSG = sixClosure(g.dSG, n), cl3s4 = sixClosure(g.d3s4, n);
  console.log('h=' + h + ' gammaExp=' + g.gammaExp + ' dSG=' + g.dSG + ' d3s4=' + g.d3s4 +
    ' SGmatches=' + (JSON.stringify(clSG) === JSON.stringify(pubSG)) + ' 3s4matches=' + (JSON.stringify(cl3s4) === JSON.stringify(pub3s4)));
}
