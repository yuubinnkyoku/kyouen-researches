#!/usr/bin/env node
// q=32768 (h=15, odd) attribution: predicted census = translation 21 (N(15)) + Segre 6 + Glynn sigma+gamma 6 + Glynn 3sigma+4 6 = 39.
'use strict';
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function inv(x, n) { x = ((x % n) + n) % n; let [oldr, r] = [x, n], [olds, s] = [1, 0]; while (r !== 0) { const q = Math.floor(oldr / r); [oldr, r] = [r, oldr - q * r]; [olds, s] = [s, olds - q * s]; } return ((olds % n) + n) % n; }
function sixClosure(d0, n) {
  const set = new Set(); const stack = [((d0 % n) + n) % n];
  while (stack.length) { const x = stack.pop(); if (set.has(x) || x === 0 || gcd(x, n) !== 1) continue; set.add(x);
    const ix = inv(x, n); stack.push(ix); const omx = ((1 - x) % n + n) % n;
    if (gcd(omx, n) === 1) { stack.push(omx); stack.push(inv(omx, n)); stack.push((x * inv(((x - 1) % n + n) % n, n)) % n); stack.push(((((x - 1) % n + n) % n) * ix) % n); } }
  return [...set].sort((a, b) => a - b);
}
const n = 32767;
const cens = [2,4,6,16,86,128,256,258,272,382,772,1808,2048,4370,5462,8192,9552,10922,13108,16384,19660,21846,23216,24576,27306,28398,30720,30960,31996,32386,32496,32510,32512,32640,32682,32752,32762,32764,32766];
const S = new Set(cens);
let closed = true; for (const m of cens) for (const t of sixClosure(m, n)) if (!S.has(t)) { closed = false; console.log('LEAK', m, t); }
console.log('census six-closed=' + closed);
const transU = new Set(); const orbits = []; const seenT = new Set();
for (let i = 1; i <= 14; i++) { if (gcd(i, 15) !== 1) continue; let e = 1; for (let k = 0; k < i; k++) e = (e * 2) % n; if (seenT.has(e)) continue; const cl = sixClosure(e, n); cl.forEach(x => { seenT.add(x); transU.add(x); }); orbits.push({ seed: e, i, size: cl.length, elems: cl }); }
orbits.sort((a, b) => a.seed - b.seed);
for (const o of orbits) console.log('transOrbit seed=2^' + o.i + ' size=' + o.size + ' ' + JSON.stringify(o.elems));
console.log('translation union size=' + transU.size + ' (N(15)=3+6(phi(15)/2-1)=21 expected)');
const segre = sixClosure(6, n);
console.log('segre closure=' + JSON.stringify(segre));
const sigmaExp = 8; let sigma = 1; for (let k = 0; k < 8; k++) sigma = (sigma * 2) % n;
let gammaExp = -1; for (let g = 0; g < 15; g++) if ((2 * g) % 15 === 8) { gammaExp = g; break; }
let gamma = 1; for (let k = 0; k < gammaExp; k++) gamma = (gamma * 2) % n;
const dSG = (sigma + gamma) % n, d3s4 = (3 * sigma + 4) % n;
const clSG = sixClosure(dSG, n), cl3s4 = sixClosure(d3s4, n);
console.log('glynn h=15: sigmaExp=' + sigmaExp + ' gammaExp=' + gammaExp + ' sigma=' + sigma + ' gamma=' + gamma + ' sigma+gamma=' + dSG + ' 3sigma+4=' + d3s4);
console.log('closure(sigma+gamma)=' + JSON.stringify(clSG));
console.log('closure(3sigma+4)=' + JSON.stringify(cl3s4));
console.log('SG==3s4 merge: ' + (JSON.stringify(clSG) === JSON.stringify(cl3s4)));
const full = [...new Set([...transU, ...segre, ...clSG, ...cl3s4])].sort((a, b) => a - b);
const missing = cens.filter(x => !full.includes(x)), extra = full.filter(x => !S.has(x));
console.log('attribution size=' + full.length);
console.log('beyond-classical (census minus families) = ' + JSON.stringify(missing));
console.log('families minus census = ' + JSON.stringify(extra));
console.log('attribution exact (both directions): ' + (missing.length === 0 && extra.length === 0 && full.length === cens.length));
