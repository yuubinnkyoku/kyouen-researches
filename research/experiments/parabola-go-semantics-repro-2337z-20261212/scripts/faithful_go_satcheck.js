// faithful_go_satcheck.js — faithful port of the published satsearch.go
// (research/experiments/parabola-zerosum-20261212/solver/satsearch.go)
// INCLUDING its uint64 semantics: masks are 64-bit, point idx=64 is
// unrepresentable (Go: uint64(1) << 64 == 0), and partner masks (triples)
// of quads containing idx 64 lose that bit.
//
// Same search tree, same pruning, same node counting as the Go code:
//   rec(mask, start, size):
//     nodes++; if nodes>limit {exceeded; return}
//     if size==k { if saturated(mask) found=true; return }
//     if size+(m-start)<k return
//     excluded = [0,start) &^ mask
//     for x in [0,start)\mask: if no triple of x avoids excluded: return
//     for nxt in [start,m): if size+(m-nxt)<k break;
//                          if canAdd(mask,nxt): rec(mask|bit(nxt),nxt+1,size+1)
//
// Implementation notes:
//   * masks: {lo, hi} two 32-bit words (bits 0..31 / 32..63); bit 64 -> lost.
//   * canAdd via incrementally maintained blocked[p] = #quads Q∋p with
//     trunc(Q\{p}) ⊆ mask  (semantically identical to the Go triple scan).
//   * explicit stack + checkpoint/resume (blocked rebuilt from top mask).
//
// FIX 2026-12-12 (signed-AND bug): JS bitwise & returns a SIGNED 32-bit
// int, while masks are stored unsigned (>>>0). Every subset check
// (x & y) === y must be written ((x & y) >>> 0) === y; otherwise partner
// masks with bit 31 set (point idx 31, or idx 63 in the hi word) never
// match, canAdd returns false negatives (points look unblocked), and the
// tree inflates (n=25 k=9: 15,104,578 vs correct 13,953,590; first
// divergence at n=22 k=6 record 7231, candidate 39 blocked by quad
// [2,16,31,39]). All subset checks below are unsigned-safe.
//
// Usage: node faithful_go_satcheck.js <instance.json> <k> <limit> [ckptPath] [ckptIntervalSec]
// Prints one JSON line (Go-compatible fields).

"use strict";
const fs = require("fs");

const [instPath, kArg, limitArg, ckptPath, intervalArg] = process.argv.slice(2);
const targetK = parseInt(kArg, 10);
const limit = BigInt(limitArg);
const ckptInterval = intervalArg ? parseFloat(intervalArg) : 0;

const inst = JSON.parse(fs.readFileSync(instPath, "utf8"));
const points = inst.points;
const quads = inst.quads;
const m = points.length;

// ---- word helpers (uint32) ----
const M32 = 0xFFFFFFFF;
function bitLo(p) { return p < 32 ? (1 << p) : 0; }
function bitHi(p) { return p >= 32 && p < 64 ? (1 << (p - 32)) : 0; }
// Go: uint64(1)<<64 == 0 -> bit 64 contributes nothing (faithful).
// NOTE: bitLo(31) is negative in JS (1<<31); only used with | (then >>>0)
// or in !==0 tests, both of which are safe.

// ---- triples per point under Go semantics ----
// triples[p] = array of {lo,hi}: partner masks of quads containing p,
// with bit 64 dropped (Go: tm |= 1<<r, r=64 contributes 0).
const triples = new Array(m);
for (let p = 0; p < m; p++) triples[p] = [];
for (const q of quads) {
  for (const p of q) {
    let lo = 0, hi = 0;
    for (const r of q) {
      if (r === p) continue;
      if (r < 64) {                   // Go: 1<<64 == 0
        if (r < 32) lo |= (1 << r); else hi |= (1 << (r - 32));
      }
    }
    triples[p].push({ lo: lo >>> 0, hi: hi >>> 0 });
  }
}

// ---- addLists[q] = [{p, req}] for quads Q containing q, p in Q, p!=q ----
// req = trunc(Q\{p}) (bit 64 dropped). Used for incremental blocked[].
const addLists = new Array(m);
for (let q = 0; q < m; q++) addLists[q] = [];
for (const Q of quads) {
  for (const q of Q) {
    for (const p of Q) {
      if (p === q) continue;
      let lo = 0, hi = 0;
      for (const r of Q) {
        if (r === p) continue;
        if (r < 64) {
          if (r < 32) lo |= (1 << r); else hi |= (1 << (r - 32));
        }
      }
      addLists[q].push({ p, lo: lo >>> 0, hi: hi >>> 0 });
    }
  }
}

// ---- state ----
let nodes = 0n;
let found = false;
let exceeded = false;
let witLo = 0, witHi = 0;
const blocked = new Int32Array(m);

function rebuildBlocked(maskLo, maskHi) {
  blocked.fill(0);
  for (let p = 0; p < m; p++) {
    let c = 0;
    for (const t of triples[p]) {
      if (((maskLo & t.lo) >>> 0) === t.lo && ((maskHi & t.hi) >>> 0) === t.hi) c++;
    }
    blocked[p] = c;
  }
}

function applyAdd(q, maskLo, maskHi) {
  // mask after adding q (bit 64 lost)
  const nLo = (maskLo | bitLo(q)) >>> 0;
  const nHi = (maskHi | bitHi(q)) >>> 0;
  const list = addLists[q];
  for (let i = 0; i < list.length; i++) {
    const e = list[i];
    const reqLo = e.lo, reqHi = e.hi;
    const inNew = ((nLo & reqLo) >>> 0) === reqLo && ((nHi & reqHi) >>> 0) === reqHi;
    const inOld = ((maskLo & reqLo) >>> 0) === reqLo && ((maskHi & reqHi) >>> 0) === reqHi;
    if (inNew && !inOld) blocked[e.p]++;
  }
  return [nLo, nHi];
}
function undoAdd(q, maskLo, maskHi) {
  // inverse of applyAdd with the same old/new masks
  const nLo = (maskLo | bitLo(q)) >>> 0;
  const nHi = (maskHi | bitHi(q)) >>> 0;
  const list = addLists[q];
  for (let i = 0; i < list.length; i++) {
    const e = list[i];
    const reqLo = e.lo, reqHi = e.hi;
    const inNew = ((nLo & reqLo) >>> 0) === reqLo && ((nHi & reqHi) >>> 0) === reqHi;
    const inOld = ((maskLo & reqLo) >>> 0) === reqLo && ((maskHi & reqHi) >>> 0) === reqHi;
    if (inNew && !inOld) blocked[e.p]--;
  }
}

// ---- frame: {mLo, mHi, start, size, nxt, entered} ----
// nxt = next candidate to consider (Go loop position).
let stack = [];

function pushFrame(mLo, mHi, start, size) {
  stack.push({ mLo: mLo >>> 0, mHi: mHi >>> 0, start, size, nxt: start, entered: false });
}

function run(maxMs) {
  const t0 = Date.now();
  while (stack.length > 0) {
    if (found || exceeded) { stack = []; return; }
    if (maxMs && Date.now() - t0 > maxMs) return;
    const f = stack[stack.length - 1];
    if (!f.entered) {
      f.entered = true;
      nodes++;
      if (nodes > limit) { exceeded = true; stack = []; return; }
      if (f.size === targetK) {
        // saturated(mask): every point not in mask must be blocked
        let sat = true;
        for (let p = 0; p < m; p++) {
          if ((f.mLo & bitLo(p)) !== 0 || (f.mHi & bitHi(p)) !== 0) continue;
          if (blocked[p] === 0) { sat = false; break; }
        }
        if (sat) { found = true; witLo = f.mLo; witHi = f.mHi; stack = []; return; }
        stack.pop();
        if (stack.length > 0) {
          const par = stack[stack.length - 1];
          undoAdd(par.nxt - 1, par.mLo, par.mHi);   // just-added point = par.nxt-1
        }
        continue;
      }
      if (f.size + (m - f.start) < targetK) {
        stack.pop();
        if (stack.length > 0) {
          const par = stack[stack.length - 1];
          undoAdd(par.nxt - 1, par.mLo, par.mHi);
        }
        continue;
      }
      // excluded-cut: excluded = [0,start) &^ mask
      let exLo = 0, exHi = 0;
      if (f.start > 0) {
        const s = f.start >= 64 ? 64 : f.start;   // start<=64 here (start=65 returns above)
        if (s >= 32) { exLo = M32; exHi = (s - 32 >= 32) ? M32 : ((1 << (s - 32)) - 1); }
        else { exLo = (1 << s) - 1; exHi = 0; }
        exLo = (exLo & ~f.mLo) >>> 0;
        exHi = (exHi & ~f.mHi) >>> 0;
      }
      let cut = false;
      for (let x = 0; x < f.start; x++) {
        if ((f.mLo & bitLo(x)) !== 0 || (f.mHi & bitHi(x)) !== 0) continue;
        let ok = false;
        const tx = triples[x];
        for (let i = 0; i < tx.length; i++) {
          const t = tx[i];
          if ((t.lo & exLo) === 0 && (t.hi & exHi) === 0) { ok = true; break; }
        }
        if (!ok) { cut = true; break; }
      }
      if (cut) {
        stack.pop();
        if (stack.length > 0) {
          const par = stack[stack.length - 1];
          undoAdd(par.nxt - 1, par.mLo, par.mHi);
        }
        continue;
      }
    }
    // candidate loop
    const fc = stack[stack.length - 1];
    let advanced = false;
    while (fc.nxt < m) {
      const nxt = fc.nxt;
      if (fc.size + (m - nxt) < targetK) break;
      fc.nxt = nxt + 1;
      if (blocked[nxt] === 0) {   // canAdd
        const [nLo, nHi] = applyAdd(nxt, fc.mLo, fc.mHi);
        pushFrame(nLo, nHi, nxt + 1, fc.size + 1);
        advanced = true;
        break;
      }
    }
    if (!advanced) {
      // frame exhausted
      stack.pop();
      if (stack.length > 0) {
        const par = stack[stack.length - 1];
        undoAdd(par.nxt - 1, par.mLo, par.mHi);
      }
    }
  }
}

// ---- checkpoint ----
function saveCkpt() {
  if (!ckptPath) return;
  const frames = stack.map(f => ({ mLo: f.mLo, mHi: f.mHi, start: f.start, size: f.size, nxt: f.nxt, ent: f.entered ? 1 : 0 }));
  const tmp = ckptPath + ".tmp";
  fs.writeFileSync(tmp, JSON.stringify({
    version: "faithful-go-satcheck-2", n: points[m - 1], m, k: targetK,
    limit: limitArg, nodes: nodes.toString(), found, exceeded,
    witLo, witHi, frames
  }));
  fs.renameSync(tmp, ckptPath);
}

// ---- resume ----
let resumed = false;
if (ckptPath && fs.existsSync(ckptPath)) {
  const ck = JSON.parse(fs.readFileSync(ckptPath, "utf8"));
  if (ck.version === "faithful-go-satcheck-2" && ck.m === m && ck.k === targetK) {
    nodes = BigInt(ck.nodes);
    found = !!ck.found;
    exceeded = !!ck.exceeded;
    witLo = ck.witLo >>> 0; witHi = ck.witHi >>> 0;
    stack = ck.frames.map(fr => ({
      mLo: fr.mLo >>> 0, mHi: fr.mHi >>> 0, start: fr.start, size: fr.size,
      nxt: fr.nxt, entered: fr.ent === 1
    }));
    // blocked[] corresponds to the current full mask = top frame's mask
    if (stack.length > 0) {
      const top = stack[stack.length - 1];
      rebuildBlocked(top.mLo, top.mHi);
    } else {
      rebuildBlocked(0, 0);
    }
    resumed = true;
    process.stderr.write(`[resume] nodes=${nodes} frames=${stack.length}\n`);
  } else if (ckptPath) {
    process.stderr.write(`[resume] checkpoint version/params mismatch, starting fresh\n`);
  }
}

if (!resumed) {
  stack = [];
  rebuildBlocked(0, 0);
  pushFrame(0, 0, 0, 0);
}

// ---- main loop with periodic checkpoint ----
let ckptsSaved = 0;
if (ckptPath && ckptInterval > 0) {
  const t0 = Date.now();
  while (stack.length > 0 && !found && !exceeded) {
    run(1000);   // 1s slices
    if (Date.now() - t0 > ckptsSaved * ckptInterval * 1000 + ckptInterval * 1000) {
      saveCkpt(); ckptsSaved++;
    }
  }
  if (found || exceeded || stack.length === 0) { saveCkpt(); ckptsSaved++; }
} else {
  run(0);
}

// ---- output (Go-compatible) ----
const wit = [];
if (found) {
  for (let p = 0; p < m; p++) {
    if ((witLo & bitLo(p)) !== 0 || (witHi & bitHi(p)) !== 0) wit.push(p);
  }
}
const popcount = (function () { let c = 0; let v = witLo; while (v) { c += v & 1; v >>>= 1; } v = witHi; while (v) { c += v & 1; v >>>= 1; } return c; })();
const out = {
  k: targetK, found, exhausted: !exceeded, nodes: nodes.toString(),
  witness_idx: wit, witness_popcount_check: popcount,
  resumed
};
console.log(JSON.stringify(out));
