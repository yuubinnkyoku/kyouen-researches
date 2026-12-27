// BEYOND-SUM QUADRANT verify.js (1215z fast lane, kappa=1 residual game H(R;X;z)).
// Theorem under test (unified position induction, regions relative to sigma=sum(X)):
//   (a) pi <= min(rho, sigma):            H = 2(pi%2)                 [MASTER, K3540 proved]
//   (b) pi = rho+1 <= sigma:              H = 1                       [W, K3540 proved (|X|>=2); here extended to single tokens]
//   (c) pi >= sigma+1 and rho >= sigma+1: H = 1 (sigma odd) / 0 (sigma even)   [FAR-FIELD, new]
//   (d) pi = sigma+1, rho = sigma:        H = 1 (sigma odd) / 2 (sigma even)   [LAYER-1 col head, new]
//   (e) pi >= sigma+2, rho = sigma:       H != 0 (sigma odd) / H != 1 (sigma even)  [weak column, new]
// Batteries: X0 cross, B1 MASTER anchor, B2 W anchor (all families incl single),
// B3 FF direct, B4 (d) direct, B5 weak column + value distribution,
// B6 STEP-REWRITE (options from IH claims ONLY; hole = lookup outside (a)-(e); fail-closed),
// B7 TAMPER 8 variants (each must be detected).
// Deterministic: sorted-key JSON audit, no time/random. Run twice, compare byte-identical.
'use strict';
const { H, Hraw, norm } = require('./engine.js');

function fams(s) {
  const out = [];
  function rec(rem, maxv, cur) {
    if (rem === 0) { out.push(cur.slice()); return; }
    const hi = Math.min(rem, maxv);
    for (let v = hi; v >= 1; v--) { cur.push(v); rec(rem - v, v, cur); cur.pop(); }
  }
  rec(s, s, []);
  return out;
}
function sum(X) { let t = 0; for (const x of X) t += x; return t; }
function mexArr(arr) {
  const s = new Set(arr);
  let g = 0; while (s.has(g)) g++;
  return g;
}
// claim classification at position pi for family Y (sum sg) at row rho.
// Returns {val} | {weak:true} | {hole:true}.
function claim(pi, Y, rho) {
  const sg = sum(Y);
  if (Y.length === 0) return { val: 0 }; // empty-fiber lemma (proved: options subset {1 XOR 0} -> mex 0; B0 battery)
  if (pi <= Math.min(rho, sg)) return { val: 2 * (pi % 2) };            // (a)
  if (pi === rho + 1 && pi <= sg) return { val: 1 };                    // (b)
  if (pi >= sg + 1 && rho >= sg + 1) return { val: sg % 2 === 1 ? 1 : 0 }; // (c)
  if (pi === sg + 1 && rho === sg) return { val: sg % 2 === 1 ? 1 : 2 };  // (d)
  if (pi >= sg + 2 && rho === sg) return { weak: true };                // (e)
  return { hole: true };                                                // below-row: open
}
// engine option values at (pi; X; rho) — for membership checks and TAMPER only
function engineOptions(pi, X, rho) {
  const opts = new Set();
  const seen = new Set();
  for (let i = 0; i < X.length; i++) {
    const x = X[i];
    if (seen.has(x)) continue;
    seen.add(x);
    if (x >= 2) opts.add(H(pi - 1, norm(X.slice(0, i).concat([x - 1], X.slice(i + 1))), rho));
    else opts.add(H(pi - 1, norm(X.slice(0, i).concat(X.slice(i + 1))), rho + 1));
  }
  if (rho >= 1) opts.add(1 ^ H(pi - 1, X, rho - 1));
  return opts;
}

const audit = { battery: {}, tamper: {}, data: {}, FAIL: [] };
function fail(msg) { audit.FAIL.push(msg); }

// B0: empty-fiber lemma (direct): H(R; (); z) = 0 = Hraw(R; (); z)
{
  let pts = 0, bad = 0;
  for (let R = 0; R <= 8; R++) for (let z = 0; z <= 8; z++) {
    pts++;
    if (H(R, [], z) !== 0 || Hraw(R, [], z) !== 0) { bad++; fail('B0 R=' + R + ' z=' + z); }
  }
  audit.battery.B0 = { pts, bad };
}
// X0: H vs Hraw cross
{
  let pts = 0, bad = 0;
  for (let s = 1; s <= 9; s++) for (const X of fams(s)) {
    for (let k = 0; k <= 5; k++) for (let c = 0; c <= 5; c++) {
      pts++;
      if (H(s + k, X, s + c) !== Hraw(s + k, X, s + c)) { bad++; if (bad <= 5) fail('X0 ' + X.join(',') + ' ' + (s + k) + '/' + (s + c)); }
    }
  }
  audit.battery.X0 = { pts, bad };
}
// B1: MASTER anchor (region a)
{
  let pts = 0, bad = 0;
  for (let s = 1; s <= 9; s++) for (const X of fams(s)) {
    for (let rho = 0; rho <= s + 2; rho++) for (let pi = 0; pi <= Math.min(rho, s); pi++) {
      pts++;
      const v = H(pi, X, rho);
      if (v !== 2 * (pi % 2)) { bad++; if (bad <= 5) fail('B1 ' + X.join(',') + ' pi=' + pi + ' rho=' + rho + ' v=' + v); }
    }
  }
  audit.battery.B1 = { pts, bad };
}
// B2: W anchor (region b), ALL nonempty families incl single tokens
{
  let pts = 0, bad = 0;
  for (let s = 1; s <= 12; s++) for (const X of fams(s)) {
    for (let rho = 0; rho <= s - 1; rho++) {
      pts++;
      const v = H(rho + 1, X, rho);
      if (v !== 1) { bad++; if (bad <= 5) fail('B2 ' + X.join(',') + ' rho=' + rho + ' v=' + v); }
    }
  }
  audit.battery.B2 = { pts, bad };
}
// B3: FAR-FIELD direct (region c)
{
  let pts = 0, bad = 0;
  for (let s = 1; s <= 12; s++) for (const X of fams(s)) {
    for (let k = 1; k <= 6; k++) for (let c = 1; c <= 6; c++) {
      pts++;
      const v = H(s + k, X, s + c);
      const exp = s % 2 === 1 ? 1 : 0;
      if (v !== exp) { bad++; if (bad <= 5) fail('B3 ' + X.join(',') + ' k=' + k + ' c=' + c + ' v=' + v); }
    }
  }
  audit.battery.B3 = { pts, bad };
}
// B4: LAYER-1 column head (region d)
{
  let pts = 0, bad = 0;
  for (let s = 1; s <= 14; s++) for (const X of fams(s)) {
    pts++;
    const v = H(s + 1, X, s);
    const exp = s % 2 === 1 ? 1 : 2;
    if (v !== exp) { bad++; if (bad <= 5) fail('B4 ' + X.join(',') + ' v=' + v + ' exp=' + exp); }
  }
  audit.battery.B4 = { pts, bad };
}
// B5: weak column (region e) + value distribution (data)
{
  let pts = 0, bad = 0;
  const dist = {};
  for (let s = 1; s <= 12; s++) for (const X of fams(s)) {
    for (let k = 2; k <= 8; k++) {
      pts++;
      const v = H(s + k, X, s);
      const par = s % 2 === 1 ? 'odd' : 'even';
      const key = par + ':v' + v;
      dist[key] = (dist[key] || 0) + 1;
      if (par === 'odd' && v === 0) { bad++; fail('B5 odd-zero ' + X.join(',') + ' k=' + k); }
      if (par === 'even' && v === 1) { bad++; fail('B5 even-one ' + X.join(',') + ' k=' + k); }
    }
  }
  audit.battery.B5 = { pts, bad };
  audit.data.columnValueDist = dist;
}
// B6: STEP-REWRITE (the load-bearing battery).
// For each claimed point, rebuild the option set from IH claims at position pi-1 ONLY.
// hole = a needed value lookup lands outside (a)-(e) -> fail.
// weak C-child (region e) is handled per the proof: no value needed, membership checked.
{
  let steps = 0, holes = 0, mism = 0;
  let cFull = 0, cWeak = 0, dFull = 0, eWeak = 0;
  for (let s = 1; s <= 10; s++) for (const X of fams(s)) {
    // region (c): k=1..5, c=1..5
    for (let k = 1; k <= 5; k++) for (let c = 1; c <= 5; c++) {
      steps++;
      const pi = s + k, rho = s + c;
      const vals = [];
      let weakC = false;
      const seen = new Set();
      for (let i = 0; i < X.length; i++) {
        const x = X[i];
        if (seen.has(x)) continue;
        seen.add(x);
        let Y;
        if (x >= 2) Y = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
        else Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
        const rr = x >= 2 ? rho : rho + 1;
        const cl = claim(pi - 1, Y, rr);
        if (cl.hole) { holes++; fail('B6c hole A/B ' + X.join(',') + ' k=' + k + ' c=' + c); }
        else if (cl.weak) { holes++; fail('B6c weak A/B (unexpected) ' + X.join(',') + ' k=' + k + ' c=' + c); }
        else vals.push(cl.val);
      }
      // C-child
      if (k === 1) {
        const cl = claim(pi - 1, X, rho - 1); // position s, row s+c-1: region (a)
        if (cl.hole || cl.weak) { holes++; fail('B6c hole C k=1 ' + X.join(',') + ' c=' + c); }
        else vals.push(1 ^ cl.val);
      } else if (c >= 2) {
        const cl = claim(pi - 1, X, rho - 1); // (k-1, c-1): region (c)
        if (cl.hole || cl.weak) { holes++; fail('B6c hole C c>=2 ' + X.join(',') + ' k=' + k + ' c=' + c); }
        else vals.push(1 ^ cl.val);
      } else {
        // k>=2, c=1: C-child is the column point (k-1, 0) -> region (d) if k=2, else (e) weak.
        // Proof uses only the weak inequality on the column value (IH at position pi-1).
        weakC = true;
        const colV = H(pi - 1, X, s);
        if (s % 2 === 1 && colV === 0) { mism++; fail('B6c col-weak odd ' + X.join(',') + ' k=' + k); }
        if (s % 2 === 0 && colV === 1) { mism++; fail('B6c col-weak even ' + X.join(',') + ' k=' + k); }
      }
      const engineV = H(pi, X, rho);
      const lawV = s % 2 === 1 ? 1 : 0;
      if (engineV !== lawV) { mism++; fail('B6c law ' + X.join(',') + ' k=' + k + ' c=' + c + ' v=' + engineV); }
      if (!weakC) {
        cFull++;
        const rebuilt = mexArr(vals);
        if (rebuilt !== engineV) { mism++; fail('B6c mex ' + X.join(',') + ' k=' + k + ' c=' + c + ' rebuilt=' + rebuilt + ' engine=' + engineV); }
      } else {
        cWeak++;
        // membership facts of the proof: children carry the parity(sigma-1) value
        const childExp = s % 2 === 1 ? 0 : 1; // children sum s-1: even->0, odd->1
        for (const v of vals) if (v !== childExp) { mism++; fail('B6c childval ' + X.join(',') + ' k=' + k + ' c=' + c + ' v=' + v); }
        if (vals.length === 0) { holes++; fail('B6c no-children ' + X.join(',')); }
      }
    }
    // region (d): pi=s+1, rho=s
    {
      steps++;
      const pi = s + 1, rho = s;
      const vals = [];
      const seen = new Set();
      for (let i = 0; i < X.length; i++) {
        const x = X[i];
        if (seen.has(x)) continue;
        seen.add(x);
        let Y;
        if (x >= 2) Y = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
        else Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
        const rr = x >= 2 ? rho : rho + 1;
        const cl = claim(pi - 1, Y, rr);
        if (cl.hole || cl.weak) { holes++; fail('B6d hole A/B ' + X.join(',')); }
        else vals.push(cl.val);
      }
      const cl = claim(pi - 1, X, rho - 1); // (s; X; s-1): region (b) W
      if (cl.hole || cl.weak) { holes++; fail('B6d hole C ' + X.join(',')); }
      else vals.push(1 ^ cl.val);
      const engineV = H(pi, X, rho);
      const lawV = s % 2 === 1 ? 1 : 2;
      if (engineV !== lawV) { mism++; fail('B6d law ' + X.join(',') + ' v=' + engineV); }
      const rebuilt = mexArr(vals);
      if (rebuilt !== engineV) { mism++; fail('B6d mex ' + X.join(',') + ' rebuilt=' + rebuilt + ' engine=' + engineV); }
      dFull++;
    }
    // region (e): k=2..6, rho=s
    for (let k = 2; k <= 6; k++) {
      steps++;
      const pi = s + k, rho = s;
      const vals = [];
      const seen = new Set();
      for (let i = 0; i < X.length; i++) {
        const x = X[i];
        if (seen.has(x)) continue;
        seen.add(x);
        let Y;
        if (x >= 2) Y = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
        else Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
        const rr = x >= 2 ? rho : rho + 1;
        const cl = claim(pi - 1, Y, rr);
        if (cl.hole || cl.weak) { holes++; fail('B6e hole A/B ' + X.join(',') + ' k=' + k); }
        else vals.push(cl.val);
      }
      // C-child is below-row: NOT claimed, NOT looked up (the proof needs only children).
      const engineV = H(pi, X, rho);
      const childExp = s % 2 === 1 ? 0 : 1;
      for (const v of vals) if (v !== childExp) { mism++; fail('B6e childval ' + X.join(',') + ' k=' + k + ' v=' + v); }
      if (vals.length === 0) { holes++; fail('B6e no-children ' + X.join(',')); }
      if (s % 2 === 1 && engineV === 0) { mism++; fail('B6e odd-zero ' + X.join(',') + ' k=' + k); }
      if (s % 2 === 0 && engineV === 1) { mism++; fail('B6e even-one ' + X.join(',') + ' k=' + k); }
      // direct membership cross-check with the engine's own option set
      const opts = engineOptions(pi, X, rho);
      if (s % 2 === 1 && !opts.has(0)) { mism++; fail('B6e membership odd ' + X.join(',') + ' k=' + k); }
      if (s % 2 === 0 && !opts.has(1)) { mism++; fail('B6e membership even ' + X.join(',') + ' k=' + k); }
      eWeak++;
    }
  }
  audit.battery.B6 = { steps, holes, mism, cFull, cWeak, dFull, eWeak };
}
// B8: ROWS-ABOVE-SUM COLLAPSE corollary: for every row rho >= sigma+1 the ENTIRE row is
// determined: pi <= sigma -> 2(pi%2); pi >= sigma+1 -> 1 (sigma odd) / 0 (sigma even).
{
  let pts = 0, bad = 0;
  for (let s = 1; s <= 10; s++) for (const X of fams(s)) {
    for (let rho = s + 1; rho <= s + 5; rho++) for (let pi = 0; pi <= s + 6; pi++) {
      pts++;
      const v = H(pi, X, rho);
      const exp = pi <= s ? 2 * (pi % 2) : (s % 2 === 1 ? 1 : 0);
      if (v !== exp) { bad++; if (bad <= 5) fail('B8 ' + X.join(',') + ' rho=' + rho + ' pi=' + pi + ' v=' + v + ' exp=' + exp); }
    }
  }
  audit.battery.B8 = { pts, bad };
}
// B7: TAMPER — each mutated law must be detected (violations > 0)
{
  const t = {};
  // T1: FF odd -> 0
  {
    let v = 0;
    for (let s = 1; s <= 12; s += 2) for (const X of fams(s)) for (let k = 1; k <= 4; k++) for (let c = 1; c <= 4; c++) if (H(s + k, X, s + c) !== 0) v++;
    t.T1_ffOddTo0 = v;
  }
  // T2: FF even -> 1
  {
    let v = 0;
    for (let s = 2; s <= 12; s += 2) for (const X of fams(s)) for (let k = 1; k <= 4; k++) for (let c = 1; c <= 4; c++) if (H(s + k, X, s + c) !== 1) v++;
    t.T2_ffEvenTo1 = v;
  }
  // T3: (d) even -> 1
  {
    let v = 0;
    for (let s = 2; s <= 14; s += 2) for (const X of fams(s)) if (H(s + 1, X, s) !== 1) v++;
    t.T3_dEvenTo1 = v;
  }
  // T4: (d) odd -> 2
  {
    let v = 0;
    for (let s = 1; s <= 13; s += 2) for (const X of fams(s)) if (H(s + 1, X, s) !== 2) v++;
    t.T4_dOddTo2 = v;
  }
  // T5: weak COL odd asserted == 0
  {
    let v = 0;
    for (let s = 1; s <= 12; s += 2) for (const X of fams(s)) for (let k = 2; k <= 6; k++) if (H(s + k, X, s) !== 0) v++;
    t.T5_colOddEq0 = v;
  }
  // T6: weak COL even asserted == 1
  {
    let v = 0;
    for (let s = 2; s <= 12; s += 2) for (const X of fams(s)) for (let k = 2; k <= 6; k++) if (H(s + k, X, s) !== 1) v++;
    t.T6_colEvenEq1 = v;
  }
  // T7: W (all families) asserted 0
  {
    let v = 0;
    for (let s = 1; s <= 10; s++) for (const X of fams(s)) for (let rho = 0; rho <= s - 1; rho++) if (H(rho + 1, X, rho) !== 0) v++;
    t.T7_wFlip = v;
  }
  // T8: step-rewrite with FF child parity flipped (children valued parity(sigma) instead of parity(sigma-1))
  {
    let v = 0;
    for (let s = 1; s <= 10; s++) for (const X of fams(s)) {
      const pi = s + 1, rho = s;
      const seen = new Set();
      const vals = [];
      for (let i = 0; i < X.length; i++) {
        const x = X[i];
        if (seen.has(x)) continue;
        seen.add(x);
        let Y;
        if (x >= 2) Y = norm(X.slice(0, i).concat([x - 1], X.slice(i + 1)));
        else Y = norm(X.slice(0, i).concat(X.slice(i + 1)));
        const rr = x >= 2 ? rho : rho + 1;
        const sg = sum(Y);
        vals.push(sg % 2 === 1 ? 1 : 0); // WRONG parity (should be of s-1 = sg, same thing... flip it):
      }
      // flip: use parity of the PARENT sum s instead of the child sum s-1
      const vals2 = vals.map(() => (s % 2 === 1 ? 1 : 0));
      const cl = claim(pi - 1, X, rho - 1); // W
      vals2.push(1 ^ cl.val);
      const rebuilt = mexArr(vals2);
      if (rebuilt !== H(pi, X, rho)) v++;
    }
    t.T8_stepParityFlip = v;
  }
  audit.tamper = t;
  for (const k of Object.keys(t)) if (t[k] === 0) fail('TAMPER not detected: ' + k);
}
// verdict
audit.OK = audit.FAIL.length === 0;
function sorted(o) {
  if (Array.isArray(o)) return o.map(sorted);
  if (o && typeof o === 'object') {
    const r = {};
    for (const k of Object.keys(o).sort()) r[k] = sorted(o[k]);
    return r;
  }
  return o;
}
const out = JSON.stringify(sorted(audit), null, 1) + '\n';
require('fs').writeFileSync(__dirname + '/output/audit.json', out);
console.log(out);
if (!audit.OK) { console.error('FAIL: ' + audit.FAIL.length); process.exit(1); }
