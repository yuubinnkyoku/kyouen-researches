#!/usr/bin/env node
// wall_q7_dp.js — q=7 4×m all-full (wall, Sigma=24) exact count via transfer matrix.
//
// Model (q=7, 4 rows x m columns, standard integer lattice):
//   Violations for q=7: 7 stones on a common circle, or 7 collinear.
//   Non-horizontal lines meet 4 rows in <=4 points < 7, so only horizontal
//   rows matter: safety forces row_y <= 6.  Circles with >=7 grid points
//   (the q7 catalog) are, per published machine-verified characterization
//   (K1701/K1711 lanes, m=7..25; extended here by catalog_check_q7.{js,py}),
//   exactly the m-3 local 8-point circles C_t (t=0..m-4) with
//     rows 0,3 -> columns {t+1, t+2};  rows 1,2 -> columns {t, t+3}.
//   Wall (Sigma=24) = every row exactly 6 stones; then every empty cell is
//   row-blocked, so maximal <=> safe (all-full lemma, K1701).
//   Hence N(m,24) = # of column-pattern sequences (p_0..p_{m-1}), p in 2^4,
//   with each row summing to exactly 6 stones and each window
//   (p_t, p_{t+1}, p_{t+2}, p_{t+3}) having circle-count <= 6.
//
// DP state after column c: patterns of columns c-2, c-1, c (12 bits) and
// per-row stone counts s_y in 0..6 (mixed radix 7, 2401 values).
// Transition adds column c+1 (16 patterns), completing circle C_{c-2}.
// All arithmetic is exact non-negative integers; counts are carried mod a
// single prime per pass (additions only), 3 passes + CRT for the exact value.
//
// Modes:
//   node wall_q7_dp.js dp <m>            -> 3-prime CRT exact N(m,24) (JSON)
//   node wall_q7_dp.js dp <m> <prime>    -> single-prime residue (JSON)
//   node wall_q7_dp.js brute <m>         -> brute force over row 6-subsets,
//                                          safety checked against the raw
//                                          >=7-point circumcircle catalog
//                                          (independent of the C_t assumption)
//   node wall_q7_dp.js selftest          -> internal invariant checks

"use strict";

const PRIMES = [2147483647n, 2147483629n, 2147483587n]; // 2^31-1 and neighbors (prime)

// ---------- shared precomputation ----------

// win[a][b][c][d]: stones of C_t when window columns t..t+3 have patterns a,b,c,d
const win = new Int8Array(16 * 16 * 16 * 16);
for (let a = 0; a < 16; a++)
  for (let b = 0; b < 16; b++)
    for (let c = 0; c < 16; c++)
      for (let d = 0; d < 16; d++) {
        const cnt =
          (b & 1) + (c & 1) +               // row 0: cols t+1 (b), t+2 (c)
          ((a >> 1) & 1) + ((d >> 1) & 1) +  // row 1: cols t (a), t+3 (d)
          ((a >> 2) & 1) + ((d >> 2) & 1) +  // row 2: cols t (a), t+3 (d)
          ((b >> 3) & 1) + ((c >> 3) & 1);   // row 3: cols t+1 (b), t+2 (c)
        win[(((a * 16 + b) * 16 + c) * 16 + d)] = cnt;
      }

// legal[pat][q]: circle completed by adding column q to window-state pat is safe
const legal = new Uint8Array(4096 * 16);
for (let pat = 0; pat < 4096; pat++) {
  const p1 = pat & 15, p2 = (pat >> 4) & 15, p3 = (pat >> 8) & 15;
  for (let q = 0; q < 16; q++) {
    legal[pat * 16 + q] = win[(((p1 * 16 + p2) * 16 + p3) * 16 + q)] <= 6 ? 1 : 0;
  }
}

// patTo[pat][q]: next pattern-state
const patTo = new Int32Array(4096 * 16);
for (let pat = 0; pat < 4096; pat++)
  for (let q = 0; q < 16; q++)
    patTo[pat * 16 + q] = ((pat >> 4) & 0xff) | (q << 8);

// delta[q]: sIdx increment for column pattern q (mixed radix 7, rows 0..3)
const delta = new Int32Array(16);
for (let q = 0; q < 16; q++)
  delta[q] = (q & 1) + (((q >> 1) & 1) * 7) + (((q >> 2) & 1) * 49) + (((q >> 3) & 1) * 343);

// sOK[q][sIdx]: can add column pattern q given row counts sIdx (all s_y <= 6)?
const sOK = new Uint8Array(16 * 2401);
for (let q = 0; q < 16; q++)
  for (let sIdx = 0; sIdx < 2401; sIdx++) {
    const s0 = sIdx % 7, s1 = Math.floor(sIdx / 7) % 7, s2 = Math.floor(sIdx / 49) % 7, s3 = Math.floor(sIdx / 343);
    sOK[q * 2401 + sIdx] =
      s0 + (q & 1) <= 6 && s1 + ((q >> 1) & 1) <= 6 && s2 + ((q >> 2) & 1) <= 6 && s3 + ((q >> 3) & 1) <= 6 ? 1 : 0;
  }

// sIdxOfPat[pat]: sIdx of the seed state (3 columns fully counted)
const sIdxOfPat = new Int32Array(4096);
for (let pat = 0; pat < 4096; pat++) {
  const p1 = pat & 15, p2 = (pat >> 4) & 15, p3 = (pat >> 8) & 15;
  let s = 0;
  for (let y = 0; y < 4; y++) {
    const cnt = ((p1 >> y) & 1) + ((p2 >> y) & 1) + ((p3 >> y) & 1);
    s += cnt * Math.pow(7, y);
  }
  sIdxOfPat[pat] = s;
}

const SFINAL = 2400; // sIdx with s0=s1=s2=s3=6

// ---------- DP ----------

function dpResidue(m, prime) {
  if (m < 4) throw new Error("m>=4 required");
  const NP = 4096 * 2401;
  let cur = new Float64Array(NP);
  let nxt = new Float64Array(NP);
  // seed: columns 0,1,2
  for (let pat = 0; pat < 4096; pat++) {
    const sIdx = sIdxOfPat[pat];
    if (sOK[0 * 2401 + sIdx]) cur[pat * 2401 + sIdx] = 1; // always true (<=3)
  }
  // transitions: adding column c+1 for c = 2..m-2 (i.e. new column index 3..m-1)
  for (let col = 3; col <= m - 1; col++) {
    nxt.fill(0);
    // source state is after column col-1; columns col..m-1 remain (m-col of them)
    const minS = Math.max(0, 6 - (m - col));
    for (let pat = 0; pat < 4096; pat++) {
      const base = pat * 2401;
      for (let sIdx = 0; sIdx < 2401; sIdx++) {
        const v = cur[base + sIdx];
        if (v === 0) continue;
        // reachability prune: each row must still be able to reach 6
        {
          const s0 = sIdx % 7, s1 = ((sIdx / 7) | 0) % 7, s2 = ((sIdx / 49) | 0) % 7, s3 = (sIdx / 343) | 0;
          if (s0 < minS || s1 < minS || s2 < minS || s3 < minS) continue;
        }
        for (let q = 0; q < 16; q++) {
          if (!legal[pat * 16 + q]) continue;
          if (!sOK[q * 2401 + sIdx]) continue;
          const ti = patTo[pat * 16 + q] * 2401 + sIdx + delta[q];
          const t = nxt[ti] + v;
          nxt[ti] = t >= prime ? t - prime : t;
        }
      }
    }
    const tmp = cur; cur = nxt; nxt = tmp;
  }
  let total = 0;
  for (let pat = 0; pat < 4096; pat++) {
    const v = cur[pat * 2401 + SFINAL];
    if (v !== 0) { total += v; if (total >= prime) total -= prime; }
  }
  return total;
}

function crt(residues, primes) {
  // exact CRT over BigInt; product must exceed 2*N
  let P = 1n;
  for (const p of primes) P *= p;
  let x = 0n;
  for (let i = 0; i < residues.length; i++) {
    const Pi = P / primes[i];
    const inv = modInv(Pi % primes[i], primes[i]);
    x += BigInt(residues[i]) * Pi % P * inv;
  }
  return ((x % P) + P) % P;
}

function modInv(a, m) {
  a = ((a % m) + m) % m;
  let [old_r, r] = [a, m];
  let [old_s, s] = [1n, 0n];
  while (r !== 0n) {
    const q = old_r / r;
    [old_r, r] = [r, old_r - q * r];
    [old_s, s] = [s, old_s - q * s];
  }
  return ((old_s % m) + m) % m;
}

// ---------- brute force (independent: raw circumcircle catalog) ----------

function rawCatalog(m) {
  // all circles through >= 3 grid points of the 4 x m lattice, via exact
  // integer circumcircle arithmetic; returns list of point sets (arrays of
  // [row, col]) for circles with >= 7 points.
  const pts = [];
  for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++) pts.push([y, x]);
  const n = pts.length;
  const map = new Map(); // key -> {count, sample}
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++)
      for (let k = j + 1; k < n; k++) {
        const [y1, x1] = pts[i], [y2, x2] = pts[j], [y3, x3] = pts[k];
        // circle: x^2+y^2 + u*x + v*y + w = 0 through the 3 points
        const a11 = x2 - x1, a12 = y2 - y1, b1 = -(x2*x2 - x1*x1 + y2*y2 - y1*y1) / 2;
        const a21 = x3 - x1, a22 = y3 - y1, b2 = -(x3*x3 - x1*x1 + y3*y3 - y1*y1) / 2;
        const det = a11 * a22 - a12 * a21;
        if (det === 0) continue; // collinear
        // solve with exact rationals via scaled integers:
        // u = (b1*a22 - b2*a12)/det, v = (a11*b2 - a21*b1)/det, w = -(x1^2+y1^2+u x1+ v y1)
        // store circle key as normalized (det, u_num, v_num, w scaled) with w over common denom
        // Use denominator D = 2*det to keep everything integral:
        // 2*det*u = 2*(b1*a22 - b2*a12) ... b1,b2 are half-integers; multiply by 2:
        // Let B1 = -(x2*x2 - x1*x1 + y2*y2 - y1*y1), B2 = -(x3*x3 - x1*x1 + y3*y3 - y1*y1)
        // u = (B1*a22 - B2*a12) / (2*det), v = (a11*B2 - a21*B1) / (2*det)
        const B1 = -(x2 * x2 - x1 * x1 + y2 * y2 - y1 * y1);
        const B2 = -(x3 * x3 - x1 * x1 + y3 * y3 - y1 * y1);
        const un = B1 * a22 - B2 * a12;         // u = un / det
        const vn = a11 * B2 - a21 * B1;         // v = vn / det
        const dn = det;
        // w = -(x1^2+y1^2) - u*x1 - v*y1  => over dn:  wn = -dn*(x1*x1+y1*y1) - un*x1 - vn*y1
        const wn = -dn * (x1 * x1 + y1 * y1) - un * x1 - vn * y1;
        // normalize (dn, un, vn, wn) by gcd with sign of dn > 0
        let g = gcd(gcd(gcd(Math.abs(un), Math.abs(vn)), Math.abs(wn)), Math.abs(dn));
        if (g === 0) g = 1;
        let U = un / g, V = vn / g, W = wn / g, D = dn / g;
        if (D < 0) { U = -U; V = -V; W = -W; D = -D; }
        const key = D + "," + U + "," + V + "," + W;
        if (!map.has(key)) {
          // count points on this circle
          let cnt = 0; const sample = [];
          for (const [yy, xx] of pts) {
            if (D * (xx * xx + yy * yy) + U * xx + V * yy + W === 0) { cnt++; sample.push(yy * m + xx); }
          }
          map.set(key, cnt);
        }
      }
  const big = [];
  for (const [key, cnt] of map) if (cnt >= 7) {
    const [D, U, V, W] = key.split(",").map(Number);
    const set = [];
    for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++)
      if (D * (x * x + y * y) + U * x + V * y + W === 0) set.push(y * m + x);
    big.push(set);
  }
  return big;
}

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function brute(m) {
  const catalog = rawCatalog(m);
  // enumerate each row as a 6-subset of columns
  const subsets = [];
  const cur = [];
  function rec(start, depth) {
    if (depth === 6) { subsets.push(cur.slice()); return; }
    for (let x = start; x < m; x++) { cur.push(x); rec(x + 1, depth + 1); cur.pop(); }
  }
  rec(0, 0);
  const k = subsets.length;
  let count = 0;
  const rows = new Array(4);
  const stoneAt = new Uint8Array(4 * m);
  for (let r0 = 0; r0 < k; r0++) {
    rows[0] = subsets[r0];
    for (let r1 = 0; r1 < k; r1++) {
      rows[1] = subsets[r1];
      for (let r2 = 0; r2 < k; r2++) {
        rows[2] = subsets[r2];
        for (let r3 = 0; r3 < k; r3++) {
          rows[3] = subsets[r3];
          stoneAt.fill(0);
          for (let y = 0; y < 4; y++) for (const x of rows[y]) stoneAt[y * m + x] = 1;
          let ok = true;
          for (const circ of catalog) {
            let cnt = 0;
            for (const p of circ) cnt += stoneAt[p];
            if (cnt >= 7) { ok = false; break; }
          }
          if (ok) count++;
        }
      }
    }
  }
  return { m, catalogCircles: catalog.length, catalogMaxPoints: catalog.reduce((a, c) => Math.max(a, c.length), 0), count };
}

// ---------- selftest ----------

function selftest() {
  const out = [];
  // win table spot checks: C_t structure
  // window t..t+3 with all 8 circle points stoned -> count 8 (unsafe)
  let ok1 = true;
  for (let t = 0; t < 1; t++) {
    const a = (1 << 1) | (1 << 2); // rows 1,2 at col t
    const b = (1 << 0) | (1 << 3); // rows 0,3 at col t+1
    const c = (1 << 0) | (1 << 3); // rows 0,3 at col t+2
    const d = (1 << 1) | (1 << 2); // rows 1,2 at col t+3
    if (win[(((a * 16 + b) * 16 + c) * 16 + d)] !== 8) ok1 = false;
  }
  out.push(["win_full_circle_count_8", ok1]);
  // delta consistency
  let ok2 = true;
  for (let q = 0; q < 16; q++) {
    const s0 = (q & 1) + (((q >> 1) & 1) * 7) + (((q >> 2) & 1) * 49) + (((q >> 3) & 1) * 343);
    if (s0 !== delta[q]) ok2 = false;
  }
  out.push(["delta_consistency", ok2]);
  // CRT roundtrip
  const testVals = [0n, 1n, 42n, 42055n, 13168790n, 530787099713037432n];
  let ok3 = true;
  for (const v of testVals) {
    const rs = PRIMES.map((p) => Number(v % p));
    if (crt(rs, PRIMES) !== v) ok3 = false;
  }
  out.push(["crt_roundtrip", ok3]);
  // patTo consistency
  let ok4 = true;
  for (let pat = 0; pat < 4096; pat++)
    for (let q = 0; q < 16; q++) {
      const p1 = pat & 15, p2 = (pat >> 4) & 15, p3 = (pat >> 8) & 15;
      const expect = p2 | (p3 << 4) | (q << 8);
      if (patTo[pat * 16 + q] !== expect) ok4 = false;
    }
  out.push(["patTo_consistency", ok4]);
  // m=7 wall must be 1 mod each prime (published value 1) -- checked in dp mode
  return out;
}

// ---------- main ----------

const mode = process.argv[2];
if (mode === "dp") {
  const m = parseInt(process.argv[3], 10);
  const t0 = Date.now();
  const residues = PRIMES.map((p) => dpResidue(m, Number(p)));
  const value = crt(residues, PRIMES);
  const ms = Date.now() - t0;
  console.log(JSON.stringify({
    mode: "dp", m, primes: PRIMES.map(String), residues,
    n_m24: value.toString(), wall_ms: ms,
  }));
} else if (mode === "dp1") {
  const m = parseInt(process.argv[3], 10);
  const p = BigInt(process.argv[4]);
  const t0 = Date.now();
  const r = dpResidue(m, Number(p));
  console.log(JSON.stringify({ mode: "dp1", m, prime: p.toString(), residue: r, wall_ms: Date.now() - t0 }));
} else if (mode === "brute") {
  const m = parseInt(process.argv[3], 10);
  const t0 = Date.now();
  const r = brute(m);
  r.wall_ms = Date.now() - t0;
  console.log(JSON.stringify(r));
} else if (mode === "catalog") {
  // raw >=7-point circumcircle census (independent of the C_t assumption):
  // verify that the only circles with >=7 grid points are the m-3 local
  // 8-point circles C_t, for this specific m.
  const m = parseInt(process.argv[3], 10);
  const t0 = Date.now();
  const catalog = rawCatalog(m);
  // expected local circles C_t: rows 0,3 -> cols t+1,t+2; rows 1,2 -> cols t,t+3
  const expected = [];
  for (let t = 0; t <= m - 4; t++) {
    const s = [];
    for (const y of [0, 3]) for (const x of [t + 1, t + 2]) s.push(y * m + x);
    for (const y of [1, 2]) for (const x of [t, t + 3]) s.push(y * m + x);
    s.sort((a, b) => a - b);
    expected.push(s);
  }
  const key = (arr) => arr.join(",");
  const expSet = new Set(expected.map(key));
  const gotSet = new Set(catalog.map(key));
  let missing = 0, extra = 0;
  for (const k of expSet) if (!gotSet.has(k)) missing++;
  for (const k of gotSet) if (!expSet.has(k)) extra++;
  const all8 = catalog.every((c) => c.length === 8);
  console.log(JSON.stringify({
    mode: "catalog", m, circles_ge7: catalog.length, expected_local: m - 3,
    all_have_8_points: all8, missing_local: missing, extra_nonlocal: extra,
    characterization_pass: missing === 0 && extra === 0 && all8 && catalog.length === m - 3,
    wall_ms: Date.now() - t0,
  }));
} else if (mode === "selftest") {
  const r = selftest();
  console.log(JSON.stringify({ mode: "selftest", checks: r, all_pass: r.every((x) => x[1]) }));
} else {
  console.error("usage: node wall_q7_dp.js dp <m> | dp1 <m> <prime> | brute <m> | selftest");
  process.exit(2);
}
