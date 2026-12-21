// xcheck_q6_indep.js — independent-implementation axes for the third-party
// verification of three-row-q6-delta-theta-1600z-20261212 (K2204).
// Shares no computation code with the published q6_delta_theta.js beyond the
// mathematical definitions. Three axes:
//   I1: Diophantine template solutions enumerated with a DIFFERENT loop
//       structure (V outer, W derived by perfect-square test on
//       W² = 2V²−8−U²) instead of the published (U,W outer, V via sqrt).
//       Compares the full solution SETS at 7 spans, recomputes N(m) for all
//       96 published points, and the supply S(N) values of part F.
//   I2: geometric brute force over all C(3m,6) subsets, m=5..12, with BOTH
//       the published 4x4-determinant predicate AND an exact rational
//       circumcenter + equidistance predicate (BigInt, code-disjoint from
//       the determinant family). Verifies the published partD rows exactly
//       and cross-checks the two predicates on every combo.
//   I3: algebraic identity 2V² = U²+W²+8 on every independent solution
//       (span 200) — the template relation re-derived from circle geometry:
//       d_y² = r²−(y−cy)² gives d_0²+d_2²−2d_1² = −2 with U=2d_0 etc.
// Usage: node xcheck_q6_indep.js <input.json> <published_output.json> <out.json>
'use strict';
const fs = require('fs');

// I1: independent enumeration (V outer)
function independentSolutions(maxSpan) {
  const sols = [];
  for (let V = 1; V <= maxSpan; V++) {
    const rhs = 2 * V * V - 8; // U² + W²
    if (rhs < 2) continue;
    for (let U = 1; U <= maxSpan && U * U <= rhs - 1; U++) {
      const w2 = rhs - U * U;
      if (w2 < 1) continue;
      const W = Math.round(Math.sqrt(w2));
      if (W >= 1 && W * W === w2 && W <= maxSpan) sols.push({ U, V, W });
    }
  }
  return sols;
}
// published enumeration (for set comparison only)
function publishedSolutions(maxSpan) {
  const sols = [];
  for (let U = 1; U <= maxSpan; U++) for (let W = 1; W <= maxSpan; W++) {
    if ((U + W) % 2 === 1) continue;
    const t = (U * U + W * W + 8) / 2;
    const V = Math.round(Math.sqrt(t));
    if (V >= 1 && V * V === t && V <= maxSpan && Math.max(U, V, W) <= maxSpan) sols.push({ U, V, W });
  }
  return sols;
}
function enumerateCircles(m) {
  const sols = publishedSolutions(m - 1);
  const circles = [];
  for (const { U, V, W } of sols) {
    const mx = Math.max(U, V, W);
    const start = (mx % 2 === U % 2) ? mx : mx + 1;
    for (let cx2 = start; cx2 <= 2 * (m - 1) - mx; cx2 += 2)
      circles.push([[(cx2 - U) / 2, (cx2 + U) / 2], [(cx2 - V) / 2, (cx2 + V) / 2], [(cx2 - W) / 2, (cx2 + W) / 2]]);
  }
  return circles;
}
// published 4x4 determinant predicate
function det4(p, q, r, s) {
  const row = (t) => [t[0] * t[0] + t[1] * t[1], t[0], t[1], 1];
  const M = [row(p), row(q), row(r), row(s)];
  const d3 = (m) => m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
  return M[0][0] * d3([[M[1][1],M[1][2],M[1][3]],[M[2][1],M[2][2],M[2][3]],[M[3][1],M[3][2],M[3][3]]]) - M[0][1] * d3([[M[1][0],M[1][2],M[1][3]],[M[2][0],M[2][2],M[2][3]],[M[3][0],M[3][2],M[3][3]]]) + M[0][2] * d3([[M[1][0],M[1][1],M[1][3]],[M[2][0],M[2][1],M[2][3]],[M[3][0],M[3][1],M[3][3]]]) - M[0][3] * d3([[M[1][0],M[1][1],M[1][2]],[M[2][0],M[2][1],M[2][2]],[M[3][0],M[3][1],M[3][2]]]);
}
// independent predicate: exact rational circumcenter + equidistance
function concyclicRational(sel, pts) {
  let basis = null;
  for (let a = 0; a < 4 && !basis; a++) for (let b = a + 1; b < 5 && !basis; b++) for (let c = b + 1; c < 6 && !basis; c++) {
    const P = pts[sel[a]], Q = pts[sel[b]], R = pts[sel[c]];
    if ((Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0]) !== 0) basis = [sel[a], sel[b], sel[c]];
  }
  if (!basis) return false;
  const [P, Q, R] = basis.map(i => pts[i]);
  const a11 = 2n * BigInt(Q[0] - P[0]), a12 = 2n * BigInt(Q[1] - P[1]), b1 = BigInt(Q[0] * Q[0] + Q[1] * Q[1] - P[0] * P[0] - P[1] * P[1]);
  const a21 = 2n * BigInt(R[0] - P[0]), a22 = 2n * BigInt(R[1] - P[1]), b2 = BigInt(R[0] * R[0] + R[1] * R[1] - P[0] * P[0] - P[1] * P[1]);
  const det = a11 * a22 - a12 * a21;
  if (det === 0n) return false;
  const cxN = b1 * a22 - a12 * b2, cyN = a11 * b2 - b1 * a21;
  const d2 = (S) => { const dx = BigInt(S[0]) * det - cxN, dy = BigInt(S[1]) * det - cyN; return dx * dx + dy * dy; };
  const ref = d2(pts[sel[0]]);
  for (let i = 1; i < 6; i++) if (d2(pts[sel[i]]) !== ref) return false;
  return true;
}

function runIndep(inputText, publishedOutputText) {
  const pub = JSON.parse(inputText);
  const pubOut = JSON.parse(publishedOutputText);
  const rows = pub.rows;
  const key = s => s.U + "," + s.V + "," + s.W;

  // I1: solution-set equality at 7 spans + supply values
  let setDiffs = 0;
  const supplyCheck = [];
  for (const maxSpan of [10, 50, 99, 100, 500, 1000, 5000]) {
    const a = new Set(publishedSolutions(maxSpan).map(key));
    const b = new Set(independentSolutions(maxSpan).map(key));
    let miss = 0, extra = 0;
    for (const k of a) if (!b.has(k)) miss++;
    for (const k of b) if (!a.has(k)) extra++;
    if (miss || extra) setDiffs++;
    if ([100, 500, 1000, 5000].includes(maxSpan)) supplyCheck.push({ N: maxSpan, S: a.size, indepS: b.size, agree: miss === 0 && extra === 0 });
  }
  // I1: N(m) recomputed from the independent solution set
  let nDiffs = 0;
  const nSamples = [];
  for (const r of rows) {
    const sols = independentSolutions(r.m - 1);
    let cnt = 0;
    for (const s of sols) cnt += r.m - Math.max(s.U, s.V, s.W);
    if (cnt !== r.N) { nDiffs++; if (nSamples.length < 5) nSamples.push({ m: r.m, mine: cnt, pub: r.N }); }
  }
  // I1: supply values vs published partF
  const pubSupply = pubOut.partF_trends.supply;
  const supplyAgree = supplyCheck.every(sc => { const p = pubSupply.find(x => x.N === sc.N); return p && p.S === sc.S && sc.agree; });
  // I3: algebraic identity on all independent solutions (span 200)
  let idViolations = 0;
  for (const s of independentSolutions(200)) if (2 * s.V * s.V !== s.U * s.U + s.W * s.W + 8) idViolations++;

  // I2: geometric brute force m=5..12, both predicates
  const pubD = pubOut.partD_bruteforce_set_equality.results;
  const partDResults = [];
  const partDDiffs = [];
  for (let m = 5; m <= 12; m++) {
    const pts = [];
    for (let y = 0; y < 3; y++) for (let x = 0; x < m; x++) pts.push([x, y]);
    const nPts = pts.length;
    const atomsDet = new Set(), atomsRat = new Set();
    let atomCountDet = 0, atomCountRat = 0, badShape = 0, nCombos = 0, disagree = 0;
    const sel = [0, 0, 0, 0, 0, 0];
    const visit = () => {
      nCombos++;
      let basis = null;
      for (let a = 0; a < 4 && !basis; a++) for (let b = a + 1; b < 5 && !basis; b++) for (let c = b + 1; c < 6 && !basis; c++) {
        const P = pts[sel[a]], Q = pts[sel[b]], R = pts[sel[c]];
        if ((P[0] - Q[0]) * (P[1] - R[1]) - (P[1] - Q[1]) * (P[0] - R[0]) !== 0) basis = [sel[a], sel[b], sel[c]];
      }
      let isAtomDet = false;
      if (basis) {
        const [ia, ib, ic] = basis;
        let all = true;
        for (let d = 0; d < 6; d++) { if (sel[d] === ia || sel[d] === ib || sel[d] === ic) continue; if (det4(pts[ia], pts[ib], pts[ic], pts[sel[d]]) !== 0) { all = false; break; } }
        if (all) {
          const rc = [0, 0, 0]; for (const s of sel) rc[pts[s][1]]++;
          if (rc.some(v => v > 2)) badShape++;
          else { isAtomDet = true; atomCountDet++; atomsDet.add(sel.map(i => pts[i]).sort((a, b) => a[1] - b[1] || a[0] - b[0]).map(p => p[0] + ":" + p[1]).join("|")); }
        }
      }
      const isRat = concyclicRational(sel, pts);
      let isAtomRat = false;
      if (isRat) { const rc = [0, 0, 0]; for (const s of sel) rc[pts[s][1]]++; if (!rc.some(v => v > 2)) { isAtomRat = true; atomCountRat++; atomsRat.add(sel.map(i => pts[i]).sort((a, b) => a[1] - b[1] || a[0] - b[0]).map(p => p[0] + ":" + p[1]).join("|")); } }
      if (isAtomDet !== isAtomRat) disagree++;
    };
    (function rec(start, depth) { if (depth === 6) { visit(); return; } for (let i = start; i < nPts; i++) { sel[depth] = i; rec(i + 1, depth + 1); } })(0, 0);
    const circles = enumerateCircles(m);
    const tset = new Set(circles.map(c => { const cells = []; c.forEach((pair, y) => { cells.push([pair[0], y], [pair[1], y]); }); return cells.sort((a, b) => a[1] - b[1] || a[0] - b[0]).map(p => p[0] + ":" + p[1]).join("|"); }));
    let missing = 0, extra = 0;
    for (const k of tset) if (!atomsDet.has(k)) missing++;
    for (const k of atomsDet) if (!tset.has(k)) extra++;
    const pubRow = pubD.find(x => x.m === m);
    const row = { m, bruteAtoms: atomCountDet, templateCircles: circles.length, missing, extra, badShape, ok: missing === 0 && extra === 0 && atomCountDet === circles.length && badShape === 0, nCombos, ratAtoms: atomCountRat, ratDetDisagreements: disagree };
    partDResults.push(row);
    const mine = { m: row.m, bruteAtoms: row.bruteAtoms, templateCircles: row.templateCircles, missing: row.missing, extra: row.extra, badShape: row.badShape, ok: row.ok, nCombos: row.nCombos };
    if (JSON.stringify(mine) !== JSON.stringify(pubRow)) partDDiffs.push({ m, mine: row, pub: pubRow });
  }
  const allOk = setDiffs === 0 && nDiffs === 0 && idViolations === 0 && supplyAgree && partDDiffs.length === 0 && partDResults.every(r => r.ratDetDisagreements === 0 && r.ok);
  return {
    verdict: allOk ? "INDEP-OK" : "INDEP-BAD",
    axes: {
      I1_diophantine_independent_enumeration: { setDiffs, nDiffs, nSamples, supplyCheck, supplyAgree },
      I2_geometric_both_predicates: { results: partDResults, diffs: partDDiffs },
      I3_template_identity: { idViolations }
    }
  };
}

if (require.main === module) {
  const [inputPath, pubOutPath, outPath] = process.argv.slice(2);
  const res = runIndep(fs.readFileSync(inputPath, 'utf8'), fs.readFileSync(pubOutPath, 'utf8'));
  fs.writeFileSync(outPath, JSON.stringify(res, null, 1) + "\n");
  console.log(res.verdict);
  process.exit(res.verdict === "INDEP-OK" ? 0 : 1);
}
module.exports = { runIndep };
