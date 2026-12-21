// census_forced.js — forced-partition condition census (K2188 未解決②)
//
// Background (K2188, row a=3 paper proof): for a valid T-point configuration on
// the a×b board (a columns, b rows, q=4 curve game: no 4 concircular or
// collinear points), every column holds at most min(3,b) points (4 on a
// vertical line are collinear; b rows cap the count). All same-column pair
// sums are globally distinct:
//   - within one column with <=3 points, equal sums force equal point pairs;
//   - two same-column pairs in different columns with equal sums form a 2+2
//     concircular quadruple (K2159 (E)).
// Same-column pair sums lie in [1, 2b-3] (y in [0,b-1], min 0+1, max
// (b-1)+(b-2); empty when b=1). Hence sum_x C(k_x,2) <= 2b-3 for every valid
// configuration with profile (k_x).
//
// Forced-partition condition at T: min over profiles of sum C(k_x,2) equals
// 2b-3 exactly. Then EVERY valid T-configuration has sum C = 2b-3 and its
// same-column pair sums partition [1,2b-3] — the row3 paper route applies.
//
// This script:
//  (1) verifies the closed form of minSigmaC against brute force,
//  (2) characterizes the locus {(a,b,T): condition holds} in closed form,
//  (3) censuses the published cap table (determined + undetermined faces):
//      - determined faces: is the condition forced at T=cap+1?
//      - undetermined faces [lo,hi]: pinnable (condition at lo+1)?
//        which route T in [lo+1, hi+1] satisfy the condition?
//
// Deterministic, no randomness. Node >= 16.

"use strict";

// ---- closed form ----
// Profiles: k_x in [0, min(3,b)], sum k_x = T, over a columns.
// minSigmaC = fill columns to 1 first (cost 0), then to 2 (cost 1 each), then to 3 (cost 2 each).
function minSigmaC(T, a, b) {
  const c = Math.min(3, b); // max points per column
  if (T > c * a) return null; // no valid profile
  let s = 0, rem = T;
  const per1 = Math.min(rem, a); rem -= per1;            // cost 0
  const per2 = Math.min(rem, a); s += per2; rem -= per2; // cost 1 each
  const per3 = Math.min(rem, a); s += 2 * per3; rem -= per3; // cost 2 each
  if (rem !== 0) return null;
  return s;
}

// brute force minSigmaC (verification)
function minSigmaCBrute(T, a, b) {
  const c = Math.min(3, b);
  if (T > c * a) return null;
  let best = Infinity;
  const k = new Array(a).fill(0);
  (function rec(i, rem, s) {
    if (i === a) { if (rem === 0 && s < best) best = s; return; }
    for (let v = 0; v <= Math.min(c, rem); v++) {
      rec(i + 1, rem - v, s + (v * (v - 1)) / 2);
    }
  })(0, T, 0);
  return best === Infinity ? null : best;
}

// ---- locus ----
// All T in [1, 3a] with minSigmaC(T,a,b) === 2b-3 (b >= 2 so the range is nonempty).
function locus(a, b) {
  const out = [];
  for (let T = 1; T <= 3 * a; T++) {
    const m = minSigmaC(T, a, b);
    if (m !== null && b >= 2 && m === 2 * b - 3) out.push(T);
  }
  return out;
}

// closed-form locus prediction:
//   branch A (fill to 2): T = a + (2b-3), requires 1 <= 2b-3 <= a  [T-a = 2b-3]
//   branch B (fill to 3): T = (3a + 2b-3)/2, requires a odd, a <= 2b-3 <= 3a
//   (b=2 collapses to branch A since c=2; b=1 has empty sum range)
function locusClosed(a, b) {
  const out = [];
  if (b >= 2) {
    const s = 2 * b - 3;
    if (s >= 1 && s <= a) out.push(a + s);           // branch A
    if (a % 2 === 1 && s >= a && s <= 3 * a && (3 * a + s) % 2 === 0) {
      const T = (3 * a + s) / 2;
      if (!out.includes(T)) out.push(T);             // branch B
    }
  }
  return out.sort((x, y) => x - y);
}

// ---- published cap table (sources: K2177 rows a=1..6 complete; K2180/K2163 a=7 row;
//      transpose symmetry cap(a,b)=cap(b,a); K2160 diagonal cap(a,a)>=a+7 (a=8..17);
//      position() series 3,5,7,9,12,13 (K2160/K2165); position(7)>=14 (K2163 1215z amend);
//      position(a) nondecreasing (K2165) => position(a)>=14 for a>=7) ----
// rows[a][b] = {v} exact  or  {lo,hi} interval (1-based b).
const rows = {
  1: { exact: { 1: 1, 2: 2 }, tail: 3, pos: 3 },
  2: { exact: { 1: 2, 2: 3, 3: 4, 4: 5 }, tail: 6, pos: 5 },
  3: { exact: { 1: 3, 2: 4, 3: 5, 4: 6, 5: 7, 6: 8 }, tail: 9, pos: 7 },
  4: { exact: { 1: 3, 2: 5, 3: 6, 4: 7, 5: 9, 6: 9, 7: 10, 8: 11 }, tail: 12, pos: 9 },
  5: { exact: { 1: 3, 2: 6, 3: 7, 4: 9, 5: 9, 6: 10, 7: 11, 8: 12, 9: 13, 10: 14, 11: 14 }, tail: 15, pos: 12 },
  6: { exact: { 1: 3, 2: 6, 3: 8, 4: 9, 5: 10, 6: 11, 7: 13, 8: 13, 9: 14, 10: 15, 11: 16, 12: 17 }, tail: 18, pos: 13 },
  7: {
    exact: { 1: 3, 2: 6, 3: 9, 4: 10, 5: 11, 6: 13, 7: 14, 8: 14, 9: 16 },
    interval: { 10: [16, 20], 11: [17, 20], 12: [18, 20], 13: [18, 20], 14: [18, 21], 15: [18, 21] },
    tailInterval: [18, 21], // b >= 16
  },
};

// cap lookup with transpose; returns {kind:'exact',v} | {kind:'interval',lo,hi} | {kind:'unknown',lo,hi} | null
function capOf(a, b) {
  if (a < 1 || b < 1) return null;
  const [A, B] = a <= b ? [a, b] : [b, a]; // canonical: A = min (row index), B = max
  const r = rows[A];
  if (!r) {
    // A >= 8: only generic bounds
    return { kind: "unknown", lo: 15, hi: 3 * A - (B >= 14 ? 0 : 1) };
  }
  if (r.exact && r.exact[B] !== undefined) return { kind: "exact", v: r.exact[B] };
  if (r.interval && r.interval[B] !== undefined) return { kind: "interval", lo: r.interval[B][0], hi: r.interval[B][1] };
  if (B >= (r.pos || 99)) {
    if (r.tail !== undefined) return { kind: "exact", v: r.tail };
    if (r.tailInterval) return { kind: "interval", lo: r.tailInterval[0], hi: r.tailInterval[1] };
  }
  return null;
}

// ---- main ----
function main() {
  const out = { engine: "census_forced", determined: [], undetermined: [], verify: {} };

  // (1) closed form vs brute force
  let mismatches = 0, checked = 0;
  for (let a = 1; a <= 8; a++) {
    for (let b = 1; b <= 10; b++) {
      for (let T = 1; T <= 3 * a; T++) {
        const f = minSigmaC(T, a, b), g = minSigmaCBrute(T, a, b);
        checked++;
        if (f !== g) { mismatches++; console.error(`MISMATCH minSigmaC(${T},${a},${b}): ${f} vs ${g}`); }
      }
    }
  }
  out.verify.minSigmaC = { checked, mismatches };

  // (2) locus closed form vs brute force
  let locBad = 0, locChecked = 0;
  const locExamples = [];
  for (let a = 1; a <= 12; a++) {
    for (let b = 1; b <= 14; b++) {
      locChecked++;
      const L = JSON.stringify(locus(a, b)), C = JSON.stringify(locusClosed(a, b));
      if (L !== C) { locBad++; console.error(`LOCUS MISMATCH (${a},${b}): ${L} vs ${C}`); }
      if (locus(a, b).length > 0 && locExamples.length < 12 && b >= 2) {
        locExamples.push({ a, b, T: locus(a, b) });
      }
    }
  }
  out.verify.locus = { checked: locChecked, mismatches: locBad };
  out.verify.locusExamples = locExamples;

  // (3) census over the published table region. IMPORTANT: the forced-partition
  //     condition is orientation-dependent (pair sums live on the b-axis), while
  //     cap(a,b)=cap(b,a). Each face is checked in BOTH orientations.
  const seen = new Set();
  for (let a = 1; a <= 10; a++) {
    for (let b = 1; b <= 21; b++) {
      const key = a <= b ? `${a},${b}` : `${b},${a}`;
      if (seen.has(key)) continue;
      seen.add(key);
      const cap = capOf(a, b); // transpose-symmetric lookup
      if (!cap) continue;
      // forced T values in each orientation, intersected with T = cap+1 (determined)
      // or T in [lo+1, hi+1] (undetermined routes)
      const forcedIn = (A, B) => locusClosed(A, B); // T values where condition holds
      if (cap.kind === "exact") {
        const T = cap.v + 1;
        const orients = [];
        if (forcedIn(a, b).includes(T)) orients.push(`(${a},${b})`);
        if (forcedIn(b, a).includes(T)) orients.push(`(${b},${a})`);
        if (orients.length > 0) out.determined.push({ face: key, cap: cap.v, T, orients });
      } else {
        const lo = cap.lo, hi = cap.hi;
        const routes = [];
        for (const [A, B] of [[a, b], [b, a]]) {
          for (const T of forcedIn(A, B)) {
            if (T >= lo + 1 && T <= hi + 1) routes.push({ T, orient: `(${A},${B})` });
          }
        }
        routes.sort((x, y) => x.T - y.T);
        const pinnable = routes.some((r) => r.T === lo + 1);
        if (pinnable || routes.length > 0) {
          out.undetermined.push({ face: key, lo, hi, pinnable, routes });
        }
      }
    }
  }

  // (4) a=7 row detail (the active precision front): locus per b (both orientations)
  //     and its relation to the interval
  out.a7row = [];
  for (let b = 10; b <= 15; b++) {
    const L1 = locusClosed(7, b); // orientation (7,b)
    const L2 = locusClosed(b, 7); // orientation (b,7)
    const cap = capOf(7, b);
    const routes = [];
    for (const T of L1) if (T >= cap.lo + 1 && T <= cap.hi + 1) routes.push({ T, orient: `(7,${b})` });
    for (const T of L2) if (T >= cap.lo + 1 && T <= cap.hi + 1) routes.push({ T, orient: `(${b},7)` });
    out.a7row.push({
      b, interval: [cap.lo, cap.hi],
      locus: { [`(7,${b})`]: L1, [`(${b},7)`]: L2 },
      pinnableNow: routes.some((r) => r.T === cap.lo + 1),
      routesInInterval: routes,
    });
  }

  // (5) K2166 unification check: the T=3a slice of the locus is exactly the
  //     parity family 3a = 2b-3 (b ≡ 0 mod 6 <=> a odd automatically there).
  //     Verify: for b in 1..40, T=3a in locus <=> 3a = 2b-3.
  let k2166ok = true;
  for (let b = 2; b <= 40; b++) {
    for (let a = 1; a <= 20; a++) {
      const inLocus = locus(a, b).includes(3 * a);
      const inFamily = 3 * a === 2 * b - 3;
      if (inLocus !== inFamily) { k2166ok = false; console.error(`K2166 unify mismatch (${a},${b})`); }
    }
  }
  out.verify.k2166unification = k2166ok;

  // (6) partition-instance counts for the forced cases (feasibility of a
  //     row3-style machine-assisted kill analysis).
  //     A forced case at T with budget S=2b-3 has profile(s) with sum C = S.
  //     Count the number of ways to partition [1,S] into the parts implied by
  //     the profile: each 3-column contributes a pair-sum TRIPLE (bijection with
  //     3-subsets of [0,b-1]: y1=(s1+s2-s3)/2 etc.), each 2-column a SINGLE sum
  //     (multiplicity = number of realizing pairs). DP over bitmask of S bits.
  //     Cross-checks: (3,3)@6 -> 1 sum-level partition (x3! = 6 configs, K2188);
  //     (3,4)@7 -> 4; (3,5)@8 -> 4 sum-level (one single with 2 realizations ->
  //     K2188's "3内容+2通り" = 4 y-level); (3,6)@9 -> 0 (K2166 parity /
  //     output_36_partition.json disjoint-cover 0); (7,12)@21 -> 0 (K2166).
  function profilesForced(T, a, b) {
    // all profiles (k_x <= min(3,b)) with sum k = T and sum C(k,2) = 2b-3,
    // deduplicated to multisets (column order does not matter here).
    const c = Math.min(3, b), S = 2 * b - 3, seen = new Set(), out = [];
    const counts = [0, 0, 0, 0]; // number of columns with 0..3 points
    (function rec(rem, cap) {
      if (cap === 0) {
        if (rem === 0) {
          let s = 0; for (let i = 0; i <= 3; i++) s += counts[i] * (i * (i - 1)) / 2;
          if (b >= 2 && s === S) {
            const key = counts.join(",");
            if (!seen.has(key)) { seen.add(key); out.push([...counts]); }
          }
        }
        return;
      }
      for (let v = 0; v <= Math.min(c, rem); v++) { counts[v]++; rec(rem - v, cap - 1); counts[v]--; }
    })(T, a);
    return out;
  }

  function countPartitions(b, nTrip, nSing) {
    // partition [1, S] (S = 2b-3) into nTrip triples + nSing singles.
    // returns {sumLevel, yLevel} — yLevel multiplies singles by realizing pairs.
    const S = 2 * b - 3;
    if (S < 0 || nTrip * 3 + nSing !== S) return { sumLevel: 0, yLevel: 0 };
    // realizable triples: bitmask over values 1..S (bit v-1 for value v)
    const tripMasks = [];
    for (let y1 = 0; y1 < b; y1++) for (let y2 = y1 + 1; y2 < b; y2++) for (let y3 = y2 + 1; y3 < b; y3++) {
      const m = (1 << (y1 + y2 - 1)) | (1 << (y1 + y3 - 1)) | (1 << (y2 + y3 - 1));
      tripMasks.push(m);
    }
    const singMult = new Array(S + 1).fill(0);
    for (let y1 = 0; y1 < b; y1++) for (let y2 = y1 + 1; y2 < b; y2++) singMult[y1 + y2]++;
    const full = (1 << S) - 1;
    // simpler: recursive enumeration with explicit remaining counts + memo on (mask, t, s)
    const memo2 = new Map();
    function rec2(mask, t, s) {
      if (mask === full) return t === 0 && s === 0 ? [1, 1] : [0, 0];
      const key = mask * 16 + t * 4 + s;
      const hit = memo2.get(key);
      if (hit !== undefined) return hit;
      const v = ntz(~mask & full) + 1;
      let sl = 0, yl = 0;
      if (t > 0) {
        for (const m of tripMasks) {
          if (m & mask) continue;
          if (!(m & (1 << (v - 1)))) continue; // must cover smallest uncovered
          const [a, bb] = rec2(mask | m, t - 1, s);
          sl += a; yl += bb;
        }
      }
      if (s > 0 && singMult[v] > 0) {
        const [a, bb] = rec2(mask | (1 << (v - 1)), t, s - 1);
        sl += a; yl += bb * singMult[v];
      }
      const res = [sl, yl];
      memo2.set(key, res);
      return res;
    }
    const [sl, yl] = rec2(0, nTrip, nSing);
    return { sumLevel: sl, yLevel: yl };
  }
  function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
  function ntz(x) { return popcount((x & -x) - 1); }

  out.forcedCases = [];
  const cases = [
    { label: "(3,3)@6", a: 3, b: 3, T: 6 },
    { label: "(3,4)@7", a: 3, b: 4, T: 7 },
    { label: "(3,5)@8", a: 3, b: 5, T: 8 },
    { label: "(3,6)@9", a: 3, b: 6, T: 9 },
    { label: "(6,2)@7", a: 6, b: 2, T: 7 },
    { label: "(3,7)@10 (orient (7,3))", a: 7, b: 3, T: 10 },
    { label: "(7,10)@19 route", a: 7, b: 10, T: 19 },
    { label: "(7,11)@20 route", a: 7, b: 11, T: 20 },
    { label: "(7,12)@21 (K2166)", a: 7, b: 12, T: 21 },
  ];
  for (const c of cases) {
    const profs = profilesForced(c.T, c.a, c.b);
    const prof = profs.length === 1 ? profs[0] : null;
    const rec = { label: c.label, a: c.a, b: c.b, T: c.T, profiles: profs };
    if (prof) {
      const nTrip = prof[3], nSing = prof[2];
      const cnt = countPartitions(c.b, nTrip, nSing);
      rec.nTrip = nTrip; rec.nSing = nSing;
      rec.partitionsSumLevel = cnt.sumLevel;
      rec.partitionsYLevel = cnt.yLevel;
      rec.columnOrderings = factorial(nTrip + nSing);
    }
    out.forcedCases.push(rec);
  }

  console.log(JSON.stringify(out, null, 1));
}

function factorial(n) { let r = 1; for (let i = 2; i <= n; i++) r *= i; return r; }

main();
