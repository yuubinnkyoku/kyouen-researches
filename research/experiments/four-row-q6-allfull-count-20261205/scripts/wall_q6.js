// wall_q6.js — N(m,20) for q=6 on 4 x m: exact count of wall-level maximal-safe
// configurations. At the wall (Sigma=20) every row has exactly 5 = q-1 stones
// (all-full lemma, same proof as K1701's q7 version), so maximal <=> safe, and
// N(m,20) = # of 4-tuples of 5-subsets (r0,r1,r2,r3) with every catalog circle
// holding <= 5 stones.
//
// Every q6 catalog circle has <= 2 points per row (row patterns 2,2,2,0 /
// 2,2,2,2 / 2,2,0,2 / 2,0,2,2 / 2,1,1,2 / 0,2,2,2 — machine-checked in
// catalog_classification.json), which the algorithm relies on:
//   * rejection of (r0,r1,r2) happens only when some circle has 2+2+2 stones
//     in rows 0,1,2 -> precomputed per-circle bitmask A1 over r2 candidates.
//   * r3 constraints are per-circle pair masks p3 (<=2 columns) with allowance
//     k = 5 - (s0+s1+s2) in {0,1}; k=0 excludes both columns, k=1 forbids
//     taking both (independent-set edges). Counted exactly by inclusion-
//     exclusion over edge subsets (subset-DP on vertex masks), DFS fallback
//     for >10 edges.
//
// Also counts (within the same sweep):
//   H    : r0==r3 && r1==r2 (horizontal-mirror-fixed) — cross-check against
//          K1705's hfull wall counts (2,69,986,7765,41314 at m=8..12).
//   R180 : r3==flip(r0) && r2==flip(r1) (column flip x -> m-1-x).
//   V    : every row column-palindromic (separate restricted sweep; only
//          possible for odd m).
// Parity: N-H, N-R, N-V must all be even (involution pairing).
//
// Modes:
//   count <m> [r0lo r0hi]   full count (or i0-slice [r0lo,r0hi) for big m)
//   vcount <m>              V-fixed restricted sweep (full range)
//   brute  <m>              naive 4-tuple enumeration (verification, m<=9)
// Circle generation is verbatim from the published search_mu6_census.js
// (git blob e6dbad579dbcc9ed3c9ddbcbc1e07930f725ea94, threshold -> q).
'use strict';
function gcd2(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { const t = a % b; a = b; b = t; } return a; }
function generateCircles(width, thr) {
  const products = Array.from({ length: 2 * width - 1 }, () => []);
  for (let a = 0; a < width; a++) for (let b = a + 1; b < width; b++) products[a + b].push(a * b);
  const keys = new Set();
  const keyStr = (k) => k.join(',');
  for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) {
    const h = j - i;
    for (let s = 0; s < 2 * width - 1; s++) {
      for (const pa of products[s]) for (const pb of products[s]) {
        const c = pb - pa - h * (i + j);
        const d = h * pa - h * i * i - c * i;
        const key = [h, -s * h, c, d];
        let g = 0;
        for (const v of key) g = gcd2(g, v);
        for (let idx = 0; idx < 4; idx++) key[idx] = Math.trunc(key[idx] / g);
        keys.add(keyStr(key));
      }
    }
  }
  const out = [];
  for (const ks of keys) {
    const [a, b, c, d] = ks.split(',').map(Number);
    let mask = 0n;
    const points = [];
    for (let y = 0; y < 4; y++) {
      const disc = b * b - 4 * a * (a * y * y + c * y + d);
      if (disc < 0) continue;
      let root = Math.floor(Math.sqrt(disc));
      while ((root + 1) * (root + 1) <= disc) root++;
      while (root * root > disc) root--;
      if (root * root !== disc) continue;
      for (const sign of [-1, 1]) {
        const numerator = -b + sign * root;
        if (numerator % (2 * a) !== 0) continue;
        const x = numerator / (2 * a);
        if (x < 0 || x >= width) continue;
        const k = y * width + x;
        if (((mask >> BigInt(k)) & 1n) === 0n) { mask |= 1n << BigInt(k); points.push(k); }
      }
    }
    if (points.length >= thr) out.push({ mask, points });
  }
  return out;
}
function buildContext(m) {
  const circles = generateCircles(m, 6);
  const NC = circles.length;
  const rmask = [0, 1, 2, 3].map(() => new Int32Array(NC));
  for (let id = 0; id < NC; id++) for (const k of circles[id].points) rmask[(k / m) | 0][id] |= 1 << (k % m);
  const subs = [];
  const rec = (start, rem, cur) => { if (rem === 0) { subs.push(cur); return; } for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x)); };
  rec(0, 5, 0);
  const NS = subs.length;
  const POP = new Uint8Array(1 << m);
  for (let i = 1; i < (1 << m); i++) POP[i] = POP[i >> 1] + (i & 1);
  const st = [0, 1, 2, 3].map(y => {
    const arr = new Array(NS);
    for (let s = 0; s < NS; s++) {
      const S = subs[s]; const a = new Uint8Array(NC);
      for (let id = 0; id < NC; id++) a[id] = POP[S & rmask[y][id]];
      arr[s] = a;
    }
    return arr;
  });
  const p3 = new Int32Array(NC);
  for (let id = 0; id < NC; id++) {
    const pm = rmask[3][id];
    if (POP[pm] > 2) throw new Error('circle with >2 row-3 points: m=' + m + ' id=' + id);
    p3[id] = pm;
  }
  const W = ((NS + 31) / 32) | 0;
  const A1 = new Array(NC);
  for (let id = 0; id < NC; id++) {
    const bm = new Uint32Array(W);
    for (let s = 0; s < NS; s++) if (st[2][s][id] <= 1) bm[(s / 32) | 0] |= 1 << (s % 32);
    A1[id] = bm;
  }
  const C = [];
  for (let n = 0; n <= m; n++) {
    C[n] = [1, 0, 0, 0, 0, 0];
    for (let k = 1; k <= Math.min(5, n); k++) C[n][k] = C[n - 1][k - 1] + C[n - 1][k];
  }
  const flipOf = (S) => { let f = 0; for (let x = 0; x < m; x++) if (S & (1 << x)) f |= 1 << (m - 1 - x); return f; };
  const subsIdx = new Map();
  for (let s = 0; s < NS; s++) subsIdx.set(subs[s], s);
  const flipIdx = new Int32Array(NS);
  for (let s = 0; s < NS; s++) flipIdx[s] = subsIdx.get(flipOf(subs[s]));
  const pal = [];
  for (let s = 0; s < NS; s++) if (flipIdx[s] === s) pal.push(s);
  return { m, NC, NS, subs, st, p3, A1, W, POP, C, flipIdx, pal, circles };
}
// count valid r3 given deduped constraints cpm[0..ne), ck[0..ne)
function countR3(ctx, cpm, ck, ne) {
  const { m, POP, C } = ctx;
  let F = 0;
  const em = [];
  for (let i = 0; i < ne; i++) {
    const pm = cpm[i];
    if (ck[i] === 0) { F |= pm; continue; }
    // k === 1: forbid taking both endpoints (pairs); single-bit masks are
    // vacuous at k=1 (a set contains a column at most once).
    if (POP[pm] === 2) em.push(pm);
  }
  const e = em.length;
  const f = POP[F];
  const base = C[m - f][5];
  if (e === 0) return base;
  if (e <= 12) {
    let total = 0;
    const vm = new Int32Array(1 << e);
    const par = new Uint8Array(1 << e); // popcount parity of T (POP is only sized 2^m)
    for (let T = 1; T < (1 << e); T++) par[T] = par[T >> 1] ^ (T & 1);
    for (let T = 1; T < (1 << e); T++) {
      const b = T & (-T);
      const bi = 31 - Math.clz32(b);
      vm[T] = vm[T ^ b] | em[bi];
      if (vm[T] & F) continue;
      const v = POP[vm[T]];
      if (v > 5) continue;
      const rem = 5 - v;
      if (m - f - v < rem) continue;
      const term = C[m - f - v][rem];
      total += par[T] ? -term : term;
    }
    return base + total;
  }
  const allowed = ((1 << m) - 1) & ~F;
  const adj = new Int32Array(m);
  for (const pm of em) {
    const a = 31 - Math.clz32(pm & (-pm));
    const hi = pm ^ (1 << a);
    const b = 31 - Math.clz32(hi & (-hi));
    adj[a] |= 1 << b; adj[b] |= 1 << a;
  }
  let cnt = 0;
  const stack = [];
  const dfs = (pos, chosen, cur) => {
    if (chosen === 5) { cnt++; return; }
    for (let x = pos; x < m; x++) {
      if (!(allowed & (1 << x)) || (cur & adj[x])) continue;
      if (chosen + 1 + (m - x - 1) < 5) break;
      dfs(x + 1, chosen + 1, cur | (1 << x));
    }
  };
  dfs(0, 0, 0);
  return cnt;
}
function validR3(ctx, s, cpm, ck, ne) {
  const { subs, POP } = ctx;
  const S = subs[s];
  for (let i = 0; i < ne; i++) if (POP[S & cpm[i]] > ck[i]) return false;
  return true;
}
function sweep(ctx, lo, hi, wantExamples) {
  const { m, NC, NS, subs, st, p3, A1, W, POP, C, flipIdx } = ctx;
  let N = 0, H = 0, R = 0;
  const examples = [];
  const MAXC = 160;
  const cpm = new Int32Array(MAXC), ck = new Int8Array(MAXC);
  const valid2 = new Uint32Array(W);
  const p01 = new Uint8Array(NC);
  const paId = new Int32Array(NC), paT4 = new Int8Array(NC), paP3 = new Int32Array(NC);
  const B = new Int32Array(NC);
  for (let i0 = lo; i0 < hi; i0++) {
    const s0 = st[0][i0];
    for (let i1 = 0; i1 < NS; i1++) {
      const s1 = st[1][i1];
      let nB = 0, nPA = 0;
      for (let id = 0; id < NC; id++) {
        const a = s0[id], b = s1[id];
        const p = a + b;
        p01[id] = p;
        if (a === 2 && b === 2) { B[nB++] = id; }
        if (p3[id] !== 0 && p >= 2) { paId[nPA] = id; paT4[nPA] = 4 - p; paP3[nPA] = p3[id]; nPA++; }
      }
      if (nB === 0) {
        valid2.fill(0xFFFFFFFF);
        const rem = NS % 32; if (rem) valid2[W - 1] = (1 << rem) - 1;
      } else {
        for (let w = 0; w < W; w++) {
          let x = 0xFFFFFFFF;
          for (let j = 0; j < nB; j++) x &= A1[B[j]][w];
          valid2[w] = x;
        }
        const rem = NS % 32; if (rem) valid2[W - 1] &= (1 << rem) - 1;
      }
      const i1Flip = flipIdx[i1], i0Flip = flipIdx[i0];
      for (let w = 0; w < W; w++) {
        let bits = valid2[w];
        while (bits) {
          const bit = bits & (-bits);
          bits ^= bit;
          const i2 = w * 32 + (31 - Math.clz32(bit));
          if (i2 >= NS) break;
          const s2 = st[2][i2];
          let ne = 0;
          for (let j = 0; j < nPA; j++) {
            const s2v = s2[paId[j]];
            if (s2v >= paT4[j]) {
              const k = 5 - p01[paId[j]] - s2v;
              const pm = paP3[j];
              let found = -1;
              for (let t = 0; t < ne; t++) if (cpm[t] === pm) { found = t; break; }
              if (found < 0) { cpm[ne] = pm; ck[ne] = k; ne++; }
              else if (k < ck[found]) ck[found] = k;
            }
          }
          N += ne === 0 ? C[m][5] : countR3(ctx, cpm, ck, ne);
          if (i1 === i2 && validR3(ctx, i0, cpm, ck, ne)) {
            H++;
            if (wantExamples && examples.length < 5) examples.push({ A: subs[i0].toString(16), B: subs[i1].toString(16) });
          }
          if (i2 === i1Flip && validR3(ctx, i0Flip, cpm, ck, ne)) R++;
        }
      }
    }
  }
  return { N, H, R, examples };
}
function sweepV(ctx) {
  const { m, NC, subs, st, p3, POP, pal } = ctx;
  if (pal.length === 0) return 0;
  let V = 0;
  const cpm = new Int32Array(160), ck = new Int8Array(160);
  for (const i0 of pal) {
    const s0 = st[0][i0];
    for (const i1 of pal) {
      const s1 = st[1][i1];
      for (const i2 of pal) {
        const s2 = st[2][i2];
        let ne = 0, ok = true;
        for (let id = 0; id < NC; id++) {
          const sum = s0[id] + s1[id] + s2[id];
          if (sum > 5) { ok = false; break; }
          if (p3[id] !== 0 && sum >= 4) {
            const k = 5 - sum; const pm = p3[id];
            let found = -1;
            for (let t = 0; t < ne; t++) if (cpm[t] === pm) { found = t; break; }
            if (found < 0) { cpm[ne] = pm; ck[ne] = k; ne++; } else if (k < ck[found]) ck[found] = k;
          }
        }
        if (!ok) continue;
        for (const i3 of pal) {
          let good = true;
          const S3 = subs[i3];
          for (let t = 0; t < ne; t++) if (POP[S3 & cpm[t]] > ck[t]) { good = false; break; }
          if (good) V++;
        }
      }
    }
  }
  return V;
}
function brute(ctx) {
  const { m, NC, NS, subs, st, POP, flipIdx, pal } = ctx;
  const palSet = new Set(pal);
  let N = 0, H = 0, R = 0, V = 0;
  for (let i0 = 0; i0 < NS; i0++) {
    const s0 = st[0][i0];
    for (let i1 = 0; i1 < NS; i1++) {
      const s1 = st[1][i1];
      for (let i2 = 0; i2 < NS; i2++) {
        const s2 = st[2][i2];
        for (let i3 = 0; i3 < NS; i3++) {
          const s3 = st[3][i3];
          let ok = true;
          for (let id = 0; id < NC; id++) if (s0[id] + s1[id] + s2[id] + s3[id] > 5) { ok = false; break; }
          if (!ok) continue;
          N++;
          if (i0 === i3 && i1 === i2) H++;
          if (i3 === flipIdx[i0] && i2 === flipIdx[i1]) R++;
          if (palSet.has(i0) && palSet.has(i1) && palSet.has(i2) && palSet.has(i3)) V++;
        }
      }
    }
  }
  return { N, H, R, V };
}
const mode = process.argv[2];
if (mode === 'count') {
  const m = parseInt(process.argv[3]);
  const lo = process.argv[4] !== undefined ? parseInt(process.argv[4]) : 0;
  const ctx = buildContext(m);
  const hi = process.argv[5] !== undefined ? parseInt(process.argv[5]) : ctx.NS;
  const t0 = Date.now();
  const res = sweep(ctx, lo, hi, lo === 0);
  const V = (lo === 0 && hi === ctx.NS) ? sweepV(ctx) : null;
  console.log(JSON.stringify({ q: 6, m, NC: ctx.NC, NS: ctx.NS, slice: [lo, hi], N: res.N, H: res.H, R180: res.R, V, examples: res.examples, ms: Date.now() - t0 }));
} else if (mode === 'vcount') {
  const m = parseInt(process.argv[3]);
  const ctx = buildContext(m);
  const t0 = Date.now();
  console.log(JSON.stringify({ q: 6, m, V: sweepV(ctx), ms: Date.now() - t0 }));
} else if (mode === 'brute') {
  const m = parseInt(process.argv[3]);
  const ctx = buildContext(m);
  const t0 = Date.now();
  const res = brute(ctx);
  console.log(JSON.stringify({ q: 6, m, NC: ctx.NC, NS: ctx.NS, brute: res, ms: Date.now() - t0 }));
} else if (mode === 'debug') {
  // per-triple comparison of countR3 against direct r3 enumeration.
  // stride: check every stride-th (i0,i1,i2) triple (deterministic sampling).
  const m = parseInt(process.argv[3]);
  const stride = process.argv[4] !== undefined ? parseInt(process.argv[4]) : 1;
  const ctx = buildContext(m);
  const { NC, NS, subs, st, p3, POP, C } = ctx;
  const cpm = new Int32Array(160), ck = new Int8Array(160);
  let bad = 0, checked = 0; const first = [];
  let tick = 0;
  for (let i0 = 0; i0 < NS; i0++) {
    const s0 = st[0][i0];
    for (let i1 = 0; i1 < NS; i1++) {
      const s1 = st[1][i1];
      for (let i2 = 0; i2 < NS; i2++) {
        if ((tick++ % stride) !== 0) continue;
        const s2 = st[2][i2];
        let rej = false; const cons = [];
        for (let id = 0; id < NC; id++) {
          const sum = s0[id] + s1[id] + s2[id];
          if (sum > 5) { rej = true; break; }
          if (p3[id] !== 0 && sum >= 4) cons.push([p3[id], 5 - sum]);
        }
        if (rej) continue;
        checked++;
        let gt = 0;
        for (let i3 = 0; i3 < NS; i3++) {
          let ok = true;
          for (const [pm, k] of cons) if (POP[subs[i3] & pm] > k) { ok = false; break; }
          if (ok) gt++;
        }
        let ne = 0;
        for (const [pm, k] of cons) {
          let f = -1;
          for (let t = 0; t < ne; t++) if (cpm[t] === pm) { f = t; break; }
          if (f < 0) { cpm[ne] = pm; ck[ne] = k; ne++; } else if (k < ck[f]) ck[f] = k;
        }
        const alg = ne === 0 ? C[m][5] : countR3(ctx, cpm, ck, ne);
        if (alg !== gt) { bad++; if (first.length < 3) first.push({ i0, i1, i2, cons: cons.map(c => [c[0].toString(2), c[1]]), alg, gt }); }
      }
    }
  }
  console.log(JSON.stringify({ m, checked, bad, first }));
} else { console.error('modes: count <m> [lo hi] | vcount <m> | brute <m> | debug <m>'); process.exit(2); }
