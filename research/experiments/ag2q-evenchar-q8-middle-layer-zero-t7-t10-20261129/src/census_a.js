// K1435 impl A (v2): full cap census of AG(2,8), exact counts at depths 3..9.
// Two-uint32 bitmasks, incremental blocked mask + covered-direction mask.
// Point id = y*8 + x, y,x in GF(8) = GF(2)[t]/(t^3+t+1) (modulus 0xB).
"use strict";
const N = 64, Q = 8, MAXD = 10, MIND = 3;

function gfMul(a, b) {
  let r = 0;
  while (b) {
    if (b & 1) r ^= a;
    b >>= 1;
    a <<= 1;
    if (a & 8) a ^= 0xb;
  }
  return r & 7;
}

const lines = [];
for (let m = 0; m < Q; m++)
  for (let b = 0; b < Q; b++) {
    const pts = [];
    for (let x = 0; x < Q; x++) pts.push((gfMul(m, x) ^ b) * Q + x);
    lines.push(pts);
  }
for (let c = 0; c < Q; c++) {
  const pts = [];
  for (let y = 0; y < Q; y++) pts.push(y * Q + c);
  lines.push(pts);
}
if (lines.length !== 72) throw new Error("line count " + lines.length);
for (const l of lines) if (new Set(l).size !== Q) throw new Error("bad line");

const pairDir = new Int8Array(N * N).fill(-1);
const pairLo = new Int32Array(N * N);
const pairHi = new Int32Array(N * N);
{
  const seen = new Int8Array(N * N);
  for (let d = 0; d < lines.length; d++) {
    const l = lines[d];
    const dir = d < 64 ? (d / 8) | 0 : 8;
    for (let i = 0; i < Q; i++)
      for (let j = 0; j < Q; j++) {
        if (i === j) continue;
        const p = l[i], s = l[j], k = p * N + s;
        if (seen[k]) throw new Error("pair on two lines");
        seen[k] = 1;
        pairDir[k] = dir;
        let lo = 0, hi = 0;
        for (let x = 0; x < Q; x++) {
          if (x === i || x === j) continue;
          const u = l[x];
          if (u < 32) lo |= 1 << u;
          else hi |= 1 << (u - 32);
        }
        pairLo[k] = lo;
        pairHi[k] = hi;
      }
  }
  for (let p = 0; p < N; p++)
    for (let s = 0; s < N; s++)
      if (p !== s && pairDir[p * N + s] < 0) throw new Error("unfilled pair " + p + "," + s);
}
const FULL_LO = -1, FULL_HI = -1; // signed 32-bit all-ones

const totals = new Float64Array(MAXD + 1);
// joint[t][u*2+comp]
const jointCnt = [];
for (let t = 0; t <= MAXD; t++) jointCnt.push(new Float64Array(20));

function popcount(x) {
  let c = 0;
  while (x) {
    x &= x - 1;
    c++;
  }
  return c;
}

const S = new Int32Array(MAXD + 1);
let nodes = 0;

function dfs(last, depth, bLo, bHi, cov) {
  nodes++;
  if (depth >= MIND) {
    let sLo = bLo, sHi = bHi;
    for (let i = 0; i < depth; i++) {
      const p = S[i];
      if (p < 32) sLo |= 1 << p;
      else sHi |= 1 << (p - 32);
    }
    const comp = sLo === FULL_LO && sHi === FULL_HI ? 1 : 0;
    const t = depth;
    totals[t]++;
    jointCnt[t][(9 - popcount(cov)) * 2 + comp]++;
    if (depth === MAXD) return;
  }
  for (let p = last + 1; p < N; p++) {
    const blocked = p < 32 ? (bLo >>> p) & 1 : (bHi >>> (p - 32)) & 1;
    if (blocked) continue;
    let nLo = bLo, nHi = bHi, nCov = cov;
    for (let i = 0; i < depth; i++) {
      const k = p * N + S[i];
      nLo |= pairLo[k];
      nHi |= pairHi[k];
      nCov |= 1 << pairDir[k];
    }
    S[depth] = p;
    dfs(p, depth + 1, nLo, nHi, nCov);
  }
}

dfs(-1, 0, 0, 0, 0);

const out = { q: 8, max_depth: MAXD, nodes, totals: {}, joint: {} };
for (let t = MIND; t <= MAXD; t++) {
  out.totals[t] = totals[t];
  const m = {};
  for (let u = 0; u <= 9; u++)
    for (let c = 0; c < 2; c++)
      if (jointCnt[t][u * 2 + c] > 0) m[u + "," + c] = jointCnt[t][u * 2 + c];
  out.joint[t] = m;
}
console.log(JSON.stringify(out));
