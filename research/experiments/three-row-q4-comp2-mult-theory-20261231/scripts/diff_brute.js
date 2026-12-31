// Brute census (independent V0): for each s, for each a1, solve a2 quadratic directly.
'use strict';
function brute(Smax) {
  const res = new Map();
  for (let s = 3; s <= Smax; s++) {
    const half = Math.floor((s - 1) / 2);
    for (let a1 = 0; a1 <= half; a1++) {
      const c = a1 * (s - a1);
      const t = 2 * c + 2;
      // a2(s-a2) = t  ->  a2^2 - s*a2 + t = 0
      const disc = s * s - 4 * t;
      if (disc < 0) continue;
      let r = Math.floor(Math.sqrt(disc));
      while (r * r > disc) r--;
      while ((r + 1) * (r + 1) <= disc) r++;
      if (r * r !== disc) continue;
      if ((s + r) % 2 !== 0) continue;
      const a2 = (s + r) / 2; // larger root; also smaller root (s-r)/2
      const a2b = (s - r) / 2;
      for (const cand of [a2, a2b]) {
        if (cand > a1 && cand <= half) {
          const key = s;
          if (!res.has(key)) res.set(key, []);
          res.get(key).push([a1, cand]);
        }
      }
    }
  }
  return res;
}
if (require.main === module) {
  const Smax = Number(process.argv[2] || 10000);
  const b = brute(Smax);
  let T = 0; const spans = [];
  for (const [s, arr] of b) { T += arr.length; spans.push([s, arr]); }
  spans.sort((a, b2) => a[0] - b2[0]);
  console.log("brute T=" + T + " N=" + b.size);
  const fc = require('./fast_census.js');
  const { solutions, mult } = fc.enumerate(Smax);
  console.log("fast T=" + solutions.length + " N=" + mult.size);
  // diff
  let missing = [], extra = [];
  for (const [s, arr] of spans) {
    const n = mult.get(s) || 0;
    if (n !== arr.length) missing.push("s=" + s + " brute=" + arr.length + " fast=" + n + " " + JSON.stringify(arr));
  }
  for (const s of mult.keys()) if (!b.has(s)) extra.push("s=" + s + " fast=" + mult.get(s));
  console.log("MISSING/short: " + JSON.stringify(missing.slice(0, 20)));
  console.log("EXTRA: " + JSON.stringify(extra.slice(0, 20)));
  // print full span list match for first mismatch
  if (process.argv[3] === "dump") {
    for (const [s, arr] of spans.slice(0, 50)) console.log(s, JSON.stringify(arr), "fastN=" + (mult.get(s) || 0));
  }
}
