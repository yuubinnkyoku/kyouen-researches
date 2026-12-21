// assemble_pub.js — pub入力71+1ファイルをrepo checkoutから <kit>/pub へ組み立て（blob SHAピン検証つき）
// usage: node assemble_pub.js <repo-checkout-root>   (e.g. node assemble_pub.js /path/to/kyouen-researches)
//   dest: 省略時は <kit>/pub（= scripts/ の親の pub/）
// 各ファイルの git blob SHA-1（sha1("blob <len>\0" + bytes)）を pub_sources.json のピンと照合し、
// 不一致・欠落があれば1ファイルでもコピーせず終了する（all-or-nothing）。
"use strict";
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const repoRoot = process.argv[2];
if (!repoRoot) { console.error("usage: node assemble_pub.js <repo-checkout-root> [dest]"); process.exit(2); }
const dest = process.argv[3] || path.join(__dirname, "..", "pub");
const doc = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "pub_sources.json"), "utf8"));
const blobSha = (buf) =>
  crypto.createHash("sha1").update(Buffer.concat([Buffer.from("blob " + buf.length + "\x00"), buf])).digest("hex");
let n = 0;
const errs = [];
const staged = [];
for (const e of doc.entries) {
  const src = path.join(repoRoot, e.repoPath);
  if (!fs.existsSync(src)) { errs.push("MISSING " + e.repoPath); continue; }
  const buf = fs.readFileSync(src);
  const sha = blobSha(buf);
  if (sha !== e.gitBlobSha) { errs.push("SHA-MISMATCH " + e.repoPath + " expected " + e.gitBlobSha + " got " + sha); continue; }
  staged.push([path.join(dest, e.pubPath), buf]);
  n++;
}
if (errs.length) {
  console.error("assemble_pub FAILED (" + errs.length + " errors, nothing written):");
  for (const e of errs) console.error("  " + e);
  process.exit(1);
}
for (const [p, buf] of staged) {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, buf);
}
console.log("assemble_pub OK: " + n + " files verified (git blob SHA) and written to " + dest);
