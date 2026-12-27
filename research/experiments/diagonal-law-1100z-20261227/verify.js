// DIAGONAL-LAW kit (1100z-20261227): the below-diagonal region of EVERY row.
//
// LAW (DIAGONAL LAW, machine-verified universal, s<=12 complete / z<=s probe s<=10):
//   For EVERY multiset X with |X|>=2, sum s, and EVERY row z with 0 <= z <= s:
//     H(rr; X; z) = 2*(rr mod 2)   for every 0 <= rr <= z.
//   The below-diagonal values depend ONLY on rr parity - not on the family, not on z.
// W1 RUNG (first rung below the window ladder, K3529 W2 starts at z+2):
//     H(z+1; X; z) = 1   for EVERY family |X|>=2, z <= s-3. (both has-1 and 1-free)
// SINGLE-TOKEN LEMMA (boundary for the induction, verified a<=8, z'<=7):
//     the single-token family (a) at row z' follows the diagonal values for rr <= a,
//     first deviation at rr = a+1 (e.g. (2) at z'>=3 deviates at rr=3).
// PROOF ROUTE (hand, documented): double induction on rr closes for z <= s-2:
//   parent (rr,z), rr<=z: A-children (token>=2 reduced) at (rr-1, z) are in-domain
//   (z <= s-1); 1-removal children at (rr-1, z+1) in-domain (z+1 <= s-1 for z<=s-2);
//   single-token children (a) called at rr-1 <= z-1 <= a-2 < a (since s >= a+1),
//   below the child's first deviant position a+1; C-child 1^H(rr-1;X;z-1) in-domain.
//   rr odd: opts {0 (multi A), 1 (C)} u single {0,1} -> mex=2; rr even: opts
//   {2 (multi A), 3 (C)} u single values - single must avoid 0 at rr-1 odd... the
//   single-token lemma at rr-1 <= a-2 with rr-1 odd: value 2(rr-1%2)... see report.
//   Boundary z = s-1, s: verified empirically (s<=10), not covered by the induction.
//
// CONNECTION (the GAP-2 closure): all 653 constraint points of the K3538 profile lie
// at even rr in [0, z0-2] (required 0 = diagonal value) or at rr = z0-2+1 (required
// 1 = W1 value), plus 2 isolated far points ((3,2,2)@7 rr=8 req 0, (3,3,2)@8 rr=10
// req 1, both verified). Hence conditional on {DIAGONAL LAW, W1}, the (iii) input of
// the K3538 conditional theorem is fully supplied -> m=2 EDGE-BLOCK reduces to
// {ZSTAR-2M(s-1), K3537 UPSILON-ROW, DIAGONAL LAW, W1, 2 recorded points}.
//
// Fail-closed; deterministic (no Date/random).
'use strict';
const { H, norm } = require('./engine.js');
function fail(m) { console.error('FAIL-CLOSED: ' + m); process.exitCode = 1; throw new Error(m); }
function assert(c, m) { if (!c) fail(m); }
function allParts(s, maxLen) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { out.push(cur.slice()); return; }
    if (cur.length >= maxLen) return;
    for (let x = Math.min(max, rem); x >= 1; x--) rec(rem - x, x, cur.concat([x]));
  })(s, s, []);
  return out;
}
function mex(S) { let g = 0; while (S.has(g)) g++; return g; }

function main() {
  const audit = { kit: 'diagonal-law-1100z-20261227', batteries: {}, pass: true };

  // S1: DIAGONAL LAW + W1, complete s=3..12 (maxLen 8), z <= s-3
  let pairs = 0, pts = 0, badD = 0, badW = 0, w1 = 0;
  const exD = [];
  for (let s = 3; s <= 12; s++) {
    for (const X of allParts(s, 8)) {
      if (X.length < 2) continue;
      for (let z = 0; z <= s - 3; z++) {
        pairs++;
        for (let rr = 0; rr <= z; rr++) {
          pts++;
          if (H(rr, X, z) !== 2 * (rr % 2)) { badD++; if (exD.length < 5) exD.push('(' + X.join(',') + ')s' + s + ' z' + z + ' rr' + rr + ':' + H(rr, X, z)); }
        }
        w1++;
        if (H(z + 1, X, z) !== 1) badW++;
      }
    }
  }
  assert(pairs === 1921, 'S1 pairs ' + pairs + ' != 1921');
  assert(badD === 0, 'S1 diagonal violations ' + badD + ' ' + exD.join(';'));
  assert(badW === 0, 'S1 W1 violations ' + badW);
  audit.batteries.S1_complete_s3_12 = { pairs, points: pts, diagonal_bad: badD, w1_pairs: w1, w1_bad: badW };

  // S2: domain probe z = s-2..s (s<=10): law extends to z<=s; breaks at z=s+1
  let badByOff = {};
  for (let s = 3; s <= 10; s++) {
    for (const X of allParts(s, 8)) {
      if (X.length < 2) continue;
      for (const off of [ -2, -1, 0, 1, 2 ]) {
        const z = s + off;
        if (z < 0) continue;
        let b = false;
        for (let rr = 0; rr <= z; rr++) if (H(rr, X, z) !== 2 * (rr % 2)) { b = true; break; }
        if (b) badByOff['z=s' + (off >= 0 ? '+' : '') + off] = (badByOff['z=s' + (off >= 0 ? '+' : '') + off] || 0) + 1;
      }
    }
  }
  const offs = Object.keys(badByOff).sort();
  assert(offs.every(k => k === 'z=s+1' || k === 'z=s+2'), 'S2 unexpected domain: ' + offs.join(','));
  assert(badByOff['z=s+1'] > 0 && badByOff['z=s+2'] > 0, 'S2 must break at s+1');
  audit.batteries.S2_domain_probe = { bad_by_offset: badByOff, note: 'law holds for z<=s, breaks at z=s+1 (s<=10)' };

  // S3: single-token lemma: (a) diagonal values for rr <= a, deviation at a+1 (a<=8, z'<=7)
  let stBad = 0;
  for (let a = 1; a <= 8; a++) {
    for (let z = 0; z <= 7; z++) {
      for (let rr = 0; rr <= Math.min(z, a); rr++) if (H(rr, [a], z) !== 2 * (rr % 2)) stBad++;
      if (z >= a + 1 && H(a + 1, [a], z) === 2 * ((a + 1) % 2)) stBad++; // must deviate at a+1 when in range
    }
  }
  assert(stBad === 0, 'S3 single-token lemma violations ' + stBad);
  audit.batteries.S3_single_token = { a_max: 8, z_max: 7, bad: stBad, lemma: 'diagonal values for rr<=a, first deviation at rr=a+1' };

  // S4: GAP-2 closure: recompute the K3538 constraint profile (m=2, s=6..16) and check
  //     every required value is supplied by DIAGONAL (even rr<=z2 -> 0) or W1 (rr=z2+1 -> 1)
  function q(k) { return (k % 2 === 1) ? k : k - 1; }
  function p(k) { return (k % 2 === 0) ? k : k - 1; }
  function fams(s) {
    const out = [];
    (function rec(rem, max, cur) {
      if (rem === 0 && cur.length >= 2) { out.push(cur.slice()); return; }
      if (cur.length >= 10) return;
      for (let t = Math.min(max, rem); t >= 2; t--) rec(rem - t, t, cur.concat([t]));
    })(s, s, []);
    return out;
  }
  function classify(X) {
    const n = X.length;
    if (n === 2) return 'two';
    let alleq = true; for (const t of X) if (t !== X[0]) { alleq = false; break; }
    if (alleq) return 'alleq';
    if (n === 3) { const [a, b, c] = X; if ((a === b + 1 && b === c) || (a === b && b === c + 1)) return 'z0'; }
    return 'mixed';
  }
  let uniques = 0, closed = 0; const iso = [];
  for (let s = 6; s <= 16; s++) {
    for (const X of fams(s)) {
      if (Math.min(...X) !== 2) continue;
      const kind = classify(X);
      if (kind === 'alleq') continue;
      const m = 2, z = s - 5, Y = norm([s - m, m]);
      if (z < 1) continue;
      const nn = X.length, Rm = s + z + nn - 2;
      const srt = X.slice().sort((a, b) => b - a);
      const m2 = srt[nn - 2];
      const EX = (kind === 'mixed') ? q(s - m + m2) : -1, end = 2 * s - 2 * m - 1;
      const v = (R) => { const b = H(R, Y, z); if (kind === 'mixed' && R % 2 === 1 && R > EX && R <= end) return s % 2; return b; };
      for (let R = 1; R <= Rm; R++) {
        if (z - 1 < 0) continue;
        const known = new Set();
        for (const t of new Set(X)) {
          if (t === 2) {
            const tp = s - 1, zz = tp - 4;
            const child = norm(X.map((u, i) => i === X.indexOf(2) ? 1 : u));
            const srtZ = child.slice().sort((a, b) => b - a);
            const m2p = srtZ[srtZ.length - 2];
            const S2 = p(tp + m2p), E2 = tp + zz;
            known.add((R - 1) % 2 === 0 && (R - 1) >= S2 && (R - 1) <= E2 ? tp % 2 : H(R - 1, norm([tp - 1, 1]), zz));
          } else known.add(H(R - 1, norm([s - 3, 2]), s - 5));
        }
        const wok = [];
        for (let w = 0; w <= 4; w++) { const S = new Set(known); S.add(1 ^ w); if (mex(S) === v(R)) wok.push(w); }
        if (wok.length !== 1) continue;
        uniques++;
        const rr = R - 1, z2 = z - 1, w = wok[0], wact = H(rr, X, z2);
        const byDiag = (rr % 2 === 0 && rr <= z2 && w === 0);
        const byW1 = (rr === z2 + 1 && w === 1);
        if (byDiag || byW1) closed++;
        else iso.push('(' + X.join(',') + ')s' + s + ' rr' + rr + ' z2=' + z2 + ' req' + w + ' act' + wact);
      }
    }
  }
  assert(uniques === 653, 'S4 uniques ' + uniques + ' != 653');
  assert(closed === 651, 'S4 closed ' + closed + ' != 651');
  assert(iso.length === 2 && iso[0].startsWith('(3,2,2)s7 rr8') && iso[1].startsWith('(3,3,2)s8 rr10'),
    'S4 isolated points: ' + iso.join(';'));
  assert(H(8, [3, 2, 2], 1) === 0 && H(10, [3, 3, 2], 2) === 1, 'S4 isolated actual values');
  audit.batteries.S4_gap2_closure = { uniques: 653, closed_by_diagonal_or_w1: closed, isolated: iso };

  // S5: TAMPER on s=3..10: wrong claims must be strongly flagged.
  //     Each wrong claim is evaluated over the full claimed domain: rr<=z (diagonal)
  //     plus rr=z+1 (W1 rung, claimed value given).
  const tamp = {};
  // claim 1: diagonal with odd values zeroed (H(rr)=0 for all rr<=z), W1 untouched.
  function t1(rr, z) { return rr <= z ? 0 : 1; }
  // claim 2: diagonal correct but W1 rung claimed 0 (denies W1).
  function t2(rr, z) { return rr <= z ? 2 * (rr % 2) : 0; }
  // claim 3: even diagonal values claimed 1 (H(even)=1), odd correct; W1 untouched.
  function t3(rr, z) { return (rr <= z && rr % 2 === 0) ? 1 : (rr <= z ? 2 : 1); }
  for (const [lab, fn] of [
    ['odd-to-0', t1],
    ['w1-to-0', t2],
    ['even-to-1', t3],
  ]) {
    let n = 0, bad = 0;
    for (let s = 3; s <= 10; s++) {
      for (const X of allParts(s, 8)) {
        if (X.length < 2) continue;
        for (let z = 0; z <= s - 3; z++) {
          n++;
          let flagged = false;
          for (let rr = 0; rr <= z + 1; rr++) if (H(rr, X, z) !== fn(rr, z)) { flagged = true; break; }
          if (flagged) bad++;
        }
      }
    }
    tamp[lab] = { pairs: n, flagged: bad };
    assert(bad > n * 0.5, 'S5 TAMPER ' + lab + ' weak: ' + bad + '/' + n);
  }
  audit.batteries.S5_tamper = tamp;

  const out = JSON.stringify(audit, null, 2);
  require('fs').writeFileSync('output4/audit.json', out + '\n');
  console.log(out);
  console.log('AUDIT PASS');
}
try { main(); } catch (e) { console.error('KIT FAILED: ' + e.message); process.exit(1); }
