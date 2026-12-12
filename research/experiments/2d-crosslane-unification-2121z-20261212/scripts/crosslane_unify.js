// crosslane_unify.js — 1958z S₆₉ 318面と2015z S₆₇312+S₆₈3+S₆₉3の一本化検証
// 入力は全て出版済みファイル（sha256 pin は MANIFEST-sha256 参照）。
// 使い方: node crosslane_unify.js <ours_newfaces> <sw67> <sw68> <sw69> <w68_ours> <w68_2015> <w69_ours> <w69_2015> <tab69_ours> <tab69_2015>
const fs = require("fs");
const crypto = require("crypto");
const sha = p => crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
const load = p => JSON.parse(fs.readFileSync(p, "utf8"));
const a = process.argv.slice(2);
const key = f => f.w + "x" + f.b;
const ours = load(a[0]);
const mOurs = new Map(ours.faces.map(f => [key(f), f.newLower]));
const m2015 = new Map();
for (const f of [...load(a[1]).faces, ...load(a[2]).faces, ...load(a[3]).faces]) {
  if (m2015.has(key(f))) throw new Error("dup in 2015: " + key(f));
  m2015.set(key(f), f.newLower);
}
let same = 0; const valDiff = [], onlyOurs = [], only2015 = [];
for (const f of ours.faces) {
  const v = m2015.get(key(f));
  if (v === undefined) onlyOurs.push(key(f) + ">=" + f.newLower);
  else if (v === f.newLower) same++;
  else valDiff.push({ face: key(f), ours: f.newLower, lane2015: v });
}
for (const [k, v] of m2015) if (!mOurs.has(k)) only2015.push(k + ">=" + v);
const byteEq = (x, y) => sha(x) === sha(y) ? "BYTE-IDENTICAL" : "DIFFER";
const out = {
  claim: "1958z S69-window 318 faces == 2015z S67 312 + S68 3 + S69 3 (set and value)",
  oursCount: ours.faces.length, lane2015Count: m2015.size,
  sameValueFaces: same, valueDiff: valDiff, onlyInOurs: onlyOurs, onlyInLane2015: only2015,
  verdict: (same === ours.faces.length && m2015.size === ours.faces.length
    && valDiff.length === 0 && onlyOurs.length === 0 && only2015.length === 0)
    ? "UNIFIED-318/318" : "MISMATCH",
  witness68: byteEq(a[4], a[5]), witness69: byteEq(a[6], a[7]),
  sw69Table: byteEq(a[8], a[9]),
  sha256: {
    witness68_ours: sha(a[4]), witness68_2015z: sha(a[5]),
    witness69_ours: sha(a[6]), witness69_2015z: sha(a[7]),
    sw69table_ours: sha(a[8]), sw69table_2015z: sha(a[9])
  }
};
console.log(JSON.stringify(out, null, 1));
