#!/usr/bin/env node
// reparse_222kit_published.js -- independent second-session re-parse of the
// n11 222nd host kit (class-11490 segment 1451-1505 battery) from published
// blobs only. 2026-12-08 ~07:1xZ long-term-lane session. Adapted from
// reparse_220kit_published.js (same session) with kit-specific constants.
//
// Fetch layer: blobs were fetched via the GitHub connector
// (get_file_contents, full text; open_url truncates ~32KB and was rejected
// after the sha256 pin check caught it). To re-run standalone, download the
// kit files listed in FETCH_LIST into ./kit/ relative to this script
// (paths preserved), then run: node reparse_222kit_published.js
//
// Verdicts are NOT consumed by this verifier; all rows remain
// adoption-pending scratch. 11x11 UNKNOWN.

const fs = require("fs");
const path = require("path");

const KIT_DIR = path.join(__dirname, "kit");
const FETCH_LIST = [
  "MANIFEST-sha256", "README.md", "queue.txt", "input/rows1451-1505-facts.txt",
  "output/lane11490.log", "output/raw-gate-passes.txt.part1of2",
  "output/raw-gate-passes.txt.part2of2", "output/raw-k18cal.txt",
  "output/raw-third.txt", "output/results-gate-11490.csv",
  "output/verify-report-11490.txt",
  "input/k18.input.csv", "input/r1451.input.csv", "input/r1485.input.csv",
  "input/r1505.input.csv", "scripts/assemble_lane11490.py",
  "scripts/consolidate_lane11490.py", "scripts/gen_manifest.py",
  "scripts/lane11490.sh",
];

// ---------- pure-JS SHA-256 (validated vs FIPS-180 vectors before use) ----------
const K = [0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
function sha256hex(str) {
  const bytes = [];
  for (let i = 0; i < str.length; i++) {
    const c = str.codePointAt(i);
    if (c >= 0x10000) { i++; bytes.push(0xf0|(c>>18),0x80|((c>>12)&63),0x80|((c>>6)&63),0x80|(c&63)); }
    else if (c >= 0x800) bytes.push(0xe0|(c>>12),0x80|((c>>6)&63),0x80|(c&63));
    else if (c >= 0x80) bytes.push(0xc0|(c>>6),0x80|(c&63));
    else bytes.push(c);
  }
  const bitLen = bytes.length * 8;
  bytes.push(0x80);
  while (bytes.length % 64 !== 56) bytes.push(0);
  const hi = Math.floor(bitLen / 0x100000000), lo = bitLen >>> 0;
  for (let i = 3; i >= 0; i--) bytes.push((hi >>> (i*8)) & 0xff);
  for (let i = 3; i >= 0; i--) bytes.push((lo >>> (i*8)) & 0xff);
  let h = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  const w = new Array(64);
  for (let off = 0; off < bytes.length; off += 64) {
    for (let i = 0; i < 16; i++) w[i] = ((bytes[off+i*4]<<24)|(bytes[off+i*4+1]<<16)|(bytes[off+i*4+2]<<8)|bytes[off+i*4+3])|0;
    for (let i = 16; i < 64; i++) {
      const s0 = ((w[i-15]>>>7)|(w[i-15]<<25))^((w[i-15]>>>18)|(w[i-15]<<14))^(w[i-15]>>>3);
      const s1 = ((w[i-2]>>>17)|(w[i-2]<<15))^((w[i-2]>>>19)|(w[i-2]<<13))^(w[i-2]>>>10);
      w[i] = (w[i-16]+s0+w[i-7]+s1)|0;
    }
    let [a,b,c,d,e,f,g,hh] = h;
    for (let i = 0; i < 64; i++) {
      const S1 = ((e>>>6)|(e<<26))^((e>>>11)|(e<<21))^((e>>>25)|(e<<7));
      const ch = (e&f)^(~e&g);
      const t1 = (hh+S1+ch+K[i]+w[i])|0;
      const S0 = ((a>>>2)|(a<<30))^((a>>>13)|(a<<19))^((a>>>22)|(a<<10));
      const mj = (a&b)^(a&c)^(b&c);
      const t2 = (S0+mj)|0;
      hh=g; g=f; f=e; e=(d+t1)|0; d=c; c=b; b=a; a=(t1+t2)|0;
    }
    h = h.map((x,idx)=>(x+[a,b,c,d,e,f,g,hh][idx])|0);
  }
  return h.map(x=>(x>>>0).toString(16).padStart(8,"0")).join("");
}

// ---------- published line formats ----------
// gate:  r{row},{cap},pp{n},replay,id,stones,legal,is_or,budget,result,nodes,wall_s,key_lo,key_hi
//        (node-exactness fields = published idx 6..10; wall idx 11 excluded)
// third: r{row},{cap},{A|B},third,{row},{stones},{legal},{legal},{result},{nodes},{counter},wall,key_lo,key_hi,status,...
//        (A/B identity: exclude side idx 2 and wall idx 11; result idx 8, nodes idx 9)
// The third implementation runs its own 15M pass first; B is only run once A
// resolves, and A@15M INDET (runlimit:cap) escalates the pair to 30M. The
// third resolving cap is therefore derived from the transcripts, not assumed
// equal to the gate resolving cap.

function main() {
  if (sha256hex("abc") !== "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    throw new Error("SHA-256 sanity fail");
  const F = {};
  for (const p of FETCH_LIST) F[p] = fs.readFileSync(path.join(KIT_DIR, p), "utf8");

  const R = [], FAIL = [];
  const pins = {};
  for (const line of F["MANIFEST-sha256"].split("\n")) {
    const m = line.match(/^([0-9a-f]{64})\s{2}(.+)$/);
    if (m) pins[m[2]] = m[1];
  }
  let v1 = 0;
  // MANIFEST-sha256 is fetched but not self-pinned; the pin check covers the rest
  for (const p of FETCH_LIST) { if (p === "MANIFEST-sha256") continue; if (sha256hex(F[p]) === pins[p]) v1++; else FAIL.push(`V1 ${p} sha mismatch`); }
  R.push(`V1 sha256 pins: ${v1}/${FETCH_LIST.length - 1} exact`);

  const gate = F["output/raw-gate-passes.txt.part1of2"].trim().split("\n")
    .concat(F["output/raw-gate-passes.txt.part2of2"].trim().split("\n"));
  const passes = {};
  for (const l of gate) {
    const f = l.split(",");
    if (f[3] !== "replay") continue;
    (passes[`${f[0]},${f[1]}`] = passes[`${f[0]},${f[1]}`] || []).push(f);
  }
  const replayN = gate.filter(l => l.split(",")[3] === "replay").length;
  const doneN = gate.filter(l => l.includes("# replay_done")).length;
  R.push(`V2 gate lines=${gate.length} replay=${replayN} replay_done=${doneN} groups=${Object.keys(passes).length}`);
  if (replayN !== 224 || doneN !== 224 || Object.keys(passes).length !== 56) FAIL.push("V2 structure mismatch");
  let v3 = 0;
  for (const [k, ps] of Object.entries(passes)) {
    const sig = (p) => p.slice(6, 11).join(",");
    if (ps.length === 4 && ps.every(p => sig(p) === sig(ps[0]))) v3++;
    else FAIL.push(`V3 ${k} not node-exact / wrong pass count`);
  }
  R.push(`V3 node-exact groups: ${v3}/56`);

  const rows = F["queue.txt"].trim().split("\n");
  const derived = {};
  for (const row of rows) {
    const g15 = passes[`r${row},15000000`];
    if (g15[0][9] === "0") {
      const g30 = passes[`r${row},30000000`];
      derived[row] = { verdict: g30[0][9], nodes: g30[0][10], cap: "30000000", key: `${g30[0][12]}:${g30[0][13]}`, legal: g30[0][6] };
    } else {
      derived[row] = { verdict: g15[0][9], nodes: g15[0][10], cap: "15000000", key: `${g15[0][12]}:${g15[0][13]}`, legal: g15[0][6] };
    }
  }
  const winRows = rows.filter(r => derived[r].verdict === "1");
  const lossRows = rows.filter(r => derived[r].verdict === "2");
  let gateSum = 0; for (const r of rows) gateSum += parseInt(derived[r].nodes);
  R.push(`V4 WIN=${winRows.length} LOSS=${lossRows.length} INDET=${rows.length-winRows.length-lossRows.length} gateNodeSum=${gateSum}`);

  const third = {};
  for (const l of F["output/raw-third.txt"].trim().split("\n")) {
    const f = l.split(",");
    (third[f[0].slice(1)] = third[f[0].slice(1)] || {});
    (third[f[0].slice(1)][f[2]] = third[f[0].slice(1)][f[2]] || {})[f[1]] = f;
  }
  const norm = (f) => [f[0], f[1]].concat(f.slice(3, 11), f.slice(12)).join(",");
  let v5 = 0, agree = 0, thirdSum = 0; const third30 = [];
  const thirdRes = {};
  for (const r of rows) {
    const A15 = third[r] && third[r].A && third[r].A["15000000"];
    if (!A15) { FAIL.push(`V5 r${r} no A@15M`); continue; }
    let cap = "15000000", A = A15, B = third[r].B && third[r].B["15000000"];
    if (A15[8] === "0") {
      third30.push(r); cap = "30000000";
      A = third[r].A["30000000"]; B = third[r].B && third[r].B["30000000"];
    }
    if (!A || !B) { FAIL.push(`V5 r${r} missing pair at ${cap}`); continue; }
    if (norm(A) !== norm(B)) { FAIL.push(`V5 r${r} A/B differ at ${cap}`); continue; }
    v5++; thirdRes[r] = { cap, res: A[8], nodes: A[9] };
    thirdSum += parseInt(A[9]);
    if (A[8] === derived[r].verdict) agree++; else FAIL.push(`V5 r${r} third/gate disagree`);
  }
  R.push(`V5 pairs=${v5}/55 agree=${agree}/55 thirdNodeSum=${thirdSum} third30M=[${third30.join(",")}]`);

  const k18 = F["output/raw-k18cal.txt"].trim().split("\n");
  const k18g = k18.filter(l => l.split(",")[3] === "replay").map(l => l.split(",").slice(6, 11).join(","));
  const k18t = (k18.find(l => l.split(",")[3] === "third") || "").split(",").slice(3, 11).join(",");
  const v6 = k18g.length === 2 && k18g.every(g => g === "88,0,15000000,2,2794769") &&
    k18t === "third,k18cal,5,88,88,2,3206199,1825665";
  R.push(`V6 k18cal=${v6}`);
  if (!v6) FAIL.push("V6 k18cal mismatch");

  const csv = F["output/results-gate-11490.csv"].trim().split("\n");
  let v7 = 0;
  for (let i = 1; i < csv.length; i++) {
    const f = csv[i].split(","); const d = derived[f[0]]; const t = thirdRes[f[0]];
    if (d && t && f[1] === d.key && f[2] === d.legal && f[3] === d.cap && f[4] === d.verdict &&
      f[5] === d.nodes && f[6] === t.res && f[7] === t.nodes && f[8] === t.cap && f[9] === "identical") v7++;
    else FAIL.push(`V7 csv row ${f[0]} mismatch`);
  }
  R.push(`V7 csv verified: ${v7}/55`);

  const vr = F["output/verify-report-11490.txt"];
  const vrWin = (vr.match(/win_rows=\[([^\]]*)\]/) || ["",""])[1].split(",").map(s => s.trim());
  const v8 = vr.includes("rows_total=55 measured=55 pending=0") && vr.includes("win=4 loss=51 indef=0") &&
    vr.includes("two_impl_measured=55 agree=55") && vr.includes("BAD=0") &&
    vrWin.length === 4 && vrWin.every((w, i) => w === winRows[i]);
  R.push(`V8 verify-report reproduced=${v8}`);
  if (!v8) FAIL.push("V8 verify-report mismatch");

  let v9 = 0;
  for (const l of F["input/rows1451-1505-facts.txt"].trim().split("\n")) {
    const [row, key, legal] = l.split(",");
    if (derived[row] && derived[row].key === key && derived[row].legal === legal) v9++;
    else FAIL.push(`V9 facts row ${row} mismatch`);
  }
  R.push(`V9 facts verified: ${v9}/55`);

  const log = F["output/lane11490.log"];
  const v10 = (log.match(/LANE11490_START/g) || []).length === 6 &&
    (log.match(/SKIP/g) || []).length === 76 && log.includes("LANE11490_DONE");
  R.push(`V10 lane log consistent=${v10}`);
  if (!v10) FAIL.push("V10 lane log mismatch");

  R.push("");
  R.push(FAIL.length === 0 ? "ALL PASS" : `FAILURES (${FAIL.length}):\n  ` + FAIL.join("\n  "));
  console.log(R.join("\n"));
}
main();
