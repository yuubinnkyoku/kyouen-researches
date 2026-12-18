'use strict';
// Continuous boundary mapping of the failure region F_hat(alpha_l, alpha_p)
// for the l^1 p^2 phase family. Lemma R: the assembled 60-point set has phases
// {2k*al + 2e'*ap mod 90deg} REGARDLESS of whether (u,v),(pu,pv) are prime,
// so rational angle approximations (u,v with atan2(v,u) ~ target) let us
// evaluate F_hat off the prime lattice. BigInt arithmetic keeps W/D exact.
const fs = require('fs');

// ---------- BigInt Gaussian machinery ----------
function gmul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function assembleLP2(u, v, pu, pv) {
  const pts = new Map();
  const units = [[1n, 0n], [0n, 1n], [-1n, 0n], [0n, -1n]];
  const pi = [BigInt(u), BigInt(v)], pib = [BigInt(u), -BigInt(v)];
  const pp = [BigInt(pu), BigInt(pv)], ppb = [BigInt(pu), -BigInt(pv)];
  function rec(idx, cur) {
    if (idx === 2) {
      for (const un of units) { const z = gmul(un, cur); pts.set(z[0] + ',' + z[1], z); }
      return;
    }
    if (idx === 0) { // l factor: exponent 1 -> pi^e pib^(2-e), e=0..2
      for (let e = 0; e <= 2; e++) {
        let w = [1n, 0n];
        for (let i = 0; i < e; i++) w = gmul(w, pi);
        for (let i = 0; i < 2 - e; i++) w = gmul(w, pib);
        rec(1, gmul(cur, w));
      }
    } else { // p factor: exponent 2 -> pp^e ppb^(4-e), e=0..4
      for (let e = 0; e <= 4; e++) {
        let w = [1n, 0n];
        for (let i = 0; i < e; i++) w = gmul(w, pp);
        for (let i = 0; i < 4 - e; i++) w = gmul(w, ppb);
        rec(2, gmul(cur, w));
      }
    }
  }
  rec(0, [1n, 0n]);
  return [...pts.values()];
}
function minSpan5B(pts) {
  const n = pts.length;
  const idx = Array.from({ length: n }, (_, i) => i).sort((a, b) => (pts[a][0] < pts[b][0] ? -1 : pts[a][0] > pts[b][0] ? 1 : 0));
  const cand = [];
  for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
    cand.push(pts[i][0] - pts[j][0] >= 0n ? pts[i][0] - pts[j][0] : pts[j][0] - pts[i][0]);
    cand.push(pts[i][1] - pts[j][1] >= 0n ? pts[i][1] - pts[j][1] : pts[j][1] - pts[i][1]);
  }
  cand.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
  const px = i => pts[idx[i]][0];
  function ok(c) {
    for (let a = 0; a < n; a++) {
      const x0 = px(a);
      const win = [];
      let b = a;
      while (b < n && px(b) <= x0 + c) { win.push(pts[idx[b]][1]); b++; }
      if (n - a < 5 && b === n) break;
      if (win.length < 5) continue;
      win.sort((p, q) => (p < q ? -1 : p > q ? 1 : 0));
      let lo = 0;
      for (let hi = 0; hi < win.length; hi++) {
        while (win[hi] - win[lo] > c) lo++;
        if (hi - lo + 1 >= 5) return true;
      }
    }
    return false;
  }
  let lo = 0, hi = cand.length - 1;
  while (lo < hi) { const mid = (lo + hi) >> 1; if (ok(cand[mid])) hi = mid; else lo = mid + 1; }
  return cand[lo];
}
function WDB(pts) {
  const W = minSpan5B(pts);
  const rot = pts.map(p => [p[0] - p[1], p[0] + p[1]]);
  const D = minSpan5B(rot);
  return { W, D, fail: W === D };
}

// ---------- rational angle approximation ----------
function ratApprox(alphaDeg, B) {
  const t = Math.tan(alphaDeg * Math.PI / 180);
  let best = null, bestErr = Infinity;
  for (let v = 1; v <= B; v++) {
    let u = Math.round(v / t);
    if (u <= v || u > B) continue;
    const err = Math.abs(Math.atan2(v, u) * 180 / Math.PI - alphaDeg);
    if (err < bestErr) { bestErr = err; best = [u, v]; }
  }
  return { uv: best, err: bestErr };
}

// F_hat at target angles with bound B
function Fhat(al, ap, B) {
  const R1 = ratApprox(al, B), R2 = ratApprox(ap, B);
  const pts = assembleLP2(R1.uv[0], R1.uv[1], R2.uv[0], R2.uv[1]);
  const r = WDB(pts);
  return { fail: r.fail, alReal: Math.atan2(R1.uv[1], R1.uv[0]) * 180 / Math.PI, apReal: Math.atan2(R2.uv[1], R2.uv[0]) * 180 / Math.PI, n: pts.length, errL: R1.err, errP: R2.err };
}

module.exports = { Fhat, ratApprox, assembleLP2, WDB };
if (require.main === module) {
  const TH0 = Math.atan(1 / Math.sqrt(15)) * 180 / Math.PI; // 14.4775 deg
  const B = Number(process.argv[2] || 4000);
  console.log('theta0 =', TH0, 'theta0/2 =', TH0 / 2);
  // sanity 1: reproduce known prime-pair results
  //   l=35597 (35.291) x p=14149 (7.2437): FAIL (fringe violator)
  //   l=38917 (35.301) x p=14149: NOT fail (in-band C, 14149 non-failing p^2)
  const s1 = Fhat(35.291, 7.2437, B);
  const s2 = Fhat(35.301, 7.2437, B);
  console.log('sanity l=35597 x p=14149 (expect fail=true):', JSON.stringify(s1));
  console.log('sanity l=38917 x p=14149 (expect fail=false):', JSON.stringify(s2));
}