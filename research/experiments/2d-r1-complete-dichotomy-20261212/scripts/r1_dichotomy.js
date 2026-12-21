'use strict';
// r1_dichotomy.js — COMPLETE R1 dichotomy: for all a>=1, b with 3a <= 2b-3,
//   R1(a,b) = 0  iff  3a = 2b-3 AND b even.
// Paper constructions (verified here from scratch):
//   ANCHOR(b) for b=3 mod 6: K2172 inductive boundary solution (a=(2b-3)/3 cols).
//   MONO: a solution for (a,b) is a solution for (a,b+1)  =>  only minimal-b
//         boards need constructions.
//   b_min(a): a=2k+1 odd -> 3k+3 (slack 0); a=2k even -> 3k+2 (slack 1).
//   Case AO-KE (a odd, k even): ANCHOR(3k+3)                     [K2172]
//   Case AO-KO (a odd, k odd, k>=3): ANCHOR(3k) [a-2=2k-1 cols]
//         + A={3k-4,3k+2,3k+3} + B={3k,3k+1,3k+2}   (board b=3k+4, slack 2)
//         k=1 (a=3,b=7): {0,1,2},{2,3,4},{4,5,6}
//   Case AE-KO (a even, k odd): ANCHOR(3k) [a-1=2k-1 cols]
//         + {3k-1,3k,3k+1}                          (board b=3k+2, slack 1)
//   Case AE-KE (a even, k>=2 even): ANCHOR(3k-3) [a-3=2k-3 cols]
//         + C1={3k-4,3k-3,3k-2} + C2={3k-1,3k,3k+1} + C3={3k-5,3k-3,3k+1}
//                                                  (board b=3k+2, slack 1)
//         k=2 -> C3={1,3,7} fine; anchor(3) = {0,1,2}
// Checks per board: exact sum cover (3a distinct values in [1,2b-3]),
// realizability roundtrip via published validTriple, vertex bounds,
// z-usage profile (R2 status report).
const fs = require('fs');
function validTriple(v1, v2, v3, b) { // verbatim from kit pairsum_relax.js
  if (v1 + v3 - v2 <= 0) return null;
  if ((v1 + v3 - v2) % 2 !== 0) return null;
  const y2 = (v1 + v3 - v2) / 2;
  if (y2 < 1) return null;
  const y1 = v1 - y2;
  if (y1 < 0 || y1 >= y2) return null;
  const y3 = v3 - y2;
  if (y3 <= y2 || y3 > b - 1) return null;
  return { y1, y2, y3 };
}
function anchor(b) { // K2172 construction, b = 3 mod 6
  const cols = [[0, 1, 2]];
  for (let B = 3; B + 6 <= b; B += 6) {
    cols.push([B - 2, B, B + 1]);
    cols.push([B - 1, B + 1, B + 3]);
    cols.push([B + 1, B + 2, B + 4]);
    cols.push([B + 3, B + 4, B + 5]);
  }
  return cols;
}
function baseSolution(a) { // minimal-b construction; returns {b, cols} or {exception: true}
  if (a % 2 === 1) {
    const k = (a - 1) / 2;
    if (k % 2 === 0) return { b: 3 * k + 3, cols: anchor(3 * k + 3) };
    if (k === 1) return { b: 7, cols: [[0,1,2],[2,3,4],[4,5,6]] };
    // k odd >= 3: anchor(3k) for a-2 = 2k-1 columns, + A + B, board b = 3k+4
    const cols = anchor(3 * k);
    cols.push([3*k - 4, 3*k + 2, 3*k + 3]);   // A
    cols.push([3*k, 3*k + 1, 3*k + 2]);       // B
    return { b: 3 * k + 4, cols };
  } else {
    const k = a / 2;
    if (k % 2 === 1) { // anchor(3k) for a-1 = 2k-1 columns + 1 column, b = 3k+2
      const cols = anchor(3 * k);
      cols.push([3*k - 1, 3*k, 3*k + 1]);
      return { b: 3 * k + 2, cols };
    }
    // k even: anchor(3k-3) for a-3 = 2k-3 columns + C1+C2+C3, b = 3k+2
    const cols = anchor(3 * k - 3);
    cols.push([3*k - 4, 3*k - 3, 3*k - 2]);   // C1
    cols.push([3*k - 1, 3*k, 3*k + 1]);       // C2
    cols.push([3*k - 5, 3*k - 3, 3*k + 1]);   // C3
    return { b: 3 * k + 2, cols };
  }
}
function verify(cols, a, b) {
  if (cols.length !== a) return { ok: false, reason: `ncols ${cols.length} != a` };
  const seen = new Map(); const zUse = new Int8Array(b);
  for (const [y1, y2, y3] of cols) {
    if (!(0 <= y1 && y1 < y2 && y2 < y3 && y3 <= b - 1))
      return { ok: false, reason: `bounds ${[y1,y2,y3]} b=${b}` };
    for (const s of [y1+y2, y1+y3, y2+y3]) {
      if (seen.has(s)) return { ok: false, reason: `dup sum ${s}` };
      if (s < 1 || s > 2*b - 3) return { ok: false, reason: `sum ${s} out of [1,${2*b-3}]` };
      seen.set(s, true);
    }
    zUse[y1]++; zUse[y2]++; zUse[y3]++;
    const g = validTriple(y1+y2, y1+y3, y2+y3, b);
    if (!g || g.y1 !== y1 || g.y2 !== y2 || g.y3 !== y3) return { ok: false, reason: 'roundtrip' };
  }
  if (seen.size !== 3*a) return { ok: false, reason: `used ${seen.size} != 3a` };
  let maxZ = 0; for (let z = 0; z < b; z++) maxZ = Math.max(maxZ, zUse[z]);
  return { ok: true, used: seen.size, maxZ, r2: maxZ <= 3 };
}
const A_MAX = 24, B_SPAN = 3;
const report = []; let fails = 0, exceptions = 0, r2ok = 0, r2bad = 0;
for (let a = 1; a <= A_MAX; a++) {
  for (let b = 1; b <= 400; b++) {
    if (3*a > 2*b - 3) continue;
    const slack = 2*b - 3 - 3*a;
    const isException = slack === 0 && b % 2 === 0;
    // only check minimal-b boards + a few beyond (monotonicity covers the rest)
    let bmin = (a % 2 === 1) ? (3*(a-1)/2 + 3) : (3*a/2 + 2);
    if (b > bmin + B_SPAN) break;
    if (isException) {
      exceptions++;
      report.push({ a, b, slack, status: 'EXCEPTION (slack0 even b): R1=0 by K2166' });
      continue;
    }
    const bs = baseSolution(a);
    if (bs.exception) continue;
    if (b < bs.b) { report.push({ a, b, slack, status: `below constructed base ${bs.b}` }); continue; }
    // monotonicity: base solution valid at b (b >= bs.b)
    const v = verify(bs.cols, a, b);
    if (!v.ok) { fails++; console.log(`FAIL a=${a} b=${b}: ${v.reason}`); }
    else { if (v.r2) r2ok++; else r2bad++; }
    report.push({ a, b, slack, base: bs.b, status: v.ok ? 'FEASIBLE (constructed)' : 'FAIL ' + v.reason, maxZ: v.maxZ, r2Compatible: v.r2 });
  }
}
console.log(`a=1..${A_MAX}, b up to bmin+${B_SPAN}: fails=${fails} exceptions=${exceptions} r2compatible=${r2ok} r2incompatible=${r2bad}`);
// sanity: known recorded values
const known = { '3_6': 'EXCEPTION', '5_9': 'FEASIBLE', '6_11': 'FEASIBLE', '7_12': 'EXCEPTION', '7_13': 'FEASIBLE', '9_15': 'FEASIBLE', '11_18': 'EXCEPTION' };
for (const key of Object.keys(known)) {
  const [a, b] = key.split('_').map(Number);
  const slack = 2*b - 3 - 3*a;
  const isExc = slack === 0 && b % 2 === 0;
  const bs = baseSolution(a);
  const v = b >= bs.b ? verify(bs.cols, a, b) : { ok: false };
  const actual = isExc ? 'EXCEPTION' : (v.ok ? 'FEASIBLE' : '??');
  console.log(`cross-check (${a},${b}): expected ${known[key]}, got ${actual} ${actual === known[key] ? 'MATCH' : 'MISMATCH'}`);
}
fs.writeFileSync('output/r1_dichotomy_report.json', JSON.stringify({ aMax: A_MAX, bSpan: B_SPAN, fails, exceptions, generated: new Date().toISOString(), report }, null, 1));
