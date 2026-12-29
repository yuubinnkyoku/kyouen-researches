// Exhaustive search: k-stone maximal safe sets on n x n (q=4: no 4 points on a circle or line)
// SAT -> witness; UNSAT -> exhaustive proof (finite complete enumeration).
// Modes:
//  span: root in row 0, x<=floor((n-1)/2); others index>root; >=1 stone in row n-1.
//        Complete up to D4 when k < s_{n-1} (window reduction; see kit README).
//  rep:  root in D4 reps {0<=y<=x<=floor((n-1)/2)}; others any index>root ordering.
//        Complete always (used for calibration).
// Semantics: cnt[C] = (#stones on C) - 1 (first stone on a curve adds no pair increment).
// Safety is O(1): coverCnt[x] = # 3-stone curves through x; placing x is unsafe iff > 0.
//
// v2 (2026-12-29, same-session follow-up to the published v1):
//  - Refactored into makeSearcher(N,K,MODE) factory; per-chunk state reset via runChunk().
//  - runChunk({root,s1,s2,s3,s4,s5}, tleSec): restricts the 2nd..6th stones to the given
//    indices (null = unrestricted). Prefix restriction is complete: every k-stone set
//    with the given prefix is still enumerated. CLI behavior of v1 is preserved exactly
//    (same DONE/PARTIAL-TIMEOUT/LEVELSTATS lines; complete-run node counts identical).
//  - Single-chunk CLI: node search.js --chunk N K MODE ROOT S1 S2 S3 S4 S5 TLE
//    (S1..S5 as 'x' or '-' mean unrestricted).
//  - module.exports = { makeSearcher } for run_chunks.js (adaptive chunked grind).
const fs = require('fs');
const path = require('path');

function makeSearcher(N, K, MODE) {
  const data = JSON.parse(fs.readFileSync(path.join(__dirname, '..', `curves_${N}.json`), 'utf8'));
  const NP = N * N;
  const curves = data.curves.map(c => c.pts);
  const nc = curves.length;
  const W = Math.ceil(NP / 32);
  const mask = new Uint32Array(nc * W);
  curves.forEach((pts, ci) => { for (const p of pts) mask[ci * W + (p >> 5)] |= (1 << (p & 31)); });
  // pair curves (flat, both directions)
  const pairStart = new Int32Array(NP * NP + 1);
  const pairArr = (() => {
    const tmp = new Map();
    for (let ci = 0; ci < nc; ci++) {
      const pts = curves[ci];
      for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
        const ka = pts[i] * NP + pts[j], kb = pts[j] * NP + pts[i];
        if (!tmp.has(ka)) { tmp.set(ka, []); tmp.set(kb, []); }
        tmp.get(ka).push(ci); tmp.get(kb).push(ci);
      }
    }
    const arr = [];
    let idx = 0;
    for (let a = 0; a < NP; a++) for (let b = 0; b < NP; b++) {
      const k = a * NP + b; pairStart[k] = idx;
      const l = tmp.get(k); if (l) { for (const ci of l) arr.push(ci); idx += l.length; }
    }
    pairStart[NP * NP] = idx;
    return Int32Array.from(arr);
  })();
  // ---- persistent tables / state ----
  const cnt = new Int32Array(nc);
  const stampArr = new Int32Array(nc); let stamp = 0;
  const coverCnt = new Int32Array(NP);
  const cnt2count = new Int32Array(NP);
  const inS = new Uint8Array(NP);
  const placed = [];
  let unc = 0, nDoomed2 = 0, hasBottom = false;
  const L2 = []; const posInL2 = new Int32Array(nc).fill(-1);
  const curStampP = new Int32Array(NP); let pStamp = 0;
  const trailCi = [], trailOld = [], trailL2 = [];
  for (let i = 0; i < K; i++) { trailCi.push([]); trailOld.push([]); trailL2.push([]); }
  function l2Enter(ci) { posInL2[ci] = L2.length; L2.push(ci); }
  function l2Leave(ci) { const p = posInL2[ci]; const lastc = L2[L2.length - 1]; L2[p] = lastc; posInL2[lastc] = p; L2.pop(); posInL2[ci] = -1; }
  function l2Undo(ev) { const ci = ev & 0x3FFFFFFF; if (ev & 0x40000000) l2Leave(ci); else l2Enter(ci); }
  const candBuf = [];
  function place(x) {
    if (coverCnt[x] > 0) return false; // x is on a 3-stone curve -> would be the 4th stone
    const lvl = placed.length;
    const tCi = trailCi[lvl], tOld = trailOld[lvl], tL2 = trailL2[lvl];
    tCi.length = 0; tOld.length = 0; tL2.length = 0;
    stamp++;
    candBuf.length = 0;
    for (let i = 0; i < placed.length; i++) {
      const a = placed[i];
      const base = a * NP + x;
      for (let j = pairStart[base]; j < pairStart[base + 1]; j++) {
        const ci = pairArr[j];
        if (stampArr[ci] === stamp) continue;
        stampArr[ci] = stamp;
        if (cnt[ci] >= 2) return false; // x would be the 4th stone on this curve
        candBuf.push(ci);
      }
    }
    // commit stone first (event loops skip x via inS), then curve events
    inS[x] = 1;
    unc--; // x was uncovered (safety guarantees no 3-stone curve through x)
    if (cnt2count[x] === 0) nDoomed2--; // x was doomed
    if (x >= N * (N - 1)) hasBottom = true;
    placed.push(x);
    for (let u = 0; u < candBuf.length; u++) {
      const ci = candBuf[u];
      const old = cnt[ci];
      cnt[ci] = old + 1;
      tCi.push(ci); tOld.push(old);
      const pts = curves[ci];
      if (old === 0) { // stones 1->2: becomes a 2-stone curve
        l2Enter(ci); tL2.push(ci | 0x40000000);
        for (let v = 0; v < pts.length; v++) { const q = pts[v]; if (inS[q]) continue; cnt2count[q]++; if (coverCnt[q] === 0 && cnt2count[q] === 1) nDoomed2--; }
      } else if (old === 1) { // stones 2->3: becomes a 3-stone curve
        l2Leave(ci); tL2.push(ci);
        for (let v = 0; v < pts.length; v++) { const q = pts[v]; if (inS[q]) continue; coverCnt[q]++; if (coverCnt[q] === 1) { unc--; if (cnt2count[q] === 0) nDoomed2--; } }
      }
    }
    return true;
  }
  function unplace() {
    const x = placed.pop();
    const lvl = placed.length;
    const tCi = trailCi[lvl], tOld = trailOld[lvl], tL2 = trailL2[lvl];
    for (let t = tCi.length - 1; t >= 0; t--) {
      const ci = tCi[t]; const old = tOld[t]; const cur = cnt[ci];
      cnt[ci] = old;
      const pts = curves[ci];
      if (cur === 1 && old === 0) { // stones 2->1
        for (let u = 0; u < pts.length; u++) { const q = pts[u]; if (inS[q]) continue; cnt2count[q]--; if (coverCnt[q] === 0 && cnt2count[q] === 0) nDoomed2++; }
      } else if (cur === 2 && old === 1) { // stones 3->2
        for (let u = 0; u < pts.length; u++) { const q = pts[u]; if (inS[q]) continue; coverCnt[q]--; if (coverCnt[q] === 0) { unc++; if (cnt2count[q] === 0) nDoomed2++; } }
      }
    }
    for (let t = tL2.length - 1; t >= 0; t--) l2Undo(tL2[t]);
    tCi.length = 0; tOld.length = 0; tL2.length = 0;
    inS[x] = 0;
    unc++;
    if (cnt2count[x] === 0) nDoomed2++;
    if (x >= N * (N - 1)) { hasBottom = false; for (const p of placed) if (p >= N * (N - 1)) { hasBottom = true; break; } }
  }
  // ---- witness verification (independent full recheck) ----
  function verifyWitness(S) {
    for (let ci = 0; ci < nc; ci++) {
      const pts = curves[ci]; let c = 0;
      for (const p of pts) if (S.includes(p)) c++;
      if (c >= 4) return { ok: false, why: 'unsafe curve ' + ci };
    }
    for (let p = 0; p < NP; p++) {
      if (S.includes(p)) continue;
      let cov = false;
      for (let ci = 0; ci < nc; ci++) {
        const pts = curves[ci];
        if (!pts.includes(p)) continue;
        let c = 0; for (const q of pts) if (S.includes(q)) c++;
        if (c >= 3) { cov = true; break; }
      }
      if (!cov) return { ok: false, why: 'uncovered point ' + p };
    }
    return { ok: true };
  }
  // ---- per-chunk run state ----
  let nodes = 0, witnesses = [], timedOut = false;
  let lvlNodes = new Array(K + 1).fill(0);
  let lvlPlace = new Array(K + 1).fill(0);
  let lvlUnsafe = new Array(K + 1).fill(0);
  let f2Restrict = 0, f2Normal = 0;
  let chunkT0 = 0, chunkTle = 0;
  let filt = [null, null, null, null, null]; // s1..s5
  const BOTTOM_ROW = N * (N - 1);
  function dfs(f) {
    nodes++;
    lvlNodes[placed.length]++;
    if (chunkTle > 0 && (nodes & 0x3FFF) === 0 && (Date.now() - chunkT0) / 1000 > chunkTle) throw { timeout: true };
    if (f === 0) {
      if (unc === 0 && (MODE !== 'span' || hasBottom)) {
        const S = placed.slice();
        const v = verifyWitness(S);
        if (!v.ok) throw new Error('BUG: search produced invalid witness: ' + v.why + ' S=' + JSON.stringify(S));
        witnesses.push(S.slice());
        if (chunkOut) fs.appendFileSync(chunkOut, JSON.stringify({ n: N, k: K, mode: MODE, witness: S }) + '\n');
        console.log('WITNESS k=' + K + ': ' + JSON.stringify(S));
      }
      return;
    }
    if (f === 1) {
      if (nDoomed2 > 0) return; // some uncovered point has no 2-curve: last stone cannot cover it
      let pStar = -1, best = 1 << 30;
      for (let p = 0; p < NP; p++) { if (inS[p] || coverCnt[p] > 0) continue; if (cnt2count[p] < best) { best = cnt2count[p]; pStar = p; } }
      if (pStar < 0) return;
      pStamp++;
      const last = placed[placed.length - 1];
      const needBottom = (MODE === 'span') && !hasBottom;
      for (let li = 0; li < L2.length; li++) {
        const ci = L2[li];
        if (((mask[ci * W + (pStar >> 5)] >> (pStar & 31)) & 1) === 0) continue;
        const pts = curves[ci];
        for (const q of pts) {
          if (inS[q] || q <= last) continue;
          if (needBottom && q < BOTTOM_ROW) continue;
          if (curStampP[q] === pStamp) continue;
          curStampP[q] = pStamp;
          if (place(q)) {
            if (unc === 0) dfs(0);
            unplace();
          }
        }
      }
      return;
    }
    // f >= 2: candidates in increasing index order among non-root stones.
    let start, skip = -1;
    if (placed.length === 1 && MODE === 'rep') { start = 0; skip = placed[0]; }
    else start = placed[placed.length - 1] + 1;
    if (f === 2 && nDoomed2 > 0) {
      f2Restrict++;
      // doomed point q1: the last two stones must lie on a common curve through q1 holding
      // exactly 1 placed stone (cnt==0 and contains a placed stone). Restrict the 7th stone
      // to such curves through q1 (complete relaxation; see kit README).
      let q1 = -1;
      for (let p = 0; p < NP; p++) { if (!inS[p] && coverCnt[p] === 0 && cnt2count[p] === 0) { q1 = p; break; } }
      pStamp++;
      for (let i = 0; i < placed.length; i++) {
        const a = placed[i];
        const base = a * NP + q1;
        for (let j = pairStart[base]; j < pairStart[base + 1]; j++) {
          const ci = pairArr[j];
          if (cnt[ci] !== 0) continue;
          const pts = curves[ci];
          for (let u = 0; u < pts.length; u++) {
            const q = pts[u];
            if (q < start || inS[q] || curStampP[q] === pStamp) continue;
            curStampP[q] = pStamp;
            lvlPlace[placed.length]++;
            if (place(q)) { dfs(1); unplace(); } else lvlUnsafe[placed.length]++;
          }
        }
      }
      return;
    }
    if (f === 2) f2Normal++;
    for (let x = start; x < NP; x++) {
      if (x === skip || inS[x]) continue; // inS: rep mode may revisit the root index
      // chunk prefix filters (stones 2..5)
      if (placed.length >= 1 && placed.length <= 5) {
        const fv = filt[placed.length - 1];
        if (fv !== null && x !== fv) continue;
      }
      lvlPlace[placed.length]++;
      if (place(x)) { dfs(f - 1); unplace(); } else lvlUnsafe[placed.length]++;
    }
  }
  let chunkOut = '';
  function resetState() {
    placed.length = 0;
    cnt.fill(0); stampArr.fill(0); stamp = 0;
    coverCnt.fill(0); cnt2count.fill(0); inS.fill(0);
    unc = NP; nDoomed2 = NP; hasBottom = false;
    L2.length = 0; posInL2.fill(-1);
    curStampP.fill(0); pStamp = 0;
    nodes = 0; witnesses = []; timedOut = false;
    f2Restrict = 0; f2Normal = 0;
    lvlNodes = new Array(K + 1).fill(0);
    lvlPlace = new Array(K + 1).fill(0);
    lvlUnsafe = new Array(K + 1).fill(0);
  }
  // Run one prefix-restricted chunk. filters: {root, s1, s2, s3, s4} (s* null = unrestricted).
  // Complete for the given prefix: enumerates every maximal safe set whose first stones
  // match the fixed indices (span-mode root/second-stone semantics unchanged).
  function runChunk(filters, tleSec, outFile) {
    resetState();
    filt = [filters.s1 ?? null, filters.s2 ?? null, filters.s3 ?? null, filters.s4 ?? null, filters.s5 ?? null];
    chunkOut = outFile || '';
    chunkT0 = Date.now();
    chunkTle = tleSec || 0;
    place(filters.root);
    try { dfs(K - 1); } catch (e) { if (e && e.timeout) { timedOut = true; } else throw e; }
    while (placed.length) unplace();
    return {
      status: timedOut ? 'TIMEOUT' : 'DONE',
      nodes, witnesses: witnesses.slice(),
      seconds: (Date.now() - chunkT0) / 1000,
      levelStats: { lvlNodes, lvlPlace, lvlUnsafe, f2Restrict, f2Normal }
    };
  }
  function roots() {
    if (MODE === 'span') { const out = []; for (let x = 0; x <= Math.floor((N - 1) / 2); x++) out.push(x); return out; }
    const out = [];
    for (let x = 0; x <= Math.floor((N - 1) / 2); x++) for (let y = 0; y <= x; y++) out.push(y * N + x);
    return out;
  }
  return { roots, runChunk, NP, N, K, MODE };
}
module.exports = { makeSearcher };

// ---- CLI ----
if (require.main === module) {
  if (process.argv[2] === '--chunk') {
    // node search.js --chunk N K MODE ROOT S1 S2 S3 S4 S5 TLE  (S*=x or - => unrestricted)
    const N = parseInt(process.argv[3]), K = parseInt(process.argv[4]);
    const MODE = process.argv[5] || 'span';
    const root = parseInt(process.argv[6]);
    const num = (s) => (s === 'x' || s === '-' || s === undefined) ? null : parseInt(s);
    const filters = { root, s1: num(process.argv[7]), s2: num(process.argv[8]), s3: num(process.argv[9]), s4: num(process.argv[10]), s5: num(process.argv[11]) };
    const tle = parseFloat(process.argv[12] || '0');
    const searcher = makeSearcher(N, K, MODE);
    const res = searcher.runChunk(filters, tle);
    console.log(JSON.stringify({ n: N, k: K, mode: MODE, ...filters, status: res.status, nodes: res.nodes, witnesses: res.witnesses.length, seconds: +res.seconds.toFixed(1) }));
    process.exit(0);
  }
  const N = parseInt(process.argv[2]);
  const K = parseInt(process.argv[3]);
  const MODE = process.argv[4] || 'span';
  const TIME_LIMIT_S = parseFloat(process.argv[5] || '0');
  const OUT_FILE = process.argv[6] || '';
  const t0 = Date.now();
  const searcher = makeSearcher(N, K, MODE);
  let totalNodes = 0, totalWit = 0, timedOutAny = false, lastStats = null;
  for (const r of searcher.roots()) {
    const remain = TIME_LIMIT_S > 0 ? TIME_LIMIT_S - (Date.now() - t0) / 1000 : 0;
    if (TIME_LIMIT_S > 0 && remain <= 0) { console.log('TIMEOUT at root ' + r); timedOutAny = true; break; }
    const res = searcher.runChunk({ root: r }, TIME_LIMIT_S > 0 ? remain : 0, OUT_FILE);
    totalNodes += res.nodes; totalWit += res.witnesses.length; lastStats = res.levelStats;
    if (res.status === 'TIMEOUT') { console.log('TIMEOUT root=' + r + ' nodes=' + totalNodes); timedOutAny = true; break; }
    console.error(`root ${r} done: nodes=${totalNodes} witnesses=${totalWit} elapsed=${((Date.now()-t0)/1000).toFixed(1)}s`);
  }
  if (timedOutAny && lastStats) console.log('LEVELSTATS ' + JSON.stringify(lastStats));
  if (timedOutAny) console.log(`PARTIAL-TIMEOUT n=${N} k=${K} mode=${MODE} nodes=${totalNodes} witnesses=${totalWit} time=${((Date.now()-t0)/1000).toFixed(1)}s`);
  console.log(`DONE n=${N} k=${K} mode=${MODE} nodes=${totalNodes} witnesses=${totalWit} time=${((Date.now()-t0)/1000).toFixed(1)}s verdict=${totalWit > 0 ? 'SAT' : 'UNSAT(roots covered)'}`);
}
