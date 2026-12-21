// brute_check.js — direct (W0,W1) double loop, independent of the rep method.
'use strict';
const B = parseInt(process.argv[2], 10);
const found = new Set();
function isqrt(v){let r=Math.floor(Math.sqrt(v));while(r*r>v)r--;while((r+1)*(r+1)<=v)r++;return r;}
for (let p = 1; p <= B; p++) {
  for (let q = 1; q <= B; q++) {
    const s2 = 2*q*q - p*p - 8;
    if (s2 < 1) continue;
    const s = isqrt(s2);
    if (s*s !== s2 || s < 1 || s > B) continue;
    const t2 = 2*s*s - q*q - 8;
    if (t2 < 1) continue;
    const t = isqrt(t2);
    if (t*t !== t2 || t < 1 || t > B) continue;
    found.add(p+','+q+','+s+','+t);
  }
}
const list=[...found].sort();
console.log(list.join('\n'));
console.error('brute B='+B+' templates='+list.length);