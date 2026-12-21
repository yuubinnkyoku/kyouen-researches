#!/usr/bin/env node
// gen_cnf_general.mjs - parameterized (n,K) at-least-K sequential-counter CNF
// generator for the n x n kyouen board, using the SAME censusA and the SAME
// encoding/clause order as the pinned gen_n9_cnf.mjs (byte-identical for
// n=9, K=18 and K=19 - verified). Written 2026-12-08 for the n9-ge19 lane
// controls (n=5,7,8) and the n9 main run.
//
// Usage: node gen_cnf_general.mjs <n> <K> <outfile>
import { writeFileSync } from "node:fs";
import { resolve } from "node:path";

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
  const qa = [], qb = [], qc = [], qd = [], kind = [];
  for (let a = 0; a < N - 3; a++) {
    const wa = pw[a], xa = px[a], ya = py[a];
    for (let b = a + 1; b < N - 2; b++) {
      const bw = pw[b] - wa, bx = px[b] - xa, by = py[b] - ya;
      for (let c = b + 1; c < N - 1; c++) {
        const cw = pw[c] - wa, cx = px[c] - xa, cy = py[c] - ya;
        const c1 = bx * cy - by * cx, c2 = by * cw - bw * cy, c3 = bw * cx - bx * cw;
        const cross = bx * cy - by * cx;
        for (let d = c + 1; d < N; d++) {
          if (c1 * (pw[d] - wa) + c2 * (px[d] - xa) + c3 * (py[d] - ya) === 0) {
            qa.push(a); qb.push(b); qc.push(c); qd.push(d);
            kind.push(cross === 0 ? 1 : 2);
          }
        }
      }
    }
  }
  let lines = 0, circles = 0;
  for (const k of kind) { if (k === 1) lines++; else circles++; }
  return { n, N, qa, qb, qc, qd, F: qa.length, collinearQuads: lines, cocircularQuads: circles };
}

function fnv1a64(s) {
  let h = 0xcbf29ce484222325n;
  for (let i = 0; i < s.length; i++) {
    h ^= BigInt(s.charCodeAt(i));
    h = BigInt.asUintN(64, h * 0x100000001b3n);
  }
  return h.toString(16).padStart(16, "0");
}

function genCNF(A, K) {
  const N = A.N;
  const cum = [0];
  for (let i = 1; i <= N; i++) cum[i] = cum[i - 1] + Math.min(i, K);
  const nVars = N + cum[N];
  const auxId = (i, j) => N + cum[i - 1] + j;
  const clauses = [];
  for (let i = 1; i <= N; i++) {
    for (let j = 1; j <= Math.min(i, K); j++) {
      const Aa = auxId(i, j);
      const B = j <= i - 1 ? auxId(i - 1, j) : 0;
      const C = j >= 2 ? auxId(i - 1, j - 1) : 0;
      const c1 = [-Aa];
      if (B) c1.push(B);
      c1.push(i);
      clauses.push(c1);
      if (j >= 2) {
        const c2 = [-Aa];
        if (B) c2.push(B);
        c2.push(C);
        clauses.push(c2);
      }
      if (B) clauses.push([-B, Aa]);
      if (j >= 2) clauses.push([-i, -C, Aa]);
      else clauses.push([-i, Aa]);
    }
  }
  for (let i = 0; i < A.qa.length; i++)
    clauses.push([-(A.qa[i] + 1), -(A.qb[i] + 1), -(A.qc[i] + 1), -(A.qd[i] + 1)]);
  const unit = auxId(N, K);
  clauses.push([unit]);
  const nClauses = clauses.length;
  let text = "p cnf " + nVars + " " + nClauses + "\n";
  for (const cl of clauses) text += cl.join(" ") + " 0\n";
  return { text, nVars, nClauses, bytes: text.length, fnv1a64: fnv1a64(text), F: A.F };
}

const [n, K, out] = [+(process.argv[2]), +(process.argv[3]), resolve(process.argv[4])];
const A = censusA(n);
const g = genCNF(A, K);
writeFileSync(out, g.text);
console.log(`n${n}_ge${K}: ${g.nVars} vars, ${g.nClauses} clauses, F=${g.F}, bytes=${g.bytes}, FNV-1a-64 ${g.fnv1a64}`);
