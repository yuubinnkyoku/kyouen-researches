// fast_go_satcheck.js — v4: fast faithful port of the published satsearch.go
// (research/experiments/parabola-zerosum-20261212/solver/satsearch.go)
//
// IDENTICAL search tree, pruning, and node counting to the Go code (and to
// faithful_go_satcheck.js v2), including the uint64 mask-width semantics:
//   * point idx 64 (only on the n=32 board, m=65) is unrepresentable:
//     Go: uint64(1) << 64 == 0. Adding 64 changes size but not the mask.
//   * partner masks (triples) of quads containing idx 64 lose that bit.
//
// Speed: blocked[p] = #quads Q∋p with trunc(Q\{p}) ⊆ mask is maintained
// incrementally via zero-sum complement uniqueness instead of scanning
// addLists (~1300 entries per add on n=32):
//   on add(q) [q != 64], with M = current Go mask points:
//     (T) for each pair {a,b} ⊆ M: the triple {a,b,q} completes quads
//         {a,b,q,d} with t_d = -(t_a+t_b+t_q); if d is a valid point,
//         d ∉ {a,b,q}: blocked[d]++   (covers quads without 64, and
//         quads {64,a,b,q} seen from p=64 — same rule)
//     (B) if m == 65: for each a ∈ M: the pair {a,q} completes quads
//         {p,a,q,64} with t_p = -(t_a+t_q+32); if p valid, p ∉ {a,q},
//         p != 64: blocked[p]++   (Go truncation: partner mask of p is
//         {a,q} — 64's bit is lost, so the quad blocks p as soon as the
//         PAIR {a,q} ⊆ mask, regardless of 64)
//   on add(64): mask unchanged -> no blocked[] change (faithful).
//   undo: exact reverse of the same increments.
// Each quad contributes to blocked[p] exactly once per p: quads without 64
// via (T) at the add of the last partner; quads with 64 via (B) at the add
// of the later explicit partner (for p != 64) or via (T) (for p = 64).
//
// The excluded-cut and saturated() are verbatim from the v2 faithful port
// (unsigned-safe subset checks; see the signed-AND bug note there).
//
// PRECONDITION (unit-tested): the instance's quads are exactly ALL distinct
// zero-sum 4-subsets of the point list (complement-sum counting relies on
// completeness).
//
// Usage: node fast_go_satcheck.js <instance.json> <k> <limit> [ckptPath] [ckptIntervalSec]
// Checkpoint version: fast-go-satcheck-4 (same frame schema as v2).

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
if (m > 65) { console.error("m > 65 not supported (Go itself is unsound there)"); process.exit(1); }
const n = (m - 1) / 2;           // board t in [-n, n]
const T64 = m === 65 ? points[64] : null;  // = +n on the n=32 board
const tOf = points;               // tOf[idx]

// ---- word helpers (uint32) ----
const M32 = 0xFFFFFFFF;
function bitLo(p) { return p < 32 ? (1 << p) : 0; }
function bitHi(p) { return p >= 32 && p < 64 ? (1 << (p - 32)) : 0; }

// ---- triples per point under Go semantics (for the excluded-cut scan) ----
const triples = new Array(m);
for (let p = 0; p < m; p++) triples[p] = [];
for (const q of quads) {
  for (const p of q) {
    let lo = 0, hi = 0;
    for (const r of q) {
      if (r === p) continue;
      if (r < 64) { if (r < 32) lo |= (1 << r); else hi |= (1 << (r - 32)); }
    }
    triples[p].push({ lo: lo >>> 0, hi: hi >>> 0 });
  }
}

// ---- state ----
let nodes = 0n;
let found = false;
let exceeded = false;
let witLo = 0, witHi = 0;
const blocked = new Int32Array(m);
let stack = [];

function maskPoints(mLo, mHi) {
  const sel = [];
  for (let p = 0; p < m; p++) {
    if ((mLo & bitLo(p)) !== 0 || (mHi & bitHi(p)) !== 0) sel.push(p);
  }
  return sel;
}

// definition-based rebuild (used on resume): blocked[p] = #quads Q∋p with
// trunc(Q\{p}) ⊆ mask — direct loop over instance quads, Go truncation exact.
function rebuildBlocked(maskLo, maskHi) {
  blocked.fill(0);
  for (const Q of quads) {
    for (const p of Q) {
      let lo = 0, hi = 0;
      for (const r of Q) {
        if (r === p) continue;
        if (r < 64) { if (r < 32) lo |= (1 << r); else hi |= (1 << (r - 32)); }
      }
      lo = lo >>> 0; hi = hi >>> 0;
      if (((maskLo & lo) >>> 0) === lo && ((maskHi & hi) >>> 0) === hi) blocked[p]++;
    }
  }
}

// incremental add/remove of q to a mask whose point list is sel (q NOT in sel).
// sign=+1 for add, -1 for undo. Returns new mask words.
function applyAdd(q, sel, maskLo, maskHi, sign) {
  if (q < 64) {
    const tq = tOf[q];
    const L = sel.length;
    // (T) pairs {a,b} ⊆ sel: triple {a,b,q}
    for (let i = 0; i < L; i++) {
      const ta = tOf[sel[i]];
      for (let j = i + 1; j < L; j++) {
        const td = -(ta + tOf[sel[j]] + tq);
        if (td >= -n && td <= n) {
          const d = td + n;
          if (d !== sel[i] && d !== sel[j] && d !== q) blocked[d] += sign;
        }
      }
    }
    // (B) quads containing idx 64 (only when the board has idx 64)
    if (T64 !== null) {
      const base = tq + T64;
      for (let i = 0; i < L; i++) {
        const tp = -(tOf[sel[i]] + base);
        if (tp >= -n && tp <= n) {
          const p = tp + n;
          if (p !== 64 && p !== sel[i] && p !== q) blocked[p] += sign;
        }
      }
    }
  }
  // q == 64: mask unchanged, no blocked[] change (Go semantics)
  return [((maskLo | bitLo(q)) >>> 0), ((maskHi | bitHi(q)) >>> 0)];
}

function pushFrame(mLo, mHi, start, size, sel) {
  stack.push({ mLo: mLo >>> 0, mHi: mHi >>> 0, start, size, nxt: start, entered: false, sel });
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
        let sat = true;
        for (let p = 0; p < m; p++) {
          if ((f.mLo & bitLo(p)) !== 0 || (f.mHi & bitHi(p)) !== 0) continue;
          if (blocked[p] === 0) { sat = false; break; }
        }
        if (sat) { found = true; witLo = f.mLo; witHi = f.mHi; stack = []; return; }
        stack.pop();
        if (stack.length > 0) {
          const par = stack[stack.length - 1];
          applyAdd(par.nxt - 1, par.sel, par.mLo, par.mHi, -1);
        }
        continue;
      }
      if (f.size + (m - f.start) < targetK) {
        stack.pop();
        if (stack.length > 0) {
          const par = stack[stack.length - 1];
          applyAdd(par.nxt - 1, par.sel, par.mLo, par.mHi, -1);
        }
        continue;
      }
      // excluded-cut: excluded = [0,start) &^ mask (Go wrap semantics at start=64)
      let exLo = 0, exHi = 0;
      if (f.start > 0) {
        const s = f.start >= 64 ? 64 : f.start;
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
          applyAdd(par.nxt - 1, par.sel, par.mLo, par.mHi, -1);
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
        const [nLo, nHi] = applyAdd(nxt, fc.sel, fc.mLo, fc.mHi, +1);
        const nSel = fc.sel.concat([nxt]);
        pushFrame(nLo, nHi, nxt + 1, fc.size + 1, nSel);
        advanced = true;
        break;
      }
    }
    if (!advanced) {
      stack.pop();
      if (stack.length > 0) {
        const par = stack[stack.length - 1];
        applyAdd(par.nxt - 1, par.sel, par.mLo, par.mHi, -1);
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
    version: "fast-go-satcheck-4", n: points[m - 1], m, k: targetK,
    limit: limitArg, nodes: nodes.toString(), found, exceeded,
    witLo, witHi, frames
  }));
  fs.renameSync(tmp, ckptPath);
}

// ---- resume ----
let resumed = false;
if (ckptPath && fs.existsSync(ckptPath)) {
  const ck = JSON.parse(fs.readFileSync(ckptPath, "utf8"));
  if (ck.version === "fast-go-satcheck-4" && ck.m === m && ck.k === targetK) {
    nodes = BigInt(ck.nodes);
    found = !!ck.found;
    exceeded = !!ck.exceeded;
    witLo = ck.witLo >>> 0; witHi = ck.witHi >>> 0;
    stack = ck.frames.map(fr => ({
      mLo: fr.mLo >>> 0, mHi: fr.mHi >>> 0, start: fr.start, size: fr.size,
      nxt: fr.nxt, entered: fr.ent === 1, sel: []
    }));
    // Each frame's sel = the points of its own Go mask. (A frame created by
    // adding idx 64 has the parent's mask; its sel is never used by applyAdd,
    // and 64-in-sel would be wrong there anyway — see header note.)
    for (const fr of stack) fr.sel = maskPoints(fr.mLo, fr.mHi);
    if (stack.length > 0) {
      rebuildBlocked(stack[stack.length - 1].mLo, stack[stack.length - 1].mHi);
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
  pushFrame(0, 0, 0, 0, []);
}

// ---- main loop with periodic checkpoint ----
let ckptsSaved = 0;
if (ckptPath && ckptInterval > 0) {
  const t0 = Date.now();
  while (stack.length > 0 && !found && !exceeded) {
    run(1000);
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
  resumed, impl: "fast-go-satcheck-4"
};
console.log(JSON.stringify(out));
