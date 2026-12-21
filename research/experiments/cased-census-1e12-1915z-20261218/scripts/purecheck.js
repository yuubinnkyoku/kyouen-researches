const fs = require("fs");
const LOG = (s) => fs.appendFileSync(__dirname + "/../outputs/purecheck-log.txt", s + "\n");
fs.writeFileSync(__dirname + "/../outputs/purecheck-log.txt", "");
const c = require(__dirname + "/census.js");
function check(m, k, w) {
  const rungs = c.rungsOf(m);
  const cc = 2 * k * w + 2, H = 4 * k - w, b = 4 * k + w, sx = cc - 4;
  if (rungs.get(cc) !== H) throw new Error("rung c fail");
  if (rungs.get(sx) !== b) throw new Error("rung sx fail");
  // find nested rungs p with |p-c|+h <= H, pick the best
  let best = null;
  for (const [p, h] of rungs) {
    if (p === cc || p === sx) continue;
    const v = Math.abs(p - cc) + h;
    if (v <= H && (best === null || v < best.v)) best = { p, h, v };
  }
  LOG("m=" + m + " nested best: p=" + best.p + " h=" + best.h + " |p-c|+h=" + best.v + " (H=" + H + ")");
  // 5-point construction {(c,+-H), (p,+-h), (c-4,-b)}
  const pts = [[cc, H], [cc, -H], [best.p, best.h], [best.p, -best.h], [sx, -b]];
  // all on circle x^2+y^2 = m^2 (BigInt)
  const M = BigInt(m);
  for (const [x, y] of pts) {
    if (BigInt(x) * BigInt(x) + BigInt(y) * BigInt(y) !== M * M) throw new Error("off-circle " + x + "," + y);
  }
  LOG("  all 5 points on circle: OK");
  // span and span_rot
  let xr = 0, yr = 0, ur = 0, vr = 0;
  const us = pts.map(p => p[0] - p[1]), vs = pts.map(p => p[0] + p[1]);
  const rng = (arr) => Math.max(...arr) - Math.min(...arr);
  const span = Math.max(rng(pts.map(p => p[0])), rng(pts.map(p => p[1])));
  const spanRot = Math.max(rng(us), rng(vs));
  LOG("  span=" + span + " (8k=" + 8 * k + ")  span_rot=" + spanRot + " (8k+4=" + (8 * k + 4) + ")");
  LOG("  span==8k: " + (span === 8 * k) + ", span_rot==8k+4: " + (spanRot === 8 * k + 4));
}
check(252512777225, 149769909, 843);
check(818129629865, 361683621, 1131);
LOG("DONE");
