#!/usr/bin/env node
// slice_partition.js — utilities for exact slice-parallel canon-slice65 grinding.
// Subcommands:
//   pending  <record.jsonl>            : list pending leaves (c>0) of the split tree
//   partition <record.jsonl> <N> <prefix> : round-robin disjoint --only lists (prefix-w0.txt..)
//   merge <seedSplits.jsonl> <out.jsonl> <workerOut.jsonl>... : union splits + all done records
//   verify <merged.jsonl> <reference.jsonl> : per-record byte comparison of done records
//   summary <record.jsonl> <e>        : progress65-style accounting snapshot
const fs = require("fs");
const [cmd, ...a] = process.argv.slice(2);
function readRecs(p) {
  const out = [];
  for (const line of fs.readFileSync(p, "utf8").split("\n")) {
    const t = line.trim(); if (!t) continue;
    let r; try { r = JSON.parse(t); } catch (e) { continue; }
    out.push(r);
  }
  return out;
}
if (cmd === "pending") {
  const recs = readRecs(a[0]);
  const splitMap = new Map(), doneSet = new Set();
  for (const r of recs) {
    if (r.type === "split") splitMap.set(r.slice, { c0: BigInt(r.c0), c1: BigInt(r.c1) });
    else if (r.type === "done" && r.complete) doneSet.add(r.slice);
  }
  const pend = [];
  for (const [s, cc] of splitMap) {
    for (const c of [0, 1]) {
      const ch = s + String(c);
      if (!doneSet.has(ch) && !splitMap.has(ch)) {
        const cv = c === 0 ? cc.c0 : cc.c1;
        if (cv > 0n) pend.push(ch);
      }
    }
  }
  process.stdout.write(pend.join("\n") + "\n");
} else if (cmd === "partition") {
  const recs = readRecs(a[0]);
  const N = +a[1], prefix = a[2];
  const splitMap = new Map(), doneSet = new Set();
  for (const r of recs) {
    if (r.type === "split") splitMap.set(r.slice, { c0: BigInt(r.c0), c1: BigInt(r.c1) });
    else if (r.type === "done" && r.complete) doneSet.add(r.slice);
  }
  const pend = [];
  for (const [s, cc] of splitMap) {
    for (const c of [0, 1]) {
      const ch = s + String(c);
      if (!doneSet.has(ch) && !splitMap.has(ch)) {
        const cv = c === 0 ? cc.c0 : cc.c1;
        if (cv > 0n) pend.push(ch);
      }
    }
  }
  const lists = Array.from({ length: N }, () => []);
  pend.forEach((s, i) => lists[i % N].push(s));
  lists.forEach((l, i) => fs.writeFileSync(prefix + "-w" + i + ".txt", l.join("\n") + (l.length ? "\n" : "")));
  console.log(JSON.stringify({ pending: pend.length, workers: N, sizes: lists.map(l => l.length) }));
} else if (cmd === "merge") {
  const seedP = a[0], outP = a[1], workerPs = a.slice(2);
  const lines = [];
  for (const t of fs.readFileSync(seedP, "utf8").split("\n")) { const s = t.trim(); if (s) lines.push(s); }
  let dones = 0;
  const seen = new Set();
  for (const w of workerPs) {
    for (const t of fs.readFileSync(w, "utf8").split("\n")) {
      const s = t.trim(); if (!s) continue;
      let r; try { r = JSON.parse(s); } catch (e) { continue; }
      if (r.type === "done" && r.complete) {
        if (seen.has(r.slice)) throw new Error("duplicate done slice across workers: " + r.slice);
        seen.add(r.slice); lines.push(s); dones++;
      }
    }
  }
  fs.writeFileSync(outP, lines.join("\n") + "\n");
  console.log(JSON.stringify({ mergedRecords: lines.length, doneRecords: dones, out: outP }));
} else if (cmd === "verify") {
  const ref = new Map();
  for (const t of fs.readFileSync(a[1], "utf8").split("\n")) {
    const s = t.trim(); if (!s) continue;
    let r; try { r = JSON.parse(s); } catch (e) { continue; }
    if (r.type === "done" && r.complete) ref.set(r.slice, s);
  }
  let match = 0, mism = 0, missing = 0;
  const mismS = [];
  for (const t of fs.readFileSync(a[0], "utf8").split("\n")) {
    const s = t.trim(); if (!s) continue;
    let r; try { r = JSON.parse(s); } catch (e) { continue; }
    if (r.type !== "done" || !r.complete) continue;
    const refS = ref.get(r.slice);
    if (refS === undefined) { missing++; continue; }
    if (refS === s) match++; else { mism++; if (mismS.length < 5) mismS.push(r.slice.slice(0, 40)); }
  }
  console.log(JSON.stringify({ perSliceByteMatch: match, mismatch: mism, notInReference: missing, mismSample: mismS }));
} else if (cmd === "summary") {
  const eTot = BigInt(a[1]);
  const recs = readRecs(a[0]);
  const splitMap = new Map(), doneSet = new Set();
  let leaves = 0n, closed = 0n, mult = 0n, cyc = 0n, nodes = 0n;
  for (const r of recs) {
    if (r.type === "split") splitMap.set(r.slice, { c0: BigInt(r.c0), c1: BigInt(r.c1) });
    else if (r.type === "done" && r.complete) {
      doneSet.add(r.slice);
      leaves += BigInt(r.leaves); closed += BigInt(r.closed); mult += BigInt(r.closedMultSum);
      cyc += BigInt(r.cyclic); nodes += BigInt(r.nodes);
    }
  }
  const st = [{ s: "", c: eTot }]; let pendC = 0n, doneC = 0n, pendN = 0;
  while (st.length) {
    const w = st.pop();
    if (doneSet.has(w.s)) { doneC += w.c; continue; }
    if (splitMap.has(w.s)) { const cc = splitMap.get(w.s); st.push({ s: w.s + "0", c: cc.c0 }); st.push({ s: w.s + "1", c: cc.c1 }); continue; }
    pendC += w.c; pendN++;
  }
  console.log(JSON.stringify({ file: a[0], doneSlices: doneSet.size, doneC: doneC.toString(), doneCfrac: +(Number(doneC * 10000n / eTot) / 100).toFixed(2), pendSlices: pendN, pendC: pendC.toString(), invariant: doneC + pendC === eTot ? "OK" : "VIOLATION", leaves: leaves.toString(), closed: closed.toString(), closedMultSum: mult.toString(), cyclic: cyc.toString(), nodes: nodes.toString() }));
} else {
  console.error("usage: slice_partition.js pending|partition|merge|verify|summary ...");
  process.exit(2);
}
