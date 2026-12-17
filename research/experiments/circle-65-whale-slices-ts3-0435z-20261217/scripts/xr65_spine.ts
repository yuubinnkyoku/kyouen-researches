// xr65_spine.ts - analytic spine-prune check for the second-deviation slice
// decomposition used by xr65_ts3.ts (kit circle-65-whale-slices-ts3-0435z-20261217).
//
// For slice d (prefix [1]*d+[0]: positions 0..d-1 excluded, d included), the
// whole-slice traversal starts at A_{d+1} = (d+1, d). The all-exclude spine
// A_i = (i, i-1) for i = d+1..151; A_151 = (151, 150) is the sub-chain leaf.
// Each spine node is checked (in dfs order) BEFORE its children:
//   threshold: s + SM[i][151-i] >= threshold
//   x-band:    sx + mnX[i][151-i] <= 0 <= sx + mxX[i][151-i]
//   y-band:    sy + mnY[i][151-i] <= 0 <= sy + mxY[i][151-i]
// where s/sx/sy accumulate fl/fvx/fvy over excluded positions (0..d-1, d+1..i-1).
// If the first failing spine node is A_p, the whole-slice tree contains only
// pieces e = d+1..p-1 plus (p-d) spine nodes (A_p itself is visited then pruned).
// If the spine survives to A_151, all pieces count and the spine contributes
// 150-d nodes (A_151 is the sub-chain piece root, counted in that piece).
//
// This check predicts the piece-sum reconciliation BEFORE running the search.
// Measured results (idx421, extras=[], k=2):
//   d=128: survives   d=129: survives   d=130: pruned at A_150 (x-band)
//   d=131: pruned at A_150 (x-band)   d=136: survives
// All five predictions confirmed by exact piece-sum reconciliation against the
// published per-slice table (see output/ts3-batches.json).
//
// Setup (DOM, order, fl, SM, mnX/mxX/mnY/mxY, threshold) is identical to
// xr65_ts3.ts; only the spine walk below is new.

function spineCheck(d: number) {
  // ... setup as in xr65_ts3.ts (DOM build, order sort, fl/fvx/fvy, SM/band
  // suffix tables, threshold = TOTflo - eff with eff for k=2) ...
  let s = 0, sx = 0, sy = 0;
  for (let i = 0; i < d; i++) { s += fl[i]; sx += fvx[i]; sy += fvy[i]; }
  for (let i = d + 1; i <= 151; i++) {
    const rem = nE - (i - 1);
    if (rem === 0) return { prunePoint: null, note: "spine survives; sub-chain leaf A_151 reached" };
    const base = i * W;
    const failT = s + SM[base + rem] < threshold;
    const failX = sx + mnX[base + rem] > 0 || sx + mxX[base + rem] < 0;
    const failY = sy + mnY[base + rem] > 0 || sy + mxY[base + rem] < 0;
    if (failT || failX || failY) return { prunePoint: i, failT, failX, failY };
    s += fl[i]; sx += fvx[i]; sy += fvy[i];
  }
  return { prunePoint: null };
}
