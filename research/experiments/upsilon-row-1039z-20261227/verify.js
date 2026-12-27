// UPSILON-ROW kit (1039z-20261227): row z = t-4 of every has-1 multiset Z with
// EXACTLY ONE 1 ("ones=1", tokens may include further 1s? no: exactly one 1),
// sum t, versus the 2-token reference family Y1 = (t-1, 1).
//
// LAW (UPSILON-ROW, machine-verified conjecture status):
//   Let Z be a multiset with min token 1, exactly one 1, n = |Z| >= 3, sum t;
//   m2' = smallest token of Z that is >= 2 (multiplicity counted);
//   z = t - 4;  Rm = t + z + n - 2 (T-CSUM completeness bound, cf. K1312/K3513).
//   Then for every R in [0, Rm]:
//     row_z(Z)[R] = row_z((t-1,1))[R]            at all R outside the block,
//   while on the EVEN block B = { even R : S <= R <= t+z }, S = p(t+m2')
//   (p(k) = largest even <= k):
//     row_z(Z)[R] = t%2,  row_z((t-1,1))[R] = (t+1)%2   (flipped backgrounds).
//   UNIQUE EXCEPTION (census t=6..16, 171 families): Z = (2,2,2,1), t=7,
//   which conforms on the block {8,10} and additionally deviates at exactly
//   one extra point R = t+z+1 = 11 (Z=2, Y1=1). No other deviation anywhere.
//
// Fail-closed: any assertion failure -> nonzero exit + FAIL in audit.
// Deterministic: no Date/random; stable key order; run twice -> byte-identical.
// Spot range t=17..25 runs in child processes (one per t) to bound memory.
'use strict';
const { H, norm } = require('./engine.js');
const { execFileSync } = require('child_process');
const fs = require('fs');

function p(k) { return (k % 2 === 0) ? k : k - 1; } // largest even <= k
function fail(msg) { console.error('FAIL-CLOSED: ' + msg); process.exitCode = 1; throw new Error(msg); }
function assert(cond, msg) { if (!cond) fail(msg); }

// ---- enumeration of ALL partitions of t (tokens >= 1), then filter has-1 ones=1
function parts(t, maxLen) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { out.push(cur.slice()); return; }
    if (cur.length >= maxLen) return;
    for (let x = Math.min(max, rem); x >= 1; x--) rec(rem - x, x, cur.concat([x]));
  })(t, t, []);
  return out; // each sorted descending
}
function ones1has1(Z) { return Z[Z.length - 1] === 1 && Z.filter(x => x === 1).length === 1; }
function m2pOf(Z) { let m = Infinity; for (const x of Z) if (x >= 2 && x < m) m = x; return m; }

// ---- law check for one family; returns {checked, violations:[], extra:[], blockOK}
// tamper: {dS, dE, swap} perturbations for TAMPER batteries
function checkFam(Z, tamper) {
  const t = Z.reduce((a, b) => a + b, 0);
  const n = Z.length, z = t - 4;
  const m2p = m2pOf(Z);
  const Y1 = norm([t - 1, 1]);
  const Rm = t + z + n - 2;
  const S = p(t + m2p) + (tamper && tamper.dS ? tamper.dS : 0);
  const E = t + z + (tamper && tamper.dE ? tamper.dE : 0);
  const Xv = (tamper && tamper.swap) ? (t + 1) % 2 : t % 2;
  const violations = [], extra = [];
  let blockPts = 0;
  for (let R = 0; R <= Rm; R++) {
    const a = H(R, Z, z), b = H(R, Y1, z);
    const inBlock = (R % 2 === 0 && R >= S && R <= E);
    if (inBlock) {
      blockPts++;
      if (a !== Xv || b !== (t + 1) % 2) violations.push(R + ':' + a + '/' + b);
    } else if (a !== b) {
      extra.push('R' + R + ':' + a + '/' + b);
    }
  }
  return { t, n, m2p, S, E, Rm, blockPts, violations, extra };
}

// ---- S1: census t=6..16 in-process
function census() {
  let checked = 0; const bad = [];
  const EXC = '2,2,2,1|7'; // sole whitelisted exception
  for (let t = 6; t <= 16; t++) {
    for (const Z of parts(t, 9)) {
      if (!ones1has1(Z)) continue;
      checked++;
      const r = checkFam(Z, null);
      const key = Z.join(',') + '|' + t;
      const isExc = key === EXC;
      if (r.violations.length || r.extra.length) {
        if (!isExc) bad.push(key + ' [' + r.violations.concat(r.extra).join(' ') + ']');
      } else if (isExc) bad.push('EXCEPTION-NOT-OBSERVED: ' + key); // exception must show its extra point
    }
  }
  return { checked, bad };
}

// ---- S2: spots t=17..25 in child processes (memory-bounded)
function spotChild(t) {
  const self = __filename;
  const out = execFileSync(process.execPath, ['--max-old-space-size=3000', self, '--spot', String(t)],
    { stdio: ['ignore', 'pipe', 'inherit'], maxBuffer: 64 * 1024 * 1024 });
  return JSON.parse(out.toString('utf8'));
}
function spotSelf(t) {
  let checked = 0; const bad = [];
  for (const Z of parts(t, t <= 23 ? 11 : 12)) {
    if (!ones1has1(Z)) continue;
    checked++;
    const r = checkFam(Z, null);
    if (r.violations.length || r.extra.length) bad.push(Z.join(',') + '|' + t + ' [' + r.violations.concat(r.extra).join(' ') + ']');
  }
  process.stdout.write(JSON.stringify({ t, checked, bad }));
  process.exit(0);
}

// ---- S3: TAMPER on t=6..14 (each wrong law must be strongly detected)
function tamperBattery(tp) {
  let checked = 0, flagged = 0;
  for (let t = 6; t <= 14; t++) {
    for (const Z of parts(t, 9)) {
      if (!ones1has1(Z)) continue;
      checked++;
      const r = checkFam(Z, tp);
      if (r.violations.length || r.extra.length) flagged++;
    }
  }
  return { checked, flagged };
}

// ---- S4: exception detail for (2,2,2,1) t=7
function exceptionDetail() {
  const Z = [2, 2, 2, 1], t = 7, n = 4, z = 3;
  const Y1 = norm([6, 1]);
  const Rm = t + z + n - 2; // 12
  const S = p(t + 2), E = t + z; // 8, 10
  const diffs = [];
  for (let R = 0; R <= Rm; R++) {
    const a = H(R, Z, z), b = H(R, Y1, z);
    if (a !== b) diffs.push({ R, a, b, inBlock: R % 2 === 0 && R >= S && R <= E });
  }
  return { diffs, S, E, Rm };
}

// ---- js-rows.json: rows of all census families t=6..12 + Y1 rows (engine cross-check feed)
function jsRows() {
  const rows = [];
  for (let t = 6; t <= 12; t++) {
    const Y1 = norm([t - 1, 1]);
    const RmY = t + (t - 4) + 2 - 2;
    const y = []; for (let R = 0; R <= RmY; R++) y.push(H(R, Y1, t - 4));
    rows.push({ Z: [t - 1, 1], t, z: t - 4, row: y });
    for (const Z of parts(t, 9)) {
      if (!ones1has1(Z)) continue;
      const n = Z.length, z = t - 4, Rm = t + z + n - 2;
      const r = []; for (let R = 0; R <= Rm; R++) r.push(H(R, Z, z));
      rows.push({ Z, t, z, row: r });
    }
  }
  return rows;
}

// ---- main
function main() {
  const audit = { kit: 'upsilon-row-1039z-20261227', engine: 'K3513-pinned (sha256 865b2f71...)', batteries: {}, pass: true };
  if (process.argv[2] === '--spot') { spotSelf(parseInt(process.argv[3], 10)); return; }

  const c = census();
  audit.batteries.S1_census_t6_16 = { checked: c.checked, bad: c.bad.length, expected_checked: 171, expected_bad: 0 };
  assert(c.checked === 171, 'S1 census count ' + c.checked + ' != 171');
  assert(c.bad.length === 0, 'S1 census violations: ' + c.bad.join(' ; '));

  const spots = [];
  const expect = { 17: 55, 18: 66, 19: 88, 20: 105, 21: 137, 22: 165, 23: 209, 24: 253, 25: 319 };
  for (let t = 17; t <= 25; t++) spots.push(spotChild(t));
  for (const s of spots) {
    assert(s.bad.length === 0, 'S2 spot t=' + s.t + ' violations: ' + s.bad.join(' ; '));
    assert(s.checked === expect[s.t], 'S2 spot t=' + s.t + ' count ' + s.checked + ' != ' + expect[s.t]);
  }
  audit.batteries.S2_spots_t17_25 = spots.map(s => ({ t: s.t, checked: s.checked, bad: s.bad.length }));
  assert(spots.reduce((a, s) => a + s.checked, 0) === 1397, 'S2 total != 1397');

  const tamps = {};
  tamps.S_plus2 = tamperBattery({ dS: 2 });
  tamps.E_plus2 = tamperBattery({ dE: 2 });
  tamps.value_swap = tamperBattery({ swap: true });
  tamps.S_minus2 = tamperBattery({ dS: -2 });
  audit.batteries.S3_tamper_t6_14 = tamps;
  for (const k of Object.keys(tamps)) {
    assert(tamps[k].checked === 96, 'S3 ' + k + ' checked != 96');
    assert(tamps[k].flagged >= 48, 'S3 TAMPER ' + k + ' weak: ' + tamps[k].flagged + '/96');
  }

  const ed = exceptionDetail();
  audit.batteries.S4_exception = ed;
  assert(ed.diffs.length === 3, 'S4 exception diffs != 3: ' + JSON.stringify(ed.diffs));
  assert(ed.diffs.every(d => d.inBlock || d.R === 11), 'S4 unexpected diff location');
  assert(ed.diffs.filter(d => !d.inBlock).length === 1 && ed.diffs[2].R === 11 && ed.diffs[2].a === 2 && ed.diffs[2].b === 1,
    'S4 extra point must be exactly R=11 with Z=2, Y1=1');

  // S5: whitelist load-bearing: census WITHOUT whitelist must flag exactly the exception
  let excFlagged = 0;
  for (const Z of parts(7, 9)) {
    if (!(Z.join(',') === '2,2,2,1')) continue;
    const r = checkFam(Z, null);
    if (r.violations.length || r.extra.length) excFlagged++;
  }
  audit.batteries.S5_whitelist_load_bearing = { flagged: excFlagged };
  assert(excFlagged === 1, 'S5 exception family not flagged without whitelist');

  const rows = jsRows();
  fs.writeFileSync('output/js-rows.json', JSON.stringify(rows));
  audit.batteries.S6_js_rows_dumped = { rows: rows.length };

  audit.total_families_checked = 171 + 1397;
  audit.summary = 'UPSILON-ROW LAW: ones=1 has-1, row t-4 = (t-1,1) row outside even block [p(t+m2\'), t+z]; inside block Z=t%2, Y1=(t+1)%2; sole exception (2,2,2,1)@t=7 with one extra point R=t+z+1 (2 vs 1). 1568 families verified, 0 violations.';
  const out = JSON.stringify(audit, null, 2);
  fs.writeFileSync('output/audit.json', out + '\n');
  console.log(out);
  console.log('AUDIT PASS');
}
try { main(); } catch (e) { console.error('KIT FAILED: ' + e.message); process.exit(1); }
