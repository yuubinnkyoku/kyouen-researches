'use strict';
// q0count-s8-check.js — verify the q0count(ep-) law 4*C(s/2,3)+2 at the k=5 (s=8) anchor.
// Law from s=10/12/14/16 (42/82/142/226): prediction for s=8 is 4*C(4,3)+2 = 18.
// Window: s=8 ep-: phi in (pi/17, pi/16), t in (cot(pi/16), cot(pi/17)) = (5.0273..., 5.3617...).
// box_q0 (K2685 QG): +g2+g10. k=5 atoms: [f2,g2,f4,g4,f6,g6,f8,g8,f10,g10,1], g2=1, g10=9.
const { model_points, cipow } = require('./model.js');
const K = 5;
function atoms(A, B) {
  const N = BigInt(A * A + B * B);
  const names = [], vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    names.push('f' + (2 * r)); vals.push(np * (im - re));
    names.push('g' + (2 * r)); vals.push(np * (im + re));
  }
  let nk = 1n; for (let i = 0; i < K; i++) nk *= N;
  names.push('1'); vals.push(nk);
  return { names, vals };
}
function scan(A, B, mode) {
  const pts = model_points(K, A, B);
  const at = atoms(A, B);
  const U = pts.map(p => p[0] - p[1]);
  const V = pts.map(p => p[0] + p[1]);
  const boxq0 = mode === 'epplus' ? at.vals[8] + at.vals[9] : at.vals[1] + at.vals[9]; // ep+ +f10+g10 / ep- +g2+g10
  const n = 4 * K + 2; // 22
  const counts = new Map();
  const u = U, v = V;
  for (let a = 0; a < n - 4; a++) {
    const ua0 = u[a], va0 = v[a];
    for (let b = a + 1; b < n - 3; b++) {
      const ub = u[b], vb = v[b];
      const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub;
      const vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
      for (let c = b + 1; c < n - 2; c++) {
        const uc = u[c], vc = v[c];
        const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc;
        const vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
        for (let d = c + 1; d < n - 1; d++) {
          const ud = u[d], vd = v[d];
          const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud;
          const vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
          for (let e = d + 1; e < n; e++) {
            const ue = u[e], ve = v[e];
            const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue;
            const vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
            const us = uh - ul, vs = vh - vl;
            const box = us > vs ? us : vs;
            counts.set(box, (counts.get(box) || 0) + 1);
          }
        }
      }
    }
  }
  let q0count = 0, below = 0;
  for (const [val, cnt] of counts) {
    if (val === boxq0) q0count = cnt;
    else if (val < boxq0) below++;
  }
  return { A, B, t: A / B, distinct: counts.size, q0count, below, rank: below + 1 };
}
function runWindow(out, lo, hi, mode) {
  const pi = Math.PI;
  const spots = [];
  for (let B = 1; B <= 30; B++) {
    for (let A = Math.floor(lo * B) + 1; A <= Math.ceil(hi * B) - 1; A++) {
      const t = A / B;
      if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      let g = A, h = B; while (h) { const x = g % h; g = h; h = x; }
      if (g !== 1) continue;
      spots.push([A, B]);
    }
  }
  spots.sort((p, q) => p[0] / p[1] - q[0] / q[1]);
  const sel = spots.length <= 20 ? spots : spots.filter((_, i) => i % Math.ceil(spots.length / 20) === 0);
  for (const [A, B] of sel) {
    const r = scan(A, B, mode);
    out.spots.push(r);
    console.error(JSON.stringify(r));
    if (mode === 'epplus' && r.q0count !== 2) out.allOK = false;
    if (mode === 'epplus' && r.distinct !== 45) out.allOK = false;
  }
  out.q0countValues = [...new Set(out.spots.map(r => r.q0count))];
  out.rankValues = [...new Set(out.spots.map(r => r.rank))].sort((a, b) => a - b);
  out.lawHolds = out.q0countValues.length === 1 && out.q0countValues[0] === out.prediction;
}
function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const lo = cot(pi / 16), hi = cot(pi / 17);
  const outp = { script: 'q0count-s8-check.js', s: 8, k: 5, window: [cot(pi/15), cot(pi/16)], boxq0: '+f10+g10', prediction: 2, spots: [], allOK: true };
  runWindow(outp, cot(pi / 15), cot(pi / 16), 'epplus');
  console.log(JSON.stringify(outp));
  const spots = [];
  for (let B = 1; B <= 30; B++) {
    for (let A = Math.floor(lo * B) + 1; A <= Math.ceil(hi * B) - 1; A++) {
      const t = A / B;
      if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      let g = A, h = B; while (h) { const x = g % h; g = h; h = x; }
      if (g !== 1) continue;
      spots.push([A, B]);
    }
  }
  spots.sort((p, q) => p[0] / p[1] - q[0] / q[1]);
  const sel = spots.length <= 20 ? spots : spots.filter((_, i) => i % Math.ceil(spots.length / 20) === 0);
  const out = { script: 'q0count-s8-check.js', s: 8, k: 5, window: [lo, hi], boxq0: '+g2+g10', prediction: 18, spots: [], allOK: true };
  for (const [A, B] of sel) {
    const r = scan(A, B, 'epminus');
    out.spots.push(r);
    console.error(JSON.stringify(r));
    if (r.q0count !== 18) out.allOK = false;
    if (r.distinct !== 45) out.allOK = false; // K2693/K2694 achieved-total law anchor
  }
  const q0s = [...new Set(out.spots.map(r => r.q0count))];
  const ranks = [...new Set(out.spots.map(r => r.rank))].sort((a, b) => a - b);
  out.q0countValues = q0s; out.rankValues = ranks;
  out.lawHolds = q0s.length === 1 && q0s[0] === 18;
  console.log(JSON.stringify(out));
}
main();
