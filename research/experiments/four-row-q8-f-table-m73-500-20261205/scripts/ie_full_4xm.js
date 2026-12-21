'use strict';
// ie_full_4xm.js — exact F(m) for 4 x m, q=8, via inclusion-exclusion over the
// COMPLETE circle catalog (K0317 proved classification, m <= 2773):
//   local family  C_s  (s = 0..m-4),  m-3 circles
//   Pell type A   A_j  (j = 36..m-38), m-73 circles (first appears at m=74)
//   Pell type B   B_j  (j = 36..m-38), m-73 circles (V-mirror of A)
// F(m) = sum_{T subset of catalog} (-1)^{|T|} prod_{r=0..3} C(m - u_r(T), 7 - u_r(T))
//   u_r(T) = number of DISTINCT grid points of row r covered by circles in T
//   (term is 0 when u_r > 7, so only u_r <= 7 subsets contribute).
//
// Enumeration strategy (exact, no double counting):
//   * subsets with NO sharing pair (no two circles share a grid point):
//       only k <= 3 possible (k >= 4 gives u_r = 8 > 7): counted combinatorially
//       k=0: +1; k=1: -N; k=2: +(C(N,2)-P); k=3: -(C(N,3)-T3)
//       where P = #sharing pairs, T3 = #triples with >= 1 sharing pair.
//   * subsets with >= 1 sharing pair: anchored DFS from the lexicographically
//       smallest sharing pair (A,B) of the subset. Skip rule: a candidate X is
//       skipped iff it forms a sharing pair with a current member that is lex
//       smaller than (A,B). Path uniqueness: after the anchor, additions are in
//       strictly increasing circle-index order.
//   * u computed exactly via a per-point coverage counter (markCnt): entering a
//       circle increments its 8 points; u_r += 2 - (#points of candidate already
//       covered in row r).
//   * tight rows (u_r >= 6): candidate must collide there -> gathered from
//     covered points of tight rows. No tight rows: ALL larger-index circles are
//     valid candidates (a disjoint addition only needs u_r <= 5 everywhere).
//
// Output: one JSON line per m: {m, N, P, T3, F, W, ms}
//   W = nonzero signed subset counts by u-vector key (u0 + 8u1 + 64u2 + 512u3).
// Usage: node ie_full_4xm.js <m_lo> <m_hi> [step]

const fs = require('fs');

function binomBig(n, k) {
  if (k < 0 || k > n) return 0n;
  let r = 1n;
  for (let i = 0; i < k; i++) r = (r * BigInt(n - i)) / BigInt(i + 1);
  return r;
}

function buildCatalog(m) {
  // returns { cat: Int32Array(N*8) [r0p0,r0p1,r1p0,...], N }
  const circles = [];
  const add = (x) => circles.push(x);
  for (let s = 0; s + 4 <= m; s++)
    add([s + 1, s + 2, s, s + 3, s, s + 3, s + 1, s + 2]);
  if (m >= 74) {
    for (let j = 36; j <= m - 38; j++)
      add([j - 17, j + 18, j - 25, j + 26, j - 31, j + 32, j - 36, j + 37]); // type A
    for (let j = 36; j <= m - 38; j++)
      add([j - 36, j + 37, j - 31, j + 32, j - 25, j + 26, j - 17, j + 18]); // type B
  }
  const N = circles.length;
  const cat = new Int32Array(N * 8);
  for (let c = 0; c < N; c++) {
    const xs = circles[c];
    for (let r = 0; r < 4; r++) {
      cat[c * 8 + 2 * r] = xs[2 * r] + r * m;
      cat[c * 8 + 2 * r + 1] = xs[2 * r + 1] + r * m;
    }
  }
  return { cat, N };
}

function computeF(m) {
  const t0 = Date.now();
  const { cat, N } = buildCatalog(m);
  const P4 = 4 * m;

  // point -> circles
  const ptMap = new Array(P4);
  for (let p = 0; p < P4; p++) ptMap[p] = [];
  for (let c = 0; c < N; c++)
    for (let i = 0; i < 8; i++) ptMap[cat[c * 8 + i]].push(c);

  // adjacency matrix + neighbor arrays
  const adjMat = new Uint8Array(N * N);
  const adjArr = new Array(N);
  for (let c = 0; c < N; c++) adjArr[c] = [];
  for (let p = 0; p < P4; p++) {
    const l = ptMap[p];
    for (let i = 0; i < l.length; i++)
      for (let j = i + 1; j < l.length; j++) {
        const a = l[i], b = l[j];
        if (adjMat[a * N + b] === 0) {
          adjMat[a * N + b] = 1; adjMat[b * N + a] = 1;
          adjArr[a].push(b); adjArr[b].push(a);
        }
      }
  }
  // anchors: sharing pairs (a<b), sorted = lex order by (a,b)
  const anchors = [];
  for (let a = 0; a < N; a++) { const l = adjArr[a]; for (let i = 0; i < l.length; i++) if (l[i] > a) anchors.push(a * N + l[i]); }
  anchors.sort((x, y) => x - y);
  const P = anchors.length;

  // DFS state
  const Wd = [];
  for (let d = 0; d < 10; d++) Wd.push(new Float64Array(4096));
  const W = Wd[2]; // depth-2 view used by anchor loop (W[uk2] += 1 below writes depth 2)
  const markCnt = new Int32Array(P4);
  const covPts = [[], [], [], []];
  const lenStack = [];
  const candMark = new Int32Array(N); let candGen = 0;
  const memArr = new Int32Array(24);
  let memLen = 0;
  let A = -1, B = -1;
  let T3 = 0;
  const depthCount = new Int32Array(24);
  const candsByDepth = [];
  for (let d = 0; d < 26; d++) candsByDepth.push([]);
  const uVec = []; for (let d = 0; d < 24; d++) uVec.push(new Int32Array(4));

  function enter(X) {
    const base = X * 8;
    lenStack.push(covPts[0].length, covPts[1].length, covPts[2].length, covPts[3].length);
    for (let i = 0; i < 8; i++) {
      const p = cat[base + i];
      if (markCnt[p]++ === 0) covPts[i >> 1].push(p);
    }
  }
  function exitX(X) {
    const base = X * 8;
    for (let i = 0; i < 8; i++) markCnt[cat[base + i]]--;
    covPts[3].length = lenStack.pop();
    covPts[2].length = lenStack.pop();
    covPts[1].length = lenStack.pop();
    covPts[0].length = lenStack.pop();
  }

  // depth >= 4 extension. u = uVec[k] (current set), last = last added index,
  // sign = (-1)^k.
  function dfsExtend(k, last, sign) {
    const u = uVec[k];
    let anyTight = false;
    for (let r = 0; r < 4; r++) if (u[r] >= 6) { anyTight = true; break; }
    const nsign = -sign;
    candGen++;
    const cands = candsByDepth[k];
    cands.length = 0;
    if (anyTight) {
      for (let r = 0; r < 4; r++) {
        if (u[r] < 6) continue;
        const cps = covPts[r];
        for (let i = 0; i < cps.length; i++) {
          const l = ptMap[cps[i]];
          for (let j = 0; j < l.length; j++) {
            const X = l[j];
            if (X > last && X !== A && X !== B && candMark[X] !== candGen) { candMark[X] = candGen; cands.push(X); }
          }
        }
      }
      for (let ci = 0; ci < cands.length; ci++) {
        const X = cands[ci];
        // skip rule
        let skip = false;
        for (let mi = 0; mi < memLen; mi++) {
          const Y = memArr[mi];
          if (adjMat[X * N + Y]) {
            const lo = X < Y ? X : Y, hi = X < Y ? Y : X;
            if (lo < A || (lo === A && hi < B)) { skip = true; break; }
          }
        }
        if (skip) continue;
        // u4
        const xb = X * 8;
        const nu = uVec[k + 1];
        let uk = 0, valid = true;
        for (let r = 0; r < 4; r++) {
          const c0 = markCnt[cat[xb + 2 * r]] > 0 ? 1 : 0;
          const c1 = markCnt[cat[xb + 2 * r + 1]] > 0 ? 1 : 0;
          const v = u[r] + 2 - c0 - c1;
          if (v > 7) { valid = false; break; }
          nu[r] = v; uk += v << (3 * r);
        }
        if (!valid) continue;
        Wd[k + 1][uk] += nsign;
        depthCount[k + 1]++;
        memArr[memLen++] = X;
        enter(X);
        dfsExtend(k + 1, X, nsign);
        exitX(X);
        memLen--;
      }
    } else {
      // no tight rows: every larger-index circle (not a member, skip-rule ok) is valid
      for (let X = last + 1; X < N; X++) {
        if (X === A || X === B) continue;
        let skip = false;
        for (let mi = 0; mi < memLen; mi++) {
          const Y = memArr[mi];
          if (adjMat[X * N + Y]) {
            const lo = X < Y ? X : Y, hi = X < Y ? Y : X;
            if (lo < A || (lo === A && hi < B)) { skip = true; break; }
          }
        }
        if (skip) continue;
        const xb = X * 8;
        const nu = uVec[k + 1];
        let uk = 0;
        for (let r = 0; r < 4; r++) {
          const c0 = markCnt[cat[xb + 2 * r]] > 0 ? 1 : 0;
          const c1 = markCnt[cat[xb + 2 * r + 1]] > 0 ? 1 : 0;
          const v = u[r] + 2 - c0 - c1;
          nu[r] = v; uk += v << (3 * r);
        }
        Wd[k + 1][uk] += nsign;
        depthCount[k + 1]++;
        memArr[memLen++] = X;
        enter(X);
        dfsExtend(k + 1, X, nsign);
        exitX(X);
        memLen--;
      }
    }
  }

  // main loop over anchors
  for (let ai = 0; ai < P; ai++) {
    const pid = anchors[ai];
    A = (pid / N) | 0; B = pid - A * N;
    enter(A);
    // u2 = 4 - |A_r ∩ B_r| : check B's points against A's marks BEFORE entering B
    const bb = B * 8;
    const u2 = uVec[2];
    let uk2 = 0;
    for (let r = 0; r < 4; r++) {
      const c0 = markCnt[cat[bb + 2 * r]] > 0 ? 1 : 0;
      const c1 = markCnt[cat[bb + 2 * r + 1]] > 0 ? 1 : 0;
      const v = 4 - c0 - c1;
      u2[r] = v; uk2 += v << (3 * r);
    }
    enter(B);
    Wd[2][uk2] += 1;
    depthCount[2]++;
    // depth 3: all C
    const u3 = uVec[3];
    for (let C = 0; C < N; C++) {
      if (C === A || C === B) continue;
      // skip rule vs {A,B}
      if (adjMat[C * N + A]) {
        const lo = C < A ? C : A, hi = C < A ? A : C;
        if (lo < A || (lo === A && hi < B)) continue;
      }
      if (adjMat[C * N + B]) {
        const lo = C < B ? C : B, hi = C < B ? B : C;
        if (lo < A || (lo === A && hi < B)) continue;
      }
      const cb = C * 8;
      let uk3 = 0;
      for (let r = 0; r < 4; r++) {
        const c0 = markCnt[cat[cb + 2 * r]] > 0 ? 1 : 0;
        const c1 = markCnt[cat[cb + 2 * r + 1]] > 0 ? 1 : 0;
        const v = u2[r] + 2 - c0 - c1;
        u3[r] = v; uk3 += v << (3 * r);
      }
      Wd[3][uk3] -= 1;
      T3++;
      depthCount[3]++;
      memArr[0] = A; memArr[1] = B; memArr[2] = C; memLen = 3;
      enter(C);
      dfsExtend(3, C, -1);
      exitX(C);
      memLen = 0;
    }
    exitX(B); exitX(A);
  }

  // disjoint (no sharing pair) subsets: k = 0..3 only (k>=4 => u_r=8 => term 0)
  Wd[0][0] += 1;
  Wd[1][1170] -= N;                                // u=(2,2,2,2)
  Wd[2][2340] += (N * (N - 1)) / 2 - P;            // u=(4,4,4,4)
  Wd[3][3510] -= (N * (N - 1) * (N - 2)) / 6 - T3; // u=(6,6,6,6)

  // final sum
  const Bv = [binomBig(m, 7), binomBig(m - 1, 6), binomBig(m - 2, 5), binomBig(m - 3, 4),
              binomBig(m - 4, 3), binomBig(m - 5, 2), BigInt(m - 6), 1n];
  let F = 0n;
  const Wout = {};
  const Fk = [];
  for (let d = 0; d < 10; d++) {
    let Fd = 0n;
    for (let uk = 0; uk < 4096; uk++) {
      const w = Wd[d][uk];
      if (w !== 0) {
        const u0 = uk & 7, u1 = (uk >> 3) & 7, u2r = (uk >> 6) & 7, u3r = (uk >> 9) & 7;
        Fd += BigInt(Math.round(w)) * Bv[u0] * Bv[u1] * Bv[u2r] * Bv[u3r];
        if (d >= 2) Wout[d + ':' + uk] = w;
      }
    }
    Fk.push(Fd.toString());
    F += Fd; // signs are already folded into the Wd counts
  }
  const ms = Date.now() - t0;
  return { m, N, P, T3, F: F.toString(), Fk, W: Wout, depth: Array.from(depthCount).slice(0, 12), ms };
}

const mLo = parseInt(process.argv[2] || '8');
const mHi = parseInt(process.argv[3] || '12');
const step = parseInt(process.argv[4] || '1');
for (let m = mLo; m <= mHi; m += step) {
  const r = computeF(m);
  console.log(JSON.stringify(r));
}
