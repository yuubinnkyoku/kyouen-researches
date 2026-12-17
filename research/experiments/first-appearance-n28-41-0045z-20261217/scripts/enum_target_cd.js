#!/usr/bin/env node
// enum_target_cd.js -- exact enumeration of m>=5 lattice circles with a given
// reduced center denominator cd on the n x n board (points (0..n-1)^2).
//
// Method: complete 3-point triple enumeration. Every circle with m>=5 board
// points contains >= C(5,3)=10 board triples; the circumcircle of any 3 of
// its points is the circle itself, and its reduced center denominator equals
// cd for every such triple. Conversely every triple whose circumcircle has
// reduced denominator in the target set is recorded. So grouping records by
// exact circle key (q,a,b,M) gives triple-count == C(m,3) for every circle,
// and circles with triple-count >= 10 are exactly the m>=5 candidates
// (no false positives, no false negatives).
//
// Two passes (memory-safe):
//   pass A: stream all triples, keep only records whose reduced circumcenter
//           denominator q is in the target list; store a 53-bit exact-key
//           hash (8 bytes) per record. Sort; hashes with multiplicity >= 8
//           become candidates (true m>=5 circles contribute C(m,3)>=10, so
//           they are always kept; collisions only add candidates).
//   pass B: re-enumerate; for records whose hash is a candidate, store the
//           exact key; group by exact key; per-circle direct point scan gives
//           m; assert triple-count == C(m,3); report m>=5 circles.
//
// Usage:
//   node enum_target_cd.js <n> <targets-comma> [--i1lo L] [--i1hi H] \
//        [--mode passA|passB] [--outA file.bin] [--inA file.bin] --out out.json
// Chunked mode: passA with --i1lo/--i1hi writes hashes (Float64 little-endian,
// via Buffer) to --outA; a final passA call without range bounds reads and
// concatenates all --inA files, sorts and writes candidates + summary.
//
// Output JSON: { n, targets, per-target: { m5_count, m_hist, circles: [...] },
//   meta: { triples, records, ... } }.  Deterministic; no timestamps inside.

'use strict';
const fs = require('fs');

function parseArgs() {
  const args = process.argv.slice(2);
  const o = { n: 0, targets: [], mode: 'full', i1lo: 0, i1hi: -1 };
  for (let i = 0; i < args.length; i++) {
    const a = args[i];
    if (a === '--i1lo') o.i1lo = +args[++i];
    else if (a === '--i1hi') o.i1hi = +args[++i];
    else if (a === '--mode') o.mode = args[++i];
    else if (a === '--outA') o.outA = args[++i];
    else if (a === '--inA') (o.inA = o.inA || []).push(args[++i]);
    else if (a === '--out') o.out = args[++i];
    else if (a === '--thresh') o.thresh = +args[++i];
    else if (/^\d+$/.test(a) && o.n === 0) o.n = +a;
    else if (/^\d+(,\d+)*$/.test(a)) o.targets = a.split(',').map(Number);
    else { console.error('bad arg', a); process.exit(2); }
  }
  if (!o.n || !o.targets.length) { console.error('need n and targets'); process.exit(2); }
  if (!o.thresh) o.thresh = 8;
  return o;
}

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// 53-bit exact hash of the circle key (q, a, b, M).
function hash53(q, a, b, M) {
  const alo = a | 0, blo = b | 0;
  let x = Math.imul(q, 0x9E3779B1) ^ Math.imul(alo, 0x85EBCA77) ^ Math.imul(blo, 0xC2B2AE3D);
  x = x ^ Math.imul((a / 65536) | 0, 0x27D4EB2F) ^ Math.imul((b / 65536) | 0, 0x165667B1);
  const Mlo = M % 4294967296, Mhi = (M - Mlo) / 4294967296;
  x = x ^ Math.imul(Mlo | 0, 0x7F4A7C15) ^ Math.imul(Mlo >>> 16, 0x9E3779B1) ^ (Mhi | 0);
  let h = Math.imul(x ^ (x >>> 16), 0x45d9f3b);
  h = Math.imul(h ^ (h >>> 16), 0x45d9f3b);
  h = h ^ (h >>> 16);
  let y = Math.imul(q + 0x165667B1, 0x27D4EB2F) ^ Math.imul(blo, 0x9E3779B1) ^ Math.imul(alo, 0x7F4A7C15) ^ (Mhi | 0);
  y = Math.imul(y ^ (y >>> 13), 0x5bd1e995);
  y = y ^ (y >>> 15);
  // combine into 53 bits: 32 from h, 21 from y
  return (h >>> 0) * 2097152 + (y & 0x1FFFFF);
}

function comb3(m) { return m < 3 ? 0 : m * (m - 1) * (m - 2) / 6; }

function main() {
  const opt = parseArgs();
  const n = opt.n, N = n * n, W = n - 1;
  const xs = new Int32Array(N), ys = new Int32Array(N), ss = new Int32Array(N);
  for (let i = 0; i < N; i++) {
    const x = i % n, y = (i / n) | 0;
    xs[i] = x; ys[i] = y; ss[i] = x * x + y * y;
  }
  const targets = opt.targets.slice().sort((p, q2) => p - q2);
  const tIdx = new Int32Array(2 * W * W + 2); // q -> target index+1
  targets.forEach((t, k) => { tIdx[t] = k + 1; });
  const divmask = new Uint16Array(2 * W * W + 2);
  const nT = targets.length;
  for (let k = 0; k < nT; k++) {
    const t = targets[k];
    for (let v = t; v <= 2 * W * W; v += t) divmask[v] |= (1 << k);
  }
  const i1hi = opt.i1hi < 0 ? N - 2 : opt.i1hi;

  if (opt.mode === 'passA') {
    // stream, collect 2^21 hashes per part, sort the part, write sorted run file
    let parts = [];
    let cur = new Float64Array(1 << 21);
    let curCnt = 0;
    let runIdx = 0;
    const pushHash = (h) => {
      cur[curCnt++] = h;
      if (curCnt === cur.length) {
        cur.sort();
        fs.writeFileSync(opt.outA + '.run' + runIdx, Buffer.from(cur.buffer, 0, curCnt * 8));
        runIdx++;
        curCnt = 0;
      }
    };
    let triples = 0, records = 0;
    for (let i1 = opt.i1lo; i1 < i1hi; i1++) {
      const x1 = xs[i1], y1 = ys[i1], s1 = ss[i1];
      for (let i2 = i1 + 1; i2 < N - 1; i2++) {
        const ux = xs[i2] - x1, uy = ys[i2] - y1, s21 = ss[i2] - s1;
        for (let i3 = i2 + 1; i3 < N; i3++) {
          const vx = xs[i3] - x1, vy = ys[i3] - y1, s31 = ss[i3] - s1;
          const cross = ux * vy - uy * vx;
          if (cross === 0) { triples++; continue; }
          triples++;
          const Den = 2 * cross, aDen = cross > 0 ? Den : -Den;
          if (divmask[aDen] === 0) continue;
          const Nx = s21 * vy - s31 * uy, Ny = s31 * ux - s21 * vx;
          let g = gcd(aDen, Nx < 0 ? -Nx : Nx);
          g = gcd(g, Ny < 0 ? -Ny : Ny);
          const q = aDen / g;
          if (tIdx[q] === 0) continue;
          let a, b;
          if (Den < 0) { a = -(Nx / g); b = -(Ny / g); } else { a = Nx / g; b = Ny / g; }
          const M = (q * x1 - a) * (q * x1 - a) + (q * y1 - b) * (q * y1 - b);
          pushHash(hash53(q, a, b, M));
          records++;
        }
      }
    }
    if (curCnt) { cur = cur.subarray(0, curCnt); cur.sort(); fs.writeFileSync(opt.outA + '.run' + runIdx, Buffer.from(cur.buffer, cur.byteOffset, curCnt * 8)); runIdx++; }
    fs.writeFileSync(opt.outA + '.nruns', String(runIdx));
    fs.writeFileSync(opt.outA + '.meta', JSON.stringify({ n, targets, i1lo: opt.i1lo, i1hi: opt.i1hi, triples, records }));
    console.log(JSON.stringify({ mode: 'passA', n, i1lo: opt.i1lo, i1hi: opt.i1hi, triples, records, runs: runIdx }));
    return;
  }

  if (opt.mode === 'passAsort') {
    // k-way merge of sorted run files written by passA; count multiplicities;
    // hashes with multiplicity >= thresh become candidates.
    const prefix = (opt.inA && opt.inA[0]) || opt.outA;
    const nruns = +fs.readFileSync(prefix + '.nruns', 'utf8');
    const files = [];
    for (let k = 0; k < nruns; k++) files.push(prefix + '.run' + k);
    files.push(prefix + '.tail'); // possible extra file (unused, skipped if absent)
    let total = 0;
    const open = [];
    for (const f of files) {
      if (!fs.existsSync(f)) continue;
      const fd = fs.openSync(f, 'r');
      const doubles = fs.statSync(f).size / 8;
      total += doubles;
      open.push({ fd, doubles, off: 0, buf: null, bpos: 0, blen: 0 });
    }
    const CH = 1 << 18;
    const fill = (r) => {
      if (r.off >= r.doubles) return false;
      const want = Math.min(CH, r.doubles - r.off);
      if (!r.buf || r.buf.length !== want) r.buf = new Float64Array(want);
      const bb = Buffer.from(r.buf.buffer, 0, want * 8);
      fs.readSync(r.fd, bb, 0, want * 8, r.off * 8);
      r.bpos = 0; r.blen = want;
      r.off += want;
      return true;
    };
    // initialize heads
    const heads = new Float64Array(open.length);
    const alive = new Uint8Array(open.length);
    for (let i = 0; i < open.length; i++) { if (fill(open[i])) { heads[i] = open[i].buf[open[i].bpos++]; alive[i] = 1; } else alive[i] = 0; }
    const cand = [];
    let cur = null, curMult = 0;
    const advance = (i) => {
      if (open[i].bpos < open[i].blen) { heads[i] = open[i].buf[open[i].bpos++]; }
      else if (fill(open[i])) { heads[i] = open[i].buf[open[i].bpos++]; }
      else { alive[i] = 0; fs.closeSync(open[i].fd); }
    };
    // binary min-heap over live run indices (compares heads[i])
    const heap = [];
    const hswap = (a, b) => { const t = heap[a]; heap[a] = heap[b]; heap[b] = t; };
    const less = (a, b) => heads[heap[a]] < heads[heap[b]] || (heads[heap[a]] === heads[heap[b]] && heap[a] < heap[b]);
    const hpush = (idx) => {
      heap.push(idx);
      let c = heap.length - 1;
      while (c > 0) { const p = (c - 1) >> 1; if (less(c, p)) { hswap(c, p); c = p; } else break; }
    };
    const hpopMin = () => {
      const top = heap[0];
      const last = heap.pop();
      if (heap.length) {
        heap[0] = last;
        let p = 0;
        for (;;) {
          let l = 2 * p + 1, r = l + 1, m = p;
          if (l < heap.length && less(l, m)) m = l;
          if (r < heap.length && less(r, m)) m = r;
          if (m === p) break;
          hswap(p, m); p = m;
        }
      }
      return top;
    };
    for (let i = 0; i < open.length; i++) if (alive[i]) hpush(i);
    while (heap.length > 0) {
      const mi = hpopMin();
      const v = heads[mi];
      if (cur === null || v !== cur) {
        if (cur !== null && curMult >= opt.thresh) cand.push(cur);
        cur = v; curMult = 0;
      }
      curMult++;
      advance(mi);
      if (alive[mi]) hpush(mi);
    }
    if (cur !== null && curMult >= opt.thresh) cand.push(cur);
    const candArr = new Float64Array(cand);
    fs.writeFileSync(opt.out, Buffer.from(candArr.buffer, candArr.byteOffset, candArr.length * 8));
    console.log(JSON.stringify({ mode: 'passAsort', n, total, candidates: cand.length }));
    return;
  }

  // mode === 'full' or 'passB'
  let candSet = null, candArr = null;
  if (opt.mode === 'passB') {
    const b = fs.readFileSync(opt.inA ? opt.inA[0] : opt.outA);
    candArr = new Float64Array(b.buffer, b.byteOffset, b.length / 8);
    candSet = new Set();
    for (let i = 0; i < candArr.length; i++) candSet.add(candArr[i]);
  }

  // exact-record collection (passB or full): key = q:a:b:M
  const keyCount = new Map(); // key -> count
  const keyMeta = new Map();  // key -> [q,a,b,M]
  let triples = 0, records = 0, candHits = 0;
  const full = opt.mode === 'full';
  const store = (q, a, b, M) => {
    const key = q + ':' + a + ':' + b + ':' + M;
    keyCount.set(key, (keyCount.get(key) || 0) + 1);
    if (!keyMeta.has(key)) keyMeta.set(key, [q, a, b, M]);
  };
  for (let i1 = opt.i1lo; i1 < i1hi; i1++) {
    const x1 = xs[i1], y1 = ys[i1], s1 = ss[i1];
    for (let i2 = i1 + 1; i2 < N - 1; i2++) {
      const ux = xs[i2] - x1, uy = ys[i2] - y1, s21 = ss[i2] - s1;
      for (let i3 = i2 + 1; i3 < N; i3++) {
        const vx = xs[i3] - x1, vy = ys[i3] - y1, s31 = ss[i3] - s1;
        const cross = ux * vy - uy * vx;
        triples++;
        if (cross === 0) continue;
        const Den = 2 * cross, aDen = cross > 0 ? Den : -Den;
        if (divmask[aDen] === 0) continue;
        const Nx = s21 * vy - s31 * uy, Ny = s31 * ux - s21 * vx;
        let g = gcd(aDen, Nx < 0 ? -Nx : Nx);
        g = gcd(g, Ny < 0 ? -Ny : Ny);
        const q = aDen / g;
        if (tIdx[q] === 0) continue;
        let a, b;
        if (Den < 0) { a = -(Nx / g); b = -(Ny / g); } else { a = Nx / g; b = Ny / g; }
        const M = (q * x1 - a) * (q * x1 - a) + (q * y1 - b) * (q * y1 - b);
        records++;
        if (full) { store(q, a, b, M); }
        else {
          const h = hash53(q, a, b, M);
          if (candSet.has(h)) { candHits++; store(q, a, b, M); }
        }
      }
    }
  }

  // group, verify, report
  const perTarget = {};
  for (const t of targets) perTarget[t] = { m5_count: 0, m_hist: {}, circles: [] };
  let checked = 0, assertFails = 0;
  const circlesAll = [];
  for (const [key, cnt] of keyCount) {
    if (cnt < 10) continue;
    const [q, a, b, M] = keyMeta.get(key);
    // direct scan
    let m = 0; const pts = [];
    for (let i = 0; i < N; i++) {
      const dx = q * xs[i] - a, dy = q * ys[i] - b;
      if (dx * dx + dy * dy === M) { m++; pts.push([xs[i], ys[i]]); }
    }
    checked++;
    if (comb3(m) !== cnt) { assertFails++; console.error('ASSERT-FAIL', key, cnt, m); continue; }
    if (m >= 5) {
      const tt = perTarget[q];
      tt.m5_count++;
      tt.m_hist[m] = (tt.m_hist[m] || 0) + 1;
      tt.circles.push({ q, a, b, M, m, triples: cnt, points: pts });
    }
  }
  // sort circles deterministically
  for (const t of targets) {
    const c = perTarget[t].circles;
    c.sort((u, v) => (u.M - v.M) || (u.a - v.a) || (u.b - v.b));
  }
  const out = {
    n, targets,
    mode: opt.mode, i1lo: opt.i1lo, i1hi: opt.i1hi,
    triples, records,
    candidates: candArr ? candArr.length : null,
    candHits: full ? null : candHits,
    circlesChecked: checked, assertFails,
    perTarget,
  };
  if (opt.out) fs.writeFileSync(opt.out, JSON.stringify(out));
  const summary = { n, targets, triples, records, circlesChecked: checked, assertFails,
    m5: {} };
  for (const t of targets) summary.m5[t] = perTarget[t].m5_count;
  console.log(JSON.stringify(summary));
}

main();
