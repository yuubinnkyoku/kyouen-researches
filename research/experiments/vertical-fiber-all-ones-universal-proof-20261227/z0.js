'use strict';
// z0.js — independent explicit form of the z=0 row CF(k,0,R), derived by hand
// from cf.js branches (case analysis on the child row (k-1,1)), verified
// against CF over a large box. Corollary of the proved K3509 theorem.
const { CF } = require('./cf.js');

// Derived form:
//  k even: CF(k,0,R) = 1 iff R === 1 (mod 4) and R <= 2k-3, else 0.
//  k odd (k>=3): 
//    R even:        0 if R <= k-1, 1 if R >= k+1
//    R === 1 mod 4: 1
//    R === 3 mod 4: 0 if R <= 2k-3, 1 if R >= 2k+1
//  (k=1: child row (0,1) is identically 0, so CF(1,0,R)=1 for all R>=1.)
function Z0(k, R) {
  if (k <= 0 || R <= 0) return 0;
  if (k === 1) return 1;
  if (k % 2 === 0) {
    return (R % 4 === 1 && R <= 2 * k - 3) ? 1 : 0;
  }
  // k odd, k >= 3
  if (R % 2 === 0) return R <= k - 1 ? 0 : 1;
  if (R % 4 === 1) return 1;
  return R <= 2 * k - 3 ? 0 : 1; // R === 3 mod 4
}

let pts = 0, bad = 0;
const badList = [];
for (let k = 1; k <= 300; k++) {
  const Rtop = 2 * k + 40;
  for (let R = 0; R <= Rtop; R++) {
    pts++;
    const a = Z0(k, R), b = CF(k, 0, R);
    if (a !== b) { bad++; if (badList.length < 10) badList.push({ k, R, a, b }); }
  }
}
// structural spot: far beyond all bands
for (let k = 1; k <= 60; k++) {
  for (let R = 2 * k + 41; R <= 2 * k + 200; R++) {
    pts++;
    const a = Z0(k, R), b = CF(k, 0, R);
    if (a !== b) { bad++; if (badList.length < 10) badList.push({ k, R, a, b }); }
  }
}
console.log(JSON.stringify({ pts, bad, badList: badList.slice(0, 5) }));
process.exit(bad === 0 ? 0 : 1);
