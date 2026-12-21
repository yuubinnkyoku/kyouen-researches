'use strict';
// epplus-infamily.js — position of S+/- inside the ep- q0-subset family:
// at K=8 t=9 (ep- window), classify all 142 subsets by pole/rung multiset;
// confirm S+/- are the unique pole-family members with rung multiset {1,1,K,K}.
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
function q0subsets(K, A, B, boxq0) {
  const pts = model_points(K, A, B);
  const n = 4 * K + 2;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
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
function describe(i) {
  if (i === 0) return 'P+';
  if (i === 1) return 'P-';
  return 'r' + Math.floor((i + 2) / 4) + 'q' + (i + 2) % 4;
}
function main() {
  const K = 8, A = 9, B = 1;
  const at = atoms(K, A, B);
  const boxq0m = at[1] + at[2 * K - 1];
  const found = q0subsets(K, A, B, boxq0m);
  const Sp = [0, 2, 4, 4 * K - 1, 4 * K + 1];
  const Sm = [1, 3, 5, 4 * K - 2, 4 * K];
  const key = ix => ix.join(',');
  const set = new Set(found.map(key));
  // classify: pole content x rung multiset
  const classCount = {};
  const rungMultiset = ix => {
    const rs = ix.filter(i => i >= 2).map(i => Math.floor((i + 2) / 4));
    rs.sort((x, y) => x - y);
    return rs.join(',');
  };
  const poleFam = { P: [], M: [] };
  for (const ix of found) {
    const hasP = ix.includes(0), hasM = ix.includes(1);
    const fam = hasP && hasM ? 'both' : hasP ? 'P+' : hasM ? 'P-' : 'none';
    const ms = rungMultiset(ix);
    const ck = fam + '|' + ms;
    classCount[ck] = (classCount[ck] || 0) + 1;
    if (fam === 'P+') poleFam.P.push({ ix, ms, desc: ix.map(describe).join(' ') });
    if (fam === 'none') poleFam.M.push({ ix, ms, desc: ix.map(describe).join(' ') });
  }
  const unique11KK = found.filter(ix => rungMultiset(ix) === '1,1,8,8');
  const out = {
    script: 'epplus-infamily.js', K, A, B, t: A / B,
    total: found.length,
    SpMember: set.has(key(Sp)), SmMember: set.has(key(Sm)),
    uniqueRung11KK: unique11KK.map(ix => ix.map(describe).join(' ')),
    unique11KKcount: unique11KK.length,
    classCount, poleFamP: poleFam.P, noPoleSample: poleFam.M.slice(0, 5),
  };
  console.log(JSON.stringify(out));
  console.error('total=' + found.length + ' Sp=' + set.has(key(Sp)) + ' Sm=' + set.has(key(Sm)) +
    ' rung{1,1,8,8} count=' + unique11KK.length + ' -> ' + JSON.stringify(out.uniqueRung11KK));
  console.error('P+ fam size=' + poleFam.P.length + ' no-pole fam size=' + poleFam.M.length);
}
main();
