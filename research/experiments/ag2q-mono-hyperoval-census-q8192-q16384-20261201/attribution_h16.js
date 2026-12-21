#!/usr/bin/env node
// q=65536 (h=16, even) attribution: Conjecture E (K1486) predicts census = translation orbits only, N(16)=3+6(phi(16)/2-1)=21.
// Census from the 8-chunk range runs (impl A poly 0x1002d, impl B poly 0x100bd, both 2-run byte-identical).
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
const n = 65535;
const cens = [2,8,32,128,512,2048,2114,8192,9362,21674,32768,43862,56174,57344,63422,63488,65024,65408,65504,65528,65534];
const S = new Set(cens);
let closed = true; for (const m of cens) for (const t of sixClosure(m, n)) if (!S.has(t)) { closed = false; console.log('LEAK', m, t); }
console.log('census six-closed=' + closed);
// translation seeds: 2^i, gcd(i,16)=1 -> i in {1,3,5,7,9,11,13,15}; inverse-class merges: 15~1, 13~3, 11~5, 9~7
const transU = new Set(); const orbits = []; const seenT = new Set();
for (let i = 1; i <= 15; i++) { if (gcd(i, 16) !== 1) continue; let e = 1; for (let k = 0; k < i; k++) e = (e * 2) % n; if (seenT.has(e)) continue; const cl = sixClosure(e, n); cl.forEach(x => { seenT.add(x); transU.add(x); }); orbits.push({ seed: e, i, size: cl.length, elems: cl }); }
orbits.sort((a, b) => a.seed - b.seed);
for (const o of orbits) console.log('transOrbit seed=2^' + o.i + ' size=' + o.size + ' ' + JSON.stringify(o.elems));
const full = [...transU].sort((a, b) => a - b);
const missing = cens.filter(x => !full.includes(x)), extra = full.filter(x => !S.has(x));
console.log('translation union size=' + full.length + ' (N(16)=3+6(phi(16)/2-1)=21)');
console.log('beyond-classical (census minus translation) = ' + JSON.stringify(missing));
console.log('translation minus census = ' + JSON.stringify(extra));
console.log('conjecture E at h=16 exact (both directions): ' + (missing.length === 0 && extra.length === 0));
console.log('h=16 even: gcd(6,65535)=' + gcd(6, n) + ' (Segre invalid if >1); (h+1)/2=' + (17 / 2) + ' (Glynn sigma non-integer -> invalid)');
