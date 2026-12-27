// EDGE-BLOCK / E-FORM kit (1021z-20261227): the band-edge row z0-1 = s-2m-1 of
// every 1-free multiset X (tokens>=2, |X|>=2) vs its 2-token body Y=(s-m,m).
//
// LAW (mixed class, machine): row_{z0-1}(X) = row_{z0-1}(Y) everywhere except
//   on the truncated far-2 tail (E_X, 2s-2m-1] (odd R only), where X = s%2, Y = 2.
//   E_X = q(s - m + m2)  (q(k)=largest odd <=k; m2 = second-smallest token of X,
//   multiplicity counted), EXCEPT on the exceptional line X=(w+1, w^k), w odd,
//   k even (k>=4; k=2 is the Z0-form), where E_X = q(s + 2).
//   X's far-2 block = exactly the odd R in [q(s), E_X];
//   deficit d = (2s-2m-1-E_X)/2 >= 1.
// Z0-forms and 2-token families: d=0, full row equality (zstar=0 class).
// All-equal families: excluded (data only).
//
// Fail-closed: any assertion failure -> nonzero exit + FAIL in audit.
// Deterministic: no Date/random; stable JSON key order; run twice -> byte-identical.
'use strict';
const { H, norm } = require('./engine.js');
const fs = require('fs');

function q(k) { return (k % 2 === 1) ? k : k - 1; }
function fail(msg) { console.error('FAIL-CLOSED: ' + msg); process.exitCode = 1; throw new Error(msg); }
function assert(cond, msg) { if (!cond) fail(msg); }

// ---- enumeration of all 1-free multisets with given sum, |X|>=2, tokens>=2
function fams(sum) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0 && cur.length >= 2) { out.push(cur.slice()); return; }
    if (cur.length >= 10) return;
    for (let t = Math.min(max, rem); t >= 2; t--) rec(rem - t, t, cur.concat([t]));
  })(sum, sum, []);
  return out; // each sorted descending
}
function classify(X) { // X sorted descending
  const n = X.length;
  if (n === 2) return 'two';
  let alleq = true; for (const t of X) if (t !== X[0]) { alleq = false; break; }
  if (alleq) return 'alleq';
  if (n === 3) {
    const [a, b, c] = X; // a>=b>=c
    if (a === b + 1 && b === c) return 'z0';   // (w+1,w,w)
    if (a === b && b === c + 1) return 'z0';   // (w+1,w+1,w)
  }
  return 'mixed';
}
function m2of(X) { const s = X.slice().sort((a, b) => a - b); return s[1]; }

// ---- row extraction (T-CSUM completeness convention: R <= s+z+n-2, cf. K1312/K3513)
function rowOf(X, z, Rmax) { const r = new Array(Rmax + 1); for (let R = 0; R <= Rmax; R++) r[R] = H(R, X, z); return r; }

// ---- one battery pass with a (possibly tampered) law; returns {checked, violations, vlist}
function battery(smin, smax, lawE, lawDev, classes, collect) { // lawE(s,m,m2,X)
  let checked = 0, violations = 0; const vlist = [];
  for (let s = smin; s <= smax; s++) {
    for (const X of fams(s)) {
      const cls = classify(X);
      if (classes.indexOf(cls) < 0) continue;
      const n = X.length, m = X[n - 1], m2 = m2of(X);
      const z = s - 2 * m - 1;
      if (z < 0) continue; // no edge row in the game domain (2-token equal pairs)
      const Y = norm([s - m, m]);
      const end = 2 * s - 2 * m - 1, qs = q(s);
      const Rmax = s + z + n - 2;
      const rowX = rowOf(X, z, Rmax), rowY = rowOf(Y, z, Rmax);
      let E;
      if (cls === 'mixed') {
        E = lawE(s, m, m2, X);
        // (a) far-2 block = exactly odd [qs, E]
        for (let R = qs; R <= Rmax; R++) {
          const is2 = rowX[R] === 2;
          const law2 = (R % 2 === 1) && (R <= E);
          if (is2 !== law2) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), s, kind: 'block', R, got: rowX[R] }); }
        }
        // (b) deficit >= 1
        if (!(E <= end - 2)) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), s, kind: 'd<1', E, end }); }
        // (c) full equality outside tail (E, end]; tail values (s+1)%2
        const dev = lawDev(s);
        for (let R = 0; R <= Rmax; R++) {
          if (R > E && R <= end && R % 2 === 1) {
            if (rowX[R] !== dev || rowY[R] !== 2) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), s, kind: 'tail', R, x: rowX[R], y: rowY[R] }); }
          } else {
            if (rowX[R] !== rowY[R]) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), s, kind: 'eq', R, x: rowX[R], y: rowY[R] }); }
          }
        }
        // (d) block nonempty: E >= qs
        if (!(E >= qs)) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), s, kind: 'empty-block', E, qs }); }
      } else { // 'z0' or 'two': full equality, no truncation
        E = end;
        for (let R = 0; R <= Rmax; R++) {
          if (rowX[R] !== rowY[R]) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), s, kind: cls + '-eq', R, x: rowX[R], y: rowY[R] }); }
        }
      }
      checked++;
      if (collect && collect.length < 4000) collect.push({ X: X.join(','), s, cls, m, m2, z, E, end, d: (end - E) / 2 });
    }
  }
  return { checked, violations, vlist };
}

// ---- S1: body-edge form (2-token bodies): far 2s = exactly odd [q(s), end]
function bodyForm(smin, smax) {
  let checked = 0, violations = 0; const vlist = [];
  const seen = new Set();
  for (let s = smin; s <= smax; s++) {
    for (const X of fams(s)) {
      const n = X.length, m = X[n - 1];
      const key = s + '|' + m; if (seen.has(key)) continue; seen.add(key);
      const z = s - 2 * m - 1; if (z < 0) continue;
      const Y = norm([s - m, m]);
      const end = 2 * s - 2 * m - 1, qs = q(s);
      const Rmax = s + z + 2; // n=2 -> s+z; +2 margin
      for (let R = qs; R <= Rmax; R++) {
        const is2 = H(R, Y, z) === 2;
        const law2 = (R % 2 === 1) && (R <= end);
        if (is2 !== law2) { violations++; if (vlist.length < 40) vlist.push({ s, m, R, got: H(R, Y, z) }); }
      }
      checked++;
    }
  }
  return { checked, violations, vlist };
}

// ---- S3: mixed spots at large s
const SPOTS = [
  [9, 9, 3], [12, 7, 5], [11, 8, 6], [15, 9, 4], [13, 13, 2], [20, 5, 5],
  [10, 9, 9, 2], [8, 8, 7, 7], [14, 9, 6, 3], [6, 6, 6, 6, 5], [17, 4, 4, 4],
  [11, 6, 6, 6], [9, 7, 7, 7], [16, 10, 8, 3], [12, 12, 11, 2],
  [7, 3, 3, 2, 2], [5, 5, 4, 4, 2], [11, 10, 2, 2], [6, 5, 5, 5, 2], [14, 8, 5, 5],
  [4, 3, 3, 3, 3, 3, 3, 3, 3], [4, 3, 3, 3, 3, 3, 3, 3, 3, 3], [6, 5, 5, 5, 5, 5, 5],
  [8, 7, 7, 7, 7], [10, 9, 9, 9, 9], [5, 4, 4, 4, 4], [6, 5, 5, 5, 5, 5]
];
function spotPass(lawE, lawDev) {
  let checked = 0, violations = 0; const vlist = [];
  for (const X0 of SPOTS) {
    const X = norm(X0);
    assert(classify(X) === 'mixed', 'spot not mixed: ' + X.join(','));
    const n = X.length, s = X.reduce((a, b) => a + b, 0), m = X[n - 1], m2 = m2of(X);
    const z = s - 2 * m - 1, Y = norm([s - m, m]);
    const end = 2 * s - 2 * m - 1, qs = q(s);
    const Rmax = s + z + n - 2 + 2; // +2 margin beyond T-CSUM bound (recorded, asserted)
    const E = lawE(s, m, m2, X), dev = lawDev(s);
    for (let R = qs; R <= Rmax; R++) {
      const is2 = H(R, X, z) === 2;
      const law2 = (R % 2 === 1) && (R <= E);
      if (is2 !== law2) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), kind: 'block', R, got: H(R, X, z) }); }
    }
    for (let R = 0; R <= Rmax; R++) {
      if (R > E && R <= end && R % 2 === 1) {
        if (H(R, X, z) !== dev) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), kind: 'tail', R, x: H(R, X, z) }); }
      } else {
        if (H(R, X, z) !== H(R, Y, z)) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), kind: 'eq', R, x: H(R, X, z), y: H(R, Y, z) }); }
      }
    }
    checked++;
  }
  return { checked, violations, vlist };
}

// ---- S4: 3-token E-law sweep (mixed only), larger s
function threeSweep(smax) {
  let checked = 0, violations = 0; const vlist = [];
  for (let m = 2; m <= 6; m++) for (let b = m; b <= m + 6; b++) for (let a = b; a <= b + 8; a++) {
    const s = a + b + m; if (s > smax) continue;
    const X = norm([a, b, m]);
    if (classify(X) !== 'mixed') continue;
    const z = s - 2 * m - 1, Y = norm([s - m, m]);
    const end = 2 * s - 2 * m - 1, qs = q(s), m2 = m2of(X);
    const Rmax = s + z + 1; // n=3 -> s+z+1
    const E = q(s - m + m2);
    for (let R = qs; R <= Rmax; R++) {
      const is2 = H(R, X, z) === 2;
      const law2 = (R % 2 === 1) && (R <= E);
      if (is2 !== law2) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), R, got: H(R, X, z) }); }
    }
    checked++;
  }
  return { checked, violations, vlist };
}

// ---- S5: exception-line battery (w+1, w^k): E = q(s+2) iff w odd, k even
function excLinePass(wmax, kmax, smax) {
  let checked = 0, violations = 0; const vlist = [];
  for (let w = 2; w <= wmax; w++) for (let k = 3; k <= kmax; k++) {
    const X = norm([w + 1].concat(Array(k).fill(w)));
    const n = X.length, s = X.reduce((a, b) => a + b, 0), m = w;
    if (s > smax) continue;
    const cls = classify(X);
    if (cls === 'z0') continue; // k=2 only; k>=3 never z0, but guard anyway
    const z = s - 2 * m - 1;
    const end = 2 * s - 2 * m - 1, qs = q(s);
    const Rmax = s + z + n - 2;
    const isExc = (w % 2 === 1) && (k % 2 === 0);
    const E = isExc ? q(s + 2) : q(s);
    for (let R = qs; R <= Rmax; R += 2) {
      const v = H(R, X, z);
      const law2 = R <= E;
      if ((v === 2) !== law2) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), w, k, R, v, E }); }
    }
    checked++;
  }
  return { checked, violations, vlist };
}

// ---- laws (true + tampered)
// exception line: X = (w+1, w^k) with w odd, k even (k=2 is the Z0-form, not mixed)
function isExcLine(X) { // X sorted descending
  const n = X.length; if (n < 4) return false;
  const w = X[n - 1];
  if (X[0] !== w + 1) return false;
  for (let i = 1; i < n; i++) if (X[i] !== w) return false;
  return (w % 2 === 1) && (n % 2 === 1); // k = n-1 even
}
function lawETrue(s, m, m2, X) { return isExcLine(X) ? q(s + 2) : q(s - m + m2); }
const lawTrue = { E: lawETrue, dev: (s) => s % 2 };
const tampers = [
  { name: 'T1-E-shift+2', E: (s, m, m2) => q(s - m + m2 + 2), dev: lawTrue.dev },
  { name: 'T2-E-shift-2', E: (s, m, m2) => q(s - m + m2 - 2), dev: lawTrue.dev },
  { name: 'T3-no-truncation', E: (s, m, m2) => 2 * s - 2 * m - 1, dev: lawTrue.dev },
  { name: 'T4-dev-flip', E: lawTrue.E, dev: (s) => (s + 1) % 2 },
  { name: 'T5-z0-as-mixed', E: lawTrue.E, dev: lawTrue.dev, classes: ['mixed', 'z0'] },
  { name: 'T6-alleq-as-mixed', E: lawTrue.E, dev: lawTrue.dev, classes: ['mixed', 'alleq'] },
  { name: 'T7-no-exc-line', E: (s, m, m2, X) => q(s - m + m2), dev: lawTrue.dev },
  { name: 'T8-exc-w-even', E: (s, m, m2, X) => {
      const n = X.length; if (n >= 4 && X[0] === X[n - 1] + 1 && X.slice(1).every(t => t === X[n - 1]) && (X[n - 1] % 2 === 0) && (n % 2 === 1)) return q(s + 2);
      return q(s - m + m2);
    }, dev: lawTrue.dev }
];

// ---- child-mode dispatcher: `node verify.js child <name>` prints one JSON result
function childMain(name) {
  let r;
  if (name === 's1') r = bodyForm(4, 18);
  else if (name === 's2') r = battery(4, 18, lawTrue.E, lawTrue.dev, ['mixed', 'z0', 'two'], null);
  else if (name === 's2classes') { const c = { mixed: 0, z0: 0, two: 0 }; const coll = []; r = battery(4, 18, lawTrue.E, lawTrue.dev, ['mixed', 'z0', 'two'], coll); for (const e of coll) c[e.cls]++; r = { checked: r.checked, violations: r.violations, classes: c, sample: coll.slice(0, 4000) }; }
  else if (name === 'alleq') r = battery(4, 12, lawTrue.E, lawTrue.dev, ['alleq'], []);
  else if (name === 's3') r = spotPass(lawTrue.E, lawTrue.dev);
  else if (name === 's4') r = threeSweep(26);
  else if (name === 's5') r = excLinePass(9, 8, 46);
  else if (name === 'T1') r = battery(4, 16, (s, m, m2) => q(s - m + m2 + 2), lawTrue.dev, ['mixed'], null);
  else if (name === 'T2') r = battery(4, 16, (s, m, m2) => q(s - m + m2 - 2), lawTrue.dev, ['mixed'], null);
  else if (name === 'T3') r = battery(4, 16, (s, m, m2) => 2 * s - 2 * m - 1, lawTrue.dev, ['mixed'], null);
  else if (name === 'T4') r = battery(4, 16, lawTrue.E, (s) => (s + 1) % 2, ['mixed'], null);
  else if (name === 'T5') { // apply the MIXED-branch law to Z0-forms (must violate: Z0 has d=0)
    let checked = 0, violations = 0; const vlist = [];
    for (let s = 4; s <= 16; s++) for (const X of fams(s)) {
      if (classify(X) !== 'z0') continue;
      const n = X.length, m = X[n - 1], m2 = m2of(X), z = s - 2 * m - 1;
      const Y = norm([s - m, m]); const end = 2 * s - 2 * m - 1, qs = q(s);
      const Rmax = s + z + n - 2; const E = q(s - m + m2), dev = s % 2;
      for (let R = qs; R <= Rmax; R++) {
        const v = H(R, X, z); const law2 = (R % 2 === 1) && (R <= E);
        if ((v === 2) !== law2) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), R, v }); }
      }
      for (let R = 0; R <= Rmax; R++) {
        if (R > E && R <= end && R % 2 === 1) { if (H(R, X, z) !== dev) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), kind: 'tail', R }); } }
        else if (H(R, X, z) !== H(R, Y, z)) { violations++; if (vlist.length < 40) vlist.push({ X: X.join(','), kind: 'eq', R }); }
      }
      checked++;
    }
    r = { checked, violations, vlist };
  }
  else if (name === 'T6') r = battery(4, 16, lawTrue.E, lawTrue.dev, ['mixed', 'alleq'], null);
  else if (name === 'T7') r = battery(4, 16, (s, m, m2) => q(s - m + m2), lawTrue.dev, ['mixed'], null);
  else if (name === 'T8') r = battery(4, 16, (s, m, m2, X) => {
    const n = X.length; if (n >= 4 && X[0] === X[n - 1] + 1 && X.slice(1).every(t => t === X[n - 1]) && (X[n - 1] % 2 === 0) && (n % 2 === 1)) return q(s + 2);
    return q(s - m + m2);
  }, lawTrue.dev, ['mixed'], null);
  else { console.error('unknown child ' + name); process.exit(2); }
  r.name = name;
  console.log('CHILDR ' + JSON.stringify(r));
}
if (process.argv[2] === 'child') { childMain(process.argv[3]); }

// ---- main
else {
function main() {
  const audit = { kit: 'edge-block-eform-1021z-20261227', engine: 'engine.js sha256 865b2f7168e311792d9c49dd1e96a0ae7f30db6e372631a8d948493dca29b48d' };
  const { spawnSync } = require('child_process');
  function runChild(name) {
    const p = spawnSync(process.execPath, ['--max-old-space-size=3000', __filename, 'child', name], { maxBuffer: 64 * 1024 * 1024 });
    if (p.status !== 0) { console.error('CHILD FAIL ' + name + ' status=' + p.status); process.exit(1); }
    const line = p.stdout.toString().split('\n').filter(l => l.indexOf('CHILDR ') === 0).pop();
    if (!line) { console.error('CHILD NO-OUTPUT ' + name); process.exit(1); }
    return JSON.parse(line.slice(7));
  }
  const S1 = runChild('s1');
  audit.S1_body_form = { checked: S1.checked, violations: S1.violations };
  const S2 = runChild('s2classes');
  audit.S2_census_s4_18 = { checked: S2.checked, violations: S2.violations, classes: S2.classes };
  audit.S2_sample = S2.sample;
  const alleqBatt = runChild('alleq');
  audit.S2c_alleq_data_only = { checked: alleqBatt.checked, violations: alleqBatt.violations, note: 'all-eq excluded from law; violations EXPECTED (recorded, not asserted)' };
  const S3 = runChild('s3');
  audit.S3_spots_s19_46 = { checked: S3.checked, violations: S3.violations };
  const S4 = runChild('s4');
  audit.S4_3token_sweep_s26 = { checked: S4.checked, violations: S4.violations };
  const S5 = runChild('s5');
  audit.S5_exc_line_s46 = { checked: S5.checked, violations: S5.violations };
  audit.tamper = [];
  for (const t of ['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8']) {
    const r = runChild(t);
    audit.tamper.push({ name: t, checked: r.checked, violations: r.violations, detected: r.violations > 0 });
  }
  const hard = [S1.violations, S2.violations, S3.violations, S4.violations, S5.violations];
  audit.battery_summary = {
    S1_body_form: S1.checked + ' pairs, ' + S1.violations + ' bad',
    S2_census: S2.checked + ' fams (mixed+z0+two), ' + S2.violations + ' bad',
    S3_spots: S3.checked + ' spots s<=46, ' + S3.violations + ' bad',
    S4_3token: S4.checked + ' fams s<=26, ' + S4.violations + ' bad',
    S5_exc_line: S5.checked + " fams (w+1,w^k) s<=46, " + S5.violations + ' bad'
  };
  const allPass = hard.every(v => v === 0) && audit.tamper.every(t => t.detected);
  audit.ALL_PASS = allPass;
  fs.writeFileSync(__dirname + '/output/audit.json', JSON.stringify(audit, null, 1));
  console.log(JSON.stringify(audit.battery_summary, null, 1));
  console.log('tamper: ' + audit.tamper.map(t => t.name + (t.detected ? '+detected(' + t.violations + ')' : '-MISSED')).join(' '));
  console.log('ALL_PASS=' + allPass);
  if (!allPass) { console.error('FAIL-CLOSED: audit not ALL_PASS'); process.exitCode = 1; }
}
main();
}
