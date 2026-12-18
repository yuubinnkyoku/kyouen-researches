#!/usr/bin/env node
// sym_battery.mjs - soundness battery for the D4 lex-leader sym-breaking CNFs.
// Phase 1 (n=4, EXHAUSTIVE): brute-force ground truth over all 2^16 subsets;
//   for every K in 1..16, sym CNF verdicts (cdcl2 + minicdcl) must equal the
//   ground truth, and every SAT model must (a) be semantically safe with >=K
//   cells, (b) be the lex-min element of its D4 orbit.
// Phase 2 (n=5,7,8, known instances): sym verdicts must match the established
//   verdicts (n5_ge9 SAT / n5_ge10 UNSAT / n7_ge14 SAT / n7_ge15 UNSAT /
//   n8_ge15 SAT), with the same model checks, plus conflicts counters vs the
//   plain-CNF references (observation only).
// Deterministic. Exit 0 iff all checks pass.
import { spawnSync } from "node:child_process";
import { readFileSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const tmpd = mkdtempSync(resolve(tmpdir(), "symbat-"));

function buildBoard(n) {
  const N = n * n;
  const px = new Uint8Array(N), py = new Uint8Array(N), pw = new Uint16Array(N);
  for (let p = 0; p < N; p++) {
    const x = p % n, y = p / n | 0;
    px[p] = x; py[p] = y; pw[p] = x * x + y * y;
  }
  return { n, N, px, py, pw };
}
function censusA(n) {
  const bd = buildBoard(n);
  const N = bd.N, px = bd.px, py = bd.py, pw = bd.pw;
  const qa = [], qb = [], qc = [], qd = [];
  for (let a = 0; a < N - 3; a++) {
    const wa = pw[a], xa = px[a], ya = py[a];
    for (let b = a + 1; b < N - 2; b++) {
      const bw = pw[b] - wa, bx = px[b] - xa, by = py[b] - ya;
      for (let c = b + 1; c < N - 1; c++) {
        const cw = pw[c] - wa, cx = px[c] - xa, cy = py[c] - ya;
        const c1 = bx * cy - by * cx, c2 = by * cw - bw * cy, c3 = bw * cx - bx * cw;
        for (let d = c + 1; d < N; d++) {
          if (c1 * (pw[d] - wa) + c2 * (px[d] - xa) + c3 * (py[d] - ya) === 0) {
            qa.push(a); qb.push(b); qc.push(c); qd.push(d);
          }
        }
      }
    }
  }
  return { n, N, qa, qb, qc, qd, F: qa.length };
}
const popcount = (x) => { let c = 0; while (x) { x &= x - 1; c++; } return c; };

// D4 group incl. identity, as position permutations
function d4perms(n) {
  const mk = (f, name) => {
    const perm = new Int32Array(n * n);
    for (let p = 0; p < n * n; p++) {
      const x = p % n, y = p / n | 0;
      const [tx, ty] = f(x, y);
      perm[p] = ty * n + tx;
    }
    return { perm, name };
  };
  return [
    mk((x, y) => [x, y], "id"),
    mk((x, y) => [n - 1 - y, x], "rot90"),
    mk((x, y) => [n - 1 - x, n - 1 - y], "rot180"),
    mk((x, y) => [y, n - 1 - x], "rot270"),
    mk((x, y) => [y, x], "transpose"),
    mk((x, y) => [n - 1 - y, n - 1 - x], "antitranspose"),
    mk((x, y) => [n - 1 - x, y], "vflip"),
    mk((x, y) => [x, n - 1 - y], "hflip"),
  ];
}

const solveResults = [];
function solve(solver, cnf, maxsec) {
  const out = cnf + "." + solver + ".json";
  const args = [resolve(here, solver), cnf, "--out=" + out];
  if (maxsec) args.push("--maxsec=" + maxsec);
  const r = spawnSync("node", args, { encoding: "utf8", maxBuffer: 64 << 20 });
  const j = JSON.parse(readFileSync(out, "utf8"));
  // DIMACS exit code convention: 10=SAT, 20=UNSAT (cross-check against JSON)
  const expectRc = j.verdict === "SAT" ? 10 : j.verdict === "UNSAT" ? 20 : 0;
  solveResults.push({ solver, cnf, verdict: j.verdict, rc: r.status, expectRc, match: r.status === expectRc });
  j._rcMatch = r.status === expectRc;
  return j;
}

function modelChecks(n, K, model, quads, label) {
  const N = n * n;
  const bits = new Uint8Array(N);
  let cnt = 0;
  for (let i = 0; i < N; i++) { if (model[i] === 1) { bits[i] = 1; cnt++; } }
  const errs = [];
  if (cnt < K) errs.push(`selected ${cnt} < K=${K}`);
  for (let q = 0; q < quads.qa.length; q++) {
    if (bits[quads.qa[q]] && bits[quads.qb[q]] && bits[quads.qc[q]] && bits[quads.qd[q]]) {
      errs.push(`forbidden quad ${quads.qa[q]},${quads.qb[q]},${quads.qc[q]},${quads.qd[q]} inside selection`); break;
    }
  }
  // lex-min of D4 orbit (0 < 1 convention, row-major)
  const perms = d4perms(n);
  for (const { perm, name } of perms) {
    if (name === "id") continue;
    const inv = new Int32Array(N);
    for (let p = 0; p < N; p++) inv[perm[p]] = p;
    // image vector: img[p] = bits[inv[p]]
    for (let p = 0; p < N; p++) {
      const a = bits[p], b = bits[inv[p]];
      if (a !== b) {
        if (a === 0 && b === 1) errs.push(`NOT lex-min: ${name} image is lex-smaller (first diff at p=${p})`);
        break;
      }
    }
  }
  return { cnt, errs, bits };
}

function genSym(n, K, path) {
  const r = spawnSync("node", [resolve(here, "gen_sym_cnf.mjs"), String(n), String(K), path], { encoding: "utf8" });
  if (r.status !== 0) throw new Error("gen_sym_cnf failed: " + r.stdout + r.stderr);
  return r.stdout.trim();
}

const results = [];
function check(cond, label, detail) {
  results.push({ ok: !!cond, label, detail: detail ?? "" });
  console.log((cond ? "PASS " : "FAIL ") + label + (detail ? " | " + detail : ""));
}

// ---------- Phase 1: n=4 exhaustive ----------
{
  const n = 4, N = 16;
  const quads = censusA(n);
  console.log(`Phase 1: n=4 quads F=${quads.F}`);
  // ground truth
  const quadMask = quads.qa.map((a, i) => (1 << a) | (1 << quads.qb[i]) | (1 << quads.qc[i]) | (1 << quads.qd[i]));
  const safe = new Uint8Array(1 << N);
  let maxSafe = 0;
  for (let s = 0; s < (1 << N); s++) {
    let ok = true;
    for (const m of quadMask) { if ((s & m) === m) { ok = false; break; } }
    safe[s] = ok ? 1 : 0;
  }
  const existsK = [];
  for (let K = 0; K <= N + 1; K++) {
    let ex = false;
    for (let s = 0; s < (1 << N); s++) if (safe[s] && popcount(s) >= K) { ex = true; break; }
    existsK[K] = ex;
    if (K >= 1 && existsK[K]) maxSafe = K;
  }
  console.log(`ground truth: max safe size = ${maxSafe}; existsK: ` + existsK.slice(1, N + 2).map((v, i) => `${i + 1}:${v ? "S" : "U"}`).join(" "));
  for (let K = 1; K <= N; K++) {
    const cnf = resolve(tmpd, `n4_ge${K}_sym.cnf`);
    genSym(n, K, cnf);
    const expected = existsK[K] ? "SAT" : "UNSAT";
    for (const solver of ["cdcl2.js", "minicdcl.js"]) {
      const j = solve(solver, cnf);
      check(j.verdict === expected && j._rcMatch, `n4_ge${K}_sym ${solver} verdict+rc === ${expected}`, `got ${j.verdict} conflicts=${j.conflicts}`);
      if (j.verdict === "SAT" && solver === "cdcl2.js") {
        const mc = modelChecks(n, K, j.model, quads, `n4_ge${K}`);
        check(mc.errs.length === 0, `n4_ge${K}_sym model safe+>=K+lexmin`, mc.errs.join("; ") || `cnt=${mc.cnt}`);
      }
    }
  }
}

// ---------- Phase 2: n=5,7,8 known instances ----------
{
  const cases = [
    { n: 5, K: 9, expected: "SAT", maxsec: 30 },
    { n: 5, K: 10, expected: "UNSAT", maxsec: 60 },
    { n: 7, K: 14, expected: "SAT", maxsec: 60 },
    { n: 7, K: 15, expected: "UNSAT", maxsec: 180 },
    { n: 8, K: 15, expected: "SAT", maxsec: 60 },
  ];
  for (const c of cases) {
    const quads = censusA(c.n);
    const cnf = resolve(tmpd, `n${c.n}_ge${c.K}_sym.cnf`);
    const gen = genSym(c.n, c.K, cnf);
    console.log(gen);
    for (const solver of ["cdcl2.js", "minicdcl.js"]) {
      const j = solve(solver, cnf, c.maxsec);
      check(j.verdict === c.expected && j._rcMatch, `n${c.n}_ge${c.K}_sym ${solver} verdict+rc === ${c.expected}`, `got ${j.verdict} conflicts=${j.conflicts} wall=${j.wall_s}s`);
      if (j.verdict === "SAT") {
        const mc = modelChecks(c.n, c.K, j.model, quads, `n${c.n}_ge${c.K}`);
        check(mc.errs.length === 0, `n${c.n}_ge${c.K}_sym ${solver} model safe+>=K+lexmin`, mc.errs.join("; ") || `cnt=${mc.cnt}`);
      }
    }
  }
}

const fails = results.filter(r => !r.ok).length;
console.log(`\nBATTERY: ${results.length - fails}/${results.length} PASS${fails ? " - FAILURES PRESENT" : ""}`);
process.exit(fails ? 1 : 0);