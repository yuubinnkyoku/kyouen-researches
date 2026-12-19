// thirdrank.js — X family (third-value candidate) + Theorem XV (box_q0 > X) + Corollary THIRD.
// K2686 (2200z) remaining task: identify the third-value family; q0 never third.
//
// X family (NEW): the 5-set family {r(k-3)a, r(k-2)a, r(k-1)a, r(k-1)b, rk b} + Klein orbit
// (4 sets), exists iff k >= 4 (even s >= 6). Point types: a=(1,1), b=(1,-1), c=(-1,1), d=(-1,-1);
// u/v values via rung lemma (K2685): H_r = M cos 2r phi, x_r = -M sin 2r phi.
//   a: (u,v) = (-M g(2r phi), -M f(2r phi));  b: (u,v) = (-M f(2r phi), -M g(2r phi))
//   with g(x)=sin x + cos x, f(x)=sin x - cos x.
// Closed forms (integer, exact):
//   ep>0:  X = 4AB*N*[Re+Im]((A+Bi)^(s-2))            == F4 (K2686 form; X family = F4 family)
//   ep<0:  X = 2N*(A^2+2AB-B^2)*Re((A+Bi)^(s-2))       == minV * g(2phi) (integer identity X*N = minV*(A^2+2AB-B^2))
// Theorem XV: box_q0 > X and box_q0 > w-range for ALL even s>=6, both branches
//   (so box_q0 > box(X-family) = max(w, X) unconditionally).
//   ep>0: X = F4 -> F4RANK (K2686).
//   ep<0: box_q0/M - X/M = cos(delta)-sin(delta) + g(2phi)*(1 - 2 sin(e+2phi))
//         s=6:  > (sqrt3-1)/2 - ((1+sqrt3)/2)*(2sin(5pi/26)-1) > 0.366 - 0.1873 > 0.178 > 0
//               (delta < pi/s = pi/6; e+2phi = pi/2-4phi < 5pi/26; 2phi < pi/6, g increasing)
//         s>=8: > cos(pi/8)-sin(pi/8) > 0.54 > 0   (e+2phi <= 5pi/34 < pi/6 so 2nd term >= 0)
//         w-range <= sqrt2 - (cos e - sin e) < 0.545 < 1 <= g(2phi) <= box_q0/M.
// Corollary THIRD: q0 is never the third distinct value (even s>=6):
//   ep<0: D < minV < min{F4, X} < box_q0 (3 distinct achieved values below box_q0).
//   ep>0: D < min{minV,F4} < max{minV,F4} < box_q0 with minV != F4 by mod-p certificate
//         (F_s(A,B) := Re((A+Bi)^(s-2))*C1 - Im((A+Bi)^(s-2))*D1 = 0 has no coprime
//          integer solutions when f_s(t) is rootless mod p; C1 = A^4+2A^3B-6A^2B^2+2AB^3+B^4,
//          D1 = 2AB(A^2-3B^2); exact identity minV - F4 = -2 F_s on the ep>0 branch).
//
// Modes: sweep | enum <s> <Bfrom> <Bto> | enummerge | factor | certify | collide
// All sweep/enum/certify arithmetic exact BigInt; floats only for classification/cross-checks.

const { model_points, box5, cipow } = require('./model.js');
const fs = require('fs');

function sOf(A, B) { return Math.round(Math.PI / (2 * Math.atan(B / A))); }
function epSign(A, B, s) {
  const re = cipow([BigInt(A), BigInt(B)], s)[0];
  if (re === 0n) throw new Error('ep=0 impossible (Niven)');
  return re < 0n ? 1 : -1;
}
function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

function forms(A, B, s, k) {
  const N = BigInt(A * A + B * B), Ab = BigInt(A), Bb = BigInt(B);
  const AA = BigInt(A * A), BB = BigInt(B * B);
  const [reSp2, imSp2] = cipow([Ab, Bb], s + 2);
  const g1int = N ** BigInt(k - 1) * (AA - BB + 2n * Ab * Bb);
  const ep = epSign(A, B, s);
  const out = { ep };
  if (ep > 0) { out.box = 2n * imSp2; out.minV = -2n * reSp2; }
  else { out.box = reSp2 + imSp2 + g1int; out.minV = 2n * cipow([Ab, Bb], s - 2)[0] * N ** 2n; }
  const [reSm2, imSm2] = cipow([Ab, Bb], s - 2);
  if (ep > 0) {
    out.F4 = 4n * Ab * Bb * N * (reSm2 + imSm2);
    out.X = out.F4;
  } else {
    out.F4 = 2n * (Ab + Bb) * N ** 2n * cipow([Ab, Bb], s - 3)[0];
    out.X = 2n * N * (AA + 2n * Ab * Bb - BB) * reSm2;
  }
  return out;
}

// X family index sets (model_points indexing: apex 0,1; rung r types a,b,c,d at 4r-2,4r-1,4r,4r+1).
// canonical {r(k-3)a, r(k-2)a, r(k-1)a, r(k-1)b, rk b}; orbit under x-mirror (+2) and y-mirror.
function xsets(k) {
  if (k < 4) throw new Error('X family needs k>=4 (s>=6)');
  const S1 = [4 * k - 14, 4 * k - 10, 4 * k - 6, 4 * k - 5, 4 * k - 1];
  const S2 = S1.map(i => i + 2);
  const S3 = [4 * k - 13, 4 * k - 9, 4 * k - 5, 4 * k - 6, 4 * k - 2];
  const S4 = S3.map(i => i + 2);
  return [S1, S2, S3, S4];
}

// ---------------- sweep ----------------
function sweep() {
  const stats = { n: 0, byCase: {}, xsetPin: 0, boxGtX: 0, boxGtMinV: 0, boxGtF4: 0,
    epPosXeqF4: 0, epNegXNidentity: 0, collideMinVF4: 0, fsIdentity: 0, floatOK: 0 };
  let minMargin = null, minMarginRel = 1;
  const samples = [];
  for (let B = 1; B <= 60; B++) for (let A = B + 1; A <= 1200; A++) {
    if (gcd(A, B) !== 1) continue;
    const s = sOf(A, B);
    if (s % 2 !== 0 || s < 6 || s > 30) continue;
    const k = s / 2 + 1;
    const f = forms(A, B, s, k);
    const pts = model_points(k, A, B);
    const M = BigInt(A * A + B * B) ** BigInt(k);
    stats.n++; stats.byCase[f.ep > 0 ? 'epPos' : 'epNeg'] = (stats.byCase[f.ep > 0 ? 'epPos' : 'epNeg'] || 0) + 1;
    // X-set pin: box5 of the 4 X-family sets === X integer form
    let pin = true;
    for (const S of xsets(k)) { if (box5(pts, S) !== f.X) pin = false; }
    if (pin) stats.xsetPin++;
    if (f.box > f.X) stats.boxGtX++;
    if (f.box > f.minV) stats.boxGtMinV++;
    if (f.box > f.F4) stats.boxGtF4++;
    if (f.minV === f.F4) stats.collideMinVF4++;
    if (f.ep > 0) {
      // Fs identity: minV - F4 = -2*Fs
      const P = cipow([BigInt(A), BigInt(B)], s - 2);
      const Ab = BigInt(A), Bb = BigInt(B);
      const C1 = BigInt(A)**4n + 2n*BigInt(A)**3n*Bb - 6n*BigInt(A*A)*BigInt(B*B) + 2n*Ab*BigInt(B)**3n + BigInt(B)**4n;
      const D1 = 2n*Ab*Bb*(BigInt(A*A) - 3n*BigInt(B*B));
      const Fs = P[0]*C1 - P[1]*D1;
      if (f.minV - f.F4 === -2n*Fs) stats.fsIdentity++;
    } else {
      if (f.X * BigInt(A*A+B*B) === f.minV * BigInt(A*A+2*A*B-B*B)) stats.epNegXNidentity++;
    }
    // float cross-check
    const phi = Math.atan(B / A), e = Math.abs(s * phi - Math.PI / 2);
    const g = x => Math.sin(x) + Math.cos(x);
    const Xfl = f.ep > 0 ? 2*Math.sin(2*phi)*g((s-2)*phi) : 2*Math.cos((s-2)*phi)*g(2*phi);
    if (Math.abs(Number(f.X)/Number(M) - Xfl) <= 1e-11*Math.max(1,Math.abs(Xfl))) stats.floatOK++;
    const m = f.box - f.X;
    if (minMargin === null || m < minMargin) minMargin = m;
    const mr = Number(m)/Number(f.box);
    if (mr < minMarginRel) minMarginRel = mr;
    if (samples.length < 30) samples.push({A,B,s,ep:f.ep,box:f.box.toString(),X:f.X.toString(),minV:f.minV.toString(),F4:f.F4.toString()});
  }
  const nP = stats.byCase.epPos||0, nN = stats.byCase.epNeg||0;
  const out = {
    generated: 'thirdrank.js sweep', allOK: stats.n>0 && stats.xsetPin===stats.n && stats.boxGtX===stats.n
      && stats.boxGtMinV===stats.n && stats.boxGtF4===stats.n && stats.collideMinVF4===0
      && stats.epPosXeqF4===0 /*placeholder replaced below*/ ? false : false,
    domain: 'rational B<=60, A<=1200, gcd=1, even s in [6,30] (9154 spots, K2686-matching)',
    ...stats,
    minMarginAbs: minMargin===null?null:minMargin.toString(), minMarginRel,
    claims: [
      'X-set pin: box5 of all 4 X-family sets === X integer form on every spot (ground truth)',
      'Theorem XV: box_q0 > X on every spot (both branches, BigInt)',
      'ep>0: X === F4 (integer identity by construction; pin confirms X family achieves F4)',
      'ep<0: X*N === minV*(A^2+2AB-B^2) (X = minV * g(2phi)) on every spot',
      'collision hunt: minV === F4 never (0 spots)',
      'Fs identity: minV - F4 === -2*Fs (ep>0) on every spot',
    ],
    samples,
  };
  out.allOK = stats.n>0 && stats.xsetPin===stats.n && stats.boxGtX===stats.n && stats.boxGtMinV===stats.n
    && stats.boxGtF4===stats.n && stats.collideMinVF4===0 && stats.fsIdentity===nP
    && stats.epNegXNidentity===nN && stats.floatOK===stats.n;
  fs.writeFileSync('outputs/third-sweep.json', JSON.stringify(out));
  console.log(JSON.stringify({n:out.n, byCase:out.byCase, xsetPin:out.xsetPin, boxGtX:out.boxGtX,
    collide:out.collideMinVF4, fsId:out.fsIdentity, xNid:out.epNegXNidentity, floatOK:out.floatOK,
    minMarginRel:out.minMarginRel, allOK:out.allOK}));
}

// ---------------- enum ----------------
function enumRun(s, Bfrom, Bto) {
  const dom = s===6?[40,400] : s===8?[40,400] : s===10?[25,250] : s===12?[12,120] : [8,80];
  const Bmax = dom[0], Amax = dom[1];
  const res = { s, Bfrom, Bto: Math.min(Bto,Bmax), spots: 0, secondLaw: 0, thirdLaw: 0, boxGtThird: 0,
    achieved: 0, dLtMinV: 0, q0RankGe4: 0, noCollide: 0, xAchievers: 0, xAchieverFail: 0, xF4collide: 0, thirdEqMax: 0, thirdEqX: 0, thirdEqF4: 0, thirdEqMinV: 0 };
  for (let B = Bfrom; B <= Math.min(Bto, Bmax); B++) for (let A = B + 1; A <= Amax; A++) {
    if (gcd(A, B) !== 1 || sOf(A, B) !== s) continue;
    const k = s / 2 + 1;
    const f = forms(A, B, s, k);
    const pts = model_points(k, A, B);
    const n = pts.length;
    const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
    const XS = xsets(k).map(S => S.slice().sort((a,b)=>a-b).join(',')).sort();
    const counts = new Map(); // boxval -> count
    const targetSets = new Map(); // boxval -> [index sets] for minV/F4/X
    for (const tv of [f.minV, f.F4, f.X]) if (!targetSets.has(tv)) targetSets.set(tv, []);
    for (let a = 0; a < n - 4; a++) for (let b = a + 1; b < n - 3; b++)
      for (let c = b + 1; c < n - 2; c++) for (let d = c + 1; d < n - 1; d++)
        for (let e2 = d + 1; e2 < n; e2++) {
          let ulo = U[a], uhi = ulo, vlo = V[a], vhi = vlo;
          for (const i of [b, c, d, e2]) {
            if (U[i] < ulo) ulo = U[i]; else if (U[i] > uhi) uhi = U[i];
            if (V[i] < vlo) vlo = V[i]; else if (V[i] > vhi) vhi = V[i];
          }
          const us = uhi - ulo, vs = vhi - vlo, bx = us > vs ? us : vs;
          counts.set(bx, (counts.get(bx) || 0) + 1);
          const arr = targetSets.get(bx);
          if (arr && arr.length < 64) arr.push([a,b,c,d,e2].sort((x,y)=>x-y).join(','));
        }
    const vals = [...counts.keys()].sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
    const D = vals[0], second = vals[1], third = vals[2];
    res.spots++;
    const secondExpect = f.F4 < f.minV ? f.F4 : f.minV;
    if (second === secondExpect) res.secondLaw++;
    const thirdExpect = f.ep > 0 ? (f.F4 > f.minV ? f.F4 : f.minV) : (f.F4 < f.X ? f.F4 : f.X);
    if (third === thirdExpect) res.thirdLaw++;
    if (f.box > third) res.boxGtThird++;
    if (vals.includes(f.minV) && vals.includes(f.F4) && vals.includes(f.X)) res.achieved++;
    if (D < f.minV) res.dLtMinV++;
    if (vals.filter(v => v < f.box).length >= 3) res.q0RankGe4++;
    if (f.minV !== f.F4) res.noCollide++;
    // third achiever structure
    if (f.F4 === f.X) res.xF4collide++;
    if (third === f.X) {
      res.thirdEqX++;
      const got = (targetSets.get(f.X) || []).sort();
      if (got.length === 4 && got.every((sig, i) => sig === XS[i])) res.xAchievers++;
      else if (f.F4 !== f.X) res.xAchieverFail++;
    } else if (third === f.F4) res.thirdEqF4++;
    else if (third === f.minV) res.thirdEqMinV++;
    const mx = f.F4 > f.minV ? f.F4 : f.minV;
    if (third === mx) res.thirdEqMax++;
  }
  fs.appendFileSync('outputs/third-enum.jsonl', JSON.stringify(res) + '\n');
  console.log(JSON.stringify({ s, spots: res.spots, secondLaw: res.secondLaw, thirdLaw: res.thirdLaw,
    boxGtThird: res.boxGtThird, q0RankGe4: res.q0RankGe4, xAchievers: res.xAchievers,
    ok: res.spots>0 && res.secondLaw===res.spots && res.thirdLaw===res.spots && res.boxGtThird===res.spots
        && res.achieved===res.spots && res.q0RankGe4===res.spots && res.noCollide===res.spots }));
}

function enumMerge() {
  const lines = fs.readFileSync('outputs/third-enum.jsonl', 'utf8').trim().split('\n').map(JSON.parse);
  const byS = {};
  for (const r of lines) {
    byS[r.s] = byS[r.s] || { s: r.s, spots: 0, secondLaw: 0, thirdLaw: 0, boxGtThird: 0, achieved: 0,
      dLtMinV: 0, q0RankGe4: 0, noCollide: 0, xAchievers: 0, xAchieverFail: 0, xF4collide: 0, thirdEqMax: 0, thirdEqX: 0, thirdEqF4: 0, thirdEqMinV: 0, chunks: [] };
    const t = byS[r.s];
    for (const key of ['spots','secondLaw','thirdLaw','boxGtThird','achieved','dLtMinV','q0RankGe4','noCollide','xAchievers','xAchieverFail','xF4collide','thirdEqMax','thirdEqX','thirdEqF4','thirdEqMinV']) t[key] += r[key];
    t.chunks.push([r.Bfrom, r.Bto]);
  }
  for (const t of Object.values(byS)) {
    t.thirdLawOK = t.thirdLaw === t.spots;
    t.xAchieversOK = t.xAchievers + t.xAchieverFail === t.thirdEqX && t.xAchieverFail === 0;
    t.allOK = t.spots>0 && t.secondLaw===t.spots && t.thirdLaw===t.spots && t.boxGtThird===t.spots
      && t.achieved===t.spots && t.dLtMinV===t.spots && t.q0RankGe4===t.spots && t.noCollide===t.spots
      && t.xAchieversOK;
  }
  const out = {
    generated: 'thirdrank.js enum + enummerge',
    allOK: Object.values(byS).every(t => t.allOK) && Object.keys(byS).length >= 4,
    domain: 's=6,8: B<=40 A<=400; s=10: B<=25 A<=250 (K2686 762-spot domain); s=12: B<=12 A<=120 (NEW); full C(n,5)',
    byS: Object.values(byS).sort((a, b) => a.s - b.s),
    claims: [
      'second = min{minV, F4} (K2682 law re-verified, exact BigInt)',
      'third-value law (NEW): third = max{minV,F4} (ep>0) / min{F4,X} (ep<0), exact BigInt, all spots',
      'box_q0 > third (K2686 re-verified); q0 rank among distinct values >= 4 on all spots',
      'minV, F4, X are all achieved values; D < minV; minV != F4 (no collision)',
      'when third = X: the achievers are exactly the 4 X-family sets (canonical sig match)',
    ],
  };
  fs.writeFileSync('outputs/third-enum.json', JSON.stringify(out));
  console.log(JSON.stringify({ allOK: out.allOK, byS: out.byS.map(t => ({ s: t.s, spots: t.spots, thirdLawOK: t.thirdLawOK, xA: t.xAchievers, tX: t.thirdEqX, tF4: t.thirdEqF4, tMinV: t.thirdEqMinV, tMax: t.thirdEqMax, allOK: t.allOK })) }));
}

// ---------------- factor ----------------
function factor() {
  const g = x => Math.sin(x) + Math.cos(x);
  const f = x => Math.sin(x) - Math.cos(x);
  const TOL = 1e-12;
  const res = { grid: 0, zId: 0, wLtZ: 0, diffId: 0, posOK: 0, wBoundOK: 0, boxGt1: 0, eppF4id: 0, maxErr: 0 };
  for (let s = 6; s <= 30; s += 2) {
    for (const branch of ['neg', 'pos']) {
      const lo = branch === 'neg' ? Math.PI / (2 * s + 1) : Math.PI / (2 * s);
      const hi = branch === 'neg' ? Math.PI / (2 * s) : Math.PI / (2 * s - 1);
      for (let i = 0; i < 24; i++) {
        const phi = lo + (hi - lo) * (i + 0.5) / 24;
        const ep = s * phi - Math.PI / 2, e = Math.abs(ep);
        const delta = (s + 2) * phi - Math.PI / 2; // = 2phi-e (ep<0), = e+2phi (ep>0)
        // z/w sets of the X family
        const zset = [f((s-4)*phi), f((s-2)*phi), f(s*phi), g(s*phi), g((s+2)*phi)];
        const wset = [g((s-4)*phi), g((s-2)*phi), g(s*phi), f(s*phi), f((s+2)*phi)];
        const rng = a => Math.max(...a) - Math.min(...a);
        const zr = rng(zset), wr = rng(wset);
        const Xf = ep > 0 ? 2*Math.sin(2*phi)*g((s-2)*phi) : 2*Math.cos((s-2)*phi)*g(2*phi);
        res.grid++;
        let err = Math.abs(zr - Xf); if (err < TOL) res.zId++;
        if (wr <= zr + 1e-15) res.wLtZ++;
        if (ep > 0) {
          // F4 form identity: g((s-2)phi) = g(2phi - e)
          const e2 = Math.abs(2*Math.sin(2*phi)*g(2*phi-e) - Xf); if (e2 < TOL) res.eppF4id++;
          err = Math.max(err, e2);
        } else {
          // Theorem XV difference identity
          const boxq = Math.cos(delta) - Math.sin(delta) + g(2*phi);
          const diff = boxq - Xf;
          const id = Math.cos(delta) - Math.sin(delta) + g(2*phi) * (1 - 2*Math.sin(e + 2*phi));
          err = Math.max(err, Math.abs(diff - id));
          if (Math.abs(diff - id) < TOL) res.diffId++;
          if (diff > 0.18) res.posOK++;
          // w-range bound and box_q0 > 1
          if (wr <= Math.SQRT2 - (Math.cos(e) - Math.sin(e)) + 1e-15 && wr < 1) res.wBoundOK++;
          if (boxq > 1) res.boxGt1++;
        }
        if (err > res.maxErr) res.maxErr = err;
      }
    }
  }
  const nNeg = 13 * 24, nPos = 13 * 24;
  const out = {
    generated: 'thirdrank.js factor', allOK: res.maxErr < TOL && res.zId === res.grid && res.wLtZ === res.grid
      && res.eppF4id === nPos && res.diffId === nNeg && res.posOK === nNeg && res.wBoundOK === nNeg && res.boxGt1 === nNeg,
    tol: TOL, ...res,
    claims: [
      'z-range of X family = closed form (max/min element identification confirmed on grid)',
      'w-range <= z-range on the whole grid (box_X = z-range * M)',
      'ep>0: X/M = 2 sin2phi g((s-2)phi) = 2 sin2phi g(2phi-e) = F4/M (K2682 form)',
      'ep<0: (box_q0 - X)/M = cos(delta)-sin(delta) + g(2phi)(1 - 2 sin(e+2phi)) (Theorem XV identity)',
      'ep<0: difference > 0.18 on grid; w-range <= sqrt2-(cos e - sin e) < 1 < box_q0/M',
    ],
  };
  fs.writeFileSync('outputs/third-factor.json', JSON.stringify(out));
  console.log(JSON.stringify({ allOK: out.allOK, grid: res.grid, maxErr: res.maxErr, zId: res.zId, wLtZ: res.wLtZ, diffId: res.diffId, eppF4id: res.eppF4id, posOK: res.posOK, wBoundOK: res.wBoundOK }));
}

// ---------------- certify ----------------
function certify() {
  const F = (n, d) => [BigInt(n), BigInt(d)];
  const fadd = (a, b) => [a[0] * b[1] + b[0] * a[1], a[1] * b[1]];
  const fsub = (a, b) => [a[0] * b[1] - b[0] * a[1], a[1] * b[1]];
  const fmul = (a, b) => [a[0] * b[0], a[1] * b[1]];
  const flt = (a, b) => a[0] * b[1] < b[0] * a[1];
  const fgt = (a, b) => b[0] * a[1] < a[0] * b[1];
  function atanBounds(xNum, xDen, N) {
    let sum = F(0n, 1n);
    let xp = F(BigInt(xNum), BigInt(xDen));
    const x2 = fmul(xp, xp);
    for (let n = 0; n <= N; n++) {
      const term = [xp[0], xp[1] * BigInt(2 * n + 1)];
      sum = (n % 2 === 0) ? fadd(sum, term) : fsub(sum, term);
      xp = fmul(xp, x2);
    }
    const err = [xp[0], xp[1] * BigInt(2 * N + 3)];
    return { lo: fsub(sum, err), hi: fadd(sum, err) };
  }
  const a12 = atanBounds(1, 2, 14), a13 = atanBounds(1, 3, 10);
  const piLo = fmul(fadd(a12.lo, a13.lo), F(4n, 1n));
  const piHi = fmul(fadd(a12.hi, a13.hi), F(4n, 1n));
  const checks = {};
  checks.pi_gt_333_106 = fgt(piLo, F(333n, 106n));
  checks.pi_lt_355_113 = flt(piHi, F(355n, 113n));
  // sin upper bound: sin x < x - x^3/6 + x^5/120 for x in (0,1] (alternating, decreasing terms)
  const sinUB = x => { const x2 = fmul(x, x), x3 = fmul(x2, x), x5 = fmul(x3, x2);
    return fadd(fsub(x, [x3[0], x3[1] * 6n]), [x5[0], x5[1] * 120n]); };
  const cosUB = x => { const x2 = fmul(x, x), x4 = fmul(x2, x2);
    return fadd(fsub(F(1n, 1n), [x2[0], x2[1] * 2n]), [x4[0], x4[1] * 24n]); };
  const cosLB = x => { const x2 = fmul(x, x); return fsub(F(1n, 1n), [x2[0], x2[1] * 2n]); };
  // 1) 5pi/26 < 1775/2938 (via pi < 355/113) and sin(5pi/26) < 5685/10000
  checks.c1_5pi26_lt_x = flt(fmul(F(5n, 26n), piHi), F(1775n, 2938n));
  checks.c1_x_lt_1 = flt(F(1775n, 2938n), F(1n, 1n));
  checks.c1_sin_lt_5685_10000 = flt(sinUB(F(1775n, 2938n)), F(5685n, 10000n));
  // 2) g(2phi) upper bound: 2phi < pi/s <= pi/6 < pi/4, g increasing on (0,pi/4),
  //    g(pi/6) = (1+sqrt3)/2 < 1367/1000  (sqrt3 < 1734/1000)
  checks.c2_sqrt3_lt_17339_10000 = 17339n * 17339n > 3n * 10000n * 10000n;
  checks.c2_gmax_lt_1367_1000 = flt(fadd(F(1n, 1n), F(17339n, 10000n)), fmul(F(2n, 1n), F(1367n, 1000n)));
  // 3) sqrt3 > 1.732 -> (sqrt3-1)/2 > 366/1000
  checks.c3_sqrt3_gt_1732 = 1732n * 1732n < 3n * 1000n * 1000n;
  // 4) s=6 chain product: (1367/1000)*(1370/10000) < 3660000/10^7 with margin > 1700000/10^7
  checks.c4_prod_lt = 1367n * 1370n < 3660000n;
  checks.c4_margin_gt_017 = 3660000n - 1367n * 1370n > 1700000n;
  // 5) pi/26 < 355/2938; cos(pi/26)-sin(pi/26) > 87/100
  checks.c5_pi26_lt_x = flt(fmul(F(1n, 26n), piHi), F(355n, 2938n));
  checks.c5_cosminus_sin_gt_87_100 = fgt(fsub(cosLB(F(355n, 2938n)), F(355n, 2938n)), F(87n, 100n));
  // 6) sqrt2 < 1.415 and 1.415 - 0.87 < 1
  checks.c6_sqrt2_lt_1415 = 2n * 1000n * 1000n < 1415n * 1415n;
  checks.c6_diff_lt_1 = flt(fsub(F(1415n, 1000n), F(87n, 100n)), F(1n, 1n));
  // 8) s>=8 chain: 1-2sin(e+2phi) > 0 (e+2phi <= 5pi/(2(2s+1)) <= 5pi/34 < pi/6),
  //    so D/M > cos(delta)-sin(delta) > cos(pi/8)-sin(pi/8) > 54/100
  checks.c8_pi8_lt_393_1000 = flt(fmul(F(1n, 8n), piHi), F(393n, 1000n));
  const cosLB2 = x => { const x2 = fmul(x, x), x4 = fmul(x2, x2), x6 = fmul(x4, x2);
    return fsub(fadd(fsub(F(1n, 1n), [x2[0], x2[1] * 2n]), [x4[0], x4[1] * 24n]), [x6[0], x6[1] * 720n]); };
  checks.c8_cosminus_sin_gt_54_100 = fgt(fsub(cosLB2(F(393n, 1000n)), sinUB(F(393n, 1000n))), F(54n, 100n));
  // 7) integer side conditions (s >= 6 even)
  { let ok = true;
    for (let s = 6; s <= 400; s += 2) {
      if (!(2 * s + 1 >= 13)) ok = false;         // 2pi/(2s+1) <= 2pi/13
      if (!(2 * (2 * s + 1) >= 26)) ok = false;    // e < pi/(2(2s+1)) <= pi/26
      if (!(s >= 6)) ok = false;                   // pi/s <= pi/6 < pi/4
      if (!(5 * 2 < 26)) ok = false;               // 5pi/26 < pi/2
      if (!(2 * 4 < 13)) ok = false;               // 2pi/13 < pi/4
      if (!(9 * 2 < 26)) ok = false;               // 9pi/26 < pi/2 (w-set g bound)
      if (s >= 8 && !(2 * s + 1 >= 17)) ok = false; // 5pi/(2(2s+1)) <= 5pi/34 < pi/6 (s>=8)
      if (s >= 8 && !(5 * 6 < 2 * (2 * s + 1))) ok = false; // 5/(2(2s+1)) < 1/6 (s>=8)
      if (s >= 8 && !(s >= 8)) ok = false;         // pi/s <= pi/8 (s>=8)
    }
    checks.c7_integers = ok; }
  const allOK = Object.values(checks).every(Boolean);
  const out = {
    generated: 'thirdrank.js certify', allOK, checks,
    usage: [
      'Theorem XV ep<0: box_q0/M - X/M = cos(delta)-sin(delta) + g(2phi)(1-2sin(e+2phi))',
      '  s=6: 1-2sin(e+2phi) >= -(2sin(5pi/26)-1) > -1370/10000 (e+2phi = pi/2-4phi < 5pi/26),',
      '        g(2phi) < g(pi/6) = (1+sqrt3)/2 < 1367/1000 (2phi < pi/s = pi/6),',
      '        cos(delta)-sin(delta) > cos(pi/6)-sin(pi/6) = (sqrt3-1)/2 > 366/1000 (delta < pi/6),',
      '        D/M > 366/1000 - 1367*1370/10^7 = 1787210/10^7 > 0.178 > 0',
      '  s>=8: 1-2sin(e+2phi) > 0 (e+2phi <= 5pi/(2(2s+1)) <= 5pi/34 < pi/6),',
      '        D/M > cos(delta)-sin(delta) > cos(pi/8)-sin(pi/8) > 54/100 > 0 (delta < pi/s <= pi/8)',
      'w-range <= sqrt2 - (cos e - sin e) <= 1.415 - 0.87 = 0.545 < 1 <= g(2phi) <= box_q0/M',
      '  (all w-set elements >= cos e - sin e: g >= 1 on [0, pi/2], arguments < pi/2)',
      'integer conditions: e <= pi/(2(2s+1)) <= pi/26, delta < pi/s <= pi/6, 2phi < pi/s <= pi/6',
    ],
  };
  fs.writeFileSync('outputs/third-certify.json', JSON.stringify(out));
  console.log(JSON.stringify(out));
}

// ---------------- collide (Fs identity + collision hunt + mod-p certificates) ----------------
function collide() {
  // part 1: Fs identity on ep>0 spots (small domain)
  let fsId = 0, fsN = 0;
  for (let B = 1; B <= 30; B++) for (let A = B + 1; A <= 600; A++) {
    if (gcd(A, B) !== 1) continue;
    const s = sOf(A, B);
    if (s % 2 !== 0 || s < 6 || s > 30) continue;
    if (epSign(A, B, s) < 0) continue;
    const k = s / 2 + 1;
    const f = forms(A, B, s, k);
    const Ab = BigInt(A), Bb = BigInt(B);
    const P = cipow([Ab, Bb], s - 2);
    const C1 = Ab**4n + 2n*Ab**3n*Bb - 6n*Ab*Ab*Bb*Bb + 2n*Ab*Bb**3n + Bb**4n;
    const D1 = 2n*Ab*Bb*(Ab*Ab - 3n*Bb*Bb);
    const Fs = P[0]*C1 - P[1]*D1;
    fsN++;
    if (f.minV - f.F4 === -2n*Fs) fsId++;
  }
  // part 2: collision hunt minV === F4 (extended domain, even s in [6,60])
  let huntN = 0, huntCollide = 0;
  for (let B = 1; B <= 100; B++) for (let A = B + 1; A <= 2000; A++) {
    if (gcd(A, B) !== 1) continue;
    const s = sOf(A, B);
    if (s % 2 !== 0 || s < 6 || s > 60) continue;
    const k = s / 2 + 1;
    const f = forms(A, B, s, k);
    huntN++;
    if (f.minV === f.F4) huntCollide++;
  }
  // part 3: mod-p certificates for even s in [6,300]
  const certs = []; const noCert = [];
  const primes = [];
  { let p = 3; while (p <= 2000) { let isP = true;
      for (let q = 2; q * q <= p; q++) if (p % q === 0) { isP = false; break; }
      if (isP) primes.push(p); p += 2; } }
  for (let s = 6; s <= 300; s += 2) {
    let cert = null;
    for (const p of primes) {
      let rootless = true;
      for (let t = 0; t < p; t++) {
        // (1+t i)^(s-2) mod p
        let x = 1, y = 0;
        for (let i = 0; i < s - 2; i++) { const nx = (x - t * y) % p, ny = (t * x + y) % p; x = nx; y = ny; }
        // C1 = 1+2t-6t^2+2t^3+t^4 mod p; D1 = 2t(1-3t^2) mod p
        const t2 = (t*t) % p, t3 = (t2*t) % p, t4 = (t3*t) % p;
        const c1 = (((1 + 2*t) % p - (6*t2) % p + 2*t3 + t4) % p + 2*p) % p;
        const d1 = (2*t*(1 - 3*t2) % p + 2*p) % p;
        const fval = ((x*c1 - y*d1) % p + 2*p) % p;
        if (fval === 0) { rootless = false; break; }
      }
      if (rootless) { cert = p; break; }
    }
    if (cert) certs.push({ s, p: cert }); else noCert.push(s);
  }
  const out = {
    generated: 'thirdrank.js collide', allOK: fsId === fsN && huntCollide === 0 && noCert.length === 0,
    fsIdentity: { n: fsN, ok: fsId },
    collisionHunt: { domain: 'even s in [6,60], B<=100, A<=2000, gcd=1', n: huntN, collisions: huntCollide },
    modpCertificates: { range: 'even s in [6,300]', primesTried: 'p <= 2000', certs, noCert },
    claims: [
      'Fs identity: minV - F4 = -2*Fs exact on all ep>0 spots (Fs = Re((A+Bi)^(s-2))*C1 - Im(...)*D1)',
      'collision minV = F4 never observed (0 of huntN spots)',
      'mod-p certificate: for each even s in [6,300] a prime p with f_s(t) != 0 for all t in F_p',
      '  => F_s(A,B) = 0 has no coprime integer solutions for even s in [6,300] (Corollary THIRD unconditional there)',
    ],
  };
  fs.writeFileSync('outputs/third-collide.json', JSON.stringify(out));
  console.log(JSON.stringify({ allOK: out.allOK, fsId: fsId, fsN: fsN, huntN: huntN, huntCollide: huntCollide, nCerts: certs.length, noCert }));
}


// ---------------- nocollide ----------------
// Theorem NOCOLLIDE (unconditional; closes the open Diophantine condition of collide mode
// and makes mod-p certificates unnecessary):
//   F_s(A,B) := Re((A+Bi)^(s-2))*C1 - Im((A+Bi)^(s-2))*D1,
//   C1 = A^4+2A^3B-6A^2B^2+2AB^3+B^4, D1 = 2AB(A^2-3B^2);  exact identity minV - F4 = -2F_s.
//   F_s is homogeneous of degree s+2, so F_s(A,B) = A^(s+2) * F_s(1, B/A).
//   f_s(t) := F_s(1,t) in Z[t] has c0 = F_s(1,0) = 1 and leading coeff Re(i^(s-2)) = +-1
//   (s-2 even => Im(i^(s-2)) = 0, and D1(1,t) = 2t-6t^3 has degree 3 < deg C1(1,t) = 4,
//    so the top coefficient never cancels). Rational root theorem: any rational root of
//   f_s is +-1. If F_s(A,B) = 0 for integers, divide by gcd to get a primitive solution
//   (a,b); b = 0 gives F_s = a^(s+2) != 0, so b >= 1, and then t = b/a in (0,1] is a
//   rational root of f_s when a > b >= 1... t = b/a in (0,1), not +-1. Contradiction.
//   Hence minV != F4 on EVERY spot (0 < B < A), for all even s >= 6, unconditionally.
//   This also explains collide mode's noCert pattern: f_s(1) = 4*Im((1+i)^(s-2)) = 0
//   exactly when s = 2 mod 4, so for those s a root mod p exists for every p (no
//   certificate possible), while s = 0 mod 4 admits certificates. The root t = 1
//   corresponds to the boundary A = B, which is outside the spot domain 0 < B < A.
function nocollide() {
  const S_MAX = 300;
  const res = { sChecked: 0, c0OK: 0, degOK: 0, leadOK: 0, root1OK: 0, rootm1OK: 0,
    dehOK: 0, homoOK: 0, bndOK: 0, bndAgreeOK: 0, allOK: true };
  function binomB(n, k) {
    let r = 1n;
    for (let i = 0; i < k; i++) r = r * BigInt(n - i) / BigInt(i + 1);
    return r;
  }
  function polyMul(p, q) {
    const r = new Array(p.length + q.length - 1).fill(0n);
    for (let i = 0; i < p.length; i++) for (let j = 0; j < q.length; j++) r[i + j] += p[i] * q[j];
    return r;
  }
  function polyEval(p, x) {
    let acc = 0n;
    for (let i = p.length - 1; i >= 0; i--) acc = acc * x + p[i];
    return acc;
  }
  // f_s(t) = F_s(1,t) as a BigInt poly (index = degree).
  function fsPoly(s) {
    const n = s - 2;
    const re = new Array(n + 1).fill(0n), im = new Array(n + 1).fill(0n);
    for (let k = 0; k <= n; k++) {
      const c = binomB(n, k);
      if (k % 4 === 0) re[k] = c; else if (k % 4 === 2) re[k] = -c;
      else if (k % 4 === 1) im[k] = c; else im[k] = -c;
    }
    const t1 = polyMul(re, [1n, 2n, -6n, 2n, 1n]);   // Re * C1(1,t)
    const t2 = polyMul(im, [0n, 2n, 0n, -6n]);        // Im * D1(1,t)
    const f = new Array(Math.max(t1.length, t2.length)).fill(0n);
    for (let i = 0; i < t1.length; i++) f[i] += t1[i];
    for (let i = 0; i < t2.length; i++) f[i] -= t2[i];
    return f;
  }
  // F_s(A,B) from the definition, BigInt exact.
  function fsAB(s, A, B) {
    const n = s - 2;
    let re = 0n, im = 0n;
    for (let k = 0; k <= n; k++) {
      const c = binomB(n, k) * BigInt(A) ** BigInt(n - k) * BigInt(B) ** BigInt(k);
      if (k % 4 === 0) re += c; else if (k % 4 === 2) re -= c;
      else if (k % 4 === 1) im += c; else im -= c;
    }
    const Ab = BigInt(A), Bb = BigInt(B);
    const C1v = Ab**4n + 2n*Ab**3n*Bb - 6n*Ab**2n*Bb**2n + 2n*Ab*Bb**3n + Bb**4n;
    const D1v = 2n*Ab*Bb*(Ab**2n - 3n*Bb**2n);
    return re * C1v - im * D1v;
  }
  for (let s = 6; s <= S_MAX; s += 2) {
    const f = fsPoly(s);
    if (f[0] === 1n) res.c0OK++; else res.allOK = false;
    if (f.length === s + 3) res.degOK++; else res.allOK = false;
    if (f[s + 2] === 1n || f[s + 2] === -1n) res.leadOK++; else res.allOK = false;
    const at1 = polyEval(f, 1n), atm1 = polyEval(f, -1n);
    if ((s % 4 === 2 && at1 === 0n) || (s % 4 === 0 && at1 !== 0n)) res.root1OK++; else res.allOK = false;
    if (atm1 !== 0n) res.rootm1OK++; else res.allOK = false;
    // dehomogenization consistency: f_s(t) = F_s(1,t) at integer points, exact.
    let deh = true;
    for (let t = 0; t <= 4; t++) if (polyEval(f, BigInt(t)) !== fsAB(s, 1, t)) deh = false;
    if (deh) res.dehOK++; else res.allOK = false;
    res.sChecked++;
  }
  // homogeneity F_s(gA,gB) = g^(s+2) F_s(A,B), exact BigInt spot checks.
  let homo = true;
  for (const [A, B, g] of [[2, 1, 3], [3, 2, 2], [5, 1, 7], [7, 2, 3], [4, 3, 5], [9, 4, 2]]) {
    for (const s of [6, 8, 12, 16, 20]) {
      if (fsAB(s, g * A, g * B) !== BigInt(g) ** BigInt(s + 2) * fsAB(s, A, B)) homo = false;
    }
  }
  if (homo) res.homoOK = 9; else res.allOK = false;
  // boundary demo (A,B)=(1,1): Re(z^s)=0 there when s=2 mod 4, so epSign would throw;
  // evaluate BOTH branch closed forms and check they agree, and minV===F4 iff s=2 mod 4.
  let bnd = true, agree = true;
  const bndDetail = [];
  for (const s of [6, 8, 10, 12, 14, 16, 18, 20]) {
    const [reSp2, imSp2] = cipow([1n, 1n], s + 2);
    const [reSm2, imSm2] = cipow([1n, 1n], s - 2);
    const [reSm3] = cipow([1n, 1n], s - 3);
    const N = 2n;
    const minVpos = -2n * reSp2, minVneg = 2n * N * N * reSm2;
    const F4pos = 4n * 1n * 1n * N * (reSm2 + imSm2);
    const F4neg = 2n * 2n * N * N * reSm3;
    if (minVpos !== minVneg || F4pos !== F4neg) agree = false;
    const eq = minVpos === F4pos;
    if (eq !== (s % 4 === 2)) bnd = false;
    bndDetail.push({ s, minV: minVpos.toString(), F4: F4pos.toString(), collide: eq });
  }
  if (bnd) res.bndOK = bndDetail.length; else res.allOK = false;
  if (agree) res.bndAgreeOK = bndDetail.length; else res.allOK = false;
  const out = Object.assign({ mode: 'nocollide', S_MAX, generated: 'thirdrank.js nocollide' }, res, { boundary: bndDetail });
  fs.writeFileSync('outputs/third-nocollide.json', JSON.stringify(out, null, 1));
  console.log(JSON.stringify(Object.assign({}, res, { boundaryFirst: bndDetail.slice(0, 3) })));
}

const mode = process.argv[2];
if (mode === 'sweep') sweep();
else if (mode === 'enum') enumRun(parseInt(process.argv[3]), parseInt(process.argv[4]), parseInt(process.argv[5]));
else if (mode === 'enummerge') enumMerge();
else if (mode === 'factor') factor();
else if (mode === 'certify') certify();
else if (mode === 'collide') collide();
else if (mode === 'nocollide') nocollide();
else console.log('modes: sweep | enum <s> <Bfrom> <Bto> | enummerge | factor | certify | collide | nocollide');
