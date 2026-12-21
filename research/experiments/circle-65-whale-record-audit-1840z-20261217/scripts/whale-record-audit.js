#!/usr/bin/env node
// whale-record-audit.js: audit completeness + progress of every published whale-band
// canon-slice65 record across kits, using the same split-tree walk accounting as
// progress65.js (done counted only when complete:true). Emits whale-audit.json/.tsv.
const fs = require("fs");
const path = require("path");

const files = [
  ["1500z", "96597", "/home/user/work/pub-whale-96597.jsonl", "1343013188128"],
  ["1500z", "96599", "/home/user/work/pub-whale-96599.jsonl", "1343013188128"],
  ["1500z", "gate1000", "/home/user/work/pub1500-slice-val-1000.jsonl", "1042012900"],
  ["1500z", "gate98822", "/home/user/work/pub1500-slice-val-98822.jsonl", "1220395944"],
  ["1430z", "96599", "/home/user/work/pub1430-whale-96599.jsonl", "1343013188128"],
  ["1430z", "96603", "/home/user/work/pub1430-whale-96603.jsonl", "1343025108336"],
  ["1430z", "269443", "/home/user/work/pub1430-whale-269443.jsonl", "1343020270392"],
  ["1530z", "269466", "/home/user/work/pub1530-whale-269466.jsonl", "1343022689364"],
  ["1530z", "269468", "/home/user/work/pub1530-whale-269468.jsonl", "1343022689364"],
  ["1645z", "19", "/home/user/work/pub1645-whale-19.jsonl", "1360598180264"],
  ["1645z", "269410", "/home/user/work/pub1645-whale-269410.jsonl", "1961960668680"],
];

function auditOne(kit, rep, fp, eStr) {
  const raw = fs.readFileSync(fp, "utf8");
  const e = BigInt(eStr);
  const endsWithNewline = raw.endsWith("\n");
  const doneSet = new Set(), splitMap = new Map();
  let nSplit = 0, nDoneComplete = 0, nDonePartial = 0, badLines = 0;
  let leaves = 0n, closed = 0n, closedMultSum = 0n, cyclic = 0n, nodes = 0n;
  let lastParseOk = false, lastType = null;
  for (const line of raw.split("\n")) {
    const t = line.trim(); if (!t) continue;
    let r;
    try { r = JSON.parse(t); lastParseOk = true; } catch (err) { badLines++; lastParseOk = false; continue; }
    lastType = r.type ?? null;
    if (r.type === "split") { nSplit++; splitMap.set(r.slice, { c0: BigInt(r.c0), c1: BigInt(r.c1) }); }
    else if (r.type === "done" && r.complete) {
      nDoneComplete++; doneSet.add(r.slice);
      leaves += BigInt(r.leaves); closed += BigInt(r.closed);
      closedMultSum += BigInt(r.closedMultSum); cyclic += BigInt(r.cyclic); nodes += BigInt(r.nodes);
    } else if (r.type === "done") { nDonePartial++; }
    else badLines++;
  }
  // split-invariant machine check: c(p) == c0+c1 for every split whose parent c is known
  let splitInvariantViol = 0;
  const st = [{ s: "", c: e }];
  let pendC = 0n, pendSlices = 0, doneCsum = 0n;
  while (st.length) {
    const w = st.pop();
    if (doneSet.has(w.s)) { doneCsum += w.c; pendSlices++; continue; }
    if (splitMap.has(w.s)) {
      const cc = splitMap.get(w.s);
      if (cc.c0 + cc.c1 !== w.c) splitInvariantViol++;
      st.push({ s: w.s + "0", c: cc.c0 }); st.push({ s: w.s + "1", c: cc.c1 });
      continue;
    }
    pendC += w.c; pendSlices++;
  }
  const invariant = doneCsum + pendC === e ? "OK" : "VIOLATION";
  return {
    kit, rep, file: path.basename(fp), bytes: Buffer.byteLength(raw),
    lines: raw.split("\n").filter(l => l.trim()).length,
    endsWithNewline, lastLineValid: lastParseOk, badLines,
    split: nSplit, doneComplete: nDoneComplete, donePartial: nDonePartial,
    splitInvariantViol,
    doneC: doneCsum.toString(), pendC: pendC.toString(),
    doneCfrac: +(Number(doneCsum * 10000n / e) / 100).toFixed(2),
    pendSlices, invariant,
    leaves: leaves.toString(), closed: closed.toString(),
    closedMultSum: closedMultSum.toString(), cyclic: cyclic.toString(), nodes: nodes.toString(),
    orbitComplete: invariant === "OK" && pendC === 0n,
    near64k: Buffer.byteLength(raw) >= 63000 && Buffer.byteLength(raw) < 65536,
    lastType,
  };
}

const results = [];
for (const [kit, rep, fp, e] of files) {
  if (!fs.existsSync(fp)) { results.push({ kit, rep, file: path.basename(fp), error: "missing locally" }); continue; }
  results.push(auditOne(kit, rep, fp, e));
}
// prefix check: is the 1500z 96599 record a line-prefix of the 1430z one?
function linePrefix(smallP, bigP) {
  const a = fs.readFileSync(smallP, "utf8").split("\n").filter(l => l.trim());
  const b = fs.readFileSync(bigP, "utf8").split("\n").filter(l => l.trim());
  let n = 0;
  while (n < a.length && n < b.length && a[n] === b[n]) n++;
  return { smallLines: a.length, commonPrefixLines: n, isStrictPrefix: n === a.length && a.length < b.length };
}
const prefix96599 = linePrefix("/home/user/work/pub-whale-96599.jsonl", "/home/user/work/pub1430-whale-96599.jsonl");
const prefix96597 = linePrefix("/home/user/work/pub-whale-96597.jsonl", "/home/user/work/pub1430-whale-96597.jsonl").smallLines >= 0 ? null : null;

fs.writeFileSync("/home/user/work/whale-audit.json",
  JSON.stringify({ mode: "whale-record-audit", generated: new Date().toISOString(), prefixCheck96599: prefix96599, results }, null, 1));
const cols = ["kit","rep","file","bytes","near64k","lines","endsWithNewline","lastLineValid","badLines","split","doneComplete","donePartial","splitInvariantViol","doneC","pendC","doneCfrac","pendSlices","invariant","leaves","closed","closedMultSum","cyclic","nodes","orbitComplete","lastType"];
fs.writeFileSync("/home/user/work/whale-audit.tsv",
  [cols.join("\t")].concat(results.map(r => cols.map(c => r[c] === undefined ? "" : String(r[c])).join("\t"))).join("\n") + "\n");
console.log(JSON.stringify({ prefix96599, rows: results.map(r => ({ kit: r.kit, rep: r.rep, bytes: r.bytes, near64k: r.near64k, done: r.doneComplete, split: r.split, frac: r.doneCfrac, inv: r.invariant, cyclic: r.cyclic, complete: r.orbitComplete, lastOK: r.lastLineValid, viol: r.splitInvariantViol })) }, null, 1));
