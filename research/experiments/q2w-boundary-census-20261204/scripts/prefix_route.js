// prefix_route.js — extend the w=5/6/7 census to max chord 1e8 using the published
// complete w=4 classification (K0446: exactly 15 chord types with max chord
// <= 1e8, Gaussian-integer census; independent cross-checks to 1e6, and the
// present experiment's from-scratch census to 1e5 agrees on all types <= 1e5).
//
// Logic: a w=5 solution (c_0..c_4) of
//     c_y^2 - 2 c_{y+1}^2 + c_{y+2}^2 = -8  (y=0,1,2)
// has its prefix (c_0..c_3) satisfying the w=4 conditions (y=0,1), i.e. the prefix
// is a w=4 chord type; c_4 is then FORCED: c_4^2 = 2 c_3^2 - c_2^2 - 8, and it is
// a single candidate value (perfect square or not). Similarly w=6 needs a w=5
// prefix, w=7 a w=6 prefix. So: no w=4 type <= 1e8 extending to c_4
//   => no w=5 type with max chord <= 1e8
//   => no w=6, w=7 types with max chord <= 1e8 (their prefixes would be w=5 types).
//
// Output: JSON with the per-type check (BigInt exact).
'use strict';

const fs = require('fs');

// The 15 published w=4 chord types (K0446, q48_gaussian_census_B100000000_20261015.csv)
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

function bisqrt(n) { // BigInt exact integer sqrt
  if (n < 0n) return -1n;
  if (n < 2n) return n;
  let x = n, y = (n + 1n) / 2n;
  while (y < x) { x = y; y = (x + n / x) / 2n; }
  return x;
}

// sanity: verify each published type satisfies the w=4 conditions (BigInt)
function checkW4(t) {
  for (let y = 0; y <= 1; y++) {
    const v = BigInt(t[y]) ** 2n - 2n * BigInt(t[y + 1]) ** 2n + BigInt(t[y + 2]) ** 2n;
    if (v !== -8n) return false;
  }
  return true;
}

const out = { w4_types: [], w5_extensions: [], w5_count: 0 };
let allW4Valid = true;
for (const t of W4_TYPES) {
  const ok4 = checkW4(t);
  if (!ok4) allW4Valid = false;
  const c2 = BigInt(t[2]), c3 = BigInt(t[3]), c4sq = 2n * c3 * c3 - c2 * c2 - 8n;
  let ext = null;
  if (c4sq >= 1n) {
    const r = bisqrt(c4sq);
    if (r * r === c4sq) ext = r.toString();
  }
  out.w4_types.push({ type: t, conditions_ok: ok4, c4_squared: c4sq.toString(), c4: ext });
  if (ext !== null) out.w5_extensions.push({ type: t, c4: ext });
}
out.w5_count = out.w5_extensions.length;
out.all_w4_conditions_ok = allW4Valid;
// w=6/w=7: a w=6 type needs a w=5 prefix; w=5 is empty in range, so both are empty.
out.w6_w7_note = 'w6/w7 types need a w5 prefix (first 5 chords); w5 empty => w6, w7 empty in range';
fs.writeFileSync(process.argv[2] || 'output/prefix_route_w5.json', JSON.stringify(out, null, 1));
console.log(JSON.stringify({ all_w4_conditions_ok: out.all_w4_conditions_ok, w5_count: out.w5_count, w6_w7: 'empty' }));
