#!/usr/bin/env node
// cdcl2.js - a from-scratch CDCL SAT solver written 2026-12-18 for the n9-ge19
// lane (third implementation, independent of minicdcl.js and fastsat.js).
// No external dependencies.
//
// Differences from minicdcl.js (independent implementation choices):
//   - clause arena in a single growable Int32Array (ref = word offset),
//     header = [size, glue]; literals follow; deleted-flag in a side array
//   - blocked-literal caching in propagation (skip clause scan when the other
//     watched literal is already true)
//   - Luby restarts (base 512) instead of geometric x1.5
//   - recursive (Minisat-style) learnt-clause minimization with failure
//     rollback, instead of one-pass antecedent-keyed minimization
//   - LBD computed with a stamp array (no per-conflict Set allocation)
//   - optional seeded diversification (--seed): 2% random decisions +
//     random initial phases, for multi-shot portfolios (default seed 0 =
//     fully deterministic)
//
// Usage: node cdcl2.js <cnf> [--drat=FILE] [--seed=N] [--maxconf=N] [--maxsec=S]
//                       [--phase=true|false] [--cellphase=true] [--out=JSONFILE]
// Prints "s UNSAT"/"s SAT"/"s INDET" plus stats; SAT prints "v ..." model.
// Exit code 10 SAT / 20 UNSAT / 0 INDET (budget cut).

const fs = require("node:fs");

function parseDimacs(path) {
  const text = fs.readFileSync(path, "utf8");
  const lines = text.split("\n");
  let nVars = 0;
  const clauses = [];
  for (const line of lines) {
    if (line.length === 0) continue;
    const c0 = line[0];
    if (c0 === "c" || c0 === "p" || c0 === "%" || c0 === "0") continue;
    const lits = line.trim().split(/\s+/).map(Number).filter(x => x !== 0);
    if (lits.length === 0) continue;
    for (const x of lits) { const v = Math.abs(x); if (v > nVars) nVars = v; }
    clauses.push(lits);
  }
  return { nVars, clauses };
}

// lit encoding: var v in [0,n); lit = v*2 (positive), v*2+1 (negative); neg = lit^1.
class Solver {
  constructor(nVars) {
    this.n = nVars;
    this.nl = 2 * nVars;
    this.val = new Int8Array(this.nl);        // per-LIT: 0 unassigned, 1 true, -1 false
    this.level = new Int32Array(nVars);
    this.reason = new Int32Array(nVars).fill(-1);
    this.activity = new Float64Array(nVars);
    this.phase = new Uint8Array(nVars);       // 1 -> decide positive
    this.seen = new Uint8Array(nVars);
    this.lbdStamp = new Int32Array(nVars + 1);
    this.lbdCur = 0;
    this.trail = new Int32Array(1 << 20);
    this.trailSize = 0;
    this.trailLim = [];
    this.watches = new Array(this.nl);
    for (let i = 0; i < this.nl; i++) this.watches[i] = [];
    // clause arena
    this.cap = 1 << 16;
    this.mem = new Int32Array(this.cap);
    this.top = 0;                              // next free word
    this.deleted = new Uint8Array(1 << 15);    // deleted flag per ref
    this.delCap = 1 << 15;
    this.learnts = [];
    this.nOriginal = 0;
    this.varInc = 1;
    this.varDecay = 0.95;
    this.heap = [];
    this.heapPos = new Int32Array(nVars).fill(-1);
    this.conflicts = 0; this.decisions = 0; this.props = 0;
    this.restarts = 0; this.reductions = 0; this.nLearnt = 0; this.learntLits = 0;
    this.randomDec = 0;
    this.rngState = 0;
    this.drat = null;
    this.clearList = [];   // vars marked seen (for cleanup)
  }
  rng() { // mulberry32
    this.rngState |= 0; this.rngState = this.rngState + 0x6D2B79F5 | 0;
    let t = Math.imul(this.rngState ^ this.rngState >>> 15, 1 | this.rngState);
    t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
    return ((t ^ t >>> 14) >>> 0) / 4294967296;
  }
  // ---------- clause arena ----------
  ensureMem(need) {
    if (this.top + need <= this.cap) return;
    while (this.top + need > this.cap) this.cap *= 2;
    const nm = new Int32Array(this.cap);
    nm.set(this.mem);
    this.mem = nm;
  }
  ensureDel(ref) {
    if (ref < this.delCap) return;
    while (ref >= this.delCap) this.delCap *= 2;
    const nd = new Uint8Array(this.delCap);
    nd.set(this.deleted);
    this.deleted = nd;
  }
  // create clause from lit array (lits length >= 1). Returns ref. Watches NOT attached.
  newClause(lits) {
    const need = 2 + lits.length;
    this.ensureMem(need);
    const ref = this.top;
    this.mem[ref] = lits.length;
    this.mem[ref + 1] = 0; // glue placeholder
    for (let i = 0; i < lits.length; i++) this.mem[ref + 2 + i] = lits[i];
    this.top = ref + need;
    this.ensureDel(ref);
    return ref;
  }
  size(ref) { return this.mem[ref]; }
  litAt(ref, i) { return this.mem[ref + 2 + i]; }
  setLitAt(ref, i, l) { this.mem[ref + 2 + i] = l; }
  glue(ref) { return this.mem[ref + 1]; }
  attach(ref) {
    this.watches[this.litAt(ref, 0)].push(ref);
    this.watches[this.litAt(ref, 1)].push(ref);
  }
  // ---------- heap ----------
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
  heapInsert(v) {
    if (this.heapPos[v] !== -1) return;
    this.heap.push(v);
    this.heapPos[v] = this.heap.length - 1;
    this.hup(this.heap.length - 1);
  }
  heapRemove(v) {
    const i = this.heapPos[v];
    if (i === -1) return;
    const last = this.heap.length - 1;
    this.heap[i] = this.heap[last];
    this.heapPos[this.heap[i]] = i;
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
  value(lit) { return this.val[lit]; }
  varOf(lit) { return lit >> 1; }
  enqueue(lit, reasonRef) {
    const v = lit >> 1;
    this.val[lit] = 1;
    this.val[lit ^ 1] = -1;
    this.level[v] = this.trailLim.length;
    this.reason[v] = reasonRef;
    this.trail[this.trailSize++] = lit;
  }
  cancelUntil(lvl) {
    if (this.trailLim.length <= lvl) return;
    const lim = this.trailLim[lvl];
    for (let i = this.trailSize - 1; i >= lim; i--) {
      const lit = this.trail[i];
      const v = lit >> 1;
      this.phase[v] = (lit & 1) === 0 ? 1 : 0;
      this.val[lit] = 0; this.val[lit ^ 1] = 0;
      this.reason[v] = -1;
      this.heapInsert(v);
    }
    this.trailSize = lim;
    this.trailLim.length = lvl;
    this.qhead = lim;
  }
  // ---------- propagation ----------
  propagate() {
    let confl = -1;
    while (this.qhead < this.trailSize) {
      const p = this.trail[this.qhead++];
      this.props++;
      const falseLit = p ^ 1;
      const ws = this.watches[falseLit];
      let i = 0, j = 0;
      const n = ws.length;
      while (i < n) {
        const ref = ws[i++];
        if (this.deleted[ref]) continue;
        let b = ref + 2;
        if (this.mem[b] === falseLit) {
          this.mem[b] = this.mem[b + 1];
          this.mem[b + 1] = falseLit;
        }
        const blocker = this.mem[b];      // other watched literal (not falseLit)
        if (this.val[blocker] === 1) { ws[j++] = ref; continue; }
        const sz = this.mem[ref];
        let found = -1;
        for (let k = 2; k < sz; k++) {
          if (this.val[this.mem[b + k]] !== -1) { found = k; break; }
        }
        if (found !== -1) {
          const tmp = this.mem[b + 1];
          this.mem[b + 1] = this.mem[b + found];
          this.mem[b + found] = tmp;
          this.watches[this.mem[b + 1]].push(ref);
          continue;
        }
        ws[j++] = ref;
        if (this.val[blocker] === -1) {
          for (; i < n;) ws[j++] = ws[i++];
          confl = ref;
          break;
        } else {
          this.enqueue(blocker, ref);
        }
      }
      ws.length = j;
      if (confl !== -1) break;
    }
    return confl;
  }
  // ---------- 1UIP analysis + recursive minimization ----------
  markSeen(v) {
    if (!this.seen[v]) { this.seen[v] = 1; this.clearList.push(v); }
  }
  litRedundant(p) {
    // Minisat-style recursive check with failure rollback.
    const stack = [p];
    const top = this.clearList.length;
    while (stack.length > 0) {
      const q = stack.pop();
      const vq = q >> 1;
      const r = this.reason[vq];
      if (r === -1) {
        for (let k = this.clearList.length - 1; k >= top; k--) this.seen[this.clearList[k]] = 0;
        this.clearList.length = top;
        return false;
      }
      const sz = this.mem[r];
      for (let i = 0; i < sz; i++) {
        const q2 = this.mem[r + 2 + i];
        const v2 = q2 >> 1;
        if (v2 === vq) continue;
        if (this.level[v2] === 0) continue;
        if (this.seen[v2]) continue;
        this.seen[v2] = 1;
        this.clearList.push(v2);
        stack.push(q2);
      }
    }
    return true;
  }
  analyze(conflRef) {
    const out = [];
    let pathC = 0;
    let idx = this.trailSize - 1;
    const curLvl = this.trailLim.length;
    // conflict clause literals
    {
      const sz = this.mem[conflRef];
      for (let i = 0; i < sz; i++) {
        const q = this.mem[conflRef + 2 + i];
        const v = q >> 1;
        if (this.seen[v] || this.level[v] === 0) continue;
        this.markSeen(v);
        this.bump(v);
        if (this.level[v] >= curLvl) pathC++;
        else out.push(q);
      }
    }
    let u = -1;
    while (pathC > 1) {
      let v;
      for (;;) { v = this.trail[idx--] >> 1; if (this.seen[v]) break; }
      this.seen[v] = 0; // temporarily unmark the resolved-away literal
      // remove v from clearList lazily (markSeen skips seen==1; we re-mark below)
      pathC--;
      const r = this.reason[v];
      const sz = this.mem[r];
      for (let i = 0; i < sz; i++) {
        const q = this.mem[r + 2 + i];
        const w = q >> 1;
        if (w === v) continue;
        if (this.seen[w] || this.level[w] === 0) continue;
        this.markSeen(w);
        this.bump(w);
        if (this.level[w] >= curLvl) pathC++;
        else out.push(q);
      }
    }
    // UIP = remaining current-level seen literal
    for (;;) { u = this.trail[idx--] >> 1; if (this.seen[u]) break; }
    const p = this.trail[idx + 1];
    // seen[u] remains 1 (asserting literal's var is NOT re-marked for minimization)
    const asserting = p ^ 1;
    // learnt clause = out + [asserting]; minimization over non-asserting lits
    // out's vars are all still seen except those popped during resolution:
    // popped vars had seen set to 0; they may still sit in clearList. markSeen
    // would skip them since seen==0 now; that's fine for cleanup (idempotent).
    const kept = [asserting];
    for (let i = out.length - 1; i >= 0; i--) {
      const q = out[i];
      const v = q >> 1;
      if (!this.seen[v]) continue; // was resolved away as a UIP earlier: cannot drop
      if (this.litRedundant(q)) {
        // drop q
      } else {
        kept.push(q);
      }
    }
    // LBD via stamp
    this.lbdCur++;
    const stamp = this.lbdStamp, cur = this.lbdCur;
    let lbd = 0;
    for (let i = 0; i < kept.length; i++) {
      const lv = this.level[kept[i] >> 1];
      if (stamp[lv] !== cur) { stamp[lv] = cur; lbd++; }
    }
    // cleanup
    for (const v of this.clearList) this.seen[v] = 0;
    this.clearList.length = 0;
    return { lits: kept, lbd };
  }
  // ---------- DB reduction ----------
  reduceDB() {
    const keep = [], cand = [];
    for (const ref of this.learnts) {
      if (this.deleted[ref]) continue;
      const g = this.mem[ref + 1];
      if (g <= 2) { keep.push(ref); continue; }
      if (this.reason[this.litAt(ref, 0) >> 1] === ref) { keep.push(ref); continue; }
      cand.push(ref);
    }
    cand.sort((a, b) => (this.mem[a + 1] - this.mem[b + 1]) || (this.mem[a] - this.mem[b]));
    const half = cand.length >> 1;
    for (let i = 0; i < half; i++) this.deleted[cand[i]] = 1;
    this.learnts = [];
    for (const ref of keep) this.learnts.push(ref);
    for (let i = half; i < cand.length; i++) this.learnts.push(cand[i]);
    this.reductions++;
  }
  // ---------- checkpoint ----------
  saveState(path) {
    // v2: streaming write (v1 built one giant string; OOM at ~177k restored
    // clauses observed 2026-12-18 under a ~512MB V8 heap cap)
    const fd = fs.openSync(path + ".tmp", "w");
    let buf = "";
    const flushIfBig = () => {
      if (buf.length >= (1 << 20)) { fs.writeSync(fd, buf); buf = ""; }
    };
    const hdr = {
      fmt: "cdcl2-ckpt-v1", n: this.n, varInc: this.varInc,
      conflicts: this.conflicts, decisions: this.decisions, props: this.props,
      restarts: this.restarts, reductions: this.reductions, nLearnt: this.nLearnt,
      learntLits: this.learntLits, rngState: this.rngState, randomDec: this.randomDec,
      maxLearnts: this.maxLearntsCur || 0, restartIdx: this.restartIdxCur || 0
    };
    buf += JSON.stringify(hdr) + "\n";
    buf += this.activity.join(",") + "\n";
    flushIfBig();
    let ph = "";
    for (let v = 0; v < this.n; v++) ph += this.phase[v] ? "1" : "0";
    buf += ph + "\n";
    flushIfBig();
    for (const ref of this.learnts) {
      if (this.deleted[ref]) continue;
      const sz = this.mem[ref];
      let line = this.mem[ref + 1] + ":";
      for (let i = 0; i < sz; i++) line += (i ? " " : "") + toDim(this.mem[ref + 2 + i]);
      buf += line + "\n";
      flushIfBig();
    }
    if (buf) { fs.writeSync(fd, buf); buf = ""; }
    fs.closeSync(fd);
    fs.renameSync(path + ".tmp", path);
  }
  loadState(path) {
    const text = fs.readFileSync(path, "utf8");
    // v2: cursor scan, no whole-file split array
    let pos = 0;
    const nl = () => { const i = text.indexOf("\n", pos); const s = text.slice(pos, i === -1 ? text.length : i); pos = i === -1 ? text.length : i + 1; return s; };
    const hdr = JSON.parse(nl());
    const act = nl().split(",").map(Number);
    for (let v = 0; v < this.n && v < act.length; v++) this.activity[v] = act[v];
    const ph = nl();
    for (let v = 0; v < this.n && v < ph.length; v++) this.phase[v] = ph[v] === "1" ? 1 : 0;
    const units = [];
    let nClauses = 0;
    while (pos < text.length) {
      const line = nl();
      if (line.length === 0) continue;
      const ci = line.indexOf(":");
      const glue = +line.slice(0, ci);
      const lits = line.slice(ci + 1).trim().split(/\s+/).map(Number).map(toInt);
      nClauses++;
      if (lits.length === 1) { units.push(lits[0]); continue; }
      const ref = this.newClause(lits);
      this.mem[ref + 1] = glue;
      this.learnts.push(ref);
      this.attach(ref);
    }
    this.restoredUnits = units;
    this.varInc = hdr.varInc;
    this.conflicts = hdr.conflicts; this.decisions = hdr.decisions; this.props = hdr.props;
    this.restarts = hdr.restarts; this.reductions = hdr.reductions;
    this.nLearnt = hdr.nLearnt; this.learntLits = hdr.learntLits;
    this.rngState = hdr.rngState || 0; this.randomDec = hdr.randomDec || 0;
    this.maxLearntsCur = hdr.maxLearnts || 0;
    this.restartIdxCur = hdr.restartIdx || 0;
    this.resumedFrom = { conflicts: hdr.conflicts, clauses: nClauses, units: units.length };
    return hdr;
  }
  // ---------- solve ----------
  solve(opts) {
    const maxConf = opts.maxconf || Infinity;
    const maxSec = opts.maxsec || Infinity;
    const t0 = Date.now();
    let maxLearnts = this.maxLearntsCur || Math.max(4000, Math.floor(this.nOriginal / 8));
    let conflictsSinceRestart = 0;
    let restartIdx = this.restartIdxCur || 0;
    let restartLimit = luby(restartIdx + 1) * 512;
    let lastSaveConf = this.conflicts;
    const saveEverySec = opts.saveeverysec || 150;
    const saveEveryConf = 50000;
    for (let v = 0; v < this.n; v++) this.heapInsert(v);
    this.qhead = 0;
    // top-level units (original + restored)
    const unitList = this.units.concat(this.restoredUnits || []);
    for (const u of unitList) {
      const vv = this.value(u);
      if (vv === 0) this.enqueue(u, -1);
      else if (vv === -1) {
        if (this.drat) this.drat.write("0\n");
        return 20;
      }
    }
    if (this.propagate() !== -1) {
      if (this.drat) this.drat.write("0\n");
      return 20;
    }
    while (true) {
      if (this.conflicts >= maxConf || (Date.now() - t0) / 1000 > maxSec) {
        if (opts.save) this.saveState(opts.save);
        return 0;
      }
      const confl = this.propagate();
      if (confl !== -1) {
        this.conflicts++;
        conflictsSinceRestart++;
        if (this.trailLim.length === 0) {
          if (this.drat) this.drat.write("0\n");
          return 20;
        }
        const res = this.analyze(confl);
        const lits = res.lits;
        if (lits.length === 0) {
          if (this.drat) this.drat.write("0\n");
          return 20;
        }
        let bt = 0;
        if (lits.length > 1) {
          let maxI = 1;
          for (let i = 2; i < lits.length; i++)
            if (this.level[lits[i] >> 1] > this.level[lits[maxI] >> 1]) maxI = i;
          const tmp = lits[maxI]; lits[maxI] = lits[1]; lits[1] = tmp;
          bt = this.level[lits[1] >> 1];
        }
        this.cancelUntil(bt);
        const ref = this.newClause(lits);
        this.mem[ref + 1] = res.lbd;
        this.nLearnt++;
        this.learntLits += lits.length;
        if (this.drat) this.drat.write(lits.map(toDim).join(" ") + " 0\n");
        if (lits.length === 1) {
          this.enqueue(lits[0], -1);
        } else {
          this.learnts.push(ref);
          this.attach(ref);
          this.enqueue(lits[0], ref);
        }
        this.varInc /= this.varDecay;
        if (this.learnts.length > maxLearnts) {
          this.reduceDB();
          maxLearnts = Math.min(40000, Math.ceil(maxLearnts * 1.05));
        }
        this.maxLearntsCur = maxLearnts;
        this.restartIdxCur = restartIdx;
        if (opts.save && (this.conflicts - lastSaveConf >= saveEveryConf) &&
            ((Date.now() - t0) / 1000 >= saveEverySec)) {
          this.saveState(opts.save);
          lastSaveConf = this.conflicts;
        }
        if (conflictsSinceRestart >= restartLimit) {
          conflictsSinceRestart = 0;
          this.restarts++;
          restartIdx++;
          restartLimit = luby(restartIdx + 1) * 512;
          this.cancelUntil(0);
        }
      } else {
        let v = -1;
        if (this.randomDec > 0 && this.rng() < this.randomDec) {
          // random decision for diversification
          const tries = 32;
          for (let t = 0; t < tries; t++) {
            const w = (this.rng() * this.n) | 0;
            if (this.val[w << 1] === 0) { v = w; break; }
          }
          if (v !== -1) {
            this.heapRemove(v);
            const lit = (v << 1) | (this.rng() < 0.5 ? 0 : 1);
            this.decisions++;
            this.trailLim.push(this.trailSize);
            this.enqueue(lit, -1);
            continue;
          }
        }
        while (this.heap.length > 0) {
          const top = this.heap[0];
          if (this.val[top << 1] === 0) { v = top; break; }
          this.heapRemove(top);
        }
        if (v === -1) return 10;
        this.decisions++;
        this.trailLim.push(this.trailSize);
        this.enqueue((v << 1) | (this.phase[v] === 1 ? 0 : 1), -1);
      }
    }
  }
  model() {
    const m = new Int8Array(this.n);
    for (let v = 0; v < this.n; v++) m[v] = this.val[v << 1] === 1 ? 1 : (this.val[(v << 1) | 1] === 1 ? -1 : 1);
    return m;
  }
}

function luby(i) {
  let k;
  for (k = 1; k < 32; k++) if (i === (1 << k) - 1) return 1 << (k - 1);
  for (k = 1;; k++) if ((1 << (k - 1)) <= i && i < (1 << k) - 1) break;
  return luby(i - (1 << (k - 1)) + 1);
}

const toInt = d => d > 0 ? ((d - 1) << 1) : (((-d - 1) << 1) | 1);
const toDim = l => (l & 1) === 0 ? ((l >> 1) + 1) : -((l >> 1) + 1);

// ---------- main ----------
const argv = process.argv.slice(2);
const cnfPath = argv[0];
const opts = {};
for (const a of argv.slice(1)) {
  const m = a.match(/^--([^=]+)=(.*)$/);
  if (m) opts[m[1]] = m[2];
  else opts[a.slice(2)] = true;
}
const { nVars, clauses } = parseDimacs(cnfPath);
const S = new Solver(nVars);
S.units = [];
S.restoredUnits = [];
for (const cl of clauses) {
  if (cl.length === 0) { console.log("s UNSAT"); console.log("c stats conflicts=0 cnf=" + cnfPath); process.exit(20); }
  const lits = cl.map(toInt);
  // dedupe + tautology removal
  const ls = [];
  let taut = false;
  const seen = new Set();
  for (const l of lits) {
    if (seen.has(l ^ 1)) { taut = true; break; }
    if (seen.has(l)) continue;
    seen.add(l); ls.push(l);
  }
  if (taut) continue;
  if (ls.length === 0) { console.log("s UNSAT"); console.log("c stats conflicts=0 cnf=" + cnfPath); process.exit(20); }
  if (ls.length === 1) { S.units.push(ls); continue; }
  const ref = S.newClause(ls);
  S.attach(ref);
  S.nOriginal++;
}
let dratW = null;
if (typeof opts.drat === "string") {
  const fd = fs.openSync(opts.drat, "w");
  let buf = "";
  dratW = {
    write(s) { buf += s; if (buf.length >= (1 << 22)) { fs.writeSync(fd, buf); buf = ""; } },
    end() { if (buf) { fs.writeSync(fd, buf); buf = ""; } fs.closeSync(fd); }
  };
}
S.drat = dratW;
if (opts.phase === "true") for (let v = 0; v < nVars; v++) S.phase[v] = 1;
if (opts.phase === "false") for (let v = 0; v < nVars; v++) S.phase[v] = 0;
if (opts.cellphase === "true") for (let v = 0; v < Math.min(81, nVars); v++) S.phase[v] = 1;
if (opts.seed) {
  S.rngState = +opts.seed;
  S.randomDec = 0.02;
  for (let v = 0; v < nVars; v++) S.phase[v] = S.rng() < 0.5 ? 1 : 0;
}
if (opts.load) {
  const hdr = S.loadState(opts.load);
  // restored phases/activities overwrite seed-random init (resume semantics)
  console.log("c resume from " + opts.load + ": prior conflicts=" + hdr.conflicts + " restoredClauses=" + S.resumedFrom.clauses + " restoredUnits=" + S.resumedFrom.units);
}
const t0 = Date.now();
const rc = S.solve({ maxconf: opts.maxconf ? +opts.maxconf : Infinity, maxsec: opts.maxsec ? +opts.maxsec : Infinity,
  save: typeof opts.save === "string" ? opts.save : null,
  saveeverysec: opts.saveeverysec ? +opts.saveeverysec : 150 });
const wall = (Date.now() - t0) / 1000;
if (dratW) dratW.end();
const verdict = rc === 10 ? "SAT" : rc === 20 ? "UNSAT" : "INDET";
console.log("s " + verdict);
console.log("c stats conflicts=" + S.conflicts + " decisions=" + S.decisions + " props=" + S.props +
  " restarts=" + S.restarts + " reductions=" + S.reductions + " learnt=" + S.nLearnt +
  " learntLits=" + S.learntLits + " wall_s=" + wall.toFixed(1) + " cnf=" + cnfPath);
if (rc === 10) {
  const m = S.model();
  const lines = [];
  for (let v = 0; v < nVars; v++) lines.push((m[v] === 1 ? "" : "-") + (v + 1));
  console.log("v " + lines.join(" ") + " 0");
}
if (opts.out) {
  const rep = { cnf: cnfPath, verdict, rc, conflicts: S.conflicts, decisions: S.decisions,
    propagations: S.props, restarts: S.restarts, reductions: S.reductions,
    learnt: S.nLearnt, learntLits: S.learntLits, wall_s: wall, nVars, nClauses: clauses.length,
    solver: "cdcl2.js", seed: +(opts.seed || 0) };
  if (rc === 10) rep.model = Array.from(S.model());
  fs.writeFileSync(opts.out, JSON.stringify(rep, null, 1) + "\n");
}
process.exit(rc === 10 ? 10 : rc === 20 ? 20 : 0);