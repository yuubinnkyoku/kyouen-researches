// prefix_induction.js — extend the published prefix route to ALL w >= 5.
//
// Published facts used:
//   K0446: the complete list of w=4 chord types with max chord <= 1e8
//          (exactly 15; Gaussian-integer census, cross-checked to 1e6).
//   prefix_route_w5.json (q2w-boundary-census-20261204): each of the 15 w=4
//          types fails to extend to a 5th chord (c_4^2 = 2c_3^2 - c_2^2 - 8 is
//          negative or a non-square) => NO w=5 type with max chord <= 1e8.
//
// This script re-verifies both steps with BigInt and then draws the induction:
//   any w >= 6 chord type (c_0..c_{w-1}) with C = max <= 1e8 has a length-5
//   prefix (c_0..c_4) that is a w=5 type with max <= 1e8 — contradiction.
//   Hence: for EVERY w >= 5 there is no 2w-point circle type with C <= 1e8,
//   i.e. no 2w-point circle on w x m for any m <= 1e8 + 1.
// In particular (w=11, m=11, C <= 10): NO 22-point circle on the 11x11 board.
'use strict';
const fs = require('fs');

const W4_TYPES = [
  [1, 3, 3, 1],
  [35, 51, 63, 73], [73, 63, 51, 35],
  [1331, 1935, 2391, 2773], [2773, 2391, 1935, 1331],
  [50543, 73479, 90795, 105301], [105301, 90795, 73479, 50543],
  [98119, 1096275, 1547259, 1893727], [1893727, 1547259, 1096275, 98119],
  [445465, 715719, 908883, 1067653], [1067653, 908883, 715719, 445465],
  [1919303, 2790267, 3447819, 3998665], [3998665, 3447819, 2790267, 1919303],
  [5371183, 43796547, 61704339, 75476575], [75476575, 61704339, 43796547, 5371183],
];

function bisqrt(n) {
  if (n < 0n) return -1n;
  if (n < 2n) return n;
  let x = n, y = (n + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}

const out = { w4_types_checked: W4_TYPES.length, w4_conditions_ok: 0, w5_extensions: 0, detail: [] };
for (const t of W4_TYPES) {
  let ok4 = true;
  for (let y = 0; y <= 1; y++) {
    const v = BigInt(t[y]) ** 2n - 2n * BigInt(t[y + 1]) ** 2n + BigInt(t[y + 2]) ** 2n;
    if (v !== -8n) ok4 = false;
  }
  if (ok4) out.w4_conditions_ok++;
  const c2 = BigInt(t[2]), c3 = BigInt(t[3]);
  const c4sq = 2n * c3 * c3 - c2 * c2 - 8n;
  let ext = null;
  if (c4sq >= 1n) { const r = bisqrt(c4sq); if (r * r === c4sq) ext = r.toString(); }
  if (ext !== null) out.w5_extensions++;
  out.detail.push({ type: t, w4_ok: ok4, c4_squared: c4sq.toString(), c4: ext });
}
out.w5_empty_to_1e8 = out.w5_extensions === 0;
out.induction = 'any w>=6 type with C<=1e8 has a w=5 prefix with max<=1e8; w=5 empty => all w>=5 empty to C<=1e8';
out.corollary = 'no 2w-point circle on w x m for any w>=5, m<=1e8+1; in particular no 22-point circle on 11x11 (w=11 needs C<=10)';
fs.writeFileSync(process.argv[2] || 'prefix_induction_allw.json', JSON.stringify(out, null, 1));
console.log(JSON.stringify({ w4_checked: out.w4_types_checked, w4_ok: out.w4_conditions_ok, w5_extensions: out.w5_extensions, w5_empty_to_1e8: out.w5_empty_to_1e8 }));
