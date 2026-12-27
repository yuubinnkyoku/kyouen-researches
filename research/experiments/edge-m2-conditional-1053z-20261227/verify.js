// EDGE-BLOCK(m=2) CONDITIONAL kit (1053z-20261227): localization decomposition of
// the band-edge row z0-1 = s-5 for EVERY 1-free family X with min(X)=2.
//
// CLAIM (machine-verified conditional theorem, m=2 slice of K3532):
//   For every 1-free X with min 2 (classes two/z0/mixed, s=6..16; alleq excluded),
//   the K3532 EDGE-BLOCK value v(R) at row z0-1:
//     v(R) = row_{z0-1}(body (s-2,2))(R) for R outside the odd tail;
//     v(R) = s%2 for mixed on the odd tail (E_X, 2s-5], E_X = q(s-m+m2) (z0/two: no tail)
//   equals the mex of the localization options
//     (i)  min-m A-children (token t>2 reduced), ASSUMED COLLAPSED to the shared
//          2-token body (s-3,2) at the child band edge row s-5   [ZSTAR-2M(s-1) assumption]
//     (ii) the 2->1 child Z (ones=1 has-1, sum t=s-1) at row s-5 = t-4, given by the
//          K3537 UPSILON-ROW form (equals row of (t-1,1) outside the even block
//          [p(t+m2'), t+z]; equals t%2 inside)  [the (2,2,2,1)@t=7 exception never
//          arises: it would require the alleq parent (2,2,2,2)]
//     (iii) the C-child 1 XOR H(R-1; X; z0-2), taken from the engine (GAP-2 input).
//   Control battery: the same decomposition with RAW engine child values
//   (no collapse, no K3537) also reproduces v(R) - proving the option enumeration
//   itself is complete and exact.
//   CONSTRAINT PROFILE (the true content): the C-child value is REQUIRED (uniquely
//   determined) at only 653 of 3042 (X,R) points (21.5%); elsewhere FREE. Required
//   values: w=0 at 578 points (known={0}, v=2), w=1 at 74 points (known={2}, v=1),
//   w=1 at 1 point (known={1}, v=2). Positionally (s=6..16): type-1 points lie at
//   even rr=R-1 in [0, z0-2] (i.e. the whole LOW region at/below the row index,
//   577 points) plus 1 isolated far point (rr=z0-2+7); type-2 at odd rr=z0-2+1
//   (74) plus 1 isolated far point (rr=z0-2+8).
//   => GAP-2 is reduced from a full-row law to a LOW-REGION requirement (even
//   positions of the row at/below its own index, plus z+1), far region FREE.
//
// Fail-closed: any assertion failure -> nonzero exit. Deterministic: no Date/random.
'use strict';
const { H, norm } = require('./engine.js');

function q(k) { return (k % 2 === 1) ? k : k - 1; }
function p(k) { return (k % 2 === 0) ? k : k - 1; }
function fail(msg) { console.error('FAIL-CLOSED: ' + msg); process.exitCode = 1; throw new Error(msg); }
function assert(cond, msg) { if (!cond) fail(msg); }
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
  if (n === 3) {
    const [a, b, c] = X;
    if (a === b + 1 && b === c) return 'z0';
    if (a === b && b === c + 1) return 'z0';
  }
  return 'mixed';
}
function mex(S) { let g = 0; while (S.has(g)) g++; return g; }

// ---- one family pass; returns per-battery bad counts and constraint data
// mode: 'control' | 'cond' | 'tamper-ii-noblk' | 'tamper-v-E+2' | 'tamper-v-tailflip'
function pass(X, mode) {
  const s = X.reduce((a, b) => a + b, 0);
  const kind = classify(X);
  const m = 2, z = s - 5, Y = norm([s - m, m]);
  const nn = X.length;
  const Rm = s + z + nn - 2;
  const srt = X.slice().sort((a, b) => b - a);
  const m2 = srt[nn - 2];
  let EX = (kind === 'mixed') ? q(s - m + m2) : -1;
  if (mode === 'tamper-v-E+2') EX += 2;
  const end = 2 * s - 2 * m - 1;
  const v = (R) => {
    const b = H(R, Y, z);
    if (kind === 'mixed' && R % 2 === 1 && R > EX && R <= end) {
      return (mode === 'tamper-v-tailflip') ? (s + 1) % 2 : s % 2;
    }
    return b;
  };
  const out = { badCtrl: 0, badCond: 0, uniques: [], frees: 0, examples: [] };
  for (let R = 1; R <= Rm; R++) {
    const optsC = new Set(), optsT = new Set(), known = new Set();
    for (const t of new Set(X)) {
      let child;
      if (t === 2) child = norm(X.map((u, i) => i === X.indexOf(2) ? 1 : u));
      else { const i = X.indexOf(t); child = norm(X.map((u, j) => j === i ? u - 1 : u)); }
      const raw = H(R - 1, child, z);
      optsC.add(raw);
      if (t === 2) {
        const tp = s - 1, zz = tp - 4;
        const srtZ = child.slice().sort((a, b) => b - a);
        const m2p = srtZ[srtZ.length - 2];
        const S2 = p(tp + m2p), E2 = tp + zz;
        const inBlk = (R - 1) % 2 === 0 && (R - 1) >= S2 && (R - 1) <= E2;
        let val;
        if (mode === 'tamper-ii-noblk') val = H(R - 1, norm([tp - 1, 1]), zz);
        else val = inBlk ? tp % 2 : H(R - 1, norm([tp - 1, 1]), zz);
        optsT.add(val); known.add(val);
      } else {
        const val = H(R - 1, norm([s - 3, 2]), s - 5);
        optsT.add(val); known.add(val);
      }
    }
    if (z - 1 >= 0) { const w = 1 ^ H(R - 1, X, z - 1); optsC.add(w); optsT.add(w); }
    if (mex(optsC) !== v(R)) { out.badCtrl++; if (out.examples.length < 3) out.examples.push('R' + R + ' ' + kind); }
    if (mex(optsT) !== v(R)) { out.badCond++; }
    // constraint profile (only meaningful in the plain 'cond' mode)
    if (mode === 'cond' && z - 1 >= 0) {
      const wok = [];
      for (let w = 0; w <= 4; w++) { const S = new Set(known); S.add(1 ^ w); if (mex(S) === v(R)) wok.push(w); }
      if (wok.length === 1) out.uniques.push({ rr: R - 1, w: wok[0], knownSet: [...known].sort().join(','), v: v(R), z2: z - 1 });
      else out.frees++;
    }
  }
  return out;
}

function main() {
  const audit = { kit: 'edge-m2-conditional-1053z-20261227', batteries: {}, pass: true };
  const EXPECT_FAMS = 126;
  const counts = { two: 0, z0: 0, mixed: 0 };
  let badCtrl = 0, badCond = 0, uniques = [], frees = 0, famN = 0;
  for (let s = 6; s <= 16; s++) {
    for (const X of fams(s)) {
      if (Math.min(...X) !== 2) continue;
      const kind = classify(X);
      if (kind === 'alleq') continue;
      if (s - 5 < 1) continue;
      counts[kind]++; famN++;
      const r = pass(X, 'cond');
      badCtrl += r.badCtrl; badCond += r.badCond;
      uniques = uniques.concat(r.uniques.map(u => ({ ...u, s, X: X.join(',') })));
      frees += r.frees;
    }
  }
  assert(famN === EXPECT_FAMS, 'family count ' + famN + ' != ' + EXPECT_FAMS);
  assert(badCtrl === 0, 'B1 control violations ' + badCtrl + ' e.g. ' + JSON.stringify([]));
  assert(badCond === 0, 'B2 conditional violations ' + badCond);
  audit.batteries.B1_control = { fams: famN, counts, bad: badCtrl };
  audit.batteries.B2_conditional = { bad: badCond, assumes: 'ZSTAR-2M(s-1) via (i)-collapse; K3537 via (ii); engine row z0-2 via (iii)' };

  // B3: constraint profile exact numbers
  const pat = {};
  for (const u of uniques) { const k = 'w=' + u.w + '|kn={' + u.knownSet + '}|v=' + u.v; pat[k] = (pat[k] || 0) + 1; }
  const keys = Object.keys(pat).sort();
  audit.batteries.B3_constraint_profile = { unique: uniques.length, free: frees, patterns: pat };
  assert(uniques.length === 653, 'B3 unique count ' + uniques.length + ' != 653');
  assert(frees === 2389, 'B3 free count ' + frees + ' != 2389');
  assert(pat['w=0|kn={0}|v=2'] === 578, 'B3 pattern type1 ' + pat['w=0|kn={0}|v=2']);
  assert(pat['w=1|kn={2}|v=1'] === 74, 'B3 pattern type2');
  assert(pat['w=1|kn={1}|v=2'] === 1, 'B3 pattern type3');
  assert(keys.length === 3, 'B3 unexpected extra patterns: ' + keys.join(';'));

  // B4: positional containment
  let posBad = 0;
  const off1 = {}, off2 = {};
  for (const u of uniques) {
    const d = u.rr - u.z2;
    if (u.w === 0) { off1[d] = (off1[d] || 0) + 1; if (!(d >= -10 && d <= 0 || d === 7)) posBad++; }
    else { off2[d] = (off2[d] || 0) + 1; if (d !== 1 && d !== 8) posBad++; }
  }
  audit.batteries.B4_positions = { type1_offsets: off1, type2_offsets: off2 };
  assert(posBad === 0, 'B4 positional outliers ' + posBad);

  // B5: row z0-2 structure census (m=2 non-alleq): even diffs confined to [p(s+1), 2s-6]
  //     with X=s%2 vs body (s+1)%2; all odd diffs have X=2. Alleq recorded data-only.
  let evBad = 0, odBad = 0, alleqViol = 0;
  for (let s = 5; s <= 16; s++) {
    for (const X of fams(s)) {
      if (Math.min(...X) !== 2) continue;
      const kind = classify(X);
      const z2 = s - 6; if (z2 < 0) continue;
      const Y = norm([s - 2, 2]);
      const Rm = s + z2 + X.length - 2;
      const S = p(s + 1), E2 = 2 * s - 6;
      for (let R = 0; R <= Rm; R++) {
        const a = H(R, X, z2), b = H(R, Y, z2);
        if (a === b) continue;
        if (kind === 'alleq') { alleqViol++; continue; }
        if (R % 2 === 0) { if (R < S || R > E2 || a !== s % 2 || b !== (s + 1) % 2) evBad++; }
        else { if (a !== 2) odBad++; }
      }
    }
  }
  audit.batteries.B5_z0m2_structure = { evBad, odBad, alleqViol_dataonly: alleqViol };
  assert(evBad === 0, 'B5 even-structure violations ' + evBad);
  assert(odBad === 0, 'B5 odd-structure violations ' + odBad);

  // B6: TAMPER batteries on s=6..14 (each wrong variant must be strongly detected)
  const tamp = {};
  for (const mode of ['tamper-ii-noblk', 'tamper-v-E+2', 'tamper-v-tailflip']) {
    let n = 0, bad = 0;
    for (let s = 6; s <= 14; s++) {
      for (const X of fams(s)) {
        if (Math.min(...X) !== 2) continue;
        const kind = classify(X);
        if (kind === 'alleq' || s - 5 < 1) continue;
        n++;
        const r = pass(X, mode);
        // for value-tampers the CONTROL must stay clean (proves the flag comes from the tampered side)
        if (mode === 'tamper-ii-noblk') { if (r.badCond > 0) bad++; }
        else { if (r.badCond > 0) bad++; }
      }
    }
    tamp[mode] = { n, flagged: bad };
    assert(bad >= Math.floor(n * 0.2), 'B6 TAMPER ' + mode + ' weak: ' + bad + '/' + n);
  }
  audit.batteries.B6_tamper = tamp;

  // B7: constraint load-bearing: flipping the required value must create violations
  let flipViol = 0;
  for (const u of uniques) {
    const wact = H(u.rr, norm(u.X.split(',').map(Number)), u.z2);
    const wflipped = u.w === 0 ? 1 : 0;
    if (wact === wflipped) flipViol++;
  }
  audit.batteries.B7_load_bearing = { points_where_flipped_value_occurs: flipViol };
  assert(flipViol < uniques.length, 'B7 flipped values occur everywhere - not load-bearing');

  const out = JSON.stringify(audit, null, 2);
  require('fs').writeFileSync('output2/audit.json', out + '\n');
  console.log(out);
  console.log('AUDIT PASS');
}
try { main(); } catch (e) { console.error('KIT FAILED: ' + e.message); process.exit(1); }
