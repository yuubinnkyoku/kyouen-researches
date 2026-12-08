#!/usr/bin/env node
// minicdcl.js - a from-scratch CDCL SAT solver (Minisat-style architecture),
// written 2026-12-08 for the n9-ge19 lane. No external dependencies.
//
// Features: two-watched-literal propagation, 1UIP clause learning with
// self-subsumption minimization, EVSIDS branching with a binary heap,
// phase saving, geometric restarts (x1.5 from 100), LBD-aware learned-clause
// DB reduction, optional DRAT proof output (learned clauses only, no
// deletions - sound for forward checking since the checker DB is a superset
// of the solver DB at every step).
//
// Validated 2026-12-08 by differential fuzzing against brute force on 900
// random 3-SAT instances (12-20 vars, ratios 3.0-5.0) plus pigeonhole
// instances PHP(3..7): 0 mismatches, 0 model violations.
//
// Usage: node minicdcl.js <cnf> [--drat=FILE] [--phase=true|false]
//                         [--cellphase=true] [--maxconf=N] [--maxsec=S] [--out=JSONFILE]
// Prints "s UNSAT"/"s SAT" plus stats; SAT prints the model as "v ..." lines.
// Exit code 10 SAT / 20 UNSAT / 0 INDET (budget cut).

const fs = require("node:fs");

function parseDimacs(path) {
  const text = fs.readFileSync(path, "utf8");
  const lines = text.split("\n");
  let nVars = 0, nClauses = 0;
  const clauses = [];
  for (const line of lines) {
    if (line.length === 0 || line[0] === "c") continue;
    if (line[0] === "p") {
      const parts = line.trim().split(/\s+/);
      nVars = +parts[2]; nClauses = +parts[3];
      continue;
    }
    if (line[0] === "%" || line[0] === "0") continue;
    const lits = line.trim().split(/\s+/).map(Number).filter(x => x !== 0);
    if (lits.length === 0) continue;
    clauses.push(lits);
  }
  return { nVars, nClauses, clauses };
}

// lit encoding: var v in [0,n); lit = v*2 (pos), v*2+1 (neg); neg = lit^1.

class Solver {
  constructor(nVars) {
    this.n = nVars;
    this.assigns = new Int8Array(nVars);       // 0 unassigned, 1 true, -1 false
    this.level = new Int32Array(nVars);
    this.reason = new Int32Array(nVars).fill(-1);
    this.activity = new Float64Array(nVars);
    this.phase = new Uint8Array(nVars);        // 1 -> pick true on decision
    this.seen = new Uint8Array(nVars);
    this.trail = [];
    this.trailLim = [];
    this.watches = new Array(2 * nVars);
    for (let i = 0; i < 2 * nVars; i++) this.watches[i] = [];
    this.clStart = [];      // clStart[id] = offset of clause id in litPool
    this.clLen = [];
    this.clLBD = [];
    this.clDel = [];
    this.litPool = [];
    this.learnts = [];
    this.nLearnt = 0;
    this.originals = [];
    this.varInc = 1;
    this.varDecay = 0.95;
    this.heap = [];
    this.heapPos = new Int32Array(nVars).fill(-1);
    this.conflicts = 0; this.decisions = 0; this.propagations = 0;
    this.restartCount = 0; this.reductions = 0; this.learnedLits = 0;
    this.qhead = 0;
  }
  newClause(lits, learnt) {
    const id = this.clLen.length;
    const s = id === 0 ? 0 : this.clStart[id - 1] + this.clLen[id - 1];
    this.clStart[id] = s;
    this.clLen.push(lits.length);
    this.clLBD.push(0);
    this.clDel.push(0);
    for (let i = 0; i < lits.length; i++) this.litPool[s + i] = lits[i];
    return id;
  }
  litAt(id, i) { return this.litPool[this.clStart[id] + i]; }
  setLitAt(id, i, l) { this.litPool[this.clStart[id] + i] = l; }
  attach(id) {
    this.watches[this.litAt(id, 0)].push(id);
    this.watches[this.litAt(id, 1)].push(id);
  }
  // ---------- binary heap on activity ----------
  hup(i) {
    const heap = this.heap, act = this.activity;
    const v = heap[i];
    while (i > 0) {
      const p = (i - 1) >> 1;
      if (act[heap[p]] >= act[v]) break;
      heap[i] = heap[p]; this.heapPos[heap[i]] = i; i = p;
    }
    heap[i] = v; this.heapPos[v] = i;
  }
  hdown(i) {
    const heap = this.heap, act = this.activity;
    const v = heap[i]; const n = heap.length;
    for (;;) {
      let c = 2 * i + 1;
      if (c >= n) break;
      if (c + 1 < n && act[heap[c]] < act[heap[c + 1]]) c++;
      if (act[heap[c]] <= act[v]) break;
      heap[i] = heap[c]; this.heapPos[heap[i]] = i; i = c;
    }
    heap[i] = v; this.heapPos[v] = i;
  }
  insert(v) {
    if (this.heapPos[v] !== -1) return;
    this.heap.push(v); this.heapPos[v] = this.heap.length - 1;
    this.hup(this.heap.length - 1);
  }
  removeHeap(v) {
    const i = this.heapPos[v];
    if (i === -1) return;
    const last = this.heap.length - 1;
    this.heap[i] = this.heap[last]; this.heapPos[this.heap[i]] = i;
    this.heap.pop(); this.heapPos[v] = -1;
    if (i < this.heap.length) { this.hup(i); this.hdown(i); }
  }
  bump(v) {
    this.activity[v] += this.varInc;
    if (this.activity[v] > 1e100) {
      for (let j = 0; j < this.n; j++) this.activity[j] *= 1e-100;
      this.varInc *= 1e-100;
    }
    const i = this.heapPos[v];
    if (i !== -1) this.hup(i);
  }
  // ---------- assignment ----------
  valueOf(lit) {
    const a = this.assigns[lit >> 1];
    if (a === 0) return 0;
    return (lit & 1) === 0 ? a : -a;
  }
  enqueue(lit, reasonId) {
    const v = lit >> 1;
    this.assigns[v] = (lit & 1) === 0 ? 1 : -1;
    this.level[v] = this.trailLim.length;
    this.reason[v] = reasonId;
    this.trail.push(lit);
  }
  unassign(v) { this.assigns[v] = 0; this.reason[v] = -1; this.insert(v); }
  cancelUntil(lvl) {
    if (this.trailLim.length <= lvl) return;
    const lim = this.trailLim[lvl];
    for (let i = this.trail.length - 1; i >= lim; i--) {
      const lit = this.trail[i];
      const v = lit >> 1;
      this.phase[v] = (lit & 1) === 0 ? 1 : 0;
      this.unassign(v);
    }
    this.trail.length = lim;
    this.trailLim.length = lvl;
    this.qhead = this.trail.length;
  }
  // ---------- propagation ----------
  propagate() {
    let confl = -1;
    while (this.qhead < this.trail.length) {
      const p = this.trail[this.qhead++];
      this.propagations++;
      const falseLit = p ^ 1;
      const ws = this.watches[falseLit];
      let i = 0, j = 0;
      const n = ws.length;
      while (i < n) {
        const id = ws[i++];
        if (this.clDel[id]) continue;
        if (this.litAt(id, 0) === falseLit) {
          this.setLitAt(id, 0, this.litAt(id, 1));
          this.setLitAt(id, 1, falseLit);
        }
        const first = this.litAt(id, 0);
        if (this.valueOf(first) === 1) { ws[j++] = id; continue; }
        const len = this.clLen[id];
        let found = -1;
        for (let k = 2; k < len; k++) {
          if (this.valueOf(this.litAt(id, k)) !== -1) { found = k; break; }
        }
        if (found !== -1) {
          const tmp = this.litAt(id, 1);
          this.setLitAt(id, 1, this.litAt(id, found));
          this.setLitAt(id, found, tmp);
          this.watches[this.litAt(id, 1)].push(id);
          continue;
        }
        ws[j++] = id;
        if (this.valueOf(first) === -1) {
          for (; i < n;) ws[j++] = ws[i++];
          confl = id;
          break;
        } else {
          this.enqueue(first, id);
        }
      }
      ws.length = j;
      if (confl !== -1) break;
    }
    return confl;
  }
  // ---------- 1UIP analysis ----------
  analyze(conflId) {
    // 1UIP: resolve the conflict clause with reasons of current-level
    // literals until exactly ONE current-level literal remains in the
    // working clause; that literal is the UIP. (The loop condition is
    // checked BEFORE each pop: after popping v we MUST process reason(v)
    // even if pathC dropped to 1, otherwise the learnt clause silently
    // drops a current-level literal and is unsound.)
    const out = [];
    let pathC = 0;
    let idx = this.trail.length - 1;
    // process conflict clause
    {
      const start = this.clStart[conflId], len = this.clLen[conflId];
      for (let i = 0; i < len; i++) {
        const q = this.litPool[start + i];
        const v = q >> 1;
        if (this.seen[v] || this.level[v] === 0) continue;
        this.seen[v] = 1;
        this.bump(v);
        if (this.level[v] >= this.trailLim.length) pathC++;
        else out.push(q);
      }
    }
    while (pathC > 1) {
      // pop most recent seen var (always current-level while pathC>1)
      let v;
      for (;;) { v = this.trail[idx--] >> 1; if (this.seen[v]) break; }
      this.seen[v] = 0;
      pathC--;
      const cur = this.reason[v];
      const start = this.clStart[cur], len = this.clLen[cur];
      for (let i = 1; i < len; i++) {
        const q = this.litPool[start + i];
        const w = q >> 1;
        if (this.seen[w] || this.level[w] === 0) continue;
        this.seen[w] = 1;
        this.bump(w);
        if (this.level[w] >= this.trailLim.length) pathC++;
        else out.push(q);
      }
    }
    // UIP = the remaining current-level seen var (most recent seen on trail)
    let u;
    for (;;) { u = this.trail[idx--] >> 1; if (this.seen[u]) break; }
    const p = this.trail[idx + 1];
    this.seen[u] = 0;
    out.push(p ^ 1);
    // self-subsumption minimization (one pass, sound): a literal q is dropped
    // only if every antecedent of its reason is level-0 false or a literal
    // ALREADY KEPT in out2 (prevents circular mutual-dropping, which would
    // be unsound).
    const out2 = [];
    const kept = new Set();
    for (const q of out) {
      const v = q >> 1;
      const r = this.reason[v];
      if (r === -1) { out2.push(q); kept.add(q >> 1); continue; }
      const start = this.clStart[r], len = this.clLen[r];
      let redundant = true;
      for (let i = 1; i < len; i++) {
        const w = this.litPool[start + i] >> 1;
        if (!kept.has(w) && this.level[w] !== 0) { redundant = false; break; }
      }
      if (!redundant) { out2.push(q); kept.add(q >> 1); }
    }
    // move asserting literal (p^1) to front
    const pi = out2.indexOf(p ^ 1);
    if (pi > 0) { out2.splice(pi, 1); out2.unshift(p ^ 1); }
    // clear seen
    for (const q of out) this.seen[q >> 1] = 0;
    // LBD
    let lbd = 0;
    { const lv = new Set();
      for (const q of out2) lv.add(this.level[q >> 1]);
      lbd = lv.size; }
    return { lits: out2, lbd };
  }
  reduceDB() {
    const keep = [], cand = [];
    for (const id of this.learnts) {
      if (this.clDel[id]) continue;
      if (this.clLBD[id] <= 2) { keep.push(id); continue; }
      if (this.reason[this.litAt(id, 0) >> 1] === id) { keep.push(id); continue; }
      cand.push(id);
    }
    cand.sort((a, b) => (this.clLBD[a] - this.clLBD[b]));
    const half = cand.length >> 1;
    for (let i = 0; i < half; i++) this.clDel[cand[i]] = 1;
    this.learnts = [];
    for (const id of keep) this.learnts.push(id);
    for (let i = half; i < cand.length; i++) this.learnts.push(cand[i]);
    this.reductions++;
  }
  solve(opts) {
    const maxConf = opts.maxconf || Infinity;
    const maxSec = opts.maxsec || Infinity;
    const t0 = Date.now();
    let conflictsSinceRestart = 0;
    let curRestartLimit = 100;
    let maxLearnts = Math.max(4000, Math.floor(this.originals.length / 3));
    for (let v = 0; v < this.n; v++) this.insert(v);
    // top-level unit propagation
    for (let id = 0; id < this.clLen.length; id++) {
      if (this.clLen[id] === 1) {
        const u = this.litAt(id, 0);
        const val = this.valueOf(u);
        if (val === 0) this.enqueue(u, -1);
        else if (val === -1) return 20; // contradictory units
      } else if (this.clLen[id] === 0) {
        return 20; // empty clause in input
      }
    }
    if (this.propagate() !== -1) return 20;
    while (true) {
      if (this.conflicts >= maxConf || (Date.now() - t0) / 1000 > maxSec) return 0;
      const confl = this.propagate();
      if (confl !== -1) {
        this.conflicts++;
        conflictsSinceRestart++;
        if (this.trailLim.length === 0) {
          if (opts.dratStream) opts.dratStream.write("0\n");
          return 20;
        }
        const res = this.analyze(confl);
        const lits = res.lits;
        if (lits.length === 0) {
          if (opts.dratStream) opts.dratStream.write("0\n");
          return 20;
        }
        let bt;
        if (lits.length === 1) bt = 0;
        else {
          let maxI = 1;
          for (let i = 2; i < lits.length; i++)
            if (this.level[lits[i] >> 1] > this.level[lits[maxI] >> 1]) maxI = i;
          const tmp = lits[maxI]; lits[maxI] = lits[1]; lits[1] = tmp;
          bt = this.level[lits[1] >> 1];
        }
        this.cancelUntil(bt);
        const id = this.newClause(lits, true);
        this.clLBD[id] = res.lbd;
        this.nLearnt++;
        this.learnedLits += lits.length;
        if (opts.dratStream) opts.dratStream.write(lits.map(toDim).join(" ") + " 0\n");
        if (lits.length === 1) {
          this.enqueue(lits[0], -1);
        } else {
          this.learnts.push(id);
          this.attach(id);
          this.enqueue(lits[0], id);
        }
        this.varInc /= this.varDecay;
        if (this.learnts.length > maxLearnts) {
          this.reduceDB();
          maxLearnts = Math.ceil(maxLearnts * 1.1);
        }
        if (conflictsSinceRestart >= curRestartLimit) {
          conflictsSinceRestart = 0;
          this.restartCount++;
          curRestartLimit = Math.ceil(curRestartLimit * 1.5);
          this.cancelUntil(0);
        }
      } else {
        let v = -1;
        while (this.heap.length > 0) {
          const top = this.heap[0];
          if (this.assigns[top] === 0) { v = top; break; }
          this.removeHeap(top);
        }
        if (v === -1) return 10;
        this.decisions++;
        this.trailLim.push(this.trail.length);
        this.enqueue((v << 1) | (this.phase[v] === 1 ? 0 : 1), -1);
      }
    }
  }
  model() {
    const m = new Int8Array(this.n);
    for (let v = 0; v < this.n; v++) m[v] = this.assigns[v] === 0 ? 1 : this.assigns[v];
    return m;
  }
}

// ---------- main ----------
const argv = process.argv.slice(2);
const cnfPath = argv[0];
const opts = {};
for (const a of argv.slice(1)) {
  const m = a.match(/^--([^=]+)=(.*)$/);
  if (m) opts[m[1]] = m[2];
  else opts[a.slice(2)] = true;
}
const { nVars, nClauses, clauses } = parseDimacs(cnfPath);
const toInt = d => d > 0 ? ((d - 1) << 1) : (((-d - 1) << 1) | 1);
const toDim = l => (l & 1) === 0 ? ((l >> 1) + 1) : -((l >> 1) + 1);
const S = new Solver(nVars);
for (const cl of clauses) {
  const id = S.newClause(cl.map(toInt), false);
  if (cl.length >= 2) { S.attach(id); S.originals.push(id); }
}
let dratStream = null;
if (typeof opts.drat === "string") {
  // Synchronous DRAT writer: the solve loop blocks the event loop, so a
  // fs.createWriteStream would never flush before exit (bug found 2026-12-08:
  // --drat silently produced no file). Buffer chunks and writeSync instead.
  const dratFd = fs.openSync(opts.drat, "w");
  let buf = "";
  dratStream = {
    write(s) { buf += s; if (buf.length >= (1 << 22)) { fs.writeSync(dratFd, buf); buf = ""; } },
    end() { if (buf) { fs.writeSync(dratFd, buf); buf = ""; } fs.closeSync(dratFd); }
  };
}
if (opts.phase === "true") for (let v = 0; v < nVars; v++) S.phase[v] = 1;
if (opts.phase === "false") for (let v = 0; v < nVars; v++) S.phase[v] = 0;
if (opts.cellphase === "true") { for (let v = 0; v < Math.min(81, nVars); v++) S.phase[v] = 1; }

const t0 = Date.now();
const rc = S.solve({ maxconf: opts.maxconf ? +opts.maxconf : Infinity, maxsec: opts.maxsec ? +opts.maxsec : Infinity, dratStream });
const wall = (Date.now() - t0) / 1000;
if (dratStream) dratStream.end();
const verdict = rc === 10 ? "SAT" : rc === 20 ? "UNSAT" : "INDET";
console.log("s " + verdict);
console.log("c stats conflicts=" + S.conflicts + " decisions=" + S.decisions + " props=" + S.propagations +
  " restarts=" + S.restartCount + " reductions=" + S.reductions + " learnt=" + S.nLearnt +
  " learntLits=" + S.learnedLits + " wall_s=" + wall.toFixed(1) + " cnf=" + cnfPath);
if (rc === 10) {
  const m = S.model();
  const lines = [];
  for (let v = 0; v < nVars; v++) lines.push((m[v] === 1 ? "" : "-") + (v + 1));
  console.log("v " + lines.join(" ") + " 0");
}
if (opts.out) {
  const rep = { cnf: cnfPath, verdict, rc, conflicts: S.conflicts, decisions: S.decisions,
    propagations: S.propagations, restarts: S.restartCount, reductions: S.reductions,
    learnt: S.nLearnt, learntLits: S.learnedLits, wall_s: wall, nVars, nClauses: clauses.length,
    solver: "minicdcl.js" };
  if (rc === 10) rep.model = Array.from(S.model());
  fs.writeFileSync(opts.out, JSON.stringify(rep, null, 1) + "\n");
}
process.exit(rc === 10 ? 10 : rc === 20 ? 20 : 0);
