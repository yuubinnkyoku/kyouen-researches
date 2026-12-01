#!/usr/bin/env node
// q=8192 (h=13) six-transform closure attribution (pure number theory mod q-1 = 8191, prime).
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
const n = 8191;
const cens = [2,4,6,8,16,32,64,128,130,190,256,388,512,546,904,1024,1152,1170,1366,1638,2048,2378,2384,2688,2730,4096,5462,5504,5808,5814,6144,6554,6826,7022,7040,7168,7288,7646,7680,7804,7936,8002,8062,8064,8128,8160,8176,8184,8186,8188,8190];
const S = new Set(cens);
// 1. census closed under six transforms
let closed = true, leak = null;
for (const m of cens) for (const t of sixClosure(m, n)) if (!S.has(t)) { closed = false; leak = [m, t]; }
console.log('census six-closed=' + closed + (leak ? ' LEAK ' + leak : ''));
// 2. seeds
const transU = new Set();
for (let i = 1; i <= 12; i++) { if (gcd(i, 13) !== 1) continue; let e = 1; for (let k = 0; k < i; k++) e = (e * 2) % n; sixClosure(e, n).forEach(x => transU.add(x)); }
const segre = sixClosure(6, n);
const sigmaExp = 7; let sigma = 1; for (let k = 0; k < 7; k++) sigma = (sigma * 2) % n;
let gammaExp = -1; for (let g = 0; g < 13; g++) if ((2 * g) % 13 === 7) { gammaExp = g; break; }
let gamma = 1; for (let k = 0; k < gammaExp; k++) gamma = (gamma * 2) % n;
const dSG = (sigma + gamma) % n, d3s4 = (3 * sigma + 4) % n;
const clSG = sixClosure(dSG, n), cl3s4 = sixClosure(d3s4, n);
console.log('translation union size=' + transU.size + ' (N(13)=3+6(phi(13)/2-1)=33 expected)');
console.log('segre closure=' + JSON.stringify(segre));
console.log('glynn h=13: sigmaExp=' + sigmaExp + ' gammaExp=' + gammaExp + ' sigma=' + sigma + ' gamma=' + gamma + ' sigma+gamma=' + dSG + ' 3sigma+4=' + d3s4);
console.log('closure(sigma+gamma)=' + JSON.stringify(clSG));
console.log('closure(3sigma+4)=' + JSON.stringify(cl3s4));
console.log('SG==3s4 merge: ' + (JSON.stringify(clSG) === JSON.stringify(cl3s4)));
const full = [...new Set([...transU, ...segre, ...clSG, ...cl3s4])].sort((a, b) => a - b);
console.log('attribution size=' + full.length);
const missing = cens.filter(x => !full.includes(x)), extra = full.filter(x => !S.has(x));
console.log('census-minus-families (beyond-classical) = ' + JSON.stringify(missing));
console.log('families-minus-census (must be empty) = ' + JSON.stringify(extra));
console.log('attribution exact (both directions): ' + (missing.length === 0 && extra.length === 0 && full.length === cens.length));
// 3. orbit decomposition of translation union
const seenT = new Set(); const orbits = [];
for (let i = 1; i <= 12; i++) { if (gcd(i, 13) !== 1) continue; let e = 1; for (let k = 0; k < i; k++) e = (e * 2) % n; if (seenT.has(e)) continue; const cl = sixClosure(e, n); cl.forEach(x => seenT.add(x)); orbits.push({ seed: e, size: cl.length, elems: cl }); }
orbits.sort((a, b) => a.seed - b.seed);
for (const o of orbits) console.log('transOrbit seed=' + o.seed + ' size=' + o.size + ' ' + JSON.stringify(o.elems));
