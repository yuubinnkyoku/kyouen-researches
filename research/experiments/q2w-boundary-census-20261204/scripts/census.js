// census.js — exact census of 2w-point circles on the w x m grid (q = 2w rule).
//
// Mathematical core (proved in README.md):
//   A circle meets each horizontal row line in <= 2 points, so a 2w-point circle
//   on w x m has exactly 2 points per row y = 0..w-1. The perpendicular bisector
//   of a horizontal chord is vertical, so all rows share the column sum s:
//   points of row y are ((s-c_y)/2, y) and ((s+c_y)/2, y) with full chord c_y >= 1.
//   Integrality of columns forces all c_y to share the parity of s.
//   The circle equation gives, for consecutive rows, d_{y+1}^2 - d_y^2 = 2cy-2y-1
//   (d_y = c_y/2), hence the second difference d_y^2 - 2d_{y+1}^2 + d_{y+2}^2 = -2,
//   i.e. in full chords
//       c_y^2 - 2 c_{y+1}^2 + c_{y+2}^2 = -8      (y = 0..w-3)
//   and conversely any same-parity positive solution gives a valid circle
//   (cy = (d_1^2 - d_0^2 + 1)/2, R^2 = d_0^2 + cy^2; row-to-row consistency is
//   exactly the second-difference conditions). A type (c_0..c_{w-1}) with
//   C = max c_y first appears at m = C+1 and contributes exactly (m - C) circles
//   (one per admissible s in [C, 2m-2-C] with s = C mod 2).
//
// Census: iterate a consecutive chord pair inside the cone forced by the
// neighboring square conditions and derive all other chords by perfect-square
// checks (forward c_{y+2}^2 = 2c_{y+1}^2 - c_y^2 - 8, backward
// c_{y-1}^2 = 2c_y^2 - c_{y+1}^2 - 8). Three independent iteration orders
// (pairs (1,2), (w-2,w-1), (0,1); for w=3 the third is the non-consecutive
// pair (0,2) with c_1^2 = (c_0^2+c_2^2+8)/2) must produce identical type lists.
//
// Usage: node census.js <w> <B> [order]     order in {A,B,C}, default: all three
// Output: JSON {w, B, order, types: [[c0..], ...], count, ms}
'use strict';

const SQ64 = new Uint8Array(64);
for (let i = 0; i < 64; i++) SQ64[(i * i) & 63] = 1;

function isqrt(v) {
  if (v < 0) return -1;
  let s = Math.floor(Math.sqrt(v));
  while (s > 0 && s * s > v) s--;
  while ((s + 1) * (s + 1) <= v) s++;
  return s;
}
function isSquare(v) {
  if (v < 1) return false;
  const s = isqrt(v);
  return s * s === v;
}

// Build the full chord tuple from consecutive pair c[i]=u, c[i+1]=v. Null if invalid.
function chain(w, B, i, u, v) {
  const c = new Array(w);
  c[i] = u; c[i + 1] = v;
  for (let y = i + 1; y <= w - 2; y++) {
    const t = 2 * c[y] * c[y] - c[y - 1] * c[y - 1] - 8;
    if (t < 1 || t > B * B) return null;
    const s = isqrt(t);
    if (s * s !== t || s < 1 || s > B) return null;
    c[y + 1] = s;
  }
  if (i >= 1) {
    for (let y = i + 1; y >= 2; y--) {
      const t = 2 * c[y - 1] * c[y - 1] - c[y] * c[y] - 8;
      if (t < 1 || t > B * B) return null;
      const s = isqrt(t);
      if (s * s !== t || s < 1 || s > B) return null;
      c[y - 2] = s;
    }
    // c[0] from (c[1], c[2]) — for i==1 the loop above already set it; re-derive is identical
    const t = 2 * c[1] * c[1] - c[2] * c[2] - 8;
    if (t < 1 || t > B * B) return null;
    const s = isqrt(t);
    if (s * s !== t || s < 1 || s > B) return null;
    c[0] = s;
  }
  for (let y = 1; y < w; y++) if (((c[y] - c[0]) & 1) !== 0) return null; // parity safety
  return c;
}

// Generic cone scanner: for fixed first chord u (with partner v ranging over
// [lo, hi] step 2, same parity), test t(v) = K - v^2 being a perfect square,
// where K = 2u^2 - 8 (orders A/B) or the forward condition (order C uses
// t = 2v^2 - u^2 - 8, handled by a callback). Survivors go through chain().
function scanPairs(w, B, i, u, lo, hi, forward) {
  const types = [];
  let v = lo; if (((v - u) & 1) !== 0) v++;
  const u2 = u * u;
  for (; v <= hi && v <= B; v += 2) {
    const t = forward ? 2 * v * v - u2 - 8 : 2 * u2 - v * v - 8;
    if (t < 1 || t > B * B) continue;
    if (!SQ64[t & 63]) continue;
    if (!isSquare(t)) continue;
    const c = chain(w, B, i, u, v);
    if (c) types.push(c);
  }
  return types;
}

// Order A: pair (c_1, c_2). Cone: c_0^2 = 2c_1^2-c_2^2-8 in [1,B^2];
// for w>=4 also c_3^2 = 2c_2^2-c_1^2-8 >= 1.
function orderA(w, B) {
  const types = [];
  for (let u = 1; u <= B; u++) {
    let lo = 1;
    if (w >= 4) lo = Math.ceil(Math.sqrt((u * u + 9) / 2));
    const hi = Math.floor(Math.sqrt(2 * u * u - 9));
    for (const c of scanPairs(w, B, 1, u, lo, hi, false)) types.push(c);
  }
  return types;
}

// Order B: pair (c_{w-2}, c_{w-1}), chained backward. Cone (w>=4):
// c_{w-3}^2 = 2u^2-v^2-8 in [1,B^2]; for w=3 the pair is (c_1,c_2), same cone.
function orderB(w, B) {
  const types = [];
  for (let u = 1; u <= B; u++) {
    const lo = Math.ceil(Math.sqrt(Math.max(1, 2 * u * u - B * B - 8)));
    const hi = Math.floor(Math.sqrt(2 * u * u - 9));
    for (const c of scanPairs(w, B, w - 2, u, lo, hi, false)) types.push(c);
  }
  return types;
}

// Order C: pair (c_0, c_1), chained forward. Cone: c_2^2 = 2v^2-u^2-8 in [1,B^2].
// For w=3: non-consecutive pair (c_0, c_2) with c_1^2 = (c_0^2+c_2^2+8)/2.
function orderC(w, B) {
  const types = [];
  if (w === 3) {
    for (let c0 = 1; c0 <= B; c0++) {
      for (let c2 = 1; c2 <= B; c2++) {
        if (((c2 - c0) & 1) !== 0) continue;
        const t = c0 * c0 + c2 * c2 + 8;
        if (t % 2 !== 0) continue;
        const h = t / 2;
        if (!SQ64[h & 63]) continue;
        if (!isSquare(h)) continue;
        const c1 = isqrt(h);
        if (c1 < 1 || c1 > B) continue;
        types.push([c0, c1, c2]);
      }
    }
    return types;
  }
  for (let u = 1; u <= B; u++) {
    const lo = Math.ceil(Math.sqrt((u * u + 9) / 2));
    const hi = Math.floor(Math.sqrt((u * u + B * B + 8) / 2));
    for (const c of scanPairs(w, B, 0, u, lo, hi, true)) types.push(c);
  }
  return types;
}

function keyOf(c) { return c.join(','); }
function sortedTypes(t) {
  return t.slice().sort((a, b) => { const ka = keyOf(a), kb = keyOf(b); return ka < kb ? -1 : ka > kb ? 1 : 0; });
}

const w = parseInt(process.argv[2]);
const B = parseInt(process.argv[3]);
const order = process.argv[4] || 'ALL';

const result = { w, B };
const orders = order === 'ALL' ? ['A', 'B', 'C'] : [order];
for (const o of orders) {
  const t0 = Date.now();
  const types = sortedTypes(o === 'A' ? orderA(w, B) : o === 'B' ? orderB(w, B) : orderC(w, B));
  result[o] = { count: types.length, ms: Date.now() - t0, types };
}
if (orders.length === 3) {
  result.agree =
    JSON.stringify(result.A.types) === JSON.stringify(result.B.types) &&
    JSON.stringify(result.A.types) === JSON.stringify(result.C.types);
}
console.log(JSON.stringify(result));
