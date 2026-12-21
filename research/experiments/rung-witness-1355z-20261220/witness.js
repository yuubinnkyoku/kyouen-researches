// witness.js — Rung Witness Theorem tool (kit: rung-witness-1355z-20261220)
// Theorem (proved 2026-12-20, session 1355z):
//   For t = A/B > 0, theta = arg(A+Bi), any k >= 1, any rung r in {1..k}:
//   all six 5-subsets of S_r = {N-pole, S-pole} | rung_r have
//     box5 = 2 * M_r,   M_r = |x_r| + |H_r| = N^k*(|cos 2r*theta| + |sin 2r*theta|) >= N^k.
//   With g_{2r} = N^k*(cos+sin), f_{2r} = N^k*(sin-cos):
//     quadrant of 2r*theta (mod 2pi): Q1 -> M=+g, Q2 -> M=+f, Q3 -> M=-g, Q4 -> M=-f.
//   Window corollary (k>=3): ep- (theta in (pi/(4k-3), pi/(4k-4))): r<=k-1 -> +g, r=k -> +f.
//     ep+ (theta in (pi/(4k-4), pi/(4k-5))): r<=k-2 -> +g, r=k-1,k -> +f.
//   The ep-/ep+ boundary t = cot(pi/(4k-4)) is exactly the r=k-1 quadrant boundary.
// Usage:
//   node witness.js --k 22 --A 294 --B 11          (single spot, all rungs)
//   node witness.js --verify --out outputs/witness-1355z.json   (battery)
const fs = require('fs');
const { cipow, rung_coords, model_points, box5 } = require('./model.js');

function atoms(K, A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const z = [BigInt(A), BigInt(B)]; let x = 1n, y = 0n;
    for (let i = 0; i < 2 * r; i++) { const nx = x * z[0] - y * z[1], ny = x * z[1] + y * z[0]; x = nx; y = ny; }
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (y - x));
    names.push('g' + (2 * r)); vals.push(np * (y + x));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}

// Check one (k, A, B, r): all 6 drops equal 2*M_r; M_r >= N^k; ident is a signed atom.
function checkRung(K, A, B, r) {
  const rc = rung_coords(K, A, B);
  const Nk = rc[0][0];
  const [H, x] = rc[r];
  const aH = H < 0n ? -H : H, ax = x < 0n ? -x : x;
  const M = aH + ax;
  const pred = M * 2n;
  const pts = model_points(K, A, B);
  const six = [0, 1, 2 + 4 * (r - 1), 3 + 4 * (r - 1), 4 + 4 * (r - 1), 5 + 4 * (r - 1)];
  const drops = [];
  let allEq = true;
  for (let drop = 0; drop < 6; drop++) {
    const five = six.filter((_, i) => i !== drop);
    const b = box5(pts, five);
    drops.push(b);
    if (b !== pred) allEq = false;
  }
  const at = atoms(K, A, B);
  const g = at.vals[at.names.indexOf('g' + (2 * r))];
  const f = at.vals[at.names.indexOf('f' + (2 * r))];
  let ident = null;
  if (M === g) ident = '+g'; else if (M === -g) ident = '-g';
  else if (M === f) ident = '+f'; else if (M === -f) ident = '-f';
  // quadrant prediction (floating point; guarded near boundaries)
  const theta = Math.atan2(B, A);
  let ang = (2 * r * theta) % (2 * Math.PI);
  if (ang < 0) ang += 2 * Math.PI;
  const EPS = 1e-9;
  let predIdent = null;
  const dist = Math.min(Math.abs(ang - Math.PI / 2) % Math.PI, Math.PI - (Math.abs(ang - Math.PI / 2) % Math.PI));
  const nearBoundary = Math.min(ang % (Math.PI / 2), Math.PI / 2 - (ang % (Math.PI / 2))) < EPS;
  if (!nearBoundary) {
    const q = Math.floor(ang / (Math.PI / 2)) + 1;
    predIdent = ['+g', '+f', '-g', '-f'][q - 1];
  }
  return {
    r, allEq, mGeNk: M >= Nk, ident, predIdent, identMatch: predIdent === null || predIdent === ident
  };
}

function checkSpot(K, A, B) {
  const rows = [];
  let ok = true;
  for (let r = 1; r <= K; r++) {
    const c = checkRung(K, A, B, r);
    rows.push(c);
    if (!c.allEq || !c.mGeNk || c.ident === null || !c.identMatch) ok = false;
  }
  return { k: K, A, B, t: A / B, ok, rungs: rows };
}

function spotInWindow(K, B, w) {
  // w = 'epm' | 'epp' | 'out'
  if (w === 'out') return null;
  const lo = w === 'epm' ? 1 / Math.tan(Math.PI / (4 * K - 4)) : 1 / Math.tan(Math.PI / (4 * K - 5));
  const hi = w === 'epm' ? 1 / Math.tan(Math.PI / (4 * K - 3)) : 1 / Math.tan(Math.PI / (4 * K - 4));
  const mid = (lo + hi) / 2;
  let A = Math.round(mid * B);
  if (A / B <= lo || A / B >= hi) { A = Math.floor(mid * B); }
  if (A / B <= lo || A / B >= hi) { A = Math.ceil(mid * B); }
  if (A / B <= lo || A / B >= hi) return null;
  return [A, B];
}

function main() {
  const args = process.argv.slice(2);
  if (args[0] === '--k') {
    const K = +args[1], A = +args[3], B = +args[5];
    const res = checkSpot(K, A, B);
    for (const row of res.rungs) {
      console.log('r=' + row.r + ' box5=2M ' + (row.allEq ? 'OK' : 'FAIL') + ' M>=N^k ' + (row.mGeNk ? 'OK' : 'FAIL') + ' ident=' + row.ident + (row.predIdent ? ' (quad pred ' + row.predIdent + (row.identMatch ? ' match' : ' MISMATCH') + ')' : ' (near boundary)'));
    }
    console.log(res.ok ? 'SPOT OK' : 'SPOT FAIL');
    process.exit(res.ok ? 0 : 1);
  }
  if (args[0] === '--verify') {
    const outPath = args[2] || 'outputs/witness-1355z.json';
    const spots = [];
    // pinned spots from published prescans (k=20,21,22) + boundary-adjacent
    spots.push([20, 387, 16, 'epm-near-boundary (published s38 spot)']);
    spots.push([20, 411, 17, 'epp (published s38 spot)']);
    spots.push([21, 465, 19, 'epm (published s40 spot)']);
    spots.push([21, 471, 19, 'epp (published s40 spot)']);
    spots.push([22, 294, 11, 'epm (published s42 spot)']);
    spots.push([22, 449, 17, 'epp (published s42 spot)']);
    spots.push([23, 648, 23, 'epm k=23 (pre-registered prediction lane)']);
    spots.push([23, 641, 23, 'epp k=23 (pre-registered prediction lane)']);
    // battery: k=3..23, windows + out-of-window
    for (let K = 3; K <= 23; K++) {
      for (const B of [4, 7, 11]) {
        for (const w of ['epm', 'epp']) {
          const s = spotInWindow(K, B, w);
          if (s) spots.push([K, s[0], s[1], w + ' battery B=' + B]);
        }
      }
      for (const [A, B] of [[2, 1], [3, 1], [5, 2]]) spots.push([K, A, B, 'out-of-window']);
    }
    const results = [];
    let allOK = true, nChecks = 0, nIdents = { '+g': 0, '+f': 0, '-g': 0, '-f': 0 };
    for (const [K, A, B, label] of spots) {
      const res = checkSpot(K, A, B);
      res.label = label;
      for (const row of res.rungs) { nChecks += 6; if (row.ident) nIdents[row.ident]++; }
      if (!res.ok) { allOK = false; console.error('FAIL: k=' + K + ' ' + A + '/' + B + ' (' + label + ')'); }
      results.push(res);
    }
    const out = {
      meta: {
        tool: 'witness.js', date: '2026-12-20', session: '1355z',
        theorem: 'Rung Witness Theorem: all six 5-subsets of {poles|rung_r} have box5 = 2*M_r, M_r = |x_r|+|H_r| = N^k(|cos 2r*theta|+|sin 2r*theta|) >= N^k; ident by quadrant of 2r*theta: Q1:+g Q2:+f Q3:-g Q4:-f',
        proofStatus: 'proved (see PROOF.md); this file is an independent exact-BigInt computational verification',
        windowCorollary: 'ep-: r<=k-1 -> +2g_{2r}, r=k -> +2f_{2k}; ep+: r<=k-2 -> +2g_{2r}, r=k-1,k -> +2f; boundary t*=cot(pi/(4k-4)) is the r=k-1 quadrant boundary (resolves k=20 t* bracket (24.177768,24.177772) \u220b cot(pi/76)=24.177770864938772)'
      },
      allOK, nSpots: spots.length, nRungChecks: nChecks / 6, nDropChecks: nChecks, identCounts: nIdents,
      spots: results.map(s => ({
        k: s.k, A: s.A, B: s.B, t: s.t, label: s.label, ok: s.ok,
        rungs: s.rungs.map(r => [r.r, r.ident, r.predIdent, r.allEq ? 1 : 0, r.mGeNk ? 1 : 0, r.identMatch ? 1 : 0])
      }))
    };
    fs.mkdirSync(outPath.split('/').slice(0, -1).join('/'), { recursive: true });
    fs.writeFileSync(outPath, JSON.stringify(out, null, 1));
    console.log('allOK=' + allOK + ' spots=' + spots.length + ' dropChecks=' + nChecks + ' idents=' + JSON.stringify(nIdents));
    console.log('written ' + outPath);
    process.exit(allOK ? 0 : 1);
  }
  console.log('see header for usage');
}
main();
