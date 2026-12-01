#!/usr/bin/env node
// Independent machine check of the LEMMAS behind the translation-orbit structure
// theorem (K1494), for all h in 3..40, exact BigInt arithmetic.
//  Lemma A: 2^k !== -1 (mod n) for all k  (i.e. -1 not in <2>)
//  Lemma B: 2^a + 2^b === 1 (mod n), 1<=a,b<=h-1  <=>  a=b=h-1
//  Lemma C: for each of the six transforms g and each i with gcd(i,h)=1,
//            g(2^i) is a power of two exactly per the classification:
//              id        -> j=i          (always)
//              inv       -> j=h-i        (always)
//              1-x       -> only i=h-1, j=h-1
//              1/(1-x)   -> only i=h-1, j=1
//              x/(x-1)   -> only i=1,    j=1
//              (x-1)/x   -> only i=1,    j=h-1
//  Theorem consequences checked: orbit sizes 3/6, inverse-class merges,
//  pairwise disjointness, union = 3 + 6(phi(h)/2 - 1).
'use strict';
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function phi(h) { let c = 0; for (let i = 1; i <= h; i++) if (gcd(i, h) === 1) c++; return c; }
function gcdBig(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function bigInv(x, n) { let [oldr, r] = [x, n], [olds, s] = [1n, 0n];
  while (r !== 0n) { const q = (oldr - (oldr % r)) / r; [oldr, r] = [r, oldr - q * r]; [olds, s] = [s, olds - q * s]; }
  return ((olds % n) + n) % n; }
const TR = [
  ["id",        (x, n) => x],
  ["inv",       (x, n) => bigInv(x, n)],
  ["1-x",       (x, n) => ((1n - x) % n + n) % n],
  ["1/(1-x)",   (x, n) => bigInv(((1n - x) % n + n) % n, n)],
  ["x/(x-1)",   (x, n) => (x * bigInv(((x - 1n) % n + n) % n, n)) % n],
  ["(x-1)/x",   (x, n) => ((((x - 1n) % n + n) % n) * bigInv(x, n)) % n]
];
const CLASS = { "id": null, "inv": null, "1-x": [[1, "h-1", "h-1"]], "1/(1-x)": [[1, "h-1", "1"]], "x/(x-1)": [[1, "1", "1"]], "(x-1)/x": [[1, "1", "h-1"]] };
let allOk = true; const fails = [];
for (let h = 3; h <= 40; h++) {
  const n = (1n << BigInt(h)) - 1n;
  const pow = k => (1n << BigInt(((k % h) + h) % h)) % n; // 2^k mod n, period h
  const isPow = x => { for (let j = 1; j <= h - 1; j++) if (x === pow(j)) return j; return 0; };
  const bad = [];
  // Lemma A
  for (let k = 0; k < h; k++) if (pow(k) === n - 1n) bad.push("A:k=" + k);
  // Lemma B
  for (let a = 1; a <= h - 1; a++) for (let b = 1; b <= h - 1; b++) {
    const lhs = (pow(a) + pow(b)) % n === 1n;
    const rhs = (a === h - 1 && b === h - 1);
    if (lhs !== rhs) bad.push("B:" + a + "," + b);
  }
  // Lemma C
  const cls = i => (i === 1 || i === h - 1);
  for (const [name, g] of TR) for (let i = 1; i <= h - 1; i++) {
    if (gcd(i, h) !== 1) continue;
    const x = pow(i); if (gcdBig(x, n) !== 1n) { bad.push("unit?i=" + i); continue; }
    const gv = g(x, n); const j = isPow(gv);
    if (name === "id") { if (j !== i) bad.push("C:id,i=" + i); continue; }
    if (name === "inv") { if (j !== ((h - i) % h === 0 ? h : h - i) && !(h - i === h)) bad.push("C:inv,i=" + i + ",j=" + j); continue; }
    const allowed = (CLASS[name] || []).some(([_, ci, cj]) =>
      (ci === "1" ? i === 1 : i === h - 1) && (cj === "1" ? j === 1 : j === h - 1));
    if (allowed ? !(j > 0 && ((name === "1-x") ? j === h - 1 : true)) : (j !== 0)) bad.push("C:" + name + ",i=" + i + ",j=" + j);
  }
  // Theorem consequences: closure-based structure
  function closure(d0) { d0 = ((d0 % n) + n) % n; const set = new Set(); const stack = [d0];
    while (stack.length) { const x = stack.pop(); if (set.has(x) || x === 0n || gcdBig(x, n) !== 1n) continue; set.add(x);
      for (const [, g] of TR) stack.push(g(x, n)); }
    return [...set]; }
  const seen = new Set(); const orbits = [];
  for (let i = 1; i <= h - 1; i++) { if (gcd(i, h) !== 1) continue;
    const e = pow(i); if (seen.has(e)) continue; const cl = closure(e); cl.forEach(z => seen.add(z));
    orbits.push({ i, cl }); }
  for (const o of orbits) { const exp = (o.i === 1 || o.i === h - 1) ? 3 : 6;
    if (o.cl.length !== exp) bad.push("size i=" + o.i + ":" + o.cl.length); }
  const pred = 3 + 6 * (phi(h) / 2 - 1);
  if (seen.size !== pred) bad.push("union=" + seen.size + " pred=" + pred);
  if (bad.length) { allOk = false; fails.push("h=" + h + ": " + bad.slice(0, 4).join(";")); }
  console.log("h=" + h + " " + (h % 2 ? "odd " : "even") + " orbits=" + orbits.length + " union=" + seen.size + " pred=" + pred + " " + (bad.length ? "FAIL " + bad.slice(0, 3).join("; ") : "OK"));
}
console.log("ALL h=3..40: " + (allOk ? "ALL_OK" : "FAIL"));
if (fails.length) console.log(fails.join("\n"));
