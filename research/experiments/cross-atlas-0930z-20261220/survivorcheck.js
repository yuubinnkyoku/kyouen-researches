'use strict';
// survivorcheck.js — verify the pin-crossing survivor law at k=10..13.
//
// Law (discovered at k=12 from prescan22 v2 otherPin data, K2718):
//   At an ep+ window spot, the ep- pin g2+g_{2K} is achieved by exactly
//   4*C(K-2,3) subsets whose rung-multiset group keys form the subfamily of
//   the ep- window's own achiever keys with middle rungs in 2..K-3, i.e.
//   the ep- own family minus every group containing rung K-2, minus the
//   special poleOne key {1,1,K,K}.
//   - poleOne surviving keys: {1,1,x,K} (x in 2..K-3) and {1,a,b,K}
//     (2<=a<b<=K-3), each key with 2 subsets per pole;
//   - poleNone surviving groups: {1,1,a,b,K} and {1,a,b,c,K} with middle
//     rungs in 2..K-3, each group exactly 4 subsets;
//   - count identity: 4*[(K-4) + 2*C(K-4,2) + C(K-4,3)] = 4*C(K-2,3)
//     (Pascal), so the numeric equality 480 = 4*C(10,3) at k=12 is
//     explained, not a coincidence.
//   At an ep- window spot the ep+ pin f_{2K}+g_{2K} has 0 achievers
//   (checked in prescan22 at k=12; re-checked here per K).
//
// Method: full C(4K+2,5) BigInt enumeration at 1 ep+ spot and 1 ep- spot
// per K (first in-window B<=20 spot), exact box vs pin comparison.
const { model_points, cipow } = require('./model.js');
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
function atoms(K, A, B) {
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
function rungOf(idx) { return idx < 2 ? 0 : Math.floor((idx + 2) / 4); }
function groupStats(subs) {
  const pp = [0, 0];
  const poleOneKeys = new Map(), poleNoneGroups = new Map();
  for (const ix of subs) {
    const poles = ix.filter(i => i < 2);
    const rungs = ix.filter(i => i >= 2).map(rungOf).sort((a, b) => a - b);
    if (poles.length === 1) {
      pp[poles[0]]++;
      const kk = poles[0] + ':' + rungs.join(',');
      poleOneKeys.set(kk, (poleOneKeys.get(kk) || 0) + 1);
    } else if (poles.length === 0) {
      const kk = rungs.join(',');
      poleNoneGroups.set(kk, (poleNoneGroups.get(kk) || 0) + 1);
    }
  }
  return {
    total: subs.length, perPole: pp,
    poleOneKeys: [...poleOneKeys.entries()].sort(),
    poleNoneGroups: [...poleNoneGroups.entries()].sort(),
  };
}
function enumerate(K, A, B, targets) {
  // targets: array of BigInt values; returns map value -> array of index tuples
  const at = atoms(K, A, B);
  const pts = model_points(K, A, B);
  const n = 4 * K + 2;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  const tset = new Map(targets.map(v => [v.toString(), v]));
  const hits = new Map(targets.map(v => [v.toString(), []]));
  let iter = 0;
  for (let a = 0; a < n - 4; a++) { const ua0 = U[a], va0 = V[a];
    for (let b = a + 1; b < n - 3; b++) { const ub = U[b], vb = V[b];
      const ulo1 = ua0 < ub ? ua0 : ub, uhi1 = ua0 > ub ? ua0 : ub, vlo1 = va0 < vb ? va0 : vb, vhi1 = va0 > vb ? va0 : vb;
      for (let c = b + 1; c < n - 2; c++) { const uc = U[c], vc = V[c];
        const ulo = ulo1 < uc ? ulo1 : uc, uhi = uhi1 > uc ? uhi1 : uc, vlo = vlo1 < vc ? vlo1 : vc, vhi = vhi1 > vc ? vhi1 : vc;
        for (let d = c + 1; d < n - 1; d++) { const ud = U[d], vd = V[d];
          const ul2 = ulo < ud ? ulo : ud, uh2 = uhi > ud ? uhi : ud, vl2 = vlo < vd ? vlo : vd, vh2 = vhi > vd ? vhi : vd;
          for (let e = d + 1; e < n; e++) { const ue = U[e], ve = V[e];
            iter++;
            const ul = ul2 < ue ? ul2 : ue, uh = uh2 > ue ? uh2 : ue, vl = vl2 < ve ? vl2 : ve, vh = vh2 > ve ? vh2 : ve;
            const us = uh - ul, vs = vh - vl;
            const box = us > vs ? us : vs;
            const key = box.toString();
            if (tset.has(key)) hits.get(key).push([a, b, c, d, e]);
          }
        }
      }
    }
  }
  return { hits, iter };
}
function firstSpot(lo, hi, maxB) {
  for (let B = 1; B <= maxB; B++) {
    for (let A = Math.floor(lo * B) + 1; A <= Math.ceil(hi * B) - 1; A++) {
      const t = A / B;
      if (t <= lo + 1e-9 || t >= hi - 1e-9) continue;
      if (gcd(A, B) !== 1) continue;
      return [A, B];
    }
  }
  return null;
}
function main() {
  const pi = Math.PI, cot = x => 1 / Math.tan(x);
  const kmin = parseInt(process.env.KMIN || '10', 10);
  const kmax = parseInt(process.env.KMAX || '13', 10);
  const out = { script: 'survivorcheck.js', cases: [] };
  for (let K = kmin; K <= kmax; K++) {
    const s = 2 * K - 2;
    const wPlus = { lo: cot(pi / (2 * s - 1)), hi: cot(pi / (2 * s)) };
    const wMinus = { lo: cot(pi / (2 * s)), hi: cot(pi / (2 * s + 1)) };
    const sp = firstSpot(wPlus.lo, wPlus.hi, 20);
    const sm = firstSpot(wMinus.lo, wMinus.hi, 20);
    const atP = atoms(K, sp[0], sp[1]), atM = atoms(K, sm[0], sm[1]);
    const pinMinusP = atP.vals[1] + atP.vals[2 * K - 1];       // g2+g_{2K} at ep+ spot
    const pinPlusP = atP.vals[2 * K - 2] + atP.vals[2 * K - 1]; // f_{2K}+g_{2K} at ep+ spot
    const pinMinusM = atM.vals[1] + atM.vals[2 * K - 1];       // g2+g_{2K} at ep- spot
    const pinPlusM = atM.vals[2 * K - 2] + atM.vals[2 * K - 1]; // f_{2K}+g_{2K} at ep- spot
    // ep+ spot: ep- pin achievers (survivors) + ep+ pin achievers (S+-, expect 2)
    const rP = enumerate(K, sp[0], sp[1], [pinMinusP, pinPlusP]);
    const surv = rP.hits.get(pinMinusP.toString());
    const own = rP.hits.get(pinPlusP.toString());
    // ep- spot: own family (ep- pin achievers) + ep+ pin achievers (expect 0)
    const rM = enumerate(K, sm[0], sm[1], [pinMinusM, pinPlusM]);
    const ownM = rM.hits.get(pinMinusM.toString());
    const revM = rM.hits.get(pinPlusM.toString());
    const stSurv = groupStats(surv), stOwn = groupStats(ownM);
    // law checks
    const predCount = 4 * (function C(n, r) { let x = 1; for (let i = 0; i < r; i++) x = x * (n - i) / (i + 1); return x; })(K - 2, 3);
    const midOk = key => key.split(',').every(r => Number(r) === 1 || Number(r) === K || (Number(r) >= 2 && Number(r) <= K - 3));
    const poleNoneKeys = stSurv.poleNoneGroups.map(g => g[0]);
    const poleOneKeys = stSurv.poleOneKeys.map(g => g[0].split(':')[1]);
    const law = {
      survivorCountEquals4C: surv.length === predCount,
      predCount,
      poleNoneGroupsAllSize4: stSurv.poleNoneGroups.every(g => g[1] === 4),
      poleNoneMiddleRungsInRange: poleNoneKeys.every(midOk),
      poleOneMiddleRungsInRange: poleOneKeys.every(midOk),
      poleNoneKeysSubsetOfOwn: stSurv.poleNoneGroups.every(g => stOwn.poleNoneGroups.some(h => h[0] === g[0])),
      poleOneKeysSubsetOfOwn: stSurv.poleOneKeys.every(g => stOwn.poleOneKeys.some(h => h[0].split(':')[1] === g[0].split(':')[1])),
      ownCount: ownM.length,
      ownCountEqualsLaw: ownM.length === 4 * (function C(n, r) { let x = 1; for (let i = 0; i < r; i++) x = x * (n - i) / (i + 1); return x; })(K - 1, 3) + 2,
      reversePinAchieversZero: revM.length === 0,
      epPlusOwnCount2: own.length === 2,
      dyingKeysAllContainRungKm2: (() => {
        const ownPN = new Set(stOwn.poleNoneGroups.map(g => g[0]));
        const survPN = new Set(poleNoneKeys);
        const die = [...ownPN].filter(k => !survPN.has(k));
        return die.every(k => k.split(',').includes(String(K - 2)));
      })(),
      dyingPoleOneAllContainRungKm2OrKK: (() => {
        const ownPO = new Set(stOwn.poleOneKeys.map(g => g[0].split(':')[1]));
        const survPO = new Set(poleOneKeys);
        const die = [...ownPO].filter(k => !survPO.has(k));
        return die.every(k => k.split(',').includes(String(K - 2)) || k === '1,1,' + K + ',' + K);
      })(),
    };
    out.cases.push({
      K, epPlusSpot: sp, epMinusSpot: sm, iterPerSpot: rP.iter,
      survivorCount: surv.length, survivorStruct: stSurv,
      ownEpMinusCount: ownM.length, ownEpMinusStruct: stOwn,
      reversePinCount: revM.length, epPlusOwnCount: own.length,
      law,
    });
    console.error(JSON.stringify({ K, survivorCount: surv.length, predCount, law }));
  }
  console.log(JSON.stringify(out));
}
main();
