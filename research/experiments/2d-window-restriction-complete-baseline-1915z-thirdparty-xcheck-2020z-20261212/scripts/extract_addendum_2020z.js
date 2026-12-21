// extract_addendum_2020z.js — 1915zキットの窓機械clamp問題で見逃された5面の証人抽出・検証
// （第三者検証 2020z の付録: 独立修正機械で発見。証人は出版 extras32 証人（違反0・出版済み）の
//   部分集合であるため構成的に違反0だが、念のため両系統述語で全組再検査する）
"use strict";
const fs = require("fs");
const path = require("path");
const PUB = process.env.KY_PUB || path.join(__dirname, "..", "pub");
const OUT = process.env.KY_OUT || path.join(__dirname, "..", "output");
const KIT1915Z = process.env.KY_KIT1915Z
  || path.join(__dirname, "..", "..", "2d-window-restriction-complete-baseline-1915z-20261212");
fs.mkdirSync(OUT, { recursive: true });
const J = (p) => JSON.parse(fs.readFileSync(p, "utf8"));

// --- reuse the independent machine from indep_lib.js (same code as indep_xcheck_1915z.js, self-tested vs brute) ---
const base = require(path.join(__dirname, "indep_lib.js"));
const { windowMachine, transformsOf, verifyQuads, idxToPts } = base;

const ex32 = J(PUB + "/witnesses/extras_32x32.json");
const pts = ex32.witnessXY.map(p => [p[0], p[1]]);
const mach = windowMachine(pts);

// baseline including ALL published sources + 1915z 81 faces + 2015z 21 faces (b=65/66: irrelevant here)
const srcs = base.buildSrcs();
{
  const pub1915 = JSON.parse(fs.readFileSync(path.join(KIT1915Z, "newfaces_1915z.json"), "utf8"));
  for (const c of pub1915.claims) srcs.push({ w: c.face[0], b: c.face[1], T: c.newLower, src: "1915z" });
}
const baseline = (W, B) => {
  let m = 0, arg = null;
  for (const s of srcs) if ((s.w <= W && s.b <= B) || (s.w <= B && s.b <= W)) if (s.T > m) { m = s.T; arg = s; }
  return { max: m, arg };
};

const faces = [[30, 32], [30, 33], [30, 34], [30, 35], [30, 36]];
const lemmaS = (w, b) => Math.floor((3 * w + 2 * b - 3) / 2);
const out = [];
for (const [w, b] of faces) {
  const r = mach.wm(w, b);
  const { d, x0, y0 } = r.arg;
  const raw = mach.extract(d, x0, y0, w, b);
  const bl = baseline(w, b);
  const vq = verifyQuads(raw);
  // provenance: window-subset of extras32 under transform d (by construction), verify set equality
  const rec = {
    face: [w, b], T: raw.length, newLower: raw.length,
    baseline_incl_1915z: bl.max, baselineSrc: bl.arg && bl.arg.src,
    improvement: raw.length > bl.max,
    lemmaSUpper: lemmaS(w, b), lemaSok: raw.length <= lemmaS(w, b),
    family: "extras32", window: { d, x0, y0 },
    witnessXY: raw, witnessIdx: raw.map(([x, y]) => x * b + y),
    quads: vq.checked, violBigInt: vq.violBigInt, violFloat: vq.violFloat,
    inBounds: raw.every(([x, y]) => x >= 0 && x < w && y >= 0 && y < b),
    noDup: new Set(raw.map(p => p.join(","))).size === raw.length,
  };
  rec.verified = rec.improvement && rec.lemaSok && vq.violBigInt === 0 && vq.violFloat === 0 && rec.inBounds && rec.noDup;
  out.push(rec);
  fs.writeFileSync(OUT + "/addendum_claim_" + w + "x" + b + ".json", JSON.stringify(rec, null, 1));
}
// also verify the full extras32 family witness itself (49 points)
const vq32 = verifyQuads(pts);
const summary = {
  note: "5 faces missed by the 1915z scan: window machinery clamps window dims to the ORIGINAL orientation spans (W0,B0) for all 8 dihedral orientations; extras32 is a WIDE witness (tight box 32x31, W0=32 > B0=31), so the transposed orientation's taller y-span (32) was clipped to 31, undercounting faces (30,b>=32). Corrected per-transform-extent machine finds 48 > baseline 47.",
  faces: out.map(r => ({ face: r.face, newLower: r.newLower, baseline_incl_1915z: r.baseline_incl_1915z, baselineSrc: r.baselineSrc, verified: r.verified })),
  extras32FamilyCheck: { T: pts.length, quads: vq32.checked, violBigInt: vq32.violBigInt, violFloat: vq32.violFloat },
  allVerified: out.every(r => r.verified),
};
fs.writeFileSync(OUT + "/addendum_5faces.json", JSON.stringify(summary, null, 1));
console.log(JSON.stringify(summary, null, 1));
