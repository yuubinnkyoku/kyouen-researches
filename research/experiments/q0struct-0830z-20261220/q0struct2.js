'use strict';
// q0struct2.js — deeper verification of the q0-subset structural decomposition.
// Claim to verify (finite, per spot): in the ep- window with s = 2K-2,
//   q0count = poleOne + poleNone,
//   poleOne = 4*C(K-2,2) + 2  (exactly one pole; per pole 2*C(K-2,2)+1),
//   poleNone = 4*C(K-2,3)     (no poles; groups keyed by rung multiset
//     {1,1,a,b,K} or {1,a,b,c,K}, each with EXACTLY 4 subsets).
// Also: decode the 4-subset sign patterns per group and the poleOne subfamilies.
// Run at 3 spots per K (early/mid/late) to check spot-invariance of the structure.
const { model_points, cipow } = require('./model.js');

function atoms(K, A, B) {
  const N = BigInt(A * A + B * B);
  const vals = [];
  for (let r = 1; r <= K; r++) {
    const [re, im] = cipow([BigInt(A), BigInt(B)], 2 * r);
    let np = 1n; for (let i = 0; i < K - r; i++) np *= N;
    vals.push(np * (im - re));
    vals.push(np * (im + re));
  }
  return vals;
}

function q0subsets(K, A, B) {
  const pts = model_points(K, A, B);
  const at = atoms(K, A, B);
  const boxq0 = at[1] + at[2 * K - 1];
  const n = 4 * K + 2;
  const U = pts.map(p => p[0] - p[1]);
  const V = pts.map(p => p[0] + p[1]);
  const found = [];
  for (let a = 0; a < n - 4; a++) {
    const ua0 = U[a], va0 = V[a];
    for (let b = a + 1; b < n - 3; b++) {
      const ub = U[b], vb = V[b];
      const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub;
      const vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
      for (let c = b + 1; c < n - 2; c++) {
        const uc = U[c], vc = V[c];
        const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc;
        const vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
        for (let d = c + 1; d < n - 1; d++) {
          const ud = U[d], vd = V[d];
          const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud;
          const vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
          for (let e = d + 1; e < n; e++) {
            const ue = U[e], ve = V[e];
            const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue;
            const vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
            const us = uh - ul, vs = vh - vl;
            const box = us > vs ? us : vs;
            if (box === boxq0) found.push([a, b, c, d, e]);
          }
        }
      }
    }
  }
  return found;
}

function comb(n, r) { if (r < 0 || r > n) return 0; let x = 1; for (let i = 0; i < r; i++) x = x * (n - i) / (i + 1); return Math.round(x); }
const rung = (i) => (i <= 1) ? 0 : Math.floor((i + 2) / 4);
const slot = (i) => (i <= 1) ? -1 : (i + 2) % 4; // 0:(+x,+H) 1:(+x,-H) 2:(-x,+H) 3:(-x,-H)

function analyzeSpot(K, A, B) {
  const found = q0subsets(K, A, B);
  const poleOne = [], poleNone = [];
  for (const idx of found) {
    const has0 = idx.includes(0), has1 = idx.includes(1);
    if (has0 !== has1) poleOne.push(idx); else if (!has0) poleNone.push(idx);
    // has0 && has1 never happens (verified in q0struct.js; keep guard)
    else if (has0 && has1) throw new Error('poleBoth found at K=' + K);
  }
  // poleNone groups by rung multiset
  const groups = new Map();
  for (const idx of poleNone) {
    const key = idx.map(rung).sort((a, b) => a - b).join(',');
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(idx);
  }
  const groupSizesOK = [...groups.values()].every(g => g.length === 4);
  // expected keys
  const expKeys = new Set();
  for (let a = 2; a <= K - 2; a++) for (let b = a + 1; b <= K - 2; b++) expKeys.add('1,1,' + a + ',' + b + ',' + K);
  for (let a = 2; a <= K - 2; a++) for (let b = a + 1; b <= K - 2; b++) for (let c = b + 1; c <= K - 2; c++) expKeys.add('1,' + a + ',' + b + ',' + c + ',' + K);
  const keysOK = expKeys.size === groups.size && [...expKeys].every(k => groups.has(k));
  // poleOne subfamilies per pole
  const sub = { 0: {}, 1: {} };
  for (const idx of poleOne) {
    const p = idx[0] === 0 ? 0 : 1;
    const rest = idx.slice(1);
    // signature: sorted list of (rung, slot)
    const sig = rest.map(i => rung(i) + 'q' + slot(i)).sort().join(' ');
    sub[p][sig] = (sub[p][sig] || 0) + 1;
  }
  const perPole0 = Object.values(sub[0]).reduce((s, x) => s + x, 0);
  const perPole1 = Object.values(sub[1]).reduce((s, x) => s + x, 0);
  return {
    K, A, B, total: found.length,
    poleOne: poleOne.length, poleNone: poleNone.length,
    expPoleOne: 4 * comb(K - 2, 2) + 2, expPoleNone: 4 * comb(K - 2, 3),
    poleOneOK: poleOne.length === 4 * comb(K - 2, 2) + 2,
    poleNoneOK: poleNone.length === 4 * comb(K - 2, 3),
    groupCount: groups.size, expGroupCount: comb(K - 2, 3),
    groupSizesAll4: groupSizesOK, keysMatchExpected: keysOK,
    perPole0, perPole1, perPoleOK: perPole0 === 2 * comb(K - 2, 2) + 1 && perPole1 === 2 * comb(K - 2, 2) + 1,
    signatures0: sub[0], signatures1: sub[1],
    sampleGroup: groups.get('1,1,2,3,' + K) || null,
    sampleGroup2: groups.get('1,2,3,' + (K - 2) < 0 ? null : ('1,2,3,4,' + K)) || null,
  };
}

function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const spots = {
    6: [[13, 2], [19, 3], [6, 1]],          // s=10 window (6.3138, 6.6346)
    7: [[23, 3], [31, 4], [15, 2]],         // s=12 (7.5958, 7.9158)
    8: [[9, 1], [37, 4], [64, 7]],          // s=14 (8.8752, 9.1948)
    9: [[41, 4], [123, 12], [31, 3]],       // s=16 (10.1532, 10.4725)
    10: [[23, 2], [11, 1], [173, 15]],      // s=18 (11.4301, 11.7491)
  };
  const out = { script: 'q0struct2.js', cases: [] };
  let allOK = true;
  for (const K of [6, 7, 8, 9, 10]) {
    const w = [cot(pi / (4 * K - 4)), cot(pi / (4 * K - 3))];
    for (const [A, B] of spots[K]) {
      const t = A / B;
      const inWin = t > w[0] && t < w[1];
      let g = A, h = B; while (h) { const x = g % h; g = h; h = x; }
      const red = g === 1;
      const res = analyzeSpot(K, A, B);
      res.t = t; res.inWindow = inWin; res.reduced = red;
      const ok = inWin && red && res.poleOneOK && res.poleNoneOK && res.groupSizesAll4 && res.keysMatchExpected && res.perPoleOK;
      if (!ok) allOK = false;
      out.cases.push(res);
      console.error('K=' + K + ' spot ' + A + '/' + B + ' inWin=' + inWin + ' red=' + red +
        ' total=' + res.total + ' poleOne=' + res.poleOne + '/' + res.expPoleOne +
        ' poleNone=' + res.poleNone + '/' + res.expPoleNone +
        ' groups=' + res.groupCount + '/' + res.expGroupCount + ' all4=' + res.groupSizesAll4 +
        ' keysOK=' + res.keysMatchExpected + ' perPoleOK=' + res.perPoleOK);
    }
  }
  out.allOK = allOK;
  console.log(JSON.stringify(out));
}
main();
