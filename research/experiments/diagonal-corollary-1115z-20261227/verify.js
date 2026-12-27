// DIAGONAL COROLLARY kit (1115z-20261227): K3539 DIAGONAL LAW + W1 RUNG are
// immediate corollaries of K3519 (proved):
//   - rows z<=s-1: K3519 Theorem U (P1) H(t;X;z)=2(t%2) for t<=z  => DIAGONAL z<=s-1
//     and (P2) H(z+1;X;z)=1                                     => W1 (z<=s-1, stronger than K3539's z<=s-3)
//   - row z=s: K3519 corollary PM-NEAR-UNIVERSAL (via K3511 Theorem N + L1-UNIVERSAL):
//     H(t;X;s)=PM(s,t) on [0,M], M=q(s+1)>=s, and PM(s,t)=2(t%2) for t<=s
//     => DIAGONAL z=s.
// Consequences:
//   - K3539 status conjectured -> proved (the hand route in K3539 is superseded).
//   - K3538 GAP-2 (iii) input is fully discharged by PROVED laws except 2 recorded
//     isolated points; m=2 EDGE-BLOCK dependency list shrinks to
//     {ZSTAR-2M(s-1), K3537 UPSILON-ROW, 2 recorded points}.
//   - NEW boundary observation (C4): H(s+1;X;s) = 2 (s even) / 1 (s odd) for every X
//     (W1 does NOT extend to z=s for even s; for odd s it does, via the PM tail).
//
// Batteries:
//   C0  engine sanity: H vs Hraw (spot)
//   C1  U-PATTERN complete s=3..14 (all multisets |X|>=2, all z<=s-1): DIAGONAL z<=s-1 + W1
//   C2  PM-ROW complete s=3..14: row z=s equals PM(s,.) on [0,M] (DIAGONAL z=s)
//   C3  identity: M=q(s+1)>=s and PM(s,t)=2(t%2) for t<=s (s=2..40)
//   C4  W1 boundary at z=s: H(s+1;X;s) = 2/1 by s parity (complete s=3..14)
//   C5  GAP-2 DISCHARGE: independent recomputation of the K3538 constraint profile
//       (126 m=2 non-alleq 1-free families, s=6..16): 653 uniques / 2389 free /
//       patterns {578,74,1}; 651 points supplied by U/W1, exactly 2 isolated
//       recorded points ((3,2,2)@s7 rr8 w0, (3,3,2)@s8 rr10 w1) with engine-verified values
//   C6  TAMPER: T1 U-odd 2->0, T2 W1 1->0, T3 U-overreach to z=s/z=s+1, T4 GAP-2
//       isolated swap, T5 PM M -> M+2 (all must flag)
//   C7  load-bearing: flipped w at the 653 points (0<->1) vs engine (K3538 B7 style)
//
// Fail-closed: any assertion failure -> nonzero exit. Deterministic: no Date/random.
'use strict';
const { H, Hraw, norm } = require('./engine.js');

function q(k) { return (k % 2 === 1) ? k : k - 1; }
function PM(s, R) { const M = q(s + 1); if (R <= M) return 2 * (R % 2); return s % 2; }
function fail(msg) { console.error('FAIL-CLOSED: ' + msg); process.exitCode = 1; throw new Error(msg); }
function assert(cond, msg) { if (!cond) fail(msg); }
function mex(S) { let g = 0; while (S.has(g)) g++; return g; }

// all multisets with tokens>=1, |X|>=2, sum s (no length cap)
function famsAll(s) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push(cur.slice()); return; }
    for (let t = Math.min(max, rem); t >= 1; t--) rec(rem - t, t, cur.concat([t]));
  })(s, s, []);
  return out;
}
// 1-free multisets (tokens>=2), min=2, sum s
function fams1free(s) {
  const out = [];
  (function rec(rem, max, cur) {
    if (rem === 0) { if (cur.length >= 2) out.push(cur.slice()); return; }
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
    if ((a === b + 1 && b === c) || (a === b && b === c + 1)) return 'z0';
  }
  return 'mixed';
}

// ---- C1: U-pattern (DIAGONAL z<=s-1 + W1). tamper: 'none' | 'odd0' | 'w10'
function c1(smax, tamper) {
  let pts = 0, bad = 0;
  for (let s = 3; s <= smax; s++) {
    for (const X of famsAll(s)) {
      for (let z = 0; z <= s - 1; z++) {
        for (let t = 0; t <= z; t++) {
          pts++;
          const exp = (t % 2 === 1) ? ((tamper === 'odd0') ? 0 : 2) : 0;
          if (H(t, X, z) !== exp) bad++;
        }
        pts++;
        const expW = (tamper === 'w10') ? 0 : 1;
        if (H(z + 1, X, z) !== expW) bad++;
      }
    }
  }
  return { pts, bad };
}

// ---- C2: PM row z=s on [0,M]. tamper: 'none' | 'M+2'
function c2(smax, tamper) {
  let pts = 0, bad = 0;
  for (let s = 3; s <= smax; s++) {
    const M0 = q(s + 1);
    const M = (tamper === 'M+2') ? M0 + 2 : M0;
    for (const X of famsAll(s)) {
      for (let t = 0; t <= M; t++) {
        pts++;
        const exp = (tamper === 'M+2')
          ? (t <= M ? 2 * (t % 2) : s % 2)   // claim: window extends to M0+2
          : PM(s, t);
        if (H(t, X, s) !== exp) bad++;
      }
    }
  }
  return { pts, bad };
}

// ---- C4: boundary H(s+1;X;s)
function c4(smax) {
  let pts = 0, bad = 0; const breaks = [];
  for (let s = 3; s <= smax; s++) {
    const exp = (s % 2 === 0) ? 2 : 1;
    for (const X of famsAll(s)) {
      pts++;
      const a = H(s + 1, X, s);
      if (a !== exp) { bad++; if (breaks.length < 5) breaks.push(s + ':' + X.join(',')); }
    }
  }
  return { pts, bad, breaks };
}

// ---- C5: GAP-2 discharge (independent recomputation of the K3538 profile)
function c5() {
  const uniques = []; let frees = 0, famN = 0;
  const counts = { two: 0, z0: 0, mixed: 0 };
  for (let s = 6; s <= 16; s++) {
    for (const X of fams1free(s)) {
      if (Math.min(...X) !== 2) continue;
      const kind = classify(X);
      if (kind === 'alleq') continue;
      counts[kind]++; famN++;
      const z = s - 5, z2 = z - 1, m = 2;
      const nn = X.length;
      const Rm = s + z + nn - 2;
      const srt = X.slice().sort((a, b) => b - a);
      const m2 = srt[nn - 2];
      const EX = (kind === 'mixed') ? q(s - m + m2) : -1;
      const end = 2 * s - 2 * m - 1;
      const Y = norm([s - m, m]);
      const v = (R) => {
        const b = H(R, Y, z);
        if (kind === 'mixed' && R % 2 === 1 && R > EX && R <= end) return s % 2;
        return b;
      };
      for (let R = 1; R <= Rm; R++) {
        const known = new Set();
        for (const t of new Set(X)) {
          let child;
          if (t === 2) child = norm(X.map((u, i) => i === X.indexOf(2) ? 1 : u));
          else { const i = X.indexOf(t); child = norm(X.map((u, j) => j === i ? u - 1 : u)); }
          let val;
          if (t === 2) {
            const tp = s - 1, zz = tp - 4;
            const srtZ = child.slice().sort((a, b) => b - a);
            const m2p = srtZ[srtZ.length - 2];
            const S2 = (tp + m2p) % 2 === 0 ? tp + m2p : tp + m2p - 1;
            const E2 = tp + zz;
            const inBlk = (R - 1) % 2 === 0 && (R - 1) >= S2 && (R - 1) <= E2;
            val = inBlk ? tp % 2 : H(R - 1, norm([tp - 1, 1]), zz);
          } else {
            val = H(R - 1, norm([s - 3, 2]), s - 5);
          }
          known.add(val);
        }
        if (z2 >= 0) {
          const wok = [];
          for (let w = 0; w <= 4; w++) { const S = new Set(known); S.add(1 ^ w); if (mex(S) === v(R)) wok.push(w); }
          if (wok.length === 1) uniques.push({ s, X: X.join(','), kind, rr: R - 1, w: wok[0], knownSet: [...known].sort().join(','), v: v(R), z2 });
          else frees++;
        }
      }
    }
  }
  return { famN, counts, uniques, frees };
}

function main() {
  const audit = { kit: 'diagonal-corollary-1115z-20261227', batteries: {}, pass: true };

  // C0 engine sanity
  let c0bad = 0, c0n = 0;
  for (let s = 3; s <= 8; s++) {
    for (const X of famsAll(s)) {
      for (let z = 0; z <= s + 1; z++) {
        for (let t = 0; t <= s + z; t += 3) { c0n++; if (H(t, X, z) !== Hraw(t, X, z)) c0bad++; }
      }
    }
  }
  assert(c0bad === 0, 'C0 H vs Hraw ' + c0bad);
  audit.batteries.C0_engine_sanity = { pts: c0n, bad: c0bad };

  // C1 U-pattern complete
  const c1r = c1(14, 'none');
  assert(c1r.bad === 0, 'C1 U-pattern violations ' + c1r.bad);
  audit.batteries.C1_upattern_complete_s3_14 = { pts: c1r.pts, bad: c1r.bad, note: 'DIAGONAL z<=s-1 + W1 z<=s-1, all multisets' };

  // C2 PM row complete
  const c2r = c2(14, 'none');
  assert(c2r.bad === 0, 'C2 PM-row violations ' + c2r.bad);
  audit.batteries.C2_pmrow_complete_s3_14 = { pts: c2r.pts, bad: c2r.bad, note: 'row z=s = PM on [0,M=q(s+1)], covers DIAGONAL z=s' };

  // C3 identity
  let c3bad = 0;
  for (let s = 2; s <= 40; s++) {
    const M = q(s + 1);
    if (M < s) c3bad++;
    for (let t = 0; t <= s; t++) if (PM(s, t) !== 2 * (t % 2)) c3bad++;
  }
  assert(c3bad === 0, 'C3 identity ' + c3bad);
  audit.batteries.C3_identity = { bad: c3bad, note: 'M>=s and PM(s,t)=2(t%2) for t<=s, s=2..40' };

  // C4 boundary
  const c4r = c4(14);
  assert(c4r.bad === 0, 'C4 boundary violations ' + c4r.bad + ' ' + JSON.stringify(c4r.breaks));
  audit.batteries.C4_w1_boundary_z_equals_s = { pts: c4r.pts, bad: c4r.bad, note: 'H(s+1;X;s)=2 (s even) / 1 (s odd): W1 fails at z=s iff s even' };

  // C5 GAP-2 discharge
  const c5r = c5();
  assert(c5r.famN === 126, 'C5 family count ' + c5r.famN);
  assert(c5r.uniques.length === 653, 'C5 unique count ' + c5r.uniques.length);
  assert(c5r.frees === 2389, 'C5 free count ' + c5r.frees);
  const pat = {};
  for (const u of c5r.uniques) { const k = 'w=' + u.w + '|kn={' + u.knownSet + '}|v=' + u.v; pat[k] = (pat[k] || 0) + 1; }
  assert(Object.keys(pat).length === 3, 'C5 patterns ' + JSON.stringify(pat));
  assert(pat['w=0|kn={0}|v=2'] === 578, 'C5 type1 ' + pat['w=0|kn={0}|v=2']);
  assert(pat['w=1|kn={2}|v=1'] === 74, 'C5 type2 ' + pat['w=1|kn={2}|v=1']);
  assert(pat['w=1|kn={1}|v=2'] === 1, 'C5 type3 ' + pat['w=1|kn={1}|v=2']);
  // closure: U/W1 supply vs isolated
  let closedUW = 0; const isolated = [];
  for (const u of c5r.uniques) {
    const d = u.rr - u.z2;
    if (u.rr % 2 === 0 && u.rr <= u.z2 && u.w === 0) { closedUW++; continue; } // DIAGONAL/U even below diag
    if (u.rr === u.z2 + 1 && u.rr % 2 === 1 && u.w === 1) { closedUW++; continue; } // W1
    isolated.push(u);
  }
  assert(closedUW === 651, 'C5 closed-by-U/W1 ' + closedUW);
  assert(isolated.length === 2, 'C5 isolated ' + isolated.length);
  const iso = isolated.map(u => u.s + ':' + u.X + ':rr' + u.rr + ':w' + u.w).sort();
  assert(iso[0] === '7:3,2,2:rr8:w0', 'C5 isolated1 ' + iso[0]);
  assert(iso[1] === '8:3,3,2:rr10:w1', 'C5 isolated2 ' + iso[1]);
  // engine-verify the isolated points' actual values equal required w
  for (const u of isolated) {
    const act = H(u.rr, norm(u.X.split(',').map(Number)), u.z2);
    assert(act === u.w, 'C5 isolated actual ' + u.X + ' rr' + u.rr + ' act ' + act + ' req ' + u.w);
  }
  audit.batteries.C5_gap2_discharge = {
    fams: c5r.famN, counts: c5r.counts, unique: c5r.uniques.length, free: c5r.frees,
    patterns: pat, closedByUW1: closedUW, isolated: iso,
    note: '653 required C-child points: 651 supplied by proved U/W1, 2 isolated with engine-verified values'
  };

  // C6 TAMPER
  const t1 = c1(9, 'odd0');   assert(t1.bad > 100, 'C6 T1 weak ' + t1.bad);
  const t2 = c1(9, 'w10');    assert(t2.bad > 50, 'C6 T2 weak ' + t2.bad);
  // T3: overreach U-pattern to z=s (H(s+1;X;s)=1 claim) and to row z=s+1
  let t3bad = 0, t3n = 0;
  for (let s = 3; s <= 10; s++) {
    for (const X of famsAll(s)) {
      t3n++; if (H(s + 1, X, s) !== 1) t3bad++;                    // claim W1 at z=s (false for even s)
      for (let t = 0; t <= s + 1; t++) { if (H(t, X, s + 1) !== 2 * (t % 2)) t3bad++; } // claim diagonal at row s+1
    }
  }
  assert(t3bad > 100, 'C6 T3 weak ' + t3bad);
  // T4: GAP-2 isolated swap
  const c5t = c5();
  let t4bad = 0;
  for (const u of c5t.uniques) {
    const d = u.rr - u.z2;
    if (!((u.rr % 2 === 0 && u.rr <= u.z2 && u.w === 0) || (u.rr === u.z2 + 1 && u.w === 1))) {
      const act = H(u.rr, norm(u.X.split(',').map(Number)), u.z2);
      if (act === (u.w === 0 ? 1 : 0)) t4bad++; // swapped value equals actual -> swap undetectable at this point
    }
  }
  assert(t4bad === 0, 'C6 T4 swapped isolated values would go undetected at ' + t4bad + ' points');
  // T5: PM window overreach M -> M+2
  const t5 = c2(11, 'M+2');
  assert(t5.bad > 0, 'C6 T5 weak ' + t5.bad);
  audit.batteries.C6_tamper = {
    T1_upattern_odd_to_0: { bad: t1.bad },
    T2_w1_to_0: { bad: t2.bad },
    T3_domain_overreach: { pts: t3n, bad: t3bad },
    T4_gap2_isolated_swap_undetected: t4bad,
    T5_pm_window_M_plus_2: { bad: t5.bad }
  };

  // C7 load-bearing: flipped w vs engine at all 653 points
  let c7flip = 0;
  for (const u of c5r.uniques) {
    const act = H(u.rr, norm(u.X.split(',').map(Number)), u.z2);
    if (act === (u.w === 0 ? 1 : 0)) c7flip++;
  }
  assert(c7flip === 0, 'C7 flipped value occurs at ' + c7flip + ' points (expected 0: required values are load-bearing)');
  audit.batteries.C7_load_bearing = { flippedOccurs: c7flip };

  audit.pass = true;
  const out = JSON.stringify(audit, null, 2);
  require('fs').writeFileSync('output/audit.json', out + '\n');
  console.log(out);
  console.log('AUDIT PASS');
}
try { main(); } catch (e) { console.error('KIT FAILED: ' + e.message); process.exit(1); }
