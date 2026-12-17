// xr65_ts3.ts - third-runtime (TypeScript) re-verification of the K2562
// whale slice tables (idx 153 / idx 421, m=66 on board 65, extras=[]).
// Faithful port of the published independent Python verifier xr65_verify.py
// (kit circle-65-m66-closure-0435z-20261217, git blob 33ffe82b2649683b3ecb3df7ef7f4af965202d12),
// function closure_indep: same traversal order (order = flo12 desc, tie-break -a,-b),
// same pruning conditions (SM suffix-max sum bound vs threshold; mnX/mxX/mnY/mxY
// centroid band checks), same counting semantics (leaves / closed / cyclic / nodes).
// Mechanical differences: TypeScript, typed arrays, Uint8Array flag exclude
// management, flo12 via BigInt integer sqrt (exact), all other arithmetic in
// Number (double) - exact for extras=[] because every intermediate is < 2^53
// (vertex coords |x|,|y| <= 924; cyclic_int terms <= 4.7e13; TOTflo ~ 1.3e15).
//
// Execution environment (measured): sandboxed TS, one 2-second compute window
// per call; the program replays from the start whenever a tool result arrives,
// so all heavy compute must sit in the single segment after the last tool call.
// performance.now() returns 0 in this sandbox, so batches are planned from the
// PUBLISHED per-slice node counts (verifier-slices-*.jsonl) instead of
// wall-clock guards. Measured throughput ~50-90M nodes/s.
//
// Usage: set CASE (153 or 421) and BATCH (slice d list, 150 = chain), or use
// PIECES mode for the second-deviation partition of slice d=128. The published
// table is fetched via the github_app connector and compared in-program.

const CASE = 153;          // 153 (k=3) or 421 (k=2), both extras=[]
const BATCH = [0, 1, 2];   // slice ids to run; 150 = chain; e.g. [112..123]
const PIECES_MODE = false; // true: run second-deviation pieces of slice 128

async function main() {
  const fv = await tools.github_app.get_file_contents({
    owner: "yuubinnkyoku", repo: "kyouen-researches",
    path: "research/experiments/circle-65-whale-slices-0635z-20261217/output/verifier-slices-" + CASE + ".jsonl",
    ref: "refs/heads/main",
  });
  const rows = fv.result.content[1].resource.text.trim().split("\n").map(l => JSON.parse(l));
  const byD = new Map<number, any>();
  for (const r of rows) byD.set(r.chain ? 150 : r.d, r);

  function isqrtBig(n: bigint): bigint {
    if (n < 2n) return n;
    let x = n; let y = (n + 1n) / 2n;
    while (y < x) { x = y; y = (y + n / y) / 2n; }
    return x;
  }
  const flCache = new Map<number, number>();
  const flo12 = (l2: number) => {
    let v = flCache.get(l2);
    if (v === undefined) { v = Number(isqrtBig(BigInt(l2) * 10n ** 24n)); flCache.set(l2, v); }
    return v;
  };
  const gcd = (a: number, b: number) => { while (b) { const t = a % b; a = b; b = t; } return a; };
  const DOM: [number, number, number][] = [];
  for (let a = -14; a <= 14; a++) for (let b = -14; b <= 14; b++) {
    if (a === 0 && b === 0) continue;
    if (gcd(Math.abs(a), Math.abs(b)) !== 1) continue;
    const l2 = a * a + b * b;
    if (l2 <= 109) DOM.push([a, b, l2]);
  }
  DOM.sort((x, y) => x[2] - y[2] || x[0] - y[0] || x[1] - y[1]);
  const eff = Number(BigInt(4 * 64 * 408 - 239 * (CASE === 153 ? 3 : 2)) * 10n ** 12n / 408n);
  const TAU = Math.PI * 2;
  const akey = (v: [number, number, number]) => {
    const h = (v[1] > 0 || (v[1] === 0 && v[0] > 0)) ? 0 : 1;
    let t = Math.atan2(v[1], v[0]) % TAU; if (t < 0) t += TAU;
    return h * 100 + t;
  };
  const ANG = [...DOM].sort((p, q) => akey(p) - akey(q));
  const nF = 216, nE = 150;
  const order = [...DOM].sort((x, y) => flo12(y[2]) - flo12(x[2]) || y[0] - x[0] || y[1] - x[1]);
  const fl = new Float64Array(nF), fvx = new Float64Array(nF), fvy = new Float64Array(nF);
  let TOTflo = 0;
  for (let i = 0; i < nF; i++) { fl[i] = flo12(order[i][2]); fvx[i] = order[i][0]; fvy[i] = order[i][1]; TOTflo += fl[i]; }
  const threshold = TOTflo - eff;
  const W = nE + 1;
  const SM = new Float64Array((nF + 1) * W), mnX = new Float64Array((nF + 1) * W), mxX = new Float64Array((nF + 1) * W), mnY = new Float64Array((nF + 1) * W), mxY = new Float64Array((nF + 1) * W);
  for (let i = nF - 1; i >= 0; i--) {
    const m = nF - i;
    const sf = Array.from(fl.slice(i)).sort((p, q) => q - p);
    const ax = Array.from(fvx.slice(i)).sort((p, q) => p - q);
    const dx = Array.from(fvx.slice(i)).sort((p, q) => q - p);
    const ay = Array.from(fvy.slice(i)).sort((p, q) => p - q);
    const dy = Array.from(fvy.slice(i)).sort((p, q) => q - p);
    const ps = (arr: number[]) => { const out = [0]; let t = 0; for (const x of arr) { t += x; out.push(t); } return out; };
    const dS = ps(sf), aX = ps(ax), dX = ps(dx), aY = ps(ay), dY = ps(dy);
    const base = i * W;
    for (let c = 0; c <= nE; c++) {
      SM[base + c] = c <= m ? dS[c] : -Infinity;
      mnX[base + c] = c <= m ? aX[c] : Infinity;
      mxX[base + c] = c <= m ? dX[c] : -Infinity;
      mnY[base + c] = c <= m ? aY[c] : Infinity;
      mxY[base + c] = c <= m ? dY[c] : -Infinity;
    }
  }
  const posOf = new Map<string, number>();
  for (let i = 0; i < nF; i++) posOf.set(order[i][0] + "," + order[i][1], i);
  const angPos: number[] = [];
  for (const v of ANG) angPos.push(posOf.get(v[0] + "," + v[1])!);
  const excl = new Uint8Array(nF);
  const vx = new Float64Array(66), vy = new Float64Array(66);
  function cyclicInt(n: number): boolean {
    const x0 = vx[0], y0 = vy[0];
    let j1 = -1;
    for (let j = 1; j < n; j++) if (vx[j] !== x0 || vy[j] !== y0) { j1 = j; break; }
    if (j1 === -1) return false;
    const x1 = vx[j1] - x0, y1 = vy[j1] - y0;
    const q1 = x1 * x1 + y1 * y1;
    let j2 = -1;
    for (let j = j1 + 1; j < n; j++) {
      const rx = vx[j] - x0, ry = vy[j] - y0;
      if (x1 * ry - y1 * rx !== 0) { j2 = j; break; }
    }
    if (j2 === -1) return false;
    const x2 = vx[j2] - x0, y2 = vy[j2] - y0;
    const q2 = x2 * x2 + y2 * y2;
    const M0 = y1 * q2 - q1 * y2, M1 = x1 * q2 - q1 * x2, M2 = x1 * y2 - y1 * x2;
    for (let j = 0; j < n; j++) {
      if (j === 0 || j === j1 || j === j2) continue;
      const x = vx[j] - x0, y = vy[j] - y0;
      if (-x * M0 + y * M1 - (x * x + y * y) * M2 !== 0) return false;
    }
    return true;
  }
  function doClosed(): number {
    let x = 0, y = 0, n = 0;
    for (const p of angPos) {
      if (excl[p]) continue;
      x += order[p][0]; y += order[p][1];
      vx[n] = x; vy[n] = y; n++;
    }
    if (x !== 0 || y !== 0 || n !== 66) throw new Error("assert " + x + "," + y + "," + n);
    return n;
  }
  let leaves = 0, closed = 0, cyc = 0, nodes = 0;
  function dfs(i: number, cnt: number, s: number, sx_: number, sy_: number): void {
    nodes++;
    if (cnt === nE) {
      leaves++;
      if (sx_ === 0 && sy_ === 0) {
        closed++;
        if (cyclicInt(doClosed())) cyc++;
      }
      return;
    }
    if (i >= nF) return;
    const rem = nE - cnt;
    const base = i * W;
    if (s + SM[base + rem] < threshold) return;
    if (sx_ + mnX[base + rem] > 0 || sx_ + mxX[base + rem] < 0) return;
    if (sy_ + mnY[base + rem] > 0 || sy_ + mxY[base + rem] < 0) return;
    excl[i] = 1;
    dfs(i + 1, cnt + 1, s + fl[i], sx_ + fvx[i], sy_ + fvy[i]);
    excl[i] = 0;
    dfs(i + 1, cnt, s, sx_, sy_);
  }
  function runPrefix(prefix: number[]) {
    excl.fill(0);
    leaves = 0; closed = 0; cyc = 0; nodes = 0;
    let pi = 0, pc = 0, ps = 0, px_ = 0, py_ = 0;
    for (const b of prefix) {
      if (b) { excl[pi] = 1; pc++; ps += fl[pi]; px_ += fvx[pi]; py_ += fvy[pi]; }
      pi++;
    }
    dfs(pi, pc, ps, px_, py_);
    return { leaves, closed, cyclic: cyc, nodes };
  }
  function runSlice(d: number) {
    const prefix = d === 150 ? new Array(150).fill(1) : new Array(d).fill(1).concat([0]);
    return runPrefix(prefix);
  }
  if (PIECES_MODE) {
    // second-deviation pieces of slice d=128: first included position e in 129..150,
    // plus the sub-chain (exclude 129..150). The 23 pieces partition slice d=128.
    const done: any[] = [];
    for (let e = 129; e <= 150; e++) {
      const pfx = new Array(128).fill(1).concat([0]).concat(new Array(e - 129).fill(1)).concat([0]);
      done.push({ e, ...runPrefix(pfx) });
    }
    done.push({ e: "subchain", ...runPrefix(new Array(128).fill(1).concat([0]).concat(new Array(22).fill(1))) });
    const t = byD.get(128);
    const sumL = done.reduce((s: number, r: any) => s + r.leaves, 0);
    const sumC = done.reduce((s: number, r: any) => s + r.closed, 0);
    const sumCy = done.reduce((s: number, r: any) => s + r.cyclic, 0);
    return JSON.stringify({ pieces: done, sumL, sumC, sumCy, target128: t });
  }
  let nMatch = 0, nNodeMatch = 0;
  const mism: any[] = [];
  let sumL = 0, sumC = 0, sumCy = 0, sumN = 0;
  for (const d of BATCH) {
    const r = runSlice(d);
    sumL += r.leaves; sumC += r.closed; sumCy += r.cyclic; sumN += r.nodes;
    const t = byD.get(d);
    const ok = t && r.leaves === t.leaves && r.closed === t.closed && r.cyclic === t.cyclic;
    const okN = t && r.nodes === t.nodes;
    if (ok) nMatch++; else mism.push({ d, mine: r, tab: t });
    if (okN) nNodeMatch++;
  }
  return JSON.stringify({ case: CASE, batch: BATCH, nMatch, nNodeMatch, mism, sums: { leaves: sumL, closed: sumC, cyclic: sumCy, nodes: sumN } });
}
main();
