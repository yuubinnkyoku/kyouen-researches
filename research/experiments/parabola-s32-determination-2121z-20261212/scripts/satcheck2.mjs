// satcheck2.mjs — faithful Number-port of independent_satcheck.mjs (BigInt).
// Same tree: same reverse-lex order, same canAdd / saturated / excluded-feasibility
// predicates, same first-witness-stop, same node counting. Masks are 3 words of
// <=26 bits (m <= 78 supported) instead of one BigInt, for speed.
// Extra: optional checkpoint file + run deadline, for chunked execution.
//
// Usage: node satcheck2.mjs <instance.json> <k> <node_limit> [ckpt.json] [max_ms]
// If ckpt.json exists it is resumed; on deadline or node-limit it is (re)written.

import { readFileSync, writeFileSync, unlinkSync, existsSync } from "node:fs";

const [instPath, kArg, limitArg, ckptPath, maxMsArg] = process.argv.slice(2);
const targetK = parseInt(kArg, 10);
const limit = Number(limitArg);
const maxMs = maxMsArg ? Number(maxMsArg) : Infinity;

const inst = JSON.parse(readFileSync(instPath, "utf8"));
const points = inst.points;
const quads = inst.quads;
const m = points.length;

// --- 3-word bit tables (word width 26) ---
const WMASK = (1 << 26) - 1;
const bit0 = new Int32Array(m), bit1 = new Int32Array(m), bit2 = new Int32Array(m);
for (let p = 0; p < m; p++) {
  if (p < 26) bit0[p] = 1 << p;
  else if (p < 52) bit1[p] = 1 << (p - 26);
  else bit2[p] = 1 << (p - 52);
}
// rangeMask[b] = bits [b..m-1] as 3 words
const rangeMask = new Array(m + 1);
for (let b = 0; b <= m; b++) {
  let r0 = 0, r1 = 0, r2 = 0;
  for (let p = b; p < m; p++) { r0 |= bit0[p]; r1 |= bit1[p]; r2 |= bit2[p]; }
  rangeMask[b] = [r0, r1, r2];
}

// quadsOf[p] = flat Int32Array [t0,t1,t2, t0,t1,t2, ...] of partner-triples
const quadsOf = new Array(m);
for (let p = 0; p < m; p++) {
  const list = [];
  for (const q of quads) {
    let has = false;
    let t0 = 0, t1 = 0, t2 = 0;
    for (const r of q) {
      if (r === p) { has = true; continue; }
      t0 |= bit0[r]; t1 |= bit1[r]; t2 |= bit2[r];
    }
    if (has) list.push(t0, t1, t2);
  }
  quadsOf[p] = Int32Array.from(list);
}

function canAdd(m0, m1, m2, p) {
  const t = quadsOf[p];
  for (let i = 0; i < t.length; i += 3) {
    if ((m0 & t[i]) === t[i] && (m1 & t[i + 1]) === t[i + 1] && (m2 & t[i + 2]) === t[i + 2]) return false;
  }
  return true;
}

function saturated(m0, m1, m2) {
  for (let p = 0; p < m; p++) {
    if ((m0 & bit0[p]) !== 0 || (m1 & bit1[p]) !== 0 || (m2 & bit2[p]) !== 0) continue;
    if (canAdd(m0, m1, m2, p)) return false;
  }
  return true;
}

// --- state ---
let nodes = 0;
let found = false;
let exceeded = false;
let witness = null; // [w0,w1,w2]
let stack = [{ mask: [0, 0, 0], bound: m, size: 0, nxt: m - 1, entered: false }];

let resumed = false;
if (ckptPath && existsSync(ckptPath)) {
  const ck = JSON.parse(readFileSync(ckptPath, "utf8"));
  if (ck.m !== m || ck.k !== targetK) throw new Error("checkpoint mismatch");
  nodes = ck.nodes; found = ck.found; exceeded = ck.exceeded;
  witness = ck.witness || null;
  stack = ck.stack.map(f => ({ mask: f.mask, bound: f.bound, size: f.size, nxt: f.nxt, entered: f.entered }));
  resumed = true;
}

const deadline = (maxMs === Infinity) ? Infinity : Date.now() + maxMs;
let checkpointed = false;
let limitHit = false;
let checkCounter = 0;

// --- explicit-stack DFS, faithful to rec() in independent_satcheck.mjs ---
while (stack.length > 0 && !found && !exceeded) {
  if (++checkCounter >= 100000) {
    checkCounter = 0;
    if (Date.now() > deadline) { checkpointed = true; break; }
  }
  const f = stack[stack.length - 1];
  if (!f.entered) {
    f.entered = true;
    nodes++;
    if (nodes > limit) {
      // pause (not abort): revert this frame's entry so a resumed run with a
      // higher limit re-enters it exactly once, then checkpoint
      f.entered = false;
      nodes--;
      exceeded = false;
      checkpointed = true;
      limitHit = true;
      break;
    }
    if (f.size === targetK) {
      if (saturated(f.mask[0], f.mask[1], f.mask[2])) { found = true; witness = f.mask.slice(); }
      stack.pop();
      continue;
    }
    if (f.size + f.bound < targetK) { stack.pop(); continue; }
    if (f.bound < m) {
      const rm = rangeMask[f.bound];
      const e0 = rm[0] & ~f.mask[0] & WMASK;
      const e1 = rm[1] & ~f.mask[1] & WMASK;
      const e2 = rm[2] & ~f.mask[2] & WMASK;
      let feasible = true;
      for (let p = f.bound; p < m; p++) {
        if (((e0 & bit0[p]) | (e1 & bit1[p]) | (e2 & bit2[p])) === 0) continue;
        let ok = false;
        const t = quadsOf[p];
        for (let i = 0; i < t.length; i += 3) {
          if ((t[i] & e0) === 0 && (t[i + 1] & e1) === 0 && (t[i + 2] & e2) === 0) { ok = true; break; }
        }
        if (!ok) { feasible = false; break; }
      }
      if (!feasible) { stack.pop(); continue; }
    }
  }
  let suspended = false;
  while (f.nxt >= 0) {
    const nxt = f.nxt;
    if (f.size + nxt + 1 < targetK) { f.nxt = -1; break; }
    f.nxt = nxt - 1;
    if (canAdd(f.mask[0], f.mask[1], f.mask[2], nxt)) {
      stack.push({
        mask: [f.mask[0] | bit0[nxt], f.mask[1] | bit1[nxt], f.mask[2] | bit2[nxt]],
        bound: nxt, size: f.size + 1, nxt: nxt - 1, entered: false,
      });
      suspended = true;
      break;
    }
  }
  if (!suspended) stack.pop();
}

const witnessIdx = [];
if (found) {
  for (let p = 0; p < m; p++) {
    if ((witness[0] & bit0[p]) !== 0 || (witness[1] & bit1[p]) !== 0 || (witness[2] & bit2[p]) !== 0) witnessIdx.push(p);
  }
}

if (checkpointed && ckptPath) {
  writeFileSync(ckptPath, JSON.stringify({ m, k: targetK, nodes, found, exceeded, witness, stack }));
  console.log(JSON.stringify({
    k: targetK, found, exhausted: false, nodes: String(nodes),
    witness_idx: witnessIdx, order: "reverse-lex", impl: "independent-num3w",
    checkpointed: true, limit_hit: limitHit, ckpt: ckptPath, resumed,
  }));
} else {
  if (ckptPath && existsSync(ckptPath)) unlinkSync(ckptPath);
  console.log(JSON.stringify({
    k: targetK, found, exhausted: !exceeded, nodes: String(nodes),
    witness_idx: witnessIdx, order: "reverse-lex", impl: "independent-num3w",
    checkpointed: false, resumed,
  }));
}
