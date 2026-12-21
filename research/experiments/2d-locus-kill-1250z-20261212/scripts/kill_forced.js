// kill_forced.js — forced-partition KILL search at the locus level T.
//
// At T in locus(a,b) (minSigmaC(T,a,b) = 2b-3 = S), every quad-free T-set on
// the a x b grid MUST have: (i) a min profile (t3 3-cols, t2 2-cols, t1
// 1-cols, 0-cols impossible since T >= a), and (ii) its 3*t3 + t2 pair sums
// pairwise distinct in [1, S], hence exactly the partition of [1, S].
// (Pigeonhole: 4 in a column = vertical line, forbidden; [2,2] equal-sum
// concyclicity = Lemma S; so all pair sums are distinct values in [1,S] and
// their count Sigma C(k_i,2) <= S, with equality forced by minSigmaC = S.)
//
// This engine enumerates ALL such partition-constrained placements with full
// forbidden-quad trigger checking ([1,1,1,1] + [2,1,1] kept; [4] impossible
// with <=3 per column; [2,2] pre-empted by the distinct-sum constraint;
// [3,1] cannot exist: no circle through 3 collinear points - asserted 0).
//   verdict UNSAT  =>  cap(a,b) <= T-1   (complete enumeration, exact)
//   verdict SAT    =>  cap(a,b) = T exactly (locus gives UNSAT at T+1:
//                       minSigmaC(T+1) > S by the closed form)
// Either way the face interval tightens. Soundness mirrors colfull6 (K2164
// lineage): trigger masks fire exactly when a quad's last point is added.
//
// Usage: node kill_forced.js a b maxsec out [mode=noflip|sym] [T]
//   mode=sym adds the height-flip canonical restriction at column 0
//   (y -> b-1-y preserves types, sums s -> 2(b-1)-s, quads, validity;
//   exactly one of C / flip(C) has a canonical first column unless the
//   first column is flip-fixed, where both agree - same lemma as colfull6).
'use strict';
const fs = require('fs');
const { genQuads2d } = require('./twod_capacity3.js');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function locusClosed(a, b) {
  const out = [];
  if (b >= 2) {
    const s = 2 * b - 3;
    if (s >= 1 && s <= a) out.push(a + s);
    if (a % 2 === 1 && s >= a && s <= 3 * a && (3 * a + s) % 2 === 0) {
      const T = (3 * a + s) / 2;
      if (!out.includes(T)) out.push(T);
    }
  }
  return out.sort((x, y) => x - y);
}

function verifyWitness(a, b, idxs) {
  const P = idxs.map(i => [Math.floor(i / b), i % b, 0]);
  const N = P.length;
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++)
    for (let k = j + 1; k < N; k++) for (let l = k + 1; l < N; l++)
      if (forbidden4(P[i], P[j], P[k], P[l]) || forbidden4_rat(P[i], P[j], P[k], P[l]))
        return false;
  return true;
}

function killForced(a, b, deadlineMs, mode, Targ) {
  const S = 2 * b - 3;
  if (b < 2 || S < 1) throw new Error('b >= 2 required');
  const loc = locusClosed(a, b);
  let T = Targ !== undefined && Targ !== null ? Targ : loc[0];
  if (!loc.includes(T)) throw new Error(`T=${T} not in locus(${a},${b})=${JSON.stringify(loc)}`);
  // min profile
  const E = T - a;
  if (E < 0) throw new Error('T < a: 0-columns would be possible; unsupported');
  const t3 = Math.max(0, E - a), t2 = E - 2 * t3, t1 = a - t2 - t3;
  if (t2 < 0 || t1 < 0) throw new Error('profile mismatch');
  if (3 * t3 + t2 !== S) throw new Error(`partition size ${3 * t3 + t2} != S=${S}`);
  // quads + triggers
  const { quads, nCol, nCirc } = genQuads2d(a, b);
  const n = a * b, W = Math.ceil(n / 32);
  const colOf = i => Math.floor(i / b);
  // trig[x][p]: flat list of W-word masks (other 3 points), only quads whose
  // other points all lie in columns <= x (the column of p).
  const trig = Array.from({ length: a }, () => Array.from({ length: n }, () => []));
  let kept = 0, drop4 = 0, drop22 = 0, pat31 = 0;
  for (const q of quads) {
    const cols = q.map(colOf);
    const cm = new Map();
    for (const c of cols) cm.set(c, (cm.get(c) || 0) + 1);
    const counts = [...cm.values()];
    if (cm.size === 1) { drop4++; continue; }
    if (cm.size === 2 && counts[0] === 2 && counts[1] === 2) { drop22++; continue; }
    if (cm.size === 2 && (counts[0] === 3 || counts[1] === 3)) { pat31++; continue; }
    kept++;
    for (let w = 0; w < 4; w++) {
      const p = q[w];
      const others = q.filter((_, u) => u !== w);
      const maxCol = Math.max(...others.map(colOf));
      if (maxCol > colOf(p)) continue; // caught at the later point instead
      const m = new Array(W).fill(0);
      for (const o of others) m[o >> 5] |= 1 << (o & 31);
      trig[colOf(p)][p].push(m);
    }
  }
  if (pat31 !== 0) throw new Error('[3,1] quads exist - theory violated');
  // candidates per column: triples (3-col) and pairs (2-col), with sum masks
  const sumMaskOf = (i, j, k) => (1 << (i + j - 1)) | (1 << (i + k - 1)) | (1 << (j + k - 1));
  const tripCands = [], pairCands = [];
  for (let x = 0; x < a; x++) {
    const t = [], p = [];
    for (let i = 0; i < b; i++) for (let j = i + 1; j < b; j++) {
      p.push([x * b + i, x * b + j, 1 << (i + j - 1)]);
      for (let k = j + 1; k < b; k++)
        t.push([x * b + i, x * b + j, x * b + k, sumMaskOf(i, j, k)]);
    }
    tripCands.push(t); pairCands.push(p);
  }
  const full = (1 << S) - 1;
  const popc = x => { let c = 0; while (x) { x &= x - 1; c++; } return c; };
  let nodes = 0, realizations = 0, okCalls = 0, symPruned = 0, witness = null;
  const counting = mode === 'count'; // disable circle checks: pure partition-instance count
  const cur = [];
  const mAll = () => new Array(W).fill(0);
  function okPoint(x, p, m) {
    okCalls++;
    if (counting) return true;
    const tl = trig[x][p];
    for (let i = 0; i < tl.length; i++) {
      const t = tl[i];
      let fire = true;
      for (let w = 0; w < W; w++) if ((t[w] & m[w]) !== t[w]) { fire = false; break; }
      if (fire) return false;
    }
    return true;
  }
  function orInto(m, p) { const r = m.slice(); r[p >> 5] |= 1 << (p & 31); return r; }
  function dfs(x, r3, r2, r1, m, used) {
    if (witness !== null) return;
    if (x === a) { realizations++; if (!counting) witness = cur.slice(); return; }
    nodes++;
    if ((nodes & 0xFFFF) === 0 && Date.now() > deadlineMs) throw new Error('TIMEOUT');
    if (popc(used) + 3 * r3 + r2 > S) return; // free-sum budget prune
    // 3-column
    if (r3 > 0) {
      for (const [p, q, r, sm] of tripCands[x]) {
        if (sm & used) continue;
        if (mode === 'sym' && x === 0) {
          const f1 = (b - 1) - (r % b), f2 = (b - 1) - (q % b), f3 = (b - 1) - (p % b);
          const z1 = p % b, z2 = q % b, z3 = r % b;
          if (z1 > f1 || (z1 === f1 && (z2 > f2 || (z2 === f2 && z3 > f3)))) { symPruned++; continue; }
        }
        if (!okPoint(x, p, m)) continue;
        const mp = orInto(m, p);
        if (!okPoint(x, q, mp)) continue;
        const mq = orInto(mp, q);
        if (!okPoint(x, r, mq)) continue;
        cur.push(p, q, r);
        dfs(x + 1, r3 - 1, r2, r1, orInto(mq, r), used | sm);
        cur.length -= 3;
        if (witness !== null) return;
      }
    }
    // 2-column
    if (r2 > 0) {
      for (const [p, q, sm] of pairCands[x]) {
        if (sm & used) continue;
        if (mode === 'sym' && x === 0) {
          const z1 = p % b, z2 = q % b, f1 = (b - 1) - z2, f2 = (b - 1) - z1;
          if (z1 > f1 || (z1 === f1 && z2 > f2)) { symPruned++; continue; }
        }
        if (!okPoint(x, p, m)) continue;
        const mp = orInto(m, p);
        if (!okPoint(x, q, mp)) continue;
        cur.push(p, q);
        dfs(x + 1, r3, r2 - 1, r1, orInto(mp, q), used | sm);
        cur.length -= 2;
        if (witness !== null) return;
      }
    }
    // 1-column (branch A only)
    if (r1 > 0) {
      for (let h = 0; h < b; h++) {
        const p = x * b + h;
        if (mode === 'sym' && x === 0 && h > (b - 1) - h) { symPruned++; continue; }
        if (!okPoint(x, p, m)) continue;
        cur.push(p);
        dfs(x + 1, r3, r2, r1 - 1, orInto(m, p), used);
        cur.length -= 1;
        if (witness !== null) return;
      }
    }
  }
  const t0 = Date.now();
  let status;
  try {
    dfs(0, t3, t2, t1, mAll(), 0);
    status = witness !== null ? 'SAT' : 'UNSAT';
  } catch (e) { if (e.message !== 'TIMEOUT') throw e; status = 'TIMEOUT'; }
  return {
    engine: 'kill_forced', a, b, T, S, locus: loc, profile: { t3, t2, t1 },
    mode, status, realizations, nodes, okCalls, symPruned,
    quadsTotal: nCol + nCirc, quadsKept: kept, quadsDrop4: drop4, quadsDrop22: drop22,
    witness, witnessVerified: witness ? verifyWitness(a, b, witness) : null,
    ms: Date.now() - t0,
  };
}

if (require.main === module) {
  const a = +process.argv[2], b = +process.argv[3];
  const maxsec = +(process.argv[4] || 280);
  const out = process.argv[5] || null;
  const mode = process.argv[6] || 'noflip';
  const T = process.argv[7] !== undefined ? +process.argv[7] : undefined;
  const res = killForced(a, b, Date.now() + maxsec * 1000, mode, T);
  console.log(`(${a},${b}) kill_forced[${mode}] T=${res.T} S=${res.S} prof=3^${res.profile.t3}2^${res.profile.t2}1^${res.profile.t1}: ${res.status} real=${res.realizations} nodes=${res.nodes} okCalls=${res.okCalls} quads=${res.quadsTotal}(kept ${res.quadsKept}) ms=${res.ms} verified=${res.witnessVerified}`);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
}
module.exports = { killForced, locusClosed };
