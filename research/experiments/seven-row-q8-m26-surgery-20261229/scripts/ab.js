// ab.js — A/B validation of the fast decider uncoveredMove(P, r, s) against a
// from-scratch reference on the SAME resulting config C1 = seed - {r} + {s}:
//   U_ref(C1) = empty cells of C1 lying on NO (q-1)-stone curve of C1
// computed by allCurves(C1) (independent code path: full curve re-enumeration
// of C1, not the incremental rCrit/survivors/new7 machinery), plus a
// consistency check against the pinned verifyConfig(C1) (ok <=> U_ref empty;
// reported cell must be the scan-order-first element of U_ref).
// Usage: node ab.js <seed.json> <tx> <ty> <out.json>
'use strict';
const path = require('path');
const fs = require('fs');
const { loadStones, curvesThrough, uncoveredMove, prep, allCurves } = require(path.join(__dirname, 'surgery.js'));
const S = require(path.join(__dirname, 'sat.js'));

const w = 7, m = 26, q = 8;

function refUncovered(C1) {
  const curves = allCurves(C1);
  const stoneSet = new Set(C1.map((p) => p[0] + ',' + p[1]));
  const blocked = new Set();
  for (const c of curves.values()) {
    if (c.stones.length !== q - 1) continue;
    for (let y = 0; y < w; y++)
      for (let x = 0; x < m; x++)
        if (!stoneSet.has(x + ',' + y) &&
            (c.type === 'line' ? S.onLine(c.co, x, y) : S.onCircle(c.co, x, y)))
          blocked.add(x + ',' + y);
  }
  const unc = [];
  for (let y = 0; y < w; y++)
    for (let x = 0; x < m; x++) {
      const k = x + ',' + y;
      if (!stoneSet.has(k) && !blocked.has(k)) unc.push([x, y]);
    }
  return unc; // scan order (y outer, x inner) = verifyConfig scan order
}

function main() {
  const seedFile = process.argv[2];
  const t = [Number(process.argv[3]), Number(process.argv[4])];
  const outFile = process.argv[5];
  const stones = loadStones(seedFile);
  const P = prep(w, m, q, stones, t);
  const key = (u) => u.map((p) => p.join(',')).sort().join(';');
  let nSafeMoves = 0, nAgree = 0, nVerifyConsistent = 0;
  const mismatches = [], verifyBad = [];
  for (let sx = 0; sx < m; sx++)
    for (let sy = 0; sy < w; sy++) {
      if (P.stoneSet.has(sx + ',' + sy)) continue;
      const s = [sx, sy];
      const cs = curvesThrough(stones, s);
      const sevenc = [...cs.values()].filter((c) => c.stones.length === q - 1);
      for (let r = 0; r < stones.length; r++) {
        if (!sevenc.every((c) => c.stones.includes(r))) continue;
        nSafeMoves++;
        const u = uncoveredMove(P, r, s);
        const C1 = stones.slice();
        C1.splice(r, 1, [sx, sy]);
        const uref = refUncovered(C1);
        if (key(u.uncovered) === key(uref)) nAgree++;
        else if (mismatches.length < 10)
          mismatches.push({ r1: stones[r], s1: s, fast: u.uncovered, ref: uref });
        const v = S.verifyConfig(w, m, q, C1);
        const okExpect = uref.length === 0;
        if (v.ok === okExpect && (okExpect || (v.why === 'not-maximal' && v.cell === uref[0].join(','))))
          nVerifyConsistent++;
        else if (verifyBad.length < 10)
          verifyBad.push({ r1: stones[r], s1: s, v, urefFirst: uref[0] || null });
      }
    }
  const rec = {
    seed: seedFile, t, w, m, q,
    nSafeMoves, nAgree, nVerifyConsistent,
    mismatches, verifyBad,
    verdict: mismatches.length === 0 && verifyBad.length === 0 && nAgree === nSafeMoves && nVerifyConsistent === nSafeMoves
      ? 'PASS' : 'FAIL',
  };
  fs.writeFileSync(outFile, JSON.stringify(rec, null, 1));
  console.log(JSON.stringify({ seed: seedFile, nSafeMoves, nAgree, nVerifyConsistent, verdict: rec.verdict }));
}
main();
