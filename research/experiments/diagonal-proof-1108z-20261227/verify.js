// DIAGONAL-PROOF kit (1108z-20261227): full inductive proof of the DIAGONAL LAW
// in its sharp MASTER form, plus the extended W rung, with machine-checked
// induction steps.
//
// MASTER THEOREM (hand-proved by induction on position; steps machine-checked):
//   For EVERY family X (any size, incl. single-token; empty trivial), with sum s,
//   for EVERY row rho >= 0 (including rows BEYOND the sum), and every position
//   pi with pi <= min(rho, s):
//       H(pi; X; rho) = 2*(pi % 2).
//   The law's true boundary is positional (pi <= s), NOT the row (rho <= s):
//   at row rho = s+1 the raw engine violates 2(pi%2) exactly at the diagonal
//   position pi = s+1 and NOWHERE below (verified s<=9; violation sets = {s+1}).
//
//   Proof (position induction, hand): base pi=0: no moves, H=0. Step pi>=1,
//   assume the claim at pi-1 for ALL families and ALL rows. Moves at (pi;X;rho):
//     A (token x>=2 -> x-1, row rho): child (pi-1; X_A; rho), sum(X_A)=s-1, and
//        pi-1 <= min(rho, s-1) (from pi <= min(rho, s)), so IH applies: value
//        2((pi-1)%2). All A-children share this single value.
//     B (token 1 -> remove, row rho+1): child (pi-1; X_B; rho+1), sum s-1,
//        pi-1 <= min(rho+1, s-1): IH applies: 2((pi-1)%2). (X=(1) -> empty child
//        at position 0: value 0 = 2(0%2), consistent; never queried at pi-1>=1
//        because then s=1 < pi is out of domain.)
//     C (rho>=1 -> rho-1, xor 1): child (pi-1; X; rho-1), pi-1 <= min(rho-1, s):
//        IH applies: value 1 XOR 2((pi-1)%2).
//   pi odd: options = {0 (A or B; X nonempty since s>=pi>=1), 1 (C; rho>=pi>=1)}
//           -> mex = 2. pi even (>=2): options = {2 (A or B), 3 (C)} -> mex = 0.
//   Well-founded: position strictly decreases; family/row universally
//   quantified in the IH. No constraint on rho ever needed beyond pi <= rho.
//
// W THEOREM (extended rung, hand-proved; steps machine-checked):
//   For EVERY multi family X (|X|>=2), sum s, and EVERY row rho with
//   0 <= rho <= s-1:  H(rho+1; X; rho) = 1.
//   Proof (induction on rho): options at (rho+1; X; rho):
//     A: (rho; X_A; rho): MASTER needs rho <= s-1: value 2(rho%2).
//     B: (rho; X_B; rho+1): MASTER needs rho <= s-1: value 2(rho%2)
//        (X_B single (a=s-1): MASTER for singles, rho <= a: same value).
//     C (rho>=1): (rho; X; rho-1) = W-position of row rho-1: 1 XOR 1 = 0.
//   rho even: options {0} -> mex 1; rho odd: {2,0} -> mex 1. Base rho=0:
//   options {0,0} -> mex 1. Domain sharp: at rho = s the A-child needs
//   rho=s <= s-1 (false) and indeed H(s+1;X;s)=1 fails for some families for
//   EVEN s (144 failing instances s<=12) and holds for all families for ODD s
//   at rho=s..s+2 (s<=11, empirical, NOT proved - recorded as observation).
//   This extends K3539's W1 (verified only to rho <= s-3) by two rows.
//
// COROLLARY (GAP-2 closure, now unconditional at the low region): every low
// point of the K3538 constraint profile (even rr <= z0-2 -> 0, rr = z0-2+1 -> 1)
// is supplied by a PROVED theorem; m=2 EDGE-BLOCK remains conditional only on
// {ZSTAR-2M(s-1), K3537 UPSILON-ROW} plus 2 recorded far points.
//
// Fail-closed; deterministic.
'use strict';
const { H, norm } = require('./engine.js');
const fs = require('fs');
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
function sum(X) { let t = 0; for (const x of X) t += x; return t; }
function mex(S) { let g = 0; while (S.has(g)) g++; return g; }
// IH lookup: MASTER-predicted value at (pi, X, rho), or null if outside the
// proved domain (a null during the step check would expose a hole).
function ihMaster(pi, X, rho) {
  if (pi === 0) return 0;
  if (pi <= Math.min(rho, sum(X))) return 2 * (pi % 2);
  return null;
}

function main() {
  const audit = { kit: 'diagonal-proof-1108z-20261227', batteries: {}, pass: true };

  // P1: MASTER direct verification (raw engine), s=2..12, len<=8, rows 0..s+3
  let pts = 0, bad = 0; const ex = [];
  for (let s = 2; s <= 12; s++) {
    for (const X of allParts(s, 8)) {
      for (let rho = 0; rho <= s + 3; rho++) {
        for (let pi = 0; pi <= Math.min(rho, s); pi++) {
          pts++;
          if (H(pi, X, rho) !== 2 * (pi % 2)) { bad++; if (ex.length < 5) ex.push('(' + X.join(',') + ')r' + rho + 'p' + pi + ':' + H(pi, X, rho)); }
        }
      }
    }
  }
  assert(pts > 20000, 'P1 pts ' + pts);
  assert(bad === 0, 'P1 MASTER violations ' + bad + ' ' + ex.join(';'));
  audit.batteries.P1_master_direct = { points: pts, bad };

  // P2: W extended (raw engine), multi families, rho = 0..s-1
  let wp = 0, wbad = 0; const wex = [];
  for (let s = 2; s <= 12; s++) {
    for (const X of allParts(s, 8)) {
      if (X.length < 2) continue;
      for (let rho = 0; rho <= s - 1; rho++) {
        wp++;
        if (H(rho + 1, X, rho) !== 1) { wbad++; if (wex.length < 5) wex.push('(' + X.join(',') + ')s' + s + 'r' + rho); }
      }
    }
  }
  assert(wbad === 0, 'P2 W-extended violations ' + wbad + ' ' + wex.join(';'));
  audit.batteries.P2_w_extended = { points: wp, bad: wbad };

  // P3: MASTER induction STEP as a rewrite (no engine values used).
  // For every claimed instance, the option values must be computable from the
  // IH alone and their mex must equal the claim. holes = IH lookups outside the
  // proved domain (must be zero, else the hand proof has a gap).
  let steps = 0, mism = 0, holes = 0; const sex = [];
  for (let s = 2; s <= 12; s++) {
    for (const X of allParts(s, 8)) {
      for (let rho = 0; rho <= s + 3; rho++) {
        for (let pi = 1; pi <= Math.min(rho, s); pi++) {
          steps++;
          const opts = new Set();
          let hole = false;
          // A-children
          for (let i = 0; i < X.length; i++) {
            if (X[i] >= 2) {
              const child = norm(X.slice(0, i).concat([X[i] - 1], X.slice(i + 1)));
              const v = ihMaster(pi - 1, child, rho);
              if (v === null) { hole = true; } else opts.add(v);
            }
          }
          // B-children
          for (let i = 0; i < X.length; i++) {
            if (X[i] === 1) {
              const child = norm(X.slice(0, i).concat(X.slice(i + 1)));
              const v = ihMaster(pi - 1, child, rho + 1);
              if (v === null) { hole = true; } else opts.add(v);
            }
          }
          // C-child
          if (rho >= 1) {
            const v = ihMaster(pi - 1, X, rho - 1);
            if (v === null) { hole = true; } else opts.add(1 ^ v);
          }
          if (hole) { holes++; if (sex.length < 5) sex.push('HOLE(' + X.join(',') + ')r' + rho + 'p' + pi); continue; }
          if (mex(opts) !== 2 * (pi % 2)) { mism++; if (sex.length < 5) sex.push('MISM(' + X.join(',') + ')r' + rho + 'p' + pi + ':' + mex(opts)); }
        }
      }
    }
  }
  assert(holes === 0, 'P3 step holes ' + holes + ' ' + sex.join(';'));
  assert(mism === 0, 'P3 step mismatches ' + mism + ' ' + sex.join(';'));
  audit.batteries.P3_master_step_rewrite = { steps, holes, mismatches: mism };

  // P4: W induction STEP as a rewrite (options from MASTER + W IH only)
  let wsteps = 0, wmism = 0, wholes = 0; const wesx = [];
  for (let s = 2; s <= 12; s++) {
    for (const X of allParts(s, 8)) {
      if (X.length < 2) continue;
      for (let rho = 0; rho <= s - 1; rho++) {
        wsteps++;
        const opts = new Set();
        let hole = false;
        for (let i = 0; i < X.length; i++) {
          if (X[i] >= 2) {
            const child = norm(X.slice(0, i).concat([X[i] - 1], X.slice(i + 1)));
            const v = ihMaster(rho, child, rho);
            if (v === null) { hole = true; } else opts.add(v);
          }
        }
        for (let i = 0; i < X.length; i++) {
          if (X[i] === 1) {
            const child = norm(X.slice(0, i).concat(X.slice(i + 1)));
            const v = ihMaster(rho, child, rho + 1);
            if (v === null) { hole = true; } else opts.add(v);
          }
        }
        if (rho >= 1) opts.add(1 ^ 1); // C-child: W-position of row rho-1 (IH)
        if (hole) { wholes++; continue; }
        if (mex(opts) !== 1) wmism++;
      }
    }
  }
  assert(wholes === 0 && wmism === 0, 'P4 W-step ' + wholes + '/' + wmism);
  audit.batteries.P4_w_step_rewrite = { steps: wsteps, holes: wholes, mismatches: wmism };

  // P5: sharpness. (a) At row s+1 the violation set (positions pi<=s+1 where the
  // engine differs from 2(pi%2)) is EXACTLY {s+1} for every violating family, and
  // at least one family violates per s (the boundary is genuine, not vacuous).
  let violBelow = 0, violFams = 0, violOnlyAtDiag = 0;
  for (let s = 2; s <= 9; s++) {
    let anyViol = false;
    for (const X of allParts(s, 7)) {
      const vs = [];
      for (let pi = 0; pi <= s + 1; pi++) if (H(pi, X, s + 1) !== 2 * (pi % 2)) vs.push(pi);
      if (vs.length) { anyViol = true; violFams++; if (vs.every(p => p === s + 1)) violOnlyAtDiag++; else violBelow += vs.filter(p => p < s + 1).length; }
    }
    assert(anyViol, 'P5 expected violations at row s+1 for s=' + s);
  }
  assert(violBelow === 0, 'P5 violations below the diagonal at row s+1: ' + violBelow);
  audit.batteries.P5_sharpness = { violating_families: violFams, only_at_diagonal: violOnlyAtDiag, below_diagonal: violBelow };
  let wFailAtS = { even: 0, odd: 0 };
  for (let s = 2; s <= 12; s++) {
    let f = 0;
    for (const X of allParts(s, 8)) { if (X.length < 2) continue; if (H(s + 1, X, s) !== 1) f++; }
    if (s % 2 === 0) assert(f > 0, 'P5b W at rho=s should fail for some family (even s=' + s + ')');
    wFailAtS[s % 2 === 0 ? 'even' : 'odd'] += f;
  }
  // Observed (empirical, NOT proved): W=1 holds beyond the proved domain rho<=s-1
  // for ODD s (0 failures at rho=s..s+2, s<=11) and fails for some families for
  // EVEN s. The proved domain stays at rho <= s-1.
  audit.batteries.P5b_w_domain_sharp = { failing_families_at_rho_equals_s: wFailAtS, note: 'even s: failures exist (sharp boundary); odd s: 0 failures (empirical extension, not proved)' };

  // P6: TAMPER — wrong claims over the full claimed domain must be flagged.
  const tamp = {};
  const claims = {
    'odd-to-0': (pi, rho, s) => pi <= Math.min(rho, s) ? 0 : 1,
    'even-to-1': (pi, rho, s) => (pi <= Math.min(rho, s) && pi % 2 === 0) ? 1 : (pi <= Math.min(rho, s) ? 2 : 1),
    'row-capped': (pi, rho, s) => rho <= s ? 2 * (pi % 2) : 0, // denies the beyond-sum rows (claims 0 there)
  };
  for (const [lab, fn] of Object.entries(claims)) {
    let n = 0, bad2 = 0, beyond = 0, beyondBad = 0;
    for (let s = 2; s <= 10; s++) {
      for (const X of allParts(s, 8)) {
        for (let rho = 0; rho <= s + 3; rho++) {
          n++;
          if (rho > s) beyond++;
          let fl = false;
          for (let pi = 0; pi <= Math.min(rho, s); pi++) {
            if (H(pi, X, rho) !== fn(pi, rho, s)) { fl = true; break; }
          }
          if (fl) { bad2++; if (rho > s) beyondBad++; }
        }
      }
    }
    tamp[lab] = { pairs: n, flagged: bad2, beyond_sum_pairs: beyond, beyond_flagged: beyondBad };
    if (lab === 'row-capped') {
      assert(beyondBad === beyond && beyond > 0, 'P6 TAMPER row-capped must flag every beyond-sum pair: ' + beyondBad + '/' + beyond);
    } else {
      assert(bad2 > n * 0.4, 'P6 TAMPER ' + lab + ' weak ' + bad2 + '/' + n);
    }
  }
  audit.batteries.P6_tamper = tamp;

  const out = JSON.stringify(audit, null, 2);
  fs.writeFileSync('output5/audit.json', out + '\n');
  console.log(out);
  console.log('AUDIT PASS');
}
try { main(); } catch (e) { console.error('KIT FAILED: ' + e.message); process.exit(1); }
