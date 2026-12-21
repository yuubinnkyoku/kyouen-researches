// colfull8.js — column-full exhaustive search for T=3a on the a x b 2D grid
// (q=4 curve game). Change vs colfull6: MIRROR-SLOPE PRUNING (K2170).
//
// K2170 (mirror-product collinearity lemma, proved + machine-checked):
// a [2,1,1] forbidden quad (2 points in column c1, 1 in c2, 1 in c3) is
// concyclic iff the transformed points (c1, yy'-c1^2), (c2, za(s-za)-c2^2),
// (c3, zb(s-zb)-c3^2) are collinear, where s=y+y'. [2,1,1] quads can never be
// collinear as grid points (the c1 pair lies on a vertical line), so
// forbidden <=> concyclic <=> transformed-collinear, exactly.
//
// colfull6 keeps [2,1,1] quads in the per-point trigger masks (77.5% of all
// trigger entries on (7,13): 17,317 of 25,798 kept quads). colfull8 removes
// them from the trigger lists and rejects the same placements via:
//   (A) F-mask: when a pair (c1,y,y') and a single (c2,za) are both placed,
//       each other column c3 gets a precomputed bitmask of heights z whose
//       transformed point is collinear with the pair's and za's transformed
//       points (<= 2 heights per (pair, single, column)). A candidate point
//       is rejected by one AND if its bit is set (Case A: the candidate
//       completes the quad as the second single).
//   (B) slope collision: when a candidate completes a pair (p,q) in its own
//       column, the pair + each already-placed single (c2,za) defines a slope
//       (u2-u1)/(c2-c1) (exact rational, precomputed and reduced). Two placed
//       singles in DIFFERENT columns with the same slope w.r.t. the new pair
//       are transformed-collinear => forbidden quad (Case B).
// Both checks fire exactly when the LAST point of the quad is placed, the
// same DFS position at which colfull6's trigger mask fires. The search tree
// is therefore IDENTICAL to colfull6 in noflip and sym modes: nodes,
// sumPruned, symPruned, status and witness must reproduce colfull6 published
// values exactly (validation battery). 'checks' counts only the remaining
// [1,1,1,1] trigger scans and is NOT comparable to colfull6's checks.
//
// [4] (vertical lines) and [2,2] (pre-empted by the Lemma S sum check) are
// dropped exactly as in colfull6; [3,1] cannot exist (defensive counter).
// [1,1,1,1] quads (4 distinct columns: circles and non-vertical lines) stay
// on the trigger masks; K2170 does not apply to them.
//
// Engine lineage: colfull5 (K2164) -> colfull6 (trigger filtering, first-
// column flip) -> colfull8 (mirror-slope pruning of [2,1,1]).
'use strict';
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function verify3d(a, b, idxs) {
  const W = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = W.length;
  for (let i = 0; i < N; i++) for (let j = i+1; j < N; j++) for (let k = j+1; k < N; k++) for (let l = k+1; l < N; l++)
    if (forbidden4(W[i], W[j], W[k], W[l]) || forbidden4_rat(W[i], W[j], W[k], W[l])) return false;
  return true;
}

function popcount32(x) { x -= (x >> 1) & 0x55555555; x = (x & 0x33333333) + ((x >> 2) & 0x33333333); x = (x + (x >> 4)) & 0x0f0f0f0f; return (x * 0x01010101) >> 24; }

function gcdAbs(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a || 1; }

function colFull8(a, b, deadlineMs, mode, seed) {
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b;
  const W = Math.ceil(n / 32);
  const SW = Math.ceil((2 * b - 2) / 32);
  const bitOf = (i) => { const w = new Array(W).fill(0); w[i >> 5] |= 1 << (i & 31); return w; };
  // classify quads by column-multiplicity pattern; keep [1111] on triggers,
  // move [211] to the mirror-slope system (K2170)
  const trig = Array.from({ length: n }, () => []);
  let kept = 0, dropped4 = 0, dropped22 = 0, pat31 = 0, dropped211 = 0;
  for (const [i, j, k, l] of quads) {
    const cm = new Map();
    for (const p of [i, j, k, l]) { const c = Math.floor(p / b); cm.set(c, (cm.get(c) || 0) + 1); }
    const counts = [...cm.values()];
    if (cm.size === 1) { dropped4++; continue; }              // [4] vertical line, never fires
    if (cm.size === 2 && counts[0] === 2 && counts[1] === 2) { dropped22++; continue; } // [2,2] pre-empted by sum check
    if (cm.size === 2 && (counts[0] === 3 || counts[1] === 3)) { pat31++; continue; }    // cannot exist; defensive
    if (cm.size === 3) { dropped211++; continue; }            // [2,1,1] -> mirror-slope system (K2170)
    kept++;
    const bi = bitOf(i), bj = bitOf(j), bk = bitOf(k), bl = bitOf(l);
    const or3 = (x, y, z) => { const m = new Array(W); for (let t = 0; t < W; t++) m[t] = x[t] | y[t] | z[t]; return m; };
    trig[i].push(or3(bj, bk, bl));
    trig[j].push(or3(bi, bk, bl));
    trig[k].push(or3(bi, bj, bl));
    trig[l].push(or3(bi, bj, bk));
  }
  // ---- mirror-slope precomputation (K2170) ----
  const P = b * (b - 1) / 2;                    // height pairs per column
  const pairIdx = new Int32Array(b * b).fill(-1); // pairIdx[y*b+y'] for y<y'
  { let t = 0; for (let y = 0; y < b; y++) for (let y2 = y + 1; y2 < b; y2++) pairIdx[y * b + y2] = t++; }
  // pid = c1 * P + pairIdx[y*b + y'];  forbid[(pid*n + pt)*a + c3] = bitmask of
  // forbidden heights z in column c3 (c3 not in {c1, col(pt)}), and
  // slopeN/slopeD = reduced (u2-u1)/(c2-c1) of single pt w.r.t. pair pid.
  const forbid = new Int32Array(P * a * n * a);
  const slopeN = new Int32Array(P * a * n);
  const slopeD = new Int32Array(P * a * n);
  for (let c1 = 0; c1 < a; c1++) {
    for (let y = 0; y < b; y++) for (let y2 = y + 1; y2 < b; y2++) {
      const pid = c1 * P + pairIdx[y * b + y2];
      const s = y + y2, u1 = y * y2 - c1 * c1;
      for (let pt = 0; pt < n; pt++) {
        const c2 = (pt / b) | 0, za = pt % b;
        if (c2 === c1) continue;
        const num = za * (s - za) - c2 * c2 - u1, den = c2 - c1;
        const g = gcdAbs(num, den);
        slopeN[pid * n + pt] = den < 0 ? -num / g : num / g;
        slopeD[pid * n + pt] = den < 0 ? -den / g : den / g;
        const base = (pid * n + pt) * a;
        for (let c3 = 0; c3 < a; c3++) {
          if (c3 === c1 || c3 === c2) continue;
          let m = 0;
          for (let z = 0; z < b; z++) {
            // transformed-collinear: (u3-u1)*den === num*(c3-c1)
            if ((z * (s - z) - c3 * c3 - u1) * den === num * (c3 - c1)) m |= 1 << z;
          }
          forbid[base + c3] = m;
        }
      }
    }
  }
  const triples = [];
  for (let x = 0; x < a; x++) {
    const t = [];
    for (let i = 0; i < b; i++) for (let j = i+1; j < b; j++) for (let k = j+1; k < b; k++) {
      const sm = new Array(SW).fill(0);
      for (const s of [i + j, i + k, j + k]) sm[(s - 1) >> 5] |= 1 << ((s - 1) & 31);
      t.push([x*b+i, x*b+j, x*b+k, sm]);
    }
    if (seed) {
      let s = seed * 2654435761 >>> 0;
      for (let i1 = t.length - 1; i1 > 0; i1--) {
        s = (1103515245 * s + 12345) >>> 0;
        const i2 = s % (i1 + 1);
        const tmp = t[i1]; t[i1] = t[i2]; t[i2] = tmp;
      }
    }
    triples.push(t);
  }
  const sumAvailMask = [];
  for (let t = 0; t < SW; t++) {
    const lo = 32 * t + 1;
    const hi = Math.min(32 * t + 32, 2 * b - 3);
    let m = 0;
    for (let s = lo; s <= hi; s++) m |= 1 << ((s - 1) & 31);
    sumAvailMask.push(m);
  }
  const countFreeSums = (used) => { let c = 0; for (let t = 0; t < SW; t++) c += popcount32(sumAvailMask[t] & ~used[t]); return c; };
  let nodes = 0, sumPruned = 0, checks = 0, symPruned = 0, witness = null;
  let forbidRejects = 0, pairRejects = 0, slopeChecks = 0, forbidOrs = 0;
  const cur = [];
  const mAll = () => new Array(W).fill(0);
  const F = new Int32Array(a);              // per-column forbidden-height masks (b <= 31)
  const Fsave = new Int32Array(a * a);      // F snapshot per dfs level (indexed by x*a)
  const colPairs = Array.from({ length: a }, () => new Int32Array(3)); // pids of each completed column
  const placedPts = [];                     // points of completed columns, in order
  const slopeSeen = new Map();
  function okPoint(p, m) {
    const tl = trig[p];
    for (let i = 0; i < tl.length; i++) {
      checks++;
      const t = tl[i];
      let fire = true;
      for (let w = 0; w < W; w++) if ((t[w] & m[w]) !== t[w]) { fire = false; break; }
      if (fire) return false;
    }
    return true;
  }
  function orInto(m, bits) { const r = m.slice(); for (let w = 0; w < W; w++) r[w] |= bits[w]; return r; }
  // add F-contributions of single pt (in column x) w.r.t. all active pairs (columns < x)
  function addSingleF(pt, x) {
    for (let c1 = 0; c1 < x; c1++) {
      const cp = colPairs[c1];
      for (let t = 0; t < 3; t++) {
        const base = (cp[t] * n + pt) * a;
        for (let c3 = x + 1; c3 < a; c3++) { F[c3] |= forbid[base + c3]; forbidOrs++; }
      }
    }
  }
  // add F-contributions of the 3 new pairs of column x w.r.t. all placed singles
  function activatePairs(x, pid1, pid2, pid3) {
    const np = placedPts.length;
    for (let t = 0; t < 3; t++) {
      const pid = t === 0 ? pid1 : t === 1 ? pid2 : pid3;
      for (let i = 0; i < np; i++) {
        const base = (pid * n + placedPts[i]) * a;
        for (let c3 = x + 1; c3 < a; c3++) { F[c3] |= forbid[base + c3]; forbidOrs++; }
      }
    }
  }
  // Case B: does new pair pid (in column x) collide with two placed singles in different columns?
  function pairCollision(pid, x) {
    slopeSeen.clear();
    const np = placedPts.length;
    const pbase = pid * n;
    for (let i = 0; i < np; i++) {
      const S = placedPts[i];
      slopeChecks++;
      const key = slopeN[pbase + S] * 64 + slopeD[pbase + S];
      const prev = slopeSeen.get(key);
      if (prev === undefined) slopeSeen.set(key, (S / b) | 0);
      else if (prev !== ((S / b) | 0)) return true; // same slope from a different column
    }
    return false;
  }
  function dfs(x, m, used) {
    if (witness !== null) return;
    if (x === a) { witness = cur.slice(); return; }
    nodes++;
    if ((nodes & 0xFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    if (countFreeSums(used) < 3 * (a - x)) { sumPruned++; return; }
    const tl = triples[x];
    const sv = Fsave.subarray(x * a, x * a + a);
    for (let c = 0; c < tl.length; c++) {
      const [p, q, r, sm] = tl[c];
      if (x === 0 && mode === 'sym') {
        // height-flip canonical restriction at the first column
        const z1 = p, z2 = q, z3 = r; // x=0 so index == height
        const f1 = (b - 1) - z3, f2 = (b - 1) - z2, f3 = (b - 1) - z1;
        if (z1 > f1 || (z1 === f1 && (z2 > f2 || (z2 === f2 && z3 > f3)))) { symPruned++; continue; }
      }
      let conflict = false;
      for (let t = 0; t < SW; t++) if (sm[t] & used[t]) { conflict = true; break; }
      if (conflict) { sumPruned++; continue; }
      // ---- place p (first point of the column's triple) ----
      if (F[x] & (1 << (p % b))) { forbidRejects++; continue; }
      if (!okPoint(p, m)) continue;
      const bp = bitOf(p), mp = orInto(m, bp);
      for (let t = 0; t < a; t++) sv[t] = F[t];
      addSingleF(p, x);
      // ---- place q ----
      if (F[x] & (1 << (q % b))) { forbidRejects++; F.set(sv); continue; }
      const pid_pq = x * P + pairIdx[(p % b) * b + (q % b)];
      if (pairCollision(pid_pq, x)) { pairRejects++; F.set(sv); continue; }
      if (!okPoint(q, mp)) { F.set(sv); continue; }
      const bq = bitOf(q), mq = orInto(mp, bq);
      addSingleF(q, x);
      // ---- place r ----
      if (F[x] & (1 << (r % b))) { forbidRejects++; F.set(sv); continue; }
      const pid_pr = x * P + pairIdx[(p % b) * b + (r % b)];
      const pid_qr = x * P + pairIdx[(q % b) * b + (r % b)];
      if (pairCollision(pid_pr, x) || pairCollision(pid_qr, x)) { pairRejects++; F.set(sv); continue; }
      if (!okPoint(r, mq)) { F.set(sv); continue; }
      const br = bitOf(r), mr = orInto(mq, br);
      addSingleF(r, x);
      // ---- column x complete: activate its 3 pairs, then recurse ----
      activatePairs(x, pid_pq, pid_pr, pid_qr);
      const used2 = used.slice();
      for (let t = 0; t < SW; t++) used2[t] |= sm[t];
      cur.push(p, q, r);
      colPairs[x][0] = pid_pq; colPairs[x][1] = pid_pr; colPairs[x][2] = pid_qr;
      placedPts.push(p, q, r);
      dfs(x + 1, mr, used2);
      placedPts.length -= 3;
      cur.length -= 3;
      F.set(sv);
      if (witness !== null) return;
    }
  }
  const t0 = Date.now();
  let status;
  try { dfs(0, mAll(), new Array(SW).fill(0)); status = witness !== null ? 'SAT' : 'UNSAT'; }
  catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return { a, b, T: 3*a, status, nodes, sumPruned, symPruned, checks, ms: Date.now() - t0,
    witness, witnessVerified: witness ? verify3d(a, b, witness) : null, nCol, nCirc,
    quadsKept: kept, quadsDropped4: dropped4, quadsDropped22: dropped22, quadsPat31: pat31,
    quadsDropped211: dropped211, forbidRejects, pairRejects, slopeChecks, forbidOrs,
    seed: seed || 0, engine: 'colfull8', mode, maskWords: W };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const mode = process.argv[6] || 'sym';
  const seed = +(process.argv[7] || 0);
  const res = colFull8(a, b, Date.now() + maxsec * 1000, mode, seed);
  console.log(`(${a},${b}) colfull8[${mode}] T=${res.T}: ${res.status} nodes=${res.nodes} sumPruned=${res.sumPruned} symPruned=${res.symPruned} checks=${res.checks} ms=${res.ms} quads=${res.nCol + res.nCirc} (kept=${res.quadsKept} drop4=${res.quadsDropped4} drop22=${res.quadsDropped22} drop211=${res.quadsDropped211}) fRej=${res.forbidRejects} pRej=${res.pairRejects} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { colFull8 };
