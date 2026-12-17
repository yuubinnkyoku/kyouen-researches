const C = require('./closure_core.js');
const { PLO12, bfloor, buildCtx, subcaseContextsSafe } = C;
const { ClassFramework } = require('./profile67.js');
// counting DFS with per-axis exact-r class-level reachability oracle
const ctx = buildCtx(67, 67);
const fw = new ClassFramework(ctx);
const { subs } = subcaseContextsSafe(ctx, 4);
const sc = subs.find(s => s.label === 't1');
const assign = sc.assigns[0];
const cctx = fw.ctx;
const pinned = assign.dirs;
const need = cctx.M - pinned.length;
let pinnedFlo = 0, pinnedWx = 0, pinnedWy = 0;
for (const d of pinned) { pinnedFlo += cctx.FLO[d]; pinnedWx += cctx.DOM[d][0]; pinnedWy += cctx.DOM[d][1]; }
const effBound = sc.bound - pinnedFlo;
const tx = -assign.tv[0] - pinnedWx, ty = -assign.tv[1] - pinnedWy;
const L = fw.L;
const caps = new Int32Array(L); const tables = [];
for (let ci = 0; ci < L; ci++) { const t = fw.tableFor(ci, pinned); caps[ci] = t.freeSize; tables.push(t); }
const suf = fw.sufminTables({ cap: caps, need });
const byN = tables.map(t => { const g = new Map(); for (const [k, c] of t.cnt) { const [n, sx, sy] = fw.unkey(k); if (!g.has(n)) g.set(n, []); g.get(n).push([sx, sy, c, k]); } return g; });

// ---- build per-axis reachability bitsets: reach[i][rem] over offset sums ----
function buildReach(axis) { // axis 0 = x, 1 = y
  // per class: sums by n (from state tables)
  const clsSums = tables.map(t => {
    const byn = new Map();
    for (const k of t.cnt.keys()) {
      const [n, sx, sy] = fw.unkey(k);
      const v = axis === 0 ? sx : sy;
      if (!byn.has(n)) byn.set(n, []);
      byn.get(n).push(v);
    }
    return byn;
  });
  const XMAX = cctx.DOM.reduce((a, v) => a + Math.abs(axis === 0 ? v[0] : v[1]), 0);
  const W = 2 * XMAX + 1;
  const NB = Math.ceil(W / 8);
  const reach = [];
  for (let i = 0; i <= L; i++) { const row = []; for (let r = 0; r <= need; r++) row.push(new Uint8Array(NB)); reach.push(row); }
  setBit(reach[L][0], XMAX);
  for (let i = L - 1; i >= 0; i--) {
    for (let r = 0; r <= need; r++) {
      const dst = reach[i][r];
      const g = clsSums[i];
      for (const [n, sums] of g) {
        if (n > r) continue;
        const src = reach[i + 1][r - n];
        for (const s of sums) {
          orShift(dst, src, s, NB);
        }
      }
    }
  }
  return { reach, XMAX, NB };
}
function setBit(bs, off) { bs[off >> 3] |= 1 << (off & 7); }
function getBit(bs, off) { return (bs[off >> 3] >> (off & 7)) & 1; }
function orShift(dst, src, shift, NB) {
  // dst |= src << shift  (offset space: bit index = value + XMAX)
  const s = shift >> 3, sb = shift & 7;
  if (s >= NB) return;
  if (sb === 0) { for (let b = NB - 1; b >= s; b--) dst[b] |= src[b - s]; return; }
  for (let b = NB - 1; b >= s + 1; b--) {
    dst[b] |= (src[b - s] << sb) | (src[b - s - 1] >> (8 - sb));
  }
  dst[s] |= src[0] << sb;
}
const RX = buildReach(0), RY = buildReach(1);

let visited = 0, closed = 0, pruned = 0;
const t0 = Date.now();
const DEADLINE = t0 + 150000;
class TimeUp extends Error {}
function rec(i, rem, s, sx, sy, prod) {
  if ((++visited & 0xfffff) === 0 && Date.now() > DEADLINE) throw new TimeUp();
  if (rem === 0) { if (sx === tx && sy === ty) closed += prod; return; }
  if (i >= L) return;
  if (s + suf[i][rem] > effBound) return;
  // oracle prune
  const dx = tx - sx, dy = ty - sy;
  if (Math.abs(dx) > RX.XMAX || !getBit(RX.reach[i][rem], dx + RX.XMAX)) { pruned++; return; }
  if (Math.abs(dy) > RY.XMAX || !getBit(RY.reach[i][rem], dy + RY.XMAX)) { pruned++; return; }
  const g = byN[i]; const fi = fw.classes[i].flo;
  const cap = Math.min(caps[i], rem);
  for (let n = 0; n <= cap; n++) {
    const ns = s + n * fi;
    if (ns + suf[i + 1][rem - n] > effBound) continue;
    const states = g.get(n); if (!states) continue;
    for (const [ax, ay, ways] of states) rec(i + 1, rem - n, ns, sx + ax, sy + ay, prod * ways);
  }
}
const tb = Date.now();
try { rec(0, need, 0, 0, 0, 1); console.log(`COMPLETE closed=${closed} visited=${visited.toLocaleString('en-US')} pruned=${pruned.toLocaleString('en-US')} ${((Date.now()-t0)/1000).toFixed(1)}s oracleBuild=${((tb-t0)/1000).toFixed(1)}s`); }
catch (e) { if (e instanceof TimeUp) console.log(`TIMEUP closed-so-far=${closed.toLocaleString('en-US')} visited=${visited.toLocaleString('en-US')} pruned=${pruned.toLocaleString('en-US')} rate=${(visited/((Date.now()-tb)/1000)/1e6).toFixed(1)}M/s oracleBuild=${((tb-t0)/1000).toFixed(1)}s`); else throw e; }
