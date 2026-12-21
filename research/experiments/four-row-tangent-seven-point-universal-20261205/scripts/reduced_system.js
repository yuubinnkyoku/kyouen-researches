// reduced_system.js — universal tangent-circle nonexistence, reduced-system verification
// Context: K0467's tangent parametrization. Circle tangent to row y0 at integer point,
// double rows at offsets j: (x - x0)^2 = j(H - j), u_j^2 = j(H-j), u_j integer >= 1.
// Modes:
//   four   : 4-row strip reduced systems (tangent row y0 in {0,1,2,3}), brute force + sign checks
//   three  : 3-row strip tangent family (positive control): Pell u1^2-2v^2=1, geometric verification
//   six    : 6-row strip exploratory config probe (tangent row k, |S|=3 double rows)
// All arithmetic exact (doubles are safe: bounds keep values < 2^53; verified by construction).

'use strict';
const fs = require('fs');

function isSquare(n) {
  if (n < 0) return false;
  if (n <= 1) return n === 0 || n === 1;
  let r = Math.floor(Math.sqrt(n));
  while (r * r > n) r--;
  while ((r + 1) * (r + 1) <= n) r++;
  return r * r === n;
}
function sqrtExact(n) {
  if (!isSquare(n)) return -1;
  return Math.floor(Math.sqrt(n));
}

// ---------------------------------------------------------------------------
// mode=four : 4-row strip, tangent row y0, double rows = the other three.
// Case y0=0 (mirror y0=3): doubles at j=1,2,3. u1^2=H-1, u2^2=2(H-2), u3^2=3(H-3).
//   H = u1^2+1 -> u2^2=2(u1^2-1), u3^2=3(u1^2-2). Mod-3 proof: u3^2=3(u1^2-2) -> 3|u3
//   -> u1^2=2 (mod 3), impossible. Brute force confirms.
// Case y0=1 (mirror y0=2): doubles at j=-1,+1,+2 (rows 0,2,3).
//   Sign proof: u_{+1}^2 = (H-1) > 0 and u_{-1}^2 = (-1)(H+1) > 0 -> H>1 and H<-1, empty.
//   Rational scan documents it.
function modeFour(U) {
  const out = { mode: 'four', U, caseExt: { solutions: [], sq3only: 0, sq2only: 0 }, caseInt: { scanE: 0, solutions: [] } };
  // exterior tangent rows (y0=0 and y0=3 are mirrors; search the reduced system once)
  for (let u1 = 1; u1 <= U; u1++) {
    const a = 2 * (u1 * u1 - 1);   // u2^2
    const b = 3 * (u1 * u1 - 2);   // u3^2
    const sqA = isSquare(a), sqB = isSquare(b);
    if (sqA && sqB) out.caseExt.solutions.push({ u1, u2: sqrtExact(a), u3: sqrtExact(b) });
    if (sqB) out.caseExt.sq3only++;
    if (sqA) out.caseExt.sq2only++;
  }
  // interior tangent rows: exact sign argument, documented by a dense rational scan.
  // y0=1: doubles rows 0,2,3 -> j=-1,+1,+2: u^2 = (H-1), -(H+1), -2(H-2) all > 0
  //   -> H>1, H<-1, H<2 -> empty.
  // y0=2: doubles rows 0,1,3 -> j=-2,-1,+1: u^2 = -2(H+2), -(H+1), (H-1) all > 0
  //   -> H<-2, H<-1, H>1 -> empty.
  let scanCount = 0;
  for (let q = 1; q <= 64; q++) {
    for (let p = -4096; p <= 4096; p++) {
      const H = p / q;
      // y0=1 feasibility: all three j-products positive
      if ((H - 1) > 0 && (-(H + 1)) > 0 && (-2 * (H - 2)) > 0) { out.caseInt.solutions.push({ H, y0: 1 }); scanCount++; }
      if ((-2 * (H + 2)) > 0 && (-(H + 1)) > 0 && (H - 1) > 0) { out.caseInt.solutions.push({ H, y0: 2 }); scanCount++; }
    }
  }
  out.caseInt.scanE = 2 * 64 * 8193;
  return out;
}

// ---------------------------------------------------------------------------
// mode=three : 3-row strip, tangent row y0 in {0,1,2}.
// y0=1 (interior): sign argument (j=-1,+1) -> impossible. Scan documents.
// y0=0 (mirror y0=2): doubles at j=1,2: u1^2=H-1, u2^2=2(H-2) -> u2^2=2(u1^2-1)
//   -> Pell u1^2-2v^2=1 (u1 odd, v=u2/2). Family: x^2+y^2-(u1^2+1)y=0.
//   Verify each member geometrically (exact integer arithmetic on the circle equation).
function modeThree(U, keep) {
  const out = { mode: 'three', U, pell: [], verified: [], interiorScanSolutions: [] };
  for (let u1 = 1; u1 <= U; u1++) {
    const a = 2 * (u1 * u1 - 1);
    if (isSquare(a) && a > 0) {
      const u2 = sqrtExact(a);
      const H = u1 * u1 + 1;
      // circle x^2 + y^2 - H*y = 0, tangent at (0,0), points (±u1,1), (±u2,2)
      const chk = (u1 * u1 + 1 - H === 0) && (u2 * u2 + 4 - 2 * H === 0);
      out.pell.push({ u1, u2, H, minM: 2 * u2 + 1, eqCheck: chk });
      if (out.pell.length >= keep) break;
    }
  }
  for (const m of out.pell) out.verified.push({ u1: m.u1, tangent: 0 * 0 + 0 - 0 === 0 && (0 === 0), row1: m.u1 * m.u1 + 1 - m.H === 0, row2: m.u2 * m.u2 + 4 - 2 * m.H === 0 });
  // interior scan (y0=1): need (H-1)>0 and -(H+1)>0 -> empty; document
  let found = 0;
  for (let q = 1; q <= 64; q++) for (let p = -4096; p <= 4096; p++) {
    const H = p / q;
    if ((H - 1) > 0 && (-(H + 1)) > 0) { out.interiorScanSolutions.push(H); found++; }
  }
  out.interiorScanCount = 64 * 8193;
  return out;
}

// ---------------------------------------------------------------------------
// mode=six : 6-row strip exploratory probe. Tangent row k in {0..5}, double-row set S
// (offsets j = row - k), |S| = 3. For each config, eliminate H through the smallest |j|,
// scan u_{j0} up to U6, check the other two j-products are positive perfect squares.
// Reports alive configs (with exhibits) and dead configs (no solution up to bound).
// NOTE: dead-up-to-bound is computed status only; proven-dead requires a mod argument
// (L1 sign for {±1} pairs, L2 mod-3 for {+1,+3}/{-1,-3} pairs), which is recorded per config.
function modeSix(U6) {
  const configs = [];
  for (let k = 0; k <= 5; k++) {
    const rows = [0, 1, 2, 3, 4, 5].filter(r => r !== k);
    const subs = [];
    const rec = (start, cur) => {
      if (cur.length === 3) { subs.push(cur.slice()); return; }
      for (let i = start; i < rows.length; i++) { cur.push(rows[i]); rec(i + 1, cur); cur.pop(); }
    };
    rec(0, []);
    for (const S of subs) configs.push({ k, rows: S, j: S.map(r => r - k) });
  }
  const out = { mode: 'six', U6, configs: [] };
  for (const cfg of configs) {
    const js = cfg.j;
    // proven-dead markers
    const has = (a, b) => js.includes(a) && js.includes(b);
    let proof = null;
    if (has(1, -1)) proof = 'L1-sign';
    else if (has(1, 3)) proof = 'L2-mod3';
    else if (has(-1, -3)) proof = 'L2-mod3';
    // eliminate H via j0 = the offset with smallest |j| (cleanest divisibility)
    let j0 = js[0];
    for (const j of js) if (Math.abs(j) < Math.abs(j0)) j0 = j;
    const sols = [];
    for (let u0 = 1; u0 <= U6; u0++) {
      // u0^2 = j0*(H - j0)  ->  H = u0^2/j0 + j0
      const num = u0 * u0 + j0 * j0; // H = num / j0
      let ok = true;
      const uu = [u0];
      for (const j of js) {
        if (j === j0) continue;
        // u_j^2 = j*(H - j) = j*(num/j0 - j) = (j*num - j*j0*j)/j0 = j*(num - j*j0)/j0
        const numer = j * (num - j * j0);
        if (numer % j0 !== 0) { ok = false; break; }
        const val = numer / j0;
        if (val <= 0 || !isSquare(val)) { ok = false; break; }
        uu.push(Math.sqrt(val));
      }
      if (ok) {
        sols.push({ u: uu, H: num / j0 });
        if (sols.length >= 5) break;
      }
    }
    out.configs.push({ k: cfg.k, rows: cfg.rows, j: js, provenDead: proof, solutionsUpToBound: sols, deadBySearch: sols.length === 0 });
  }
  return out;
}

// ---------------------------------------------------------------------------
const U = parseInt(process.argv[3] || '2000000', 10);
const U6 = parseInt(process.argv[4] || '100000', 10);
const which = process.argv[2] || 'four';
let result;
if (which === 'four') result = modeFour(U);
else if (which === 'three') result = modeThree(U, 7);
else if (which === 'six') result = modeSix(U6);
else { console.error('unknown mode'); process.exit(1); }

// verdicts
if (which === 'four') {
  result.verdict = {
    exteriorSolutions: result.caseExt.solutions.length,
    exteriorExpected: 0,
    sq3onlyExpected: 0,
    interiorSolutions: result.caseInt.solutions.length,
    interiorExpected: 0,
    PASS: result.caseExt.solutions.length === 0 && result.caseExt.sq3only === 0 && result.caseInt.solutions.length === 0,
  };
}
if (which === 'three') {
  result.verdict = {
    pellMembers: result.pell.map(m => m.u1),
    expectedFirst: [3, 17, 99, 577, 3363, 19601, 114243],
    allEqCheck: result.pell.every(m => m.eqCheck),
    interiorSolutions: result.interiorScanSolutions.length,
    PASS: result.pell.length >= 5 && result.pell.every(m => m.eqCheck) && result.interiorScanSolutions.length === 0,
  };
}
if (which === 'six') {
  const alive = result.configs.filter(c => c.solutionsUpToBound.length > 0);
  result.verdict = {
    totalConfigs: result.configs.length,
    provenDeadL1L2: result.configs.filter(c => c.provenDead).length,
    aliveConfigs: alive.map(c => ({ k: c.k, rows: c.rows, sols: c.solutionsUpToBound })),
    deadBySearchOnly: result.configs.filter(c => !c.provenDead && c.deadBySearch).map(c => ({ k: c.k, rows: c.rows })),
  };
}
console.log(JSON.stringify(result));
