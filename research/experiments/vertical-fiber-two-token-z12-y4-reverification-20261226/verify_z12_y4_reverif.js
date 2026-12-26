// verify_z12_y4_reverif.js
// K3500: independent re-verification of K1024 (two-token z=12, y=4 boundary slice
// H(R;(x,4);12), full Grundy classification).
// Single-file reassembly of the chunked sandbox audits run in the 2026-12-26
// fastlane session (lightweight environment: no native Python/Node available,
// the identical logic was executed in a sandboxed TS runtime in chunks).
// The closed form and the signature band table below were derived independently
// in that session (double-engine exploration) BEFORE reading K1024; the published
// K1024 report then matched exactly (T/P set-equal, signature bands identical,
// mex table identical).
// Run: node verify_z12_y4_reverif.js   (deterministic; prints a JSON audit to stdout)

function inSet(r, s) { return s.indexOf(r) >= 0; }

// ---------------- candidate closed form (independently re-derived; equals K1024) ----------------
function candT(x, R) {
  if (x === 4) return inSet(R, [1,3,5,7]);
  if (x === 5 || x === 6) return inSet(R, [1,3,5,7,9]);
  if (x === 7) return inSet(R, [1,3,5,7,9,11]);
  if (x === 8) return inSet(R, [1,3,5,7,9,11,13,15]);
  if (x === 9) return inSet(R, [1,3,5,7,9,11]);
  if (x === 10) return inSet(R, [1,3,5,7,9,11,17]);
  if (x <= 13) return inSet(R, [1,3,5,7,9,11]);
  if (x === 14) return inSet(R, [1,3,5,7,9,11,19]);
  if (x <= 16) return inSet(R, [1,3,5,7,9,11]);
  if (x === 17) return inSet(R, [1,3,5,7,9,11]) || (21 <= R && R <= 33 && R % 2 === 1);
  return inSet(R, [1,3,5,7,9,11,21]);
}
function candP(x, R) {
  if (x === 4 || x === 6 || x === 8) return false;
  if (x === 5) return R >= 10;
  if (x === 7) return R >= 12;
  if (x === 9) return R === 13 || R === 15 || R >= 17;
  if (x === 10) return R === 13 || R === 15;
  if (x === 11) return R === 13 || R === 15 || R === 17 || R >= 18;
  if (x === 12) return R === 13 || R === 15 || R === 17;
  if (x === 13 || x === 15) return R === 13 || R === 15 || R === 17 || R === 19 || R >= 20;
  if (x === 14) return R === 13 || R === 15 || R === 17;
  if (x === 16) return R === 13 || R === 15 || R === 17 || R === 19;
  if (x === 17) return R === 13 || R === 15 || R === 17 || R === 19 || (R % 2 === 0 && 22 <= R && R <= 34) || R >= 34;
  if (x === 18) return R === 13 || R === 15 || R === 17 || R === 19 || (R % 2 === 0 && 22 <= R && R <= 34);
  if (x === 19) return R === 13 || R === 15 || R === 17 || R === 19 || (R % 2 === 0 && 22 <= R && R <= 34) || R >= 36;
  if (x === 20) return R === 13 || R === 15 || R === 17 || R === 19 || (R % 2 === 0 && 22 <= R && R <= 36);
  if (x % 2 === 1) return R === 13 || R === 15 || R === 17 || R === 19 || (R % 2 === 0 && 22 <= R && R <= x + 15) || R >= x + 17;
  return R === 13 || R === 15 || R === 17 || R === 19 || (R % 2 === 0 && 22 <= R && R <= x + 16);
}
function cand(x, R) { if (R === 0) return 0; if (candT(x, R)) return 2; return candP(x, R) ? 1 : 0; }

// ---------------- B child: K1021 (z=12, y=3) published closed form ----------------
function T123(x, r) {
  if (x === 3) return inSet(r, [1,3,5]);
  if (x === 4 || x === 5) return inSet(r, [1,3,5,7]);
  if (x === 6 || x === 7) return inSet(r, [1,3,5,7,9]);
  if (x === 8) return inSet(r, [1,3,5,7,9,11]);
  if (x === 9) return inSet(r, [1,3,5,7,9,11,13,15]);
  if (x <= 12) return inSet(r, [1,3,5,7,9,11]);
  if (x === 13) return inSet(r, [1,3,5,7,9,11,17]);
  if (x <= 15) return inSet(r, [1,3,5,7,9,11]);
  if (x === 16) return inSet(r, [1,3,5,7,9,11]) || (19 <= r && r <= 31 && r % 2 === 1);
  return inSet(r, [1,3,5,7,9,11,19]);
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

// ---------------- C child: K1015 (z=11, y=4) published closed form ----------------
function T114(x, r) {
  if (x === 4) return inSet(r, [1,3,5,7]);
  if (x === 5 || x === 6) return inSet(r, [1,3,5,7,9]);
  if (x === 7) return inSet(r, [1,3,5,7,9,11,13,15]);
  if (x <= 10) return inSet(r, [1,3,5,7,9,11]);
  if (x === 11) return inSet(r, [1,3,5,7,9,11,17]);
  if (x <= 14) return inSet(r, [1,3,5,7,9,11]);
  if (x === 15) return inSet(r, [1,3,5,7,9,11,19]);
  if (x === 16) return inSet(r, [1,3,5,7,9,11]) || (19 <= r && r <= 31 && r % 2 === 1);
  return inSet(r, [1,3,5,7,9,11,19]);
}
function P114(x, r) {
  if (x === 4 || x === 6) return false;
  if (x === 5) return r >= 10;
  if (x === 7 || x === 9) return r === 12 || r === 14 || r >= 16;
  if (x === 8) return r === 12 || r === 14;
  if (x === 10) return r === 12 || r === 14 || r === 16;
  if (x === 11 || x === 13) return r === 12 || r === 14 || r === 16 || r >= 18;
  if (x === 12) return r === 12 || r === 14 || r === 16;
  if (x === 14 || x === 16) return r === 12 || r === 14 || r === 16 || r === 18;
  if (x === 15) return r === 12 || r === 14 || r === 16 || r === 18 || r >= 20;
  if (x % 2 === 0) return r === 12 || r === 14 || r === 16 || r === 18 || (r % 2 === 1 && 21 <= r && r <= x + 15);
  return r === 12 || r === 14 || r === 16 || r === 18 || (r % 2 === 1 && 21 <= r && r <= x + 14) || r >= x + 16;
}
function f114(x, R) { if (R === 0) return 0; if (T114(x, R)) return 2; return P114(x, R) ? 1 : 0; }

// ---------------- canonical direct recursion (sorted multiset, b<=4; key stride a*5+b) ----------------
function makeCanonical(SZ) {
  const memo = new Int8Array(SZ).fill(-1);
  function H(a, b, z, R) {
    if (R === 0) return 0;
    const k = ((a * 5 + b) * 16 + z) * 128 + R;
    if (memo[k] >= 0) return memo[k];
    const opts = [false, false, false, false];
    if (b >= 1) {
      if (a > 1) { const c = a - 1; if (c >= b) opts[H(c, b, z, R - 1)] = true; else opts[H(b, c, z, R - 1)] = true; }
      else opts[H(1, 0, z + 1, R - 1)] = true;
      if (b > 1) opts[H(a, b - 1, z, R - 1)] = true;
      else if (a > 1) opts[H(a, 0, z + 1, R - 1)] = true;
    } else if (a >= 1) {
      if (a > 1) opts[H(a - 1, 0, z, R - 1)] = true;
      else opts[H(0, 0, z + 1, R - 1)] = true;
    }
    if (z >= 1) opts[1 ^ H(a, b, z - 1, R - 1)] = true;
    let m = 0; while (opts[m]) m++;
    memo[k] = m; return m;
  }
  return H;
}

// ---------------- ordered direct recursion (token order kept) ----------------
function makeOrdered(SZ) {
  const memo = new Int8Array(SZ).fill(-1);
  function Ho(a, b, z, R) {
    if (R === 0) return 0;
    const k = ((a * 64 + b) * 16 + z) * 128 + R;
    if (memo[k] >= 0) return memo[k];
    const opts = [false, false, false, false];
    if (a >= 1 && b >= 1) {
      if (a > 1) opts[Ho(a - 1, b, z, R - 1)] = true; else opts[Ho(b, 0, z + 1, R - 1)] = true;
      if (b > 1) opts[Ho(a, b - 1, z, R - 1)] = true; else if (a > 1) opts[Ho(a, 0, z + 1, R - 1)] = true;
    } else if (a >= 1) {
      if (a > 1) opts[Ho(a - 1, 0, z, R - 1)] = true; else opts[Ho(0, 0, z + 1, R - 1)] = true;
    } else if (b >= 1) {
      if (b > 1) opts[Ho(b - 1, 0, z, R - 1)] = true; else opts[Ho(0, 0, z + 1, R - 1)] = true;
    }
    if (z >= 1) opts[1 ^ Ho(a, b, z - 1, R - 1)] = true;
    let m = 0; while (opts[m]) m++;
    memo[k] = m; return m;
  }
  return Ho;
}

// ---------------- single-token engine (height-only reduction, K0832) ----------------
function makeSingle(SZ) {
  const memo = new Int8Array(SZ).fill(-1);
  function S(v, z, R) {
    if (R === 0) return 0;
    const k = (v * 16 + z) * 16 + R;
    if (memo[k] >= 0) return memo[k];
    const opts = [false, false, false, false];
    if (v > 1) opts[S(v - 1, z, R - 1)] = true; else opts[0] = true;
    if (z >= 1) opts[1 ^ S(v, z - 1, R - 1)] = true;
    let m = 0; while (opts[m]) m++;
    memo[k] = m; return m;
  }
  return S;
}

// ---------------- signature machinery (children via published closed forms) ----------------
function sig(x, R) {
  const r = R - 1;
  const vA = (x === 4) ? f123(4, r) : cand(x - 1, r);
  const vB = f123(x, r);
  const vC = 1 ^ f114(x, r);
  const m = [false, false, false, false];
  m[vA] = true; m[vB] = true; m[vC] = true;
  return m;
}
function sigStr(m) { let s = ""; for (let i = 0; i <= 3; i++) if (m[i]) s += i; return s; }
function mexOf(m) { for (let i = 0; i <= 3; i++) if (!m[i]) return i; return 4; }

// expected signature band table (independently re-derived; verified on x in [4,1500], R in [1,x+18])
function expSig(x, R) {
  const o = R % 2 === 1;
  if (x === 4) return o ? (R <= 7 ? "01" : "1") : (R <= 8 ? "23" : "1");
  if (x === 5) return o ? (R <= 9 ? "01" : "0") : (R <= 8 ? "23" : (R === 10 ? "03" : "0"));
  if (x === 6) return o ? (R <= 9 ? "01" : "1") : (R <= 10 ? "23" : "1");
  if (x === 7) return o ? (R <= 11 ? "01" : "0") : (R <= 10 ? "23" : (R <= 16 ? "03" : "0"));
  if (x === 8) return o ? ((R <= 13 || R === 15) ? "01" : "1") : (R <= 12 ? "23" : "1");
  if (x === 9) return o ? (R <= 11 ? "01" : "0") : (R <= 12 ? "23" : ((R === 14 || R === 16) ? "12" : "0"));
  if (x === 10) return o ? (R <= 11 ? "01" : ((R === 13 || R === 15) ? "0" : (R === 17 ? "01" : "1"))) : (R <= 12 ? "23" : "1");
  if (x === 11) return o ? (R <= 11 ? "01" : "0") : (R <= 12 ? "23" : ((R === 14 || R === 16) ? "1" : (R === 18 ? "023" : "0")));
  if (x === 12) return o ? (R <= 11 ? "01" : ((R === 13 || R === 15 || R === 17) ? "0" : "1")) : (R <= 12 ? "23" : "1");
  if (x === 13) return o ? (R <= 11 ? "01" : "0") : (R <= 12 ? "23" : ((R === 14 || R === 16) ? "1" : (R === 18 ? "12" : "0")));
  if (x === 14) return o ? (R <= 11 ? "01" : ((R === 13 || R === 15 || R === 17) ? "0" : (R === 19 ? "01" : "1"))) : (R <= 12 ? "23" : "1");
  if (x === 15) return o ? (R <= 11 ? "01" : "0") : (R <= 12 ? "23" : ((R === 14 || R === 16 || R === 18) ? "1" : (R === 20 ? "023" : "0")));
  if (x === 16) return o ? (R <= 11 ? "01" : ((R === 13 || R === 15 || R === 17 || R === 19) ? "0" : "1")) : (R <= 12 ? "23" : ((R === 14 || R === 16 || R === 18) ? "1" : ((R % 2 === 0 && 20 <= R && R <= 32) ? "123" : "1")));
  if (x === 17) return o ? (R <= 11 ? "01" : ((R === 13 || R === 15 || R === 17 || R === 19) ? "0" : (R <= 33 ? "01" : "0"))) : (R <= 12 ? "23" : ((R === 14 || R === 16 || R === 18) ? "1" : (R === 20 ? "123" : "0")));
  if (x === 18) return o ? (R <= 11 ? "01" : ((R === 13 || R === 15 || R === 17 || R === 19) ? "0" : (R === 21 ? "01" : "1"))) : (R <= 12 ? "23" : ((R === 14 || R === 16 || R === 18) ? "1" : (R === 20 ? "123" : ((R % 2 === 0 && R <= 34) ? "02" : "1"))));
  if (x % 2 === 1) {
    if (o) { if (R <= 11) return "01"; if (R === 13 || R === 15 || R === 17 || R === 19) return "0"; if (R === 21) return "01"; if (R <= x + 16) return "1"; return "0"; }
    if (R <= 12) return "23"; if (R === 14 || R === 16 || R === 18) return "1"; if (R === 20) return "123"; if (R === 22) return "02"; return "0";
  }
  if (o) { if (R <= 11) return "01"; if (R === 13 || R === 15 || R === 17 || R === 19) return "0"; if (R === 21) return "01"; return "1"; }
  if (R <= 12) return "23"; if (R === 14 || R === 16 || R === 18) return "1"; if (R === 20) return "123"; if (R === 22) return "02"; if (R <= x + 16) return "0"; return "1";
}

// ---------------- components ----------------
function compCanonical() {
  const H = makeCanonical(700000);
  let checks = 0, fails = 0; const ff = [];
  for (let x = 4; x <= 60; x++) for (let R = 0; R <= x + 40; R++) {
    checks++;
    if (H(x, 4, 12, R) !== cand(x, R)) { fails++; if (ff.length < 8) ff.push(x + "," + R); }
  }
  return { name: "canonical_direct_recursion_vs_closed_form", scope: "x in [4,60], R in [0,x+40]", checks: checks, fails: fails, first_failures: ff };
}

function compOrdered() {
  const Ho = makeOrdered(5600000);
  let checks = 0, fails = 0; const ff = [];
  for (let x = 4; x <= 40; x++) for (let R = 0; R <= x + 25; R++) {
    checks++;
    if (Ho(x, 4, 12, R) !== cand(x, R)) { fails++; if (ff.length < 8) ff.push("F " + x + "," + R); }
  }
  return { name: "ordered_direct_recursion_vs_closed_form", scope: "start (x,4): x in [4,40], R in [0,x+25]", checks: checks, fails: fails, first_failures: ff };
}

function compSwapped() {
  const Ho = makeOrdered(5600000);
  let checks = 0, fails = 0; const ff = [];
  for (let x = 4; x <= 20; x++) for (let R = 0; R <= x + 25; R++) {
    checks++;
    if (Ho(4, x, 12, R) !== cand(x, R)) { fails++; if (ff.length < 8) ff.push("S " + x + "," + R); }
  }
  return { name: "ordered_swapped_start_symmetry", scope: "start (4,x): x in [4,20], R in [0,x+25]", checks: checks, fails: fails, first_failures: ff };
}

function compAnchorB() {
  const H = makeCanonical(700000);
  let checks = 0, fails = 0; const ff = [];
  for (let x = 4; x <= 40; x++) for (let R = 0; R <= x + 38; R++) {
    checks++;
    if (H(x, 3, 12, R) !== f123(x, R)) { fails++; if (ff.length < 8) ff.push(x + "," + R); }
  }
  return { name: "anchor_B_canonical_vs_K1021", scope: "x in [4,40], R in [0,x+38], slice (x,3);12", checks: checks, fails: fails, first_failures: ff };
}

function compAnchorC() {
  const H = makeCanonical(700000);
  let checks = 0, fails = 0; const ff = [];
  for (let x = 4; x <= 40; x++) for (let R = 0; R <= x + 38; R++) {
    checks++;
    if (H(x, 4, 11, R) !== f114(x, R)) { fails++; if (ff.length < 8) ff.push(x + "," + R); }
  }
  return { name: "anchor_C_canonical_vs_K1015", scope: "x in [4,40], R in [0,x+38], slice (x,4);11", checks: checks, fails: fails, first_failures: ff };
}

function compSigBands(xLo, xHi) {
  let checks = 0, fails = 0; const ff = [];
  for (let x = xLo; x <= xHi; x++) for (let R = 1; R <= x + 18; R++) {
    const m = sig(x, R);
    const s = sigStr(m);
    const e = expSig(x, R);
    const w = cand(x, R);
    const mx = mexOf(m);
    checks++;
    const bad = (s !== e) || (mx !== w) || (R % 2 === 1 && m[2]) || (R % 2 === 0 && m[0] && m[1]);
    if (bad) { fails++; if (ff.length < 8) ff.push(x + "," + R + ":" + s + "/" + e); }
  }
  return { name: "abc_signature_bands_coverage_value_mex_theoremT", scope: "x in [" + xLo + "," + xHi + "], R in [1,x+18]", checks: checks, fails: fails, first_failures: ff };
}

function compHeightOnly() {
  const S = makeSingle(260000);
  let checks = 0, fails = 0; const ff = [];
  for (let x = 4; x <= 1000; x++) for (let R = 0; R <= 13; R++) {
    checks++;
    if (S(x + 4, 12, R) !== cand(x, R)) { fails++; if (ff.length < 8) ff.push(x + "," + R); }
  }
  return { name: "height_only_reduction_single_token", scope: "x in [4,1000], R in [0,13]: cand(x,R) == S(x+4,12,R)", checks: checks, fails: fails, first_failures: ff };
}

function compTail() {
  let checks = 0, fails = 0; const ff = [];
  for (let x = 4; x <= 10000; x++) for (let R = x + 17; R <= x + 20; R++) {
    checks++;
    if ((x + 4) % 2 !== cand(x, R)) { fails++; if (ff.length < 8) ff.push(x + "," + R); }
  }
  return { name: "general_tail", scope: "x in [4,10000], R in [x+17,x+20]: cand == (x+4) mod 2", checks: checks, fails: fails, first_failures: ff };
}

function compTheoremT(xLo, xHi) {
  let checks = 0, fails = 0; const ff = [];
  for (let x = xLo; x <= xHi; x++) for (let R = 0; R <= x + 24; R++) {
    const w = cand(x, R);
    checks++;
    if (R % 2 === 0 && w > 1) { fails++; if (ff.length < 8) ff.push(x + "," + R + ":" + w); }
    if (R % 2 === 1 && w > 2) { fails++; if (ff.length < 8) ff.push(x + "," + R + ":" + w); }
  }
  return { name: "theoremT_parity_grid", scope: "x in [" + xLo + "," + xHi + "], R in [0,x+24]: even R value<=1, odd R value<=2", checks: checks, fails: fails, first_failures: ff };
}

function compScatter() {
  let seed = 123456789;
  function rnd() { seed = (seed * 1103515245 + 12345) % 2147483648; return seed; }
  let checks = 0, fails = 0; const ff = [];
  for (let i = 0; i < 25000; i++) {
    const x = 4 + (rnd() % 2997);
    const R = 1 + (rnd() % (x + 100));
    const m = sig(x, R);
    const mx = mexOf(m);
    const w = cand(x, R);
    checks++;
    if (mx !== w) { fails++; if (ff.length < 8) ff.push(x + "," + R + ":" + mx + "/" + w); }
  }
  return { name: "fixed_seed_abc_scatter", scope: "25000 points, x in [4,3000], R in [1,x+100], LCG seed 123456789 (IEEE-754 double arithmetic)", checks: checks, fails: fails, first_failures: ff };
}

function main() {
  const comps = [
    compCanonical(),
    compOrdered(),
    compSwapped(),
    compAnchorB(),
    compAnchorC(),
    compSigBands(4, 500),
    compSigBands(501, 1000),
    compSigBands(1001, 1500),
    compHeightOnly(),
    compTail(),
    compTheoremT(4, 900),
    compTheoremT(901, 1700),
    compTheoremT(1701, 2500),
    compScatter()
  ];
  let total = 0, fails = 0;
  for (let i = 0; i < comps.length; i++) { total += comps[i].checks; fails += comps[i].fails; }
  const out = {
    claim: "K3500 independent re-verification of K1024 (two-token z12 y4 boundary slice)",
    verdict: { all_pass: fails === 0, total_checks: total, total_fails: fails },
    components: comps
  };
  console.log(JSON.stringify(out, null, 2));
}
main();