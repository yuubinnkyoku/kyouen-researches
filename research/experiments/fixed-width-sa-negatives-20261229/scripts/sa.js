'use strict';
// Simulated-annealing witness hunter for row-deficient maximal safe configurations
// on fixed-width q-point boards (w x m). Forbidden: q points on a common circle or line.
// A "witness" = maximal safe set with some row holding <= q-2 stones.
//   safety   : every census curve (>= q grid points) carries <= q-1 stones
//   blocking : every empty cell p lies on some census curve with == q-1 stones
// Energy E = 1000 * violUnits + unblockedCells ; witness <=> E == 0.
const { census } = require('./engine.js');

function makeGame(w, m, q) {
  const cen = census(w, m, q, {});
  const { pts, curves } = cen;
  const n = pts.length;
  const nC = curves.length;
  const curvePts = curves.map(c => Int32Array.from(c.pts));
  const pointCurves = Array.from({ length: n }, () => []);
  for (let c = 0; c < nC; c++) for (const p of curvePts[c]) pointCurves[p].push(c);
  const rowOf = new Int32Array(n); pts.forEach((p, i) => rowOf[i] = p[1]);
  return { w, m, q, n, nC, pts, curvePts, pointCurves, rowOf, curves };
}

function makeState(G) {
  const { n, nC, q, curvePts, pointCurves } = G;
  const stone = new Uint8Array(n);
  const curveCount = new Int32Array(nC);
  const blockers = new Int32Array(n);
  const st = { G, stone, curveCount, blockers, violUnits: 0, unblocked: n, k: 0 };
  st.energy = () => 1000 * st.violUnits + st.unblocked;
  st.add = (p) => {
    stone[p] = 1; st.k++;
    if (blockers[p] === 0) st.unblocked--;
    for (const c of pointCurves[p]) {
      const v = curveCount[c], v2 = v + 1;
      curveCount[c] = v2;
      if (v2 > q - 1) st.violUnits++;
      if (v === q - 2) { // becomes blocker
        for (const p2 of curvePts[c]) { blockers[p2]++; if (!stone[p2] && blockers[p2] === 1) st.unblocked--; }
      } else if (v === q - 1) { // was blocker, now violating
        for (const p2 of curvePts[c]) { blockers[p2]--; if (!stone[p2] && blockers[p2] === 0) st.unblocked++; }
      }
    }
  };
  st.remove = (p) => {
    stone[p] = 0; st.k--;
    if (blockers[p] === 0) st.unblocked++;
    for (const c of pointCurves[p]) {
      const v = curveCount[c], v2 = v - 1;
      curveCount[c] = v2;
      if (v > q - 1) st.violUnits--;
      if (v === q - 1) { // stops being blocker
        for (const p2 of curvePts[c]) { const b = --blockers[p2]; if (!stone[p2] && b === 0) st.unblocked++; }
      } else if (v === q) { // stops violating, becomes blocker
        for (const p2 of curvePts[c]) { blockers[p2]++; if (!stone[p2] && blockers[p2] === 1) st.unblocked--; }
      }
    }
  };
  return st;
}

function fullEval(G, stones) {
  const { nC, q, curvePts, n, pointCurves } = G;
  const inS = new Uint8Array(n); for (const p of stones) inS[p] = 1;
  const cnt = new Int32Array(nC);
  let viol = 0;
  for (let c = 0; c < nC; c++) { let x = 0; for (const p of curvePts[c]) x += inS[p]; cnt[c] = x; if (x > q - 1) viol += x - (q - 1); }
  let un = 0;
  for (let p = 0; p < n; p++) {
    if (inS[p]) continue;
    let blocked = false;
    for (const c of pointCurves[p]) if (cnt[c] === q - 1) { blocked = true; break; }
    if (!blocked) un++;
  }
  return { viol, un, E: 1000 * viol + un };
}

function verifyWitness(G, stones) {
  const { w, q, pts } = G;
  const rows = new Array(w).fill(0); for (const p of stones) rows[pts[p][1]]++;
  const fe = fullEval(G, stones);
  const deficient = rows.some(r => r <= q - 2);
  const rowCap = rows.every(r => r <= q - 1);
  return {
    k: stones.length, rows, deficient, rowCap,
    safe: fe.viol === 0, maximal: fe.un === 0, E: fe.E,
    pass: fe.viol === 0 && fe.un === 0 && deficient && rowCap,
  };
}

function saChain(G, profile, opts) {
  const { w, m, n, rowOf, pointCurves, curvePts, q } = G;
  const S = makeState(G);
  let rngState = (opts.seed >>> 0) || 1;
  function rnd() {
    rngState ^= rngState << 13; rngState >>>= 0;
    rngState ^= rngState >>> 17; rngState ^= rngState << 5; rngState >>>= 0;
    return rngState / 4294967296;
  }
  if (opts.initStones) {
    for (const [x, y] of opts.initStones) S.add(y * m + x);
  } else {
  for (let r = 0; r < w; r++) {
    const cols = []; for (let x = 0; x < m; x++) cols.push(x);
    for (let i = cols.length - 1; i > 0; i--) { const j = (rnd() * (i + 1)) | 0; const t = cols[i]; cols[i] = cols[j]; cols[j] = t; }
    for (let i = 0; i < profile[r]; i++) S.add(r * m + cols[i]);
  }
  }
  const stones = []; for (let p = 0; p < n; p++) if (S.stone[p]) stones.push(p);
  const steps = opts.steps; const t0 = opts.t0 ?? 2.0, t1 = opts.t1 ?? 0.04;
  const targeted = opts.targeted ?? 0.5;
  let E = S.energy(), bestE = E, bestStone = stones.slice();
  const unblockedList = () => { const L = []; for (let p = 0; p < n; p++) if (!S.stone[p] && S.blockers[p] === 0) L.push(p); return L; };
  let lastBestStep = 0;
  for (let step = 0; step < steps; step++) {
    if (E === 0) break;
    const T = t0 * Math.pow(t1 / t0, step / steps);
    if (rnd() < targeted && S.unblocked > 0) {
      const UL = unblockedList();
      const u = UL[(rnd() * UL.length) | 0];
      const cs = pointCurves[u].filter(c => S.curveCount[c] === q - 2);
      if (cs.length) {
        const c = cs[(rnd() * cs.length) | 0];
        const cand = []; for (const p2 of curvePts[c]) if (!S.stone[p2]) cand.push(p2);
        if (cand.length) {
          const p2 = cand[(rnd() * cand.length) | 0];
          const r = rowOf[p2];
          const rowStones = []; for (let x = 0; x < m; x++) { const p = r * m + x; if (S.stone[p]) rowStones.push(p); }
          if (rowStones.length) {
            const si = (rnd() * rowStones.length) | 0;
            const s = rowStones[si];
            S.remove(s); S.add(p2);
            const E2 = S.energy();
            if (E2 <= E || rnd() < Math.exp((E - E2) / T)) {
              E = E2; const idx = stones.indexOf(s); stones[idx] = p2;
            } else { S.remove(p2); S.add(s); }
          }
        }
      }
    } else {
      const moveType = rnd();
      const si = (rnd() * stones.length) | 0;
      const s = stones[si];
      const r = rowOf[s];
      let p2;
      if (moveType < (opts.crossRow ?? 0)) {
        const r2 = (rnd() * G.w) | 0; // any row (may equal r -> within-row)
        p2 = r2 * m + ((rnd() * m) | 0);
      } else {
        p2 = r * m + ((rnd() * m) | 0);
      }
      if (p2 !== s && !S.stone[p2]) {
        S.remove(s); S.add(p2);
        const E2 = S.energy();
        if (E2 <= E || rnd() < Math.exp((E - E2) / T)) { E = E2; stones[si] = p2; } else { S.remove(p2); S.add(s); }
      }
    }
    if (E < bestE) {
      bestE = E; bestStone = stones.slice(); lastBestStep = step;
      if (opts.onBest) opts.onBest(E, bestStone, step);
      if (E === 0) break;
    }
  }
  return { bestE, bestStone, finalE: E, lastBestStep };
}

module.exports = { makeGame, makeState, fullEval, verifyWitness, saChain };

