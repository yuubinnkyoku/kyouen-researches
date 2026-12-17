const C = require('./closure_core.js');
const { PLO12, bfloor, buildCtx, subcaseContextsSafe } = C;
const { ClassFramework } = require('./profile67.js');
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
let visited = 0, closed = 0;
const t0 = Date.now();
const DEADLINE = t0 + 120000;
class TimeUp extends Error {}
function rec(i, rem, s, sx, sy, prod) {
  if ((++visited & 0xfffff) === 0 && Date.now() > DEADLINE) throw new TimeUp();
  if (rem === 0) { if (sx === tx && sy === ty) closed += prod; return; }
  if (i >= L) return;
  if (s + suf[i][rem] > effBound) return;
  const g = byN[i]; const fi = fw.classes[i].flo;
  const cap = Math.min(caps[i], rem);
  for (let n = 0; n <= cap; n++) {
    const ns = s + n * fi;
    if (ns + suf[i + 1][rem - n] > effBound) continue;
    const states = g.get(n); if (!states) continue;
    for (const [ax, ay, ways] of states) rec(i + 1, rem - n, ns, sx + ax, sy + ay, prod * ways);
  }
}
try { rec(0, need, 0, 0, 0, 1); console.log(`COMPLETE closed=${closed} visited=${visited.toLocaleString('en-US')} ${((Date.now()-t0)/1000).toFixed(1)}s`); }
catch (e) { if (e instanceof TimeUp) console.log(`TIMEUP closed-so-far=${closed.toLocaleString('en-US')} visited=${visited.toLocaleString('en-US')} rate=${(visited/120/1e6).toFixed(1)}M/s`); else throw e; }
