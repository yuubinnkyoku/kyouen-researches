// safe_count.js — S(m,Sigma) for q=6 on 4 x m: the exact count of SAFE
// (not necessarily maximal) configurations at a given level, decomposed by
// ordered row-size composition. This is the safety-only analogue of the
// published wall counter wall_q6.js (K1709 experiment): same circle
// generation (verbatim from the published search_mu6_census.js lineage,
// git blob e6dbad57..., threshold 6), same (r0,r1) -> r2-filter -> r3-IE
// structure, generalized from "all rows 5-subsets" to arbitrary row sizes
// (n0,n1,n2,n3) with each n_i in [0,5].
//
// Safety only: no maximality is checked. A configuration is safe iff every
// catalog circle holds <= 5 stones (rows hold <= 5 < 6 stones, and
// non-horizontal lines meet the 4 rows in <= 4 < 6 points, so catalog
// circles are the only possible violation source).
//
// Used by the shadow-identity cross-check: if every safe config at level
// Sigma has at most one addable cell, then
//     N(m,Sigma) = S(m,Sigma) - (Sigma+1) * S(m,Sigma+1)
// (see the experiment README for the exact statement and its test status).
//
// Modes:
//   count <m> <n0,n1,n2,n3> [i0lo i0hi]   S for one ordered composition
//                                          (i0-slice [i0lo,i0hi) for big m)
//   wallcontrol <m>                        all-rows-5 composition must
//                                          reproduce wall_q6.js / K1709
//                                          N(m,20) exactly (mode parity)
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
function buildContext(m, sizes) {
  const circles = generateCircles(m, 6);
  const NC = circles.length;
  const rmask = [0, 1, 2, 3].map(() => new Int32Array(NC));
  for (let id = 0; id < NC; id++) for (const k of circles[id].points) rmask[(k / m) | 0][id] |= 1 << (k % m);
  const POP = new Uint8Array(1 << m);
  for (let i = 1; i < (1 << m); i++) POP[i] = POP[i >> 1] + (i & 1);
  // per-row subset lists (size n_y) and stone-count arrays st[y][s][id]
  const subs = [], st = [];
  for (let y = 0; y < 4; y++) {
    const n = sizes[y];
    const sl = [];
    const rec = (start, rem, cur) => { if (rem === 0) { sl.push(cur); return; } for (let x = start; x <= m - rem; x++) rec(x + 1, rem - 1, cur | (1 << x)); };
    rec(0, n, 0);
    subs.push(sl);
    const arr = sl.map(S => { const a = new Uint8Array(NC); for (let id = 0; id < NC; id++) a[id] = POP[S & rmask[y][id]]; return a; });
    st.push(arr);
  }
  const p3 = new Int32Array(NC);
  for (let id = 0; id < NC; id++) {
    const pm = rmask[3][id];
    if (POP[pm] > 2) throw new Error('circle with >2 row-3 points: m=' + m + ' id=' + id);
    p3[id] = pm;
  }
  // A1[id]: bitmask over row-2 candidates with s2(id) <= 1 (used when a=b=2,
  // the only (s0,s1) pair that can force an auto-rejection at the triple stage).
  const NS2 = subs[2].length;
  const W = ((NS2 + 31) / 32) | 0;
  const A1 = new Array(NC);
  for (let id = 0; id < NC; id++) {
    const bm = new Uint32Array(W);
    for (let s = 0; s < NS2; s++) if (st[2][s][id] <= 1) bm[(s / 32) | 0] |= 1 << (s % 32);
    A1[id] = bm;
  }
  const C = [];
  for (let n = 0; n <= m; n++) {
    C[n] = [1, 0, 0, 0, 0, 0];
    for (let k = 1; k <= Math.min(5, n); k++) C[n][k] = C[n - 1][k - 1] + C[n - 1][k];
  }
  return { m, NC, sizes, subs, st, p3, A1, W, POP, C, circles };
}
// count valid r3 (size n3) given deduped constraints cpm[0..ne), ck[0..ne)
function countR3(ctx, cpm, ck, ne) {
  const { m, POP, C, sizes } = ctx;
  const n3 = sizes[3];
  let F = 0;
  const em = [];
  for (let i = 0; i < ne; i++) {
    const pm = cpm[i];
    if (ck[i] === 0) { F |= pm; continue; }
    if (POP[pm] === 2) em.push(pm);
  }
  const e = em.length;
  const f = POP[F];
  if (m - f < n3) return 0;
  const base = C[m - f][n3];
  if (e === 0) return base;
  if (e <= 12) {
    let total = 0;
    const vm = new Int32Array(1 << e);
    const par = new Uint8Array(1 << e);
    for (let T = 1; T < (1 << e); T++) par[T] = par[T >> 1] ^ (T & 1);
    for (let T = 1; T < (1 << e); T++) {
      const b = T & (-T);
      const bi = 31 - Math.clz32(b);
      vm[T] = vm[T ^ b] | em[bi];
      if (vm[T] & F) continue;
      const v = POP[vm[T]];
      if (v > n3) continue;
      const rem = n3 - v;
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
  const dfs = (pos, chosen, cur) => {
    if (chosen === n3) { cnt++; return; }
    for (let x = pos; x < m; x++) {
      if (!(allowed & (1 << x)) || (cur & adj[x])) continue;
      if (chosen + 1 + (m - x - 1) < n3) break;
      dfs(x + 1, chosen + 1, cur | (1 << x));
    }
  };
  dfs(0, 0, 0);
  return cnt;
}
function sweep(ctx, lo, hi) {
  const { m, NC, sizes, subs, st, p3, A1, W, POP, C } = ctx;
  let S = 0;
  const examples = [];
  const MAXC = 160;
  const cpm = new Int32Array(MAXC), ck = new Int8Array(MAXC);
  const valid2 = new Uint32Array(W);
  const p01 = new Uint8Array(NC);
  const paId = new Int32Array(NC), paT4 = new Int8Array(NC), paP3 = new Int32Array(NC);
  const B = new Int32Array(NC);
  const NS0 = subs[0].length, NS1 = subs[1].length, NS2 = subs[2].length;
  for (let i0 = lo; i0 < hi; i0++) {
    const s0 = st[0][i0];
    for (let i1 = 0; i1 < NS1; i1++) {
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
        const rem = NS2 % 32; if (rem) valid2[W - 1] = (1 << rem) - 1;
      } else {
        for (let w = 0; w < W; w++) {
          let x = 0xFFFFFFFF;
          for (let j = 0; j < nB; j++) x &= A1[B[j]][w];
          valid2[w] = x;
        }
        const rem = NS2 % 32; if (rem) valid2[W - 1] &= (1 << rem) - 1;
      }
      for (let w = 0; w < W; w++) {
        let bits = valid2[w];
        while (bits) {
          const bit = bits & (-bits);
          bits ^= bit;
          const i2 = w * 32 + (31 - Math.clz32(bit));
          if (i2 >= NS2) break;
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
          S += ne === 0 ? C[m][sizes[3]] : countR3(ctx, cpm, ck, ne);
          if (examples.length < 5 && ne === 0) examples.push({ i0: subs[0][i0].toString(16), i1: subs[1][i1].toString(16), i2: subs[2][i2].toString(16) });
        }
      }
    }
  }
  return { S, examples };
}
const mode = process.argv[2];
if (mode === 'count') {
  const m = parseInt(process.argv[3]);
  const sizes = process.argv[4].split(',').map(Number);
  if (sizes.length !== 4 || sizes.some(n => n < 0 || n > 5)) { console.error('sizes must be 4 values in [0,5]'); process.exit(2); }
  const lo = process.argv[5] !== undefined ? parseInt(process.argv[5]) : 0;
  const ctx = buildContext(m, sizes);
  const hi = process.argv[6] !== undefined ? parseInt(process.argv[6]) : ctx.subs[0].length;
  const t0 = Date.now();
  const res = sweep(ctx, lo, hi);
  console.log(JSON.stringify({ q: 6, m, sizes, NC: ctx.NC, NS: ctx.subs.map(s => s.length), slice: [lo, hi], S: res.S, examples: res.examples, ms: Date.now() - t0 }));
} else if (mode === 'wallcontrol') {
  // control: the all-rows-5 composition must reproduce the published wall
  // counts N(m,20) (K1709) — at the wall maximal <=> safe, so S == N there.
  const m = parseInt(process.argv[3]);
  const expect = { 6: 0, 7: 60, 8: 105892, 9: 17506883, 10: 712427718, 11: 14293008281, 12: 174185430798 };
  const ctx = buildContext(m, [5, 5, 5, 5]);
  const t0 = Date.now();
  const res = sweep(ctx, 0, ctx.subs[0].length);
  const ok = res.S === expect[m];
  console.log(JSON.stringify({ control: 'wall', m, S: res.S, expect: expect[m], ok, ms: Date.now() - t0 }));
  process.exit(ok ? 0 : 1);
} else { console.error('modes: count <m> <n0,n1,n2,n3> [lo hi] | wallcontrol <m>'); process.exit(2); }
