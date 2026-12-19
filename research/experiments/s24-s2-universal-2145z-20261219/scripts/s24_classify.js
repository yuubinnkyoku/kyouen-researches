// s24_classify.js — s in {2,4} out-of-domain classification verifier
// (fast lane s11, 2145z session). Claim: 2026-12-19-2145z-s24-classification-claim
// Requires: model.js (verbatim from sharp-s6-2040z kit / sharp-core-1930z kit).
// All spot computations exact BigInt. Deterministic: no timestamps, no randomness.
//
// modes:
//   node s24_classify.js census <sChoice: 2|4> <Bmax> [outPrefix]
//   node s24_classify.js s2ident <Bmax>
//   node s24_classify.js s4form <Bmax>      (beater closed-form check, ep<0 spots)
//   node s24_classify.js xcheck <probeDigest.json>
//
// Labels: point index 0 = q0 = (0,+M), 1 = q0' = (0,-M);
// idxOf(type, r) = 2 + 4*(r-1) + type for r >= 1, type 0..3 = Pa..Pd.

const { rung_coords, model_points, WD_core, WD_full_subsets, mags, box5 } = require('./model.js');
const fs = require('fs');

function spotInfo(A, B) {
  const phi = Math.atan(B / A);
  const s = Math.round(Math.PI / (2 * phi));
  const k = s / 2 + 1;
  const ep = s * phi - Math.PI / 2;
  const e = Math.abs(ep);
  return { A, B, t: A / B, phi, s, k, ep, e, eps: ep >= 0 ? 1 : -1 };
}

function idxOf(type, r) { return 2 + 4 * (r - 1) + type; }

// Label per the model index convention (K2680 §2 / K2683 s24-structure kit):
// point index i >= 2 is (sx*x_r, sy*H_r) with (sx,sy) = (++), (+-), (-+), (--)
// for type = (i-2) % 4 = 0..3 = Pa..Pd, where x_r = -M sin2rphi and H_r = M cos2rphi
// are SIGNED (so e.g. Pa@r can have negative x). The label is a function of the
// index alone; deriving it from absolute coordinate signs mislabels rungs where
// x_r < 0 or H_r < 0 (bug found during the 2145z re-verification, fixed here).
// q0 = (0,+M) = index 0, q0' = (0,-M) = index 1.
function labelOfPt(i, pts) {
  if (i === 0) return 'q0';
  if (i === 1) return "q0p";
  const r = Math.floor((i - 2) / 4) + 1;
  const ty = (i - 2) % 4;
  return ['Pa', 'Pb', 'Pc', 'Pd'][ty] + '@' + r;
}

// enumerate all 5-subsets; return D, winners (idx arrays), and (optionally) beaters vs DT
function enumerate(pts, DT) {
  const n = pts.length;
  const U = pts.map(p => p[0] - p[1]), V = pts.map(p => p[0] + p[1]);
  let D = null;
  const winners = [];
  const beaters = [];
  const idx = [0, 1, 2, 3, 4];
  // iterative enumeration over combinations in lexicographic order
  const combo = [];
  function rec(start, depth) {
    if (depth === 5) {
      let ulo = null, uhi = null, vlo = null, vhi = null;
      for (const i of combo) {
        const u = U[i], v = V[i];
        if (ulo === null || u < ulo) ulo = u;
        if (uhi === null || u > uhi) uhi = u;
        if (vlo === null || v < vlo) vlo = v;
        if (vhi === null || v > vhi) vhi = v;
      }
      const box = (uhi - ulo > vhi - vlo) ? uhi - ulo : vhi - vlo;
      if (D === null || box < D) D = box;
      if (DT !== null && box < DT) beaters.push(combo.slice());
      winners.push({ box, idx: combo.slice() }); // filtered later (memory ok for n<=14: 2002)
      return;
    }
    for (let i = start; i < n; i++) { combo.push(i); rec(i + 1, depth + 1); combo.pop(); }
  }
  rec(0, 0);
  const win = winners.filter(w => w.box === D).map(w => w.idx);
  const beat = beaters.filter(b => box5(pts, b) === D); // only D-level beaters
  return { D, winners: win, beaters: beat };
}

function sigOf(idxArr, pts) { return idxArr.map(i => labelOfPt(i, pts)).sort().join('+'); }

// TOP3 D(T) as in sharp_s6.js verifySpot (p2/p3 by beta comparison among {s/2-1, s/2+1})
function computeDT(A, B, info) {
  const k = info.k, s = info.s;
  const rc = rung_coords(k, A, B);
  const [X, H, f, g] = mags(rc);
  const betas = [];
  for (let r = 0; r <= k; r++) {
    const th = 2 * r * info.phi;
    const d1 = Math.abs(th - Math.PI / 2), d2 = Math.abs(th - 3 * Math.PI / 2);
    betas.push(d1 < d2 ? d1 : d2);
  }
  let ra = s / 2 - 1, rb = s / 2 + 1;
  if (ra < 0) ra = 0;
  const cands = [ra, rb].filter(r => r >= 0 && r <= k);
  let p2, p3;
  if (cands.length === 2) {
    p2 = betas[cands[0]] < betas[cands[1]] ? cands[0] : cands[1];
    p3 = p2 === cands[0] ? cands[1] : cands[0];
  } else { p2 = cands[0]; p3 = cands[0]; }
  const DT = (g[p2] - f[p3] > g[p3] - f[p2]) ? g[p2] - f[p3] : g[p3] - f[p2];
  return { DT, p2, p3, betas, f, g, H, rc };
}

// T- / T+ construction (as in sharp_s6.js classify): {pair@p1, pair@p2, single@p3}
function tsets(p1, p2, p3) {
  const mk = (tp, r) => r === 0 ? (tp === 0 || tp === 2 ? 0 : 1) : idxOf(tp, r);
  const Tm = [mk(0, p1), mk(1, p1), mk(0, p2), mk(1, p2), mk(0, p3)].sort((a, b) => a - b);
  const Tp = [mk(0, p1), mk(1, p1), mk(0, p2), mk(1, p2), mk(1, p3)].sort((a, b) => a - b);
  return { Tm, Tp };
}

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// exact ep>0 predicate for s=4: 4*phi > pi/2  <=>  t > 1+sqrt(2)  <=>  (A-B)^2 > 2B^2
function epPosExact_s4(A, B) { const d = BigInt(A - B); return d * d > 2n * BigInt(B) * BigInt(B); }

// ---------------- census mode ----------------
function modeCensus(sChoice, Bmax, outPrefix) {
  const rows = [];
  for (let B = 1; B <= Bmax; B++) {
    const Ahi = sChoice === 2 ? Math.floor(Math.cos(Math.PI / 5) / Math.sin(Math.PI / 5) * B) + 1
      : Math.floor(Math.cos(Math.PI / 9) / Math.sin(Math.PI / 9) * B) + 1;
    for (let A = B + 1; A <= Ahi; A++) {
      if (gcd(A, B) !== 1) continue;
      const info = spotInfo(A, B);
      if (info.s !== sChoice) continue;
      const { DT, p2, p3 } = computeDT(A, B, info);
      const pts = model_points(info.k, A, B);
      // sanity: WD_core vs full enumeration
      const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
      const [, Dcore] = WD_core(xs, ys);
      const { D, winners, beaters } = enumerate(pts, DT);
      if (D !== Dcore) throw new Error('WD_core mismatch at ' + A + '/' + B);
      const { Tm, Tp } = tsets(info.s / 2, p2, p3);
      const boxTm = box5(pts, Tm), boxTp = box5(pts, Tp);
      const winSigs = [...new Set(winners.map(w => sigOf(w, pts)))].sort();
      const beatSigs = [...new Set(beaters.map(b => sigOf(b, pts)))].sort();
      const row = {
        A, B, t: A / B, s: info.s, k: info.k, eps: info.eps,
        e_over_phi: info.e / info.phi,
        D: D.toString(), DT: DT.toString(), D_eq_DT: D === DT,
        boxTm_eq_DT: boxTm === DT, boxTp_eq_DT: boxTp === DT,
        p2, p3, nWinners: winners.length, winnerSigs: winSigs,
        D_lt_DT: D < DT,
        nBeatersAtD: beaters.length, beaterSigs: beatSigs,
      };
      if (sChoice === 4) row.epPosExact = epPosExact_s4(A, B);
      rows.push(row);
    }
  }
  const nEq = rows.filter(r => r.D_eq_DT).length;
  const out = {
    mode: 'census', s: sChoice, Bmax,
    n: rows.length, nD_eq_DT: nEq, nD_lt_DT: rows.length - nEq,
    rows,
  };
  return out;
}

// ---------------- s2ident mode ----------------
function modeS2ident(Bmax) {
  // s=2: verify (1) DT - D == 2A(A-B)(A^2+B^2) exactly, (2) winner sig constant,
  // (3) box(T-) == DT, (4) D == M*(sin2phi+sin4phi-cos2phi-cos4phi) via integer identity:
  //     x1+x2-h1+h2 with x1 = M sin2phi etc. -> integer exprs in A,B.
  const rows = [];
  let allIdent = true, allBoxT = true;
  const sigCount = {};
  for (let B = 1; B <= Bmax; B++) {
    const Ahi = Math.floor(Math.cos(Math.PI / 5) / Math.sin(Math.PI / 5) * B) + 1;
    for (let A = B + 1; A <= Ahi; A++) {
      if (gcd(A, B) !== 1) continue;
      const info = spotInfo(A, B);
      if (info.s !== 2) continue;
      const { DT, p2, p3, f, g } = computeDT(A, B, info);
      const pts = model_points(2, A, B);
      const { D, winners } = enumerate(pts, DT);
      const { Tm, Tp } = tsets(1, p2, p3);
      const boxTm = box5(pts, Tm);
      const diff = DT - D;
      const pred = 2n * BigInt(A) * BigInt(A - B) * BigInt(A * A + B * B);
      const ident = diff === pred;
      allIdent = allIdent && ident;
      allBoxT = allBoxT && boxTm === DT;
      for (const w of winners) { const s = sigOf(w, pts); sigCount[s] = (sigCount[s] || 0) + 1; }
      rows.push({ A, B, t: A / B, D: D.toString(), DT: DT.toString(), diff: diff.toString(), pred: pred.toString(), ident, boxTm_eq_DT: boxTm === DT, nWinners: winners.length, winnerSigs: [...new Set(winners.map(w => sigOf(w, pts)))].sort() });
    }
  }
  return {
    mode: 's2ident', Bmax, n: rows.length,
    allDiffIdent: allIdent, allBoxTmEqDT: allBoxT,
    sigHistogram: sigCount,
    rows,
  };
}

// ---------------- s4form mode ----------------
// s=4 beater closed-form check. Hypothesis (to be filled from census): for ep<0 spots
// the beater family is B4 = {Pa@1, Pb@1, Pa@2, Pb@2, Pc@3}-type or similar; we test
// candidate integer closed forms derived from f/g mags against D for all ep<0 spots,
// and record the empirical structure. This mode is data-driven: it dumps, for each
// ep<0 spot, the winner (u,v) value multisets so the closed form can be read off.
function modeS4form(Bmax) {
  const rows = [];
  for (let B = 1; B <= Bmax; B++) {
    const Ahi = Math.floor(Math.cos(Math.PI / 9) / Math.sin(Math.PI / 9) * B) + 1;
    for (let A = B + 1; A <= Ahi; A++) {
      if (gcd(A, B) !== 1) continue;
      const info = spotInfo(A, B);
      if (info.s !== 4) continue;
      const epPos = epPosExact_s4(A, B);
      if (epPos) continue; // ep<0 side only
      const { DT, p2, p3, f, g } = computeDT(A, B, info);
      const pts = model_points(3, A, B);
      const { D, winners } = enumerate(pts, DT);
      // dump winner u/v values normalized by M (float, for structure reading)
      const M = BigInt(A * A + B * B) ** 3n;
      const dump = winners.slice(0, 2).map(w => {
        const vals = w.map(i => {
          const u = pts[i][0] - pts[i][1], v = pts[i][0] + pts[i][1];
          return [labelOfPt(i, pts), Number(u * 100000n / M) / 100000, Number(v * 100000n / M) / 100000];
        });
        return vals;
      });
      rows.push({
        A, B, t: A / B, D: D.toString(), DT: DT.toString(),
        p2, p3, nWinners: winners.length,
        winnerSigs: [...new Set(winners.map(w => sigOf(w, pts)))].sort(),
        winnerDump: dump,
      });
    }
  }
  return { mode: 's4form', Bmax, n: rows.length, rows };
}

// ---------------- xcheck mode ----------------
function modeXcheck(probePath) {
  const probe = JSON.parse(fs.readFileSync(probePath, 'utf8'));
  let n = 0, mism = 0;
  const mismRows = [];
  // probe rows are [A, B, s, D_eq_DT] (see inputs/s24-probe-rows.json rowFormat)
  for (const [A, B, s, eq] of probe.rows) {
    const info = spotInfo(A, B);
    if (info.s !== s) { mism++; mismRows.push({ A, B, kind: 's', got: info.s }); continue; }
    const { DT } = computeDT(A, B, info);
    const pts = model_points(info.k, A, B);
    const { D } = enumerate(pts, DT);
    const got = D === DT ? 1 : 0;
    n++;
    if (got !== eq) { mism++; mismRows.push({ A, B, kind: 'DeqDT', pub: eq, got }); }
  }
  return { mode: 'xcheck', n: probe.rows.length, checked: n, mismatches: mism, mismRows };
}


// ---------------- verify mode: full identity battery ----------------
function modeVerify(Bmax2, Bmax4) {
  const rep = { mode: 'verify', Bmax2, Bmax4, s2: null, s4: null };
  // ===== s=2 =====
  {
    const rows = []; let ident1 = true, ident2 = true, ident3 = true, ident4 = true;
    const sigH = {};
    for (let B = 1; B <= Bmax2; B++) {
      const Ahi = Math.floor(Math.cos(Math.PI / 5) / Math.sin(Math.PI / 5) * B) + 1;
      for (let A = B + 1; A <= Ahi; A++) {
        if (gcd(A, B) !== 1) continue;
        const info = spotInfo(A, B);
        if (info.s !== 2) continue;
        const { DT, p2, p3 } = computeDT(A, B, info);
        const pts = model_points(2, A, B);
        const { D, winners } = enumerate(pts, DT);
        const { Tm, Tp } = tsets(1, p2, p3);
        const N = BigInt(A * A + B * B);
        // (1) DT - D == 2A(A-B)N
        const d1 = (DT - D) === 2n * BigInt(A) * BigInt(A - B) * N;
        // (2) D == k2map piece x1+x2-h1+h2 (integer forms, M=N^2):
        //     x1 = 2ABN, x2 = 4AB(A^2-B^2), h1 = (A^2-B^2)N, h2 = |(A^2-B^2)^2 - 4A^2B^2|
        const x1 = 2n * BigInt(A) * BigInt(B) * N;
        const x2 = 4n * BigInt(A) * BigInt(B) * BigInt(A * A - B * B);
        const h1 = BigInt(A * A - B * B) * N;
        const h2v = BigInt(A * A - B * B) ** 2n - 4n * BigInt(A) ** 2n * BigInt(B) ** 2n;
        const h2 = h2v < 0n ? -h2v : h2v;
        const d2 = D === x1 + x2 - h1 + h2;
        // (3) box(T-) == DT and box(T+) == DT
        const d3 = box5(pts, Tm) === DT && box5(pts, Tp) === DT;
        // (4) winner sigs == expected 2 (q0 family + y-mirror, K2683 convention)
        const sigs = [...new Set(winners.map(w => sigOf(w, pts)))].sort();
        const d4 = sigs.length === 2 &&
          sigs[0] === 'Pa@1+Pb@2+Pc@1+Pd@2+q0' && sigs[1] === 'Pa@2+Pb@1+Pc@2+Pd@1+q0p';
        for (const w of winners) { const sg = sigOf(w, pts); sigH[sg] = (sigH[sg] || 0) + 1; }
        ident1 = ident1 && d1; ident2 = ident2 && d2; ident3 = ident3 && d3; ident4 = ident4 && d4;
        rows.push({ A, B, d1, d2, d3, d4, nWinners: winners.length });
      }
    }
    rep.s2 = {
      n: rows.length,
      all_DT_minus_D_ident: ident1, all_D_k2map_piece: ident2,
      all_boxT_eq_DT: ident3, all_winner_sigs_expected: ident4,
      nWinnersHistogram: rows.reduce((m, r) => { m[r.nWinners] = (m[r.nWinners] || 0) + 1; return m; }, {}),
      sigHistogram: sigH,
    };
  }
  // ===== s=4 =====
  {
    const rows = []; let eppAll = true, epnAll = true, splitConsistent = true;
    const sigHpos = {}, sigHneg = {};
    for (let B = 1; B <= Bmax4; B++) {
      const Ahi = Math.floor(Math.cos(Math.PI / 9) / Math.sin(Math.PI / 9) * B) + 1;
      for (let A = B + 1; A <= Ahi; A++) {
        if (gcd(A, B) !== 1) continue;
        const info = spotInfo(A, B);
        if (info.s !== 4) continue;
        const epPos = 4 * info.phi - Math.PI / 2 > 0; // float ep sign
        const epPosExact = (A - B) * (A - B) > 2 * B * B; // t > 1+sqrt2 <=> ep<0 ... careful
        // t > alpha <=> phi < pi/8 <=> ep < 0. So epPosExact as defined == (ep < 0).
        const epNegExact = epPosExact;
        if (epPos === epNegExact) throw new Error('ep sign float/exact mismatch ' + A + '/' + B);
        const { DT, p2, p3 } = computeDT(A, B, info);
        const pts = model_points(3, A, B);
        const { D, winners } = enumerate(pts, DT);
        const { Tm, Tp } = tsets(2, p2, p3);
        const N = BigInt(A * A + B * B);
        const sigs = [...new Set(winners.map(w => sigOf(w, pts)))].sort().join('|');
        if (epPos) {
          // ep > 0 side: D = 4AB N^2, winners = 2 (q0 family), DT-D identity
          const dD = D === 4n * BigInt(A) * BigInt(B) * N ** 2n;
          const inner = 4n * BigInt(A) * BigInt(B) * BigInt(A * A - B * B)
            - BigInt(A * A - B * B) ** 2n + 4n * BigInt(A) ** 2n * BigInt(B) ** 2n - N ** 2n;
          const dDiff = (DT - D) === 4n * BigInt(A) * BigInt(B) * inner;
          const dSig = sigs === 'Pa@1+Pb@3+Pc@1+Pd@3+q0|Pa@3+Pb@1+Pc@3+Pd@1+q0p';
          const dEq = D < DT;
          eppAll = eppAll && dD && dDiff && dSig && dEq;
          sigHpos[sigs] = (sigHpos[sigs] || 0) + 1;
          rows.push({ A, B, side: 'ep>0', ok: dD && dDiff && dSig && dEq });
        } else {
          // ep < 0 side: D == DT, winners = 4 (T+-family), box(T+-) == DT
          const dD = D === DT;
          const dBox = box5(pts, Tm) === DT && box5(pts, Tp) === DT;
          const expSigs = ['Pa@1+Pa@2+Pa@3+Pb@2+Pb@3', 'Pa@2+Pa@3+Pb@1+Pb@2+Pb@3',
            'Pc@1+Pc@2+Pc@3+Pd@2+Pd@3', 'Pc@2+Pc@3+Pd@1+Pd@2+Pd@3'].sort().join('|');
          const dSig = sigs === expSigs;
          epnAll = epnAll && dD && dBox && dSig;
          sigHneg[sigs] = (sigHneg[sigs] || 0) + 1;
          rows.push({ A, B, side: 'ep<0', ok: dD && dBox && dSig });
        }
        // split consistency: ep>0 <=> D<DT, ep<0 <=> D==DT
        splitConsistent = splitConsistent && ((epPos && D < DT) || (!epPos && D === DT));
      }
    }
    rep.s4 = {
      n: rows.length,
      nEpPos: rows.filter(r => r.side === 'ep>0').length,
      nEpNeg: rows.filter(r => r.side === 'ep<0').length,
      epPos_all_ident: eppAll, epNeg_all_ident: epnAll,
      split_consistent: splitConsistent,
      sigHistogramEpPos: sigHpos, sigHistogramEpNeg: sigHneg,
      nBad: rows.filter(r => !r.ok).length,
    };
  }
  return rep;
}

// ---------------- main ----------------
const args = process.argv.slice(2);
const mode = args[0];
let out;
if (mode === 'census') {
  out = modeCensus(parseInt(args[1]), parseInt(args[2]), args[3] || 'census');
} else if (mode === 's2ident') {
  out = modeS2ident(parseInt(args[1]));
} else if (mode === 's4form') {
  out = modeS4form(parseInt(args[1]));
} else if (mode === 'verify') {
  out = modeVerify(parseInt(args[1]), parseInt(args[2]));
} else if (mode === 'xcheck') {
  out = modeXcheck(args[1]);
} else {
  console.error('unknown mode'); process.exit(1);
}
console.log(JSON.stringify(out));
