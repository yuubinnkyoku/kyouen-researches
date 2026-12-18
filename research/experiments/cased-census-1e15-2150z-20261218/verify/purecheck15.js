// 1e15 edition: verify the case-D 5-point construction for ALL 18 pure classes
// (the 6 known at 1e12 plus the 12 new at 1e15). For each pure class:
//   - rung structure (c, H) and (sx, b),
//   - nested rung p with |p-c| + h <= H (best = nestedBest from the census),
//   - the 5 points {(c,+-H), (p,+-h), (sx,-b)} all lie on x^2+y^2 = m^2 (BigInt),
//   - span = 8k and span_rot = 8k+4 exactly (the pure-class witness achieving
//     the theoretical span).
// Also cross-checks nestedBest against the census records.
const fs = require("fs");
const c = require(__dirname + "/../scripts/census15.js");
const LOG = (s) => fs.appendFileSync(__dirname + "/purecheck15-log.txt", s + "\n");
fs.writeFileSync(__dirname + "/purecheck15-log.txt", "");
const B = fs.readFileSync(__dirname + "/../outputs/famB-1e15.jsonl", "utf8").trimEnd().split("\n").map(JSON.parse);
const pure = B.filter((r) => r.pure);
console.log("pure classes:", pure.length);
let fails = 0;
for (const rec of pure) {
  const { m, k, w } = rec;
  const rungs = c.rungsOf(m);
  const cc = 2 * k * w + 2, H = 4 * k - w, b = 4 * k + w, sx = cc - 4;
  if (rungs.get(cc) !== H) throw new Error("rung c fail m=" + m);
  if (rungs.get(sx) !== b) throw new Error("rung sx fail m=" + m);
  let best = null;
  for (const [p, h] of rungs) {
    if (p === cc || p === sx) continue;
    const v = Math.abs(p - cc) + h;
    if (v <= H && (best === null || v < best.v)) best = { p, h, v };
  }
  if (best === null) {
    // degenerate base case (m=5): no nested rung; purity is by brute WD, not by
    // the 5-point construction. Verify the census agrees there is no config.
    if (rec.configExists || rec.nestedBest !== null) { console.log("FAIL config mismatch m=" + m); fails++; }
    else console.log("m=" + m + " degenerate (no nested rung), census agrees");
    continue;
  }
  if (best.v !== rec.nestedBest) { console.log("FAIL nestedBest m=" + m + ": " + best.v + " != " + rec.nestedBest); fails++; }
  const pts = [[cc, H], [cc, -H], [best.p, best.h], [best.p, -best.h], [sx, -b]];
  const M = BigInt(m);
  for (const [x, y] of pts) {
    if (BigInt(x) * BigInt(x) + BigInt(y) * BigInt(y) !== M * M) throw new Error("off-circle " + x + "," + y + " m=" + m);
  }
  const us = pts.map((p) => p[0] - p[1]), vs = pts.map((p) => p[0] + p[1]);
  const rng = (arr) => Math.max(...arr) - Math.min(...arr);
  const span = Math.max(rng(pts.map((p) => p[0])), rng(pts.map((p) => p[1])));
  const spanRot = Math.max(rng(us), rng(vs));
  const okSpan = span === 8 * k, okRot = spanRot === 8 * k + 4;
  if (!okSpan || !okRot) fails++;
  LOG("m=" + m + " k=" + k + " w=" + w + " nested p=" + best.p + " h=" + best.h + " v=" + best.v +
      " | on-circle OK | span=" + span + "==8k:" + okSpan + " span_rot=" + spanRot + "==8k+4:" + okRot);
  console.log("m=" + m + " span==8k:" + okSpan + " span_rot==8k+4:" + okRot + " nestedBest ok:" + (best.v === rec.nestedBest));
}
console.log("PURE CHECK: " + pure.length + " classes, fails=" + fails);
process.exit(fails ? 1 : 0);
