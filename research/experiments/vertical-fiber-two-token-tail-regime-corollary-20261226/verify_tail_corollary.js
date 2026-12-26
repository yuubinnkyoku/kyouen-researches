// verify_tail_corollary.js
// K3487: two-token tail rule H(R;(x,y);z) = (x+y) mod 2 for R >= x+y+z+1
// is the |X|=2 specialization of K0832's regime lemma (all-t theorem, component 5,
// with play-length lemma P: L = sum(X)+|X|+z decreases by exactly 1 per move).
// Single-file reassembly of the chunked sandbox audits run in the 2026-12-26
// long-lane session (lightweight environment: no native Python/Node available,
// the identical logic was executed in a sandboxed TS runtime in small chunks).
// Run: node verify_tail_corollary.js   (deterministic; prints a JSON audit to stdout)

"use strict";

// ---------------- canonical direct recursion (sorted multiset a>=b) ----------------
function makeEngine(AM, BM, ZM, RM) {
  const memo = new Int8Array((AM + 1) * (BM + 1) * (ZM + 1) * (RM + 1)).fill(-1);
  const S2 = (RM + 1);
  function H(a, b, z, R) {
    if (R === 0) return 0;
    const k = ((a * (BM + 1) + b) * (ZM + 1) + z) * S2 + R;
    const m = memo[k];
    if (m >= 0) return m;
    const o = [false, false, false, false];
    if (b >= 1) {
      if (a > 1) { const c = a - 1; if (c >= b) o[H(c, b, z, R - 1)] = true; else o[H(b, c, z, R - 1)] = true; }
      else o[H(1, 0, z + 1, R - 1)] = true;
      if (b > 1) o[H(a, b - 1, z, R - 1)] = true;
      else if (a > 1) o[H(a, 0, z + 1, R - 1)] = true;
    } else if (a >= 1) {
      if (a > 1) o[H(a - 1, 0, z, R - 1)] = true;
      else o[H(0, 0, z + 1, R - 1)] = true;
    }
    if (z >= 1) o[1 ^ H(a, b, z - 1, R - 1)] = true;
    let mex = 0; while (o[mex]) mex++;
    memo[k] = mex; return mex;
  }
  return H;
}

// ---------------- ordered direct recursion (token order kept) ----------------
function makeOrdered(AM, ZM, RM) {
  const memo = new Int8Array((AM + 1) * (AM + 1) * (ZM + 1) * (RM + 1)).fill(-1);
  const S2 = (RM + 1);
  function Ho(a, b, z, R) {
    if (R === 0) return 0;
    const k = ((a * (AM + 1) + b) * (ZM + 1) + z) * S2 + R;
    const m = memo[k];
    if (m >= 0) return m;
    const o = [false, false, false, false];
    if (a >= 1 && b >= 1) {
      if (a > 1) o[Ho(a - 1, b, z, R - 1)] = true; else o[Ho(b, 0, z + 1, R - 1)] = true;
      if (b > 1) o[Ho(a, b - 1, z, R - 1)] = true; else o[Ho(a, 0, z + 1, R - 1)] = true;
    } else if (a >= 1) {
      if (a > 1) o[Ho(a - 1, 0, z, R - 1)] = true; else o[Ho(0, 0, z + 1, R - 1)] = true;
    } else if (b >= 1) {
      if (b > 1) o[Ho(b - 1, 0, z, R - 1)] = true; else o[Ho(0, 0, z + 1, R - 1)] = true;
    }
    if (z >= 1) o[1 ^ Ho(a, b, z - 1, R - 1)] = true;
    let mex = 0; while (o[mex]) mex++;
    memo[k] = mex; return mex;
  }
  return Ho;
}

// ---------------- single-token engine (v>=1; v=0 handled as empty: no token move) ----
function makeSingle(SZ) {
  const memo = new Int8Array(SZ).fill(-1);
  function S(v, z, R) {
    if (R === 0) return 0;
    const k = (v * 64 + z) * 64 + R;
    const m = memo[k];
    if (m >= 0) return m;
    const o = [false, false, false, false];
    if (v >= 1) { if (v > 1) o[S(v - 1, z, R - 1)] = true; else o[0] = true; }
    if (z >= 1) o[1 ^ S(v, z - 1, R - 1)] = true;
    let mex = 0; while (o[mex]) mex++;
    memo[k] = mex; return mex;
  }
  return S;
}

// ---------------- all-ones collapsed engine h(k,z,R) ----------------
function makeAllOnes(KM, ZM, RM) {
  const memo = new Int8Array((KM + 1) * (ZM + 1) * (RM + 1)).fill(-1);
  function h(k, z, R) {
    if (R === 0) return 0;
    const key = (k * (ZM + 1) + z) * (RM + 1) + R;
    const m = memo[key];
    if (m >= 0) return m;
    const o = [false, false, false, false];
    if (k >= 1) o[h(k - 1, z + 1, R - 1)] = true;
    if (z >= 1) o[1 ^ h(k, z - 1, R - 1)] = true;
    let mex = 0; while (o[mex]) mex++;
    memo[key] = mex; return mex;
  }
  return h;
}

// ---------------- published closed forms (verbatim transcription) ----------------
function inSet(r, s) { return s.indexOf(r) >= 0; }
// K3485: z=13, y=2 (from verify_z13_y3.js)
function T132(x, r) {
  if (x === 2) return inSet(r, [1, 3]);
  if (x <= 4) return inSet(r, [1, 3, 5]);
  if (x <= 6) return inSet(r, [1, 3, 5, 7]);
  if (x <= 8) return inSet(r, [1, 3, 5, 7, 9]);
  if (x <= 10) return inSet(r, [1, 3, 5, 7, 9, 11]);
  if (x === 11) return inSet(r, [1, 3, 5, 7, 9, 11, 13, 15]);
  if (x <= 14) return inSet(r, [1, 3, 5, 7, 9, 11, 13]);
  if (x === 15) return inSet(r, [1, 3, 5, 7, 9, 11, 13, 17]);
  if (x === 16) return inSet(r, [1, 3, 5, 7, 9, 11, 13]) || (17 <= r && r <= 31 && r % 2 === 1);
  return inSet(r, [1, 3, 5, 7, 9, 11, 13, 17]);
}
function P132(x, r) {
  if (x % 2 === 0 && x <= 10) return false;
  if (x === 3 || x === 5 || x === 7 || x === 9) return r >= x + 3;
  if (x === 11) return r === 14 || r === 16 || r >= 17;
  if (x === 12) return r === 14;
  if (x === 13) return r === 14 || r === 16 || r >= 17;
  if (x === 14) return r === 14 || r === 16;
  if (x === 15) return r === 14 || r === 16 || r >= 18;
  if (x === 16) return r === 14 || r === 16;
  if (x % 2 === 1) return r === 14 || r === 16 || (r % 2 === 1 && 19 <= r && r <= x + 16) || r >= x + 17;
  return r === 14 || r === 16 || (r % 2 === 1 && 19 <= r && r <= x + 16);
}
function f132(x, R) { if (R === 0) return 0; if (T132(x, R)) return 2; return P132(x, R) ? 1 : 0; }
// K1021: z=12, y=3
function T123(x, r) {
  if (x === 3) return inSet(r, [1, 3, 5]);
  if (x === 4 || x === 5) return inSet(r, [1, 3, 5, 7]);
  if (x === 6 || x === 7) return inSet(r, [1, 3, 5, 7, 9]);
  if (x === 8) return inSet(r, [1, 3, 5, 7, 9, 11]);
  if (x === 9) return inSet(r, [1, 3, 5, 7, 9, 11, 13, 15]);
  if (x <= 12) return inSet(r, [1, 3, 5, 7, 9, 11]);
  if (x === 13) return inSet(r, [1, 3, 5, 7, 9, 11, 17]);
  if (x <= 15) return inSet(r, [1, 3, 5, 7, 9, 11]);
  if (x === 16) return inSet(r, [1, 3, 5, 7, 9, 11]) || (19 <= r && r <= 31 && r % 2 === 1);
  return inSet(r, [1, 3, 5, 7, 9, 11, 19]);
}
function P123(x, r) {
  if (x % 2 === 1 && x <= 9) return false;
  if (x === 4 || x === 6 || x === 8) return r >= x + 4;
  if (x === 10) return r === 13 || r === 15 || r >= 16;
  if (x === 11 || x === 13) return r === 13 || r === 15;
  if (x === 12 || x === 14) return r === 13 || r === 15 || r >= 17;
  if (x === 15) return r === 13 || r === 15 || r === 17;
  if (x === 16) return r === 13 || r === 15 || r === 17 || (r % 2 === 0 && 20 <= r && r <= 32) || r >= 33;
  if (x % 2 === 1) return r === 13 || r === 15 || r === 17 || (r % 2 === 0 && 20 <= r && r <= x + 15);
  return r === 13 || r === 15 || r === 17 || (r % 2 === 0 && 20 <= r && r <= x + 16) || r >= x + 17;
}
function f123(x, R) { if (R === 0) return 0; if (T123(x, R)) return 2; return P123(x, R) ? 1 : 0; }
// K3486: z=13, y=3
function cand3T(x, r) {
  if (x === 3) return inSet(r, [1, 3, 5]);
  if (x === 4 || x === 5) return inSet(r, [1, 3, 5, 7]);
  if (x === 6 || x === 7) return inSet(r, [1, 3, 5, 7, 9]);
  if (x === 8 || x === 9) return inSet(r, [1, 3, 5, 7, 9, 11]);
  if (x === 10) return inSet(r, [1, 3, 5, 7, 9, 11, 13, 15]);
  if (x === 11) return inSet(r, [1, 3, 5, 7, 9, 11, 13]);
  if (x === 12) return inSet(r, [1, 3, 5, 7, 9, 11, 13, 17]);
  if (x === 13 || x === 14 || x === 15) return inSet(r, [1, 3, 5, 7, 9, 11, 13]);
  if (x === 16) return inSet(r, [1, 3, 5, 7, 9, 11, 13, 19]);
  if (x === 17) return inSet(r, [1, 3, 5, 7, 9, 11, 13]) || (19 <= r && r <= 33 && r % 2 === 1);
  return inSet(r, [1, 3, 5, 7, 9, 11, 13, 19]);
}
function cand3P(x, r) {
  if (x % 2 === 1 && x <= 9) return false;
  if (x === 4 || x === 6 || x === 8) return r >= x + 4;
  if (x === 10) return r === 14 || r >= 16;
  if (x === 11 || x === 13) return r === 14 || r === 16;
  if (x === 12 || x === 14) return r === 14 || r === 16 || r >= 18;
  if (x === 15) return r === 14 || r === 16 || r === 18;
  if (x === 16) return r === 14 || r === 16 || r === 18 || r >= 20;
  if (x === 17) return r === 14 || r === 16 || r === 18;
  if (x % 2 === 1) return r === 14 || r === 16 || r === 18 || (r % 2 === 1 && 21 <= r && r <= x + 16);
  return r === 14 || r === 16 || r === 18 || (r % 2 === 1 && 21 <= r && r <= x + 15) || r >= x + 17;
}
function cand3(x, R) { if (R === 0) return 0; if (cand3T(x, R)) return 2; return cand3P(x, R) ? 1 : 0; }

// ---------------- audits ----------------
function a1(zlo, zhi) {
  let pts = 0, bad = 0; const badList = [];
  for (let z = zlo; z <= zhi; z++) {
    for (let y = 1; y <= 8; y++) {
      const XMAX = y + 30;
      const RMAX = XMAX + y + z + 4;
      const H = makeEngine(XMAX, y, z + 1, RMAX);
      for (let x = y; x <= XMAX; x++) {
        for (let R = x + y + z + 1; R <= x + y + z + 4; R++) {
          const v = H(x, y, z, R);
          pts++;
          if (v !== (x + y) % 2) { bad++; if (badList.length < 5) badList.push("(" + x + "," + y + "," + z + "," + R + ")=" + v); }
        }
      }
    }
  }
  return { pts, bad, badList };
}

function a1deep() {
  const cases = [[13, 3], [14, 2], [24, 8], [0, 1], [5, 5], [30, 1]];
  let pts = 0, bad = 0; const badList = [];
  for (const [z, y] of cases) {
    const XMAX = y + 150;
    const RMAX = XMAX + y + z + 3;
    const H = makeEngine(XMAX, y, z + 1, RMAX);
    for (let x = y; x <= XMAX; x++) {
      for (let R = x + y + z + 1; R <= x + y + z + 3; R++) {
        const v = H(x, y, z, R);
        pts++;
        if (v !== (x + y) % 2) { bad++; if (badList.length < 5) badList.push("(" + x + "," + y + "," + z + "," + R + ")=" + v); }
      }
    }
  }
  return { pts, bad, badList };
}

function a2() {
  let pts = 0, bad = 0; const badList = [];
  for (let z = 0; z <= 12; z++) {
    for (let y = 1; y <= 6; y++) {
      const XMAX = y + 15;
      const RMAX = XMAX + y + z + 2;
      const Ho = makeOrdered(XMAX, z + 1, RMAX);
      for (let x = y; x <= XMAX; x++) {
        for (let R = x + y + z + 1; R <= x + y + z + 2; R++) {
          const v1 = Ho(x, y, z, R);
          const v2 = Ho(y, x, z, R);
          pts += 2;
          if (v1 !== (x + y) % 2) { bad++; if (badList.length < 5) badList.push("ord(" + x + "," + y + "," + z + "," + R + ")=" + v1); }
          if (v2 !== (x + y) % 2) { bad++; if (badList.length < 5) badList.push("swp(" + x + "," + y + "," + z + "," + R + ")=" + v2); }
        }
      }
    }
  }
  return { pts, bad, badList };
}

function a3() {
  let pts = 0, bad = 0; const badList = [];
  for (let x = 2; x <= 80; x++) {
    for (let R = x + 16; R <= x + 50; R++) {
      pts++;
      if (f132(x, R) !== (x + 2) % 2) { bad++; if (badList.length < 5) badList.push("f132(" + x + "," + R + ")"); }
    }
  }
  for (let x = 3; x <= 80; x++) {
    for (let R = x + 16; R <= x + 50; R++) {
      pts++;
      if (f123(x, R) !== (x + 3) % 2) { bad++; if (badList.length < 5) badList.push("f123(" + x + "," + R + ")"); }
    }
  }
  for (let x = 3; x <= 80; x++) {
    for (let R = x + 17; R <= x + 50; R++) {
      pts++;
      if (cand3(x, R) !== (x + 3) % 2) { bad++; if (badList.length < 5) badList.push("cand3(" + x + "," + R + ")"); }
    }
  }
  return { pts, bad, badList };
}

function a4() {
  let pts = 0, dev = 0;
  const dist = { 0: 0, 1: 0, 2: 0 };
  const witnesses = [];
  for (let z = 0; z <= 20; z++) {
    for (let y = 1; y <= 8; y++) {
      const XMAX = y + 25;
      const RMAX = XMAX + y + z;
      const H = makeEngine(XMAX, y, z + 1, RMAX);
      for (let x = y; x <= XMAX; x++) {
        const R = x + y + z;
        const v = H(x, y, z, R);
        pts++;
        dist[v]++;
        if (v !== (x + y) % 2) {
          dev++;
          if (witnesses.length < 12) witnesses.push("(x,y,z,R)=(" + x + "," + y + "," + z + "," + R + ") H=" + v + " exp=" + ((x + y) % 2));
        }
      }
    }
  }
  return { pts, dev, dist, witnesses };
}

function a5() {
  const S = makeSingle(60 * 64 * 64);
  let pts = 0, bad = 0; const badList = [];
  for (let v = 1; v <= 55; v++) {
    for (let z = 0; z <= 55; z++) {
      for (let R = v + z; R <= v + z + 3; R++) {
        if (R > 63) continue;
        const val = S(v, z, R);
        pts++;
        if (val !== v % 2) { bad++; if (badList.length < 5) badList.push("S(" + v + "," + z + "," + R + ")=" + val); }
      }
    }
  }
  let ptsE = 0, badE = 0;
  for (let z = 0; z <= 60; z++) {
    for (let R = 0; R <= 63; R++) {
      ptsE++;
      if (S(0, z, R) !== 0) badE++;
    }
  }
  return { pts, bad, badList, ptsE, badE };
}

function a7() {
  const h = makeAllOnes(25, 45, 110);
  let pts = 0, bad = 0; const badList = [];
  for (let k = 0; k <= 22; k++) {
    for (let z = 0; z <= 40; z++) {
      for (let R = 2 * k + z - 1; R <= 2 * k + z + 2; R++) {
        if (R < 0) continue;
        const val = h(k, z, R);
        pts++;
        if (val !== k % 2) { bad++; if (badList.length < 5) badList.push("h(" + k + "," + z + "," + R + ")=" + val); }
      }
    }
  }
  return { pts, bad, badList };
}

function a6() {
  function runOnce() {
    let pts = 0, bad = 0, sum = 0;
    for (let z = 0; z <= 4; z++) {
      for (let y = 1; y <= 8; y++) {
        const XMAX = y + 30;
        const RMAX = XMAX + y + z + 4;
        const H = makeEngine(XMAX, y, z + 1, RMAX);
        for (let x = y; x <= XMAX; x++) {
          for (let R = x + y + z + 1; R <= x + y + z + 4; R++) {
            const v = H(x, y, z, R);
            pts++; sum += v;
            if (v !== (x + y) % 2) bad++;
          }
        }
      }
    }
    return { pts, bad, sum };
  }
  const r1 = runOnce();
  const r2 = runOnce();
  return { r1, r2, identical: JSON.stringify(r1) === JSON.stringify(r2) };
}

function main() {
  const a1p1 = a1(0, 8), a1p2 = a1(9, 16), a1p3 = a1(17, 24);
  const audit = {
    item: "K3487",
    check: "two-token tail regime corollary",
    A1_canonical_tail: [
      { zrange: [0, 8], ...a1p1 },
      { zrange: [9, 16], ...a1p2 },
      { zrange: [17, 24], ...a1p3 },
    ],
    A1_deep_x: a1deep(),
    A2_ordered_swapped: a2(),
    A3_published_forms_tail: a3(),
    A4_pretail_line_census: a4(),
    A5_single_token_tail: a5(),
    A7_all_ones_tail: a7(),
    A6_determinism: a6(),
  };
  let total = 0, badTotal = 0;
  for (const r of audit.A1_canonical_tail) { total += r.pts; badTotal += r.bad; }
  total += audit.A1_deep_x.pts + audit.A2_ordered_swapped.pts + audit.A3_published_forms_tail.pts;
  badTotal += audit.A1_deep_x.bad + audit.A2_ordered_swapped.bad + audit.A3_published_forms_tail.bad;
  const a5r = audit.A5_single_token_tail;
  total += a5r.pts + a5r.ptsE; badTotal += a5r.bad + a5r.badE;
  total += audit.A7_all_ones_tail.pts; badTotal += audit.A7_all_ones_tail.bad;
  audit.total_theorem_points = total;
  audit.total_bad = badTotal;
  audit.a4_census_points = audit.A4_pretail_line_census.pts;
  audit.notes = [
    "Universality rests on K0832's proved regime lemma (all-t theorem component 5) with play-length lemma P; the finite audits are transcription/implementation checks.",
    "A4 is a sharpness census one step below the tail start: deviations from the parity value are expected there and are data, not failures.",
    "Audit-side incident (fixed): the published makeSingle pattern (opts[0]=true for v<=1) is invalid at v=0 (the empty state has no token move). The published verify_z13_y3.js only queries v>=2, so no published result is affected. This verifier guards v>=1 and checks the empty state separately.",
    "11x11 empty board: UNKNOWN unchanged, verdicts not consumed.",
  ];
  console.log(JSON.stringify(audit, null, 1));
}

main();
