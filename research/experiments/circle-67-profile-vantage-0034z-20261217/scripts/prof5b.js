const C = require('./closure_core.js');
const { buildCtx, subcaseContextsSafe } = C;
const { ClassFramework, runAssignment } = require('./profile67.js');
const ctx = buildCtx(68, 68);
const fw = new ClassFramework(ctx);
const { subs } = subcaseContextsSafe(ctx, 2);
const sc = subs.find(s => s.label === 't1');
let last = 0;
const t0 = Date.now();
const r = runAssignment(fw, sc, sc.assigns[0], { materialize: true, progress: (closed, visited) => {
  const now = Date.now();
  if (now - last > 20000) { last = now; console.error(`[t=${((now-t0)/1000).toFixed(0)}s] closed=${closed.toLocaleString('en-US')} visited=${visited.toLocaleString('en-US')}`); }
}});
const sec = (Date.now() - t0) / 1000;
console.log(`n68 k2 t1 MATERIALIZED: closed=${r.closed.toLocaleString('en-US')} cyclic=${r.cyclic} deg=${r.degenerate} visited=${r.visited.toLocaleString('en-US')} ${sec.toFixed(1)}s`);
if (r.closed !== 22579526 || r.cyclic !== 0) { console.log('MISMATCH vs published 22,579,526/0'); process.exitCode = 1; }
