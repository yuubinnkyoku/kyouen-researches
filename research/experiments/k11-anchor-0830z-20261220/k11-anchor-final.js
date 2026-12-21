'use strict';
// k11-anchor-final.js — definitive k-ladder anchor scan k=6..11, both windows.
// Per spot (full C(4K+2,5) BigInt enumeration):
//  A. pin (box_q0) achievers: pinCount, ep+ achievers == S+- exactly,
//     box5(S+-) == pin (R2 theorem check at every K)
//  B. global min: minCount, minSubs, exact-formula check
//     ep+ : min == g_{2K-4} - g_{2K}, family {rK-2 (q0,q1), rK-1 (q0,q1), rK single}
//     ep- : min == f_{2K} - f_{2K-4}, family {rK-2 single, rK-1 (q0,q1), rK (q0,q1)}
//  C. distinct box-value count == 2k^2-5
//  D. belowPinDistinct (per-spot observation)
// atom index: f_{2r} = at[2r-2], g_{2r} = at[2r-1]; rung r points idx 4r-2..4r+1.
const { model_points, cipow } = require('./model.js');
function atoms(K, A, B) {
  const N = BigInt(A * A + B * B);
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    vals.push(np * (im - re)); vals.push(np * (im + re));
  }
  return vals;
}
function comb(n, r) { let x = 1; for (let i = 0; i < r; i++) x = x * (n - i) / (i + 1); return x; }
function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const spots = [
    { K: 6,  A: 31, B: 5, side: 'ep+' }, { K: 6,  A: 13, B: 2, side: 'ep-' },
    { K: 7,  A: 37, B: 5, side: 'ep+' }, { K: 7,  A: 31, B: 4, side: 'ep-' },
    { K: 8,  A: 43, B: 5, side: 'ep+' }, { K: 8,  A: 9,  B: 1, side: 'ep-' },
    { K: 9,  A: 10, B: 1, side: 'ep+' }, { K: 9,  A: 41, B: 4, side: 'ep-' },
    { K: 10, A: 45, B: 4, side: 'ep+' }, { K: 10, A: 56, B: 5, side: 'ep+' },
    { K: 10, A: 23, B: 2, side: 'ep-' }, { K: 10, A: 58, B: 5, side: 'ep-' },
    { K: 11, A: 25, B: 2, side: 'ep+' }, { K: 11, A: 62, B: 5, side: 'ep+' },
    { K: 11, A: 51, B: 4, side: 'ep-' }, { K: 11, A: 13, B: 1, side: 'ep-' },
  ];
  const out = { script: 'k11-anchor-final.js', cases: [] };
  for (const sp of spots) {
    const t0 = Date.now();
    const K = sp.K, A = sp.A, B = sp.B, t = A / B;
    const s = 2 * K - 2;
    const win = sp.side === 'ep+'
      ? [cot(pi / (2 * s - 1)), cot(pi / (2 * s))]
      : [cot(pi / (2 * s)), cot(pi / (2 * s + 1))];
    const inWin = t > win[0] && t < win[1];
    const at = atoms(K, A, B);
    const pin = sp.side === 'ep+' ? at[2 * K - 2] + at[2 * K - 1] : at[1] + at[2 * K - 1];
    const gK4m = at[2 * (K - 2) - 1] - at[2 * K - 1];  // g_{2K-4} - g_{2K}
    const fK4m = at[2 * K - 2] - at[2 * (K - 2) - 2];  // f_{2K} - f_{2K-4}
    const pts = model_points(K, A, B);
    const n = 4 * K + 2;
    const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
    const Sp = [0, 2, 4, 4 * K - 1, 4 * K + 1], Sm = [1, 3, 5, 4 * K - 2, 4 * K];
    const boxix = ix => { let ul = U[ix[0]], uh = ul, vl = V[ix[0]], vh = vl;
      for (let j = 1; j < 5; j++) { const i = ix[j];
        if (U[i] < ul) ul = U[i]; if (U[i] > uh) uh = U[i];
        if (V[i] < vl) vl = V[i]; if (V[i] > vh) vh = V[i]; }
      const us = uh - ul, vs = vh - vl; return us > vs ? us : vs; };
    let minbox = null, minCount = 0, minSubs = [], pinCount = 0, pinSubs = [];
    const distinct = new Set(), below = new Set();
    for (let a = 0; a < n - 4; a++) { const ua0 = U[a], va0 = V[a];
      for (let b = a + 1; b < n - 3; b++) { const ub = U[b], vb = V[b];
        const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub, vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
        for (let c = b + 1; c < n - 2; c++) { const uc = U[c], vc = V[c];
          const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc, vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
          for (let d = c + 1; d < n - 1; d++) { const ud = U[d], vd = V[d];
            const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud, vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
            for (let e = d + 1; e < n; e++) { const ue = U[e], ve = V[e];
              const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue, vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
              const us = uh - ul, vs = vh - vl;
              const box = us > vs ? us : vs;
              distinct.add(box);
              if (minbox === null || box < minbox) { minbox = box; minCount = 1; minSubs = [[a, b, c, d, e]]; }
              else if (box === minbox) { minCount++; if (minSubs.length < 8) minSubs.push([a, b, c, d, e]); }
              if (box === pin) { pinCount++; if (pinSubs.length < 8) pinSubs.push([a, b, c, d, e]); }
              if (box < pin) below.add(box);
            } } } } }
    const key = ix => ix.join(',');
    // expected min family
    const mP = 4 * (K - 2) - 2, mQ = 4 * (K - 1) - 2, mR = 4 * K - 2;
    const expMin = sp.side === 'ep+'
      ? [[mP, mP + 1, mQ, mQ + 1, mR], [mP, mP + 1, mQ, mQ + 1, mR + 1],
         [mP + 2, mP + 3, mQ + 2, mQ + 3, mR + 2], [mP + 2, mP + 3, mQ + 2, mQ + 3, mR + 3]]
      : [[mP, mQ, mQ + 1, mR, mR + 1], [mP + 1, mQ, mQ + 1, mR, mR + 1],
         [mP + 2, mQ + 2, mQ + 3, mR + 2, mR + 3], [mP + 3, mQ + 2, mQ + 3, mR + 2, mR + 3]];
    const minFamExact = minCount === 4 &&
      minSubs.length === 4 && minSubs.every((ix, i) => key(ix) === key(expMin[i]));
    const rec = {
      K, s, A, B, t: A + '/' + B, side: sp.side, inWindow: inWin,
      pinCount, pinCountPredicted: sp.side === 'ep+' ? 2 : 4 * comb(K - 1, 3) + 2,
      pinCountOK: pinCount === (sp.side === 'ep+' ? 2 : 4 * comb(K - 1, 3) + 2),
      epPlusAchieversAreSpSm: sp.side === 'ep+' ? (pinCount === 2 &&
        pinSubs.length === 2 && key(pinSubs[0]) === key(Sp) && key(pinSubs[1]) === key(Sm)) : null,
      boxSpEqPin: boxix(Sp) === pin, boxSmEqPin: boxix(Sm) === pin,
      min: minbox.toString(), minCount,
      minFormulaOK: sp.side === 'ep+' ? minbox === gK4m : minbox === fK4m,
      minFamilyExact: minFamExact,
      distinct: distinct.size, distinctPredicted: 2 * K * K - 5, distinctOK: distinct.size === 2 * K * K - 5,
      belowPinDistinct: below.size,
      ms: Date.now() - t0,
    };
    out.cases.push(rec);
    console.error(JSON.stringify(rec));
  }
  const allOK = out.cases.every(c => c.inWindow && c.pinCountOK && c.boxSpEqPin && c.boxSmEqPin &&
    c.minFormulaOK && c.minFamilyExact && c.distinctOK && (c.epPlusAchieversAreSpSm === null || c.epPlusAchieversAreSpSm === true));
  out.allOK = allOK;
  console.log(JSON.stringify(out));
}
main();
