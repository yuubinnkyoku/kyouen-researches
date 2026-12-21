// K1436 probe (final): AG(2,16) sampled caps of size 13/14/15 (q-3..q-1):
// u spectrum, constructive hyperoval containment (extension to an 18-arc in PG(2,16)),
// and the correlation u(S) = |H ∩ l_inf| on the found witness.
// Deterministic xorshift PRNG, greedy-restart sampling, full witness recording.
// GF(16) = GF(2)[t]/(t^4+t+1) (mod 0x13). Point id = y*16+x affine; 256+m slope-m
// infinity; 256+16 vertical infinity. u = undetermined affine directions of 17
// (K1418/K1423 convention), recomputed over secant line directions.
"use strict";
const Q = 16, MOD = 0x13;
function gmul(a, b) {
  let r = 0;
  while (b) { if (b & 1) r ^= a; b >>= 1; a <<= 1; if (a & 16) a ^= MOD; }
  return r & 15;
}
const NINF = Q + 1, N = Q * Q + NINF;
const lines = [];
for (let m = 0; m < Q; m++)
  for (let b = 0; b < Q; b++) {
    const pts = [];
    for (let x = 0; x < Q; x++) pts.push((gmul(m, x) ^ b) * Q + x);
    pts.push(256 + m);
    lines.push(pts);
  }
for (let c = 0; c < Q; c++) {
  const pts = [];
  for (let y = 0; y < Q; y++) pts.push(y * Q + c);
  pts.push(256 + 16);
  lines.push(pts);
}
lines.push(Array.from({ length: NINF }, (_, i) => 256 + i));
if (lines.length !== Q * Q + Q + 1) throw new Error("line count");
for (const l of lines) if (new Set(l).size !== Q + 1) throw new Error("bad line");
const pairLine = new Int32Array(N * N).fill(-1);
lines.forEach((l, li) => { for (const p of l) for (const s of l) if (p !== s) pairLine[p * N + s] = li; });
for (let p = 0; p < N; p++) for (let s = p + 1; s < N; s++) if (pairLine[p * N + s] < 0) throw new Error("unfilled");

function isArc(S) {
  const seen = new Set();
  for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) {
    const li = pairLine[S[i] * N + S[j]];
    if (seen.has(li)) return false;
    seen.add(li);
  }
  return true;
}
function dirOfLine(li) { return li < Q * Q ? (li / Q) | 0 : li < Q * Q + Q ? 16 : -1; }
function uOf(S) {
  let cov = 0;
  for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) {
    const d = dirOfLine(pairLine[S[i] * N + S[j]]);
    if (d >= 0) cov |= 1 << d;
  }
  let u = 0;
  for (let d = 0; d < NINF; d++) if (!(cov & (1 << d))) u++;
  return u;
}
function greedyCap(seed, target) {
  let rs = seed | 0;
  const rnd = (n) => { rs ^= rs << 13; rs ^= rs >>> 17; rs ^= rs << 5; return (rs >>> 0) % n; };
  let blocked = 0n; const S = [];
  for (;;) {
    const inS = new Set(S), cands = [];
    for (let p = 0; p < Q * Q; p++) if (!inS.has(p) && !((blocked >> BigInt(p)) & 1n)) cands.push(p);
    if (cands.length === 0) return null;
    const p = cands[rnd(cands.length)];
    for (const q of S) {
      const li = pairLine[p * N + q];
      if (li < 0) throw new Error("debug pair " + p + "," + q + " S=" + JSON.stringify(S));
      for (const u2 of lines[li]) if (u2 < Q * Q && u2 !== p && u2 !== q) blocked |= 1n << BigInt(u2);
    }
    S.push(p);
    if (S.length === target) return S;
  }
}
function extendTo18(S, budget) {
  const inS = new Set(S);
  let blocked = 0n;
  for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) {
    const li = pairLine[S[i] * N + S[j]];
    for (const u2 of lines[li]) if (!inS.has(u2)) blocked |= 1n << BigInt(u2);
  }
  let nodes = 0;
  const cur = S.slice();
  function dfs(b2) {
    if (cur.length === 18) return true;
    if (++nodes > budget) throw new Error("budget");
    for (let p = 0; p < N; p++) {
      if ((b2 >> BigInt(p)) & 1n || cur.includes(p)) continue;
      let nb = b2;
      for (const q of cur) {
        const li = pairLine[p * N + q];
        for (const u2 of lines[li]) if (u2 !== p && u2 !== q) nb |= 1n << BigInt(u2);
      }
      cur.push(p);
      if (dfs(nb)) return true;
      cur.pop();
    }
    return false;
  }
  try { const ok = dfs(blocked); return { ok, nodes, witness: ok ? cur.slice() : null }; }
  catch (e) { return { ok: null, nodes, witness: null }; }
}
// bonus exhaustive check: for the regular hyperoval (parabola+nucleus), every 14-subset
// of its 16-point affine part blocks all outside affine points (no addable outside point).
const conic = [];
for (let x = 0; x < Q; x++) conic.push(gmul(x, x) * Q + x);
conic.push(256 + 16);
if (!isArc(conic)) throw new Error("conic");
let nucleus = -1;
for (let n = 0; n < N; n++) {
  if (conic.includes(n)) continue;
  if (isArc(conic.concat([n]))) { if (nucleus >= 0) throw new Error("two nuclei"); nucleus = n; }
}
if (nucleus < 0) throw new Error("no nucleus");
const H = conic.concat([nucleus]);
if (!isArc(H) || H.length !== 18) throw new Error("hyperoval");
const Haff = H.filter(p => p < Q * Q);
const Hm = bigM(Haff);
function bigM(pts) { let m = 0n; for (const p of pts) m |= 1n << BigInt(p); return m; }
let noAddBases = 0, totalBases = 0;
for (let i = 0; i < Haff.length; i++)
  for (let j = i + 1; j < Haff.length; j++) {
    const base = Haff.filter((_, k) => k !== i && k !== j);
    totalBases++;
    let addable = 0;
    for (let p = 0; p < Q * Q; p++) {
      if ((Hm >> BigInt(p)) & 1n) continue;
      if (isArc(base.concat([p]))) { addable++; break; }
    }
    if (addable === 0) noAddBases++;
  }
// main sampling
const SAMPLES = parseInt(process.env.K1436_SAMPLES || "200");
const BUDGET = 3e6;
const records = [];
const summary = {};
for (const target of [13, 14, 15]) {
  let seed = 1, found = 0, stalls = 0, ext = 0, notExt = 0, bud = 0;
  const uHist = {}, winfEqU = { eq: 0, ne: 0 };
  while (found < SAMPLES && seed < 10_000_000) {
    const S = greedyCap(seed, target);
    if (S === null) { stalls++; seed++; continue; }
    if (!isArc(S)) throw new Error("not arc at seed " + seed);
    const u = uOf(S);
    const r = extendTo18(S, BUDGET);
    if (r.ok === true) {
      if (!isArc(r.witness) || r.witness.length !== 18 || !S.every(p => r.witness.includes(p))) throw new Error("bad witness");
      const winf = r.witness.filter(p => p >= Q * Q).length;
      if (winf === u) winfEqU.eq++; else winfEqU.ne++;
      ext++;
      records.push({ target, seed, S, u, witness: r.witness, witness_inf: winf, nodes: r.nodes });
    } else if (r.ok === false) { notExt++; records.push({ target, seed, S, u, witness: null, witness_inf: null, nodes: r.nodes }); }
    else { bud++; records.push({ target, seed, S, u, witness: null, witness_inf: null, nodes: r.nodes, budget_hit: true }); }
    uHist[u] = (uHist[u] || 0) + 1;
    found++;
    seed++;
  }
  summary[target] = { samples: found, restart_stalls: stalls, uHist, extendable18: ext, not_extendable: notExt, budget_hit: bud, witness_inf_eq_u: winfEqU };
}
const out = {
  q: 16, gf: "GF(2)[t]/(t^4+t+1)", samples_per_target: SAMPLES, budget: BUDGET,
  nucleus: nucleus, hyperoval_affine_part_size: Haff.length,
  bonus_exhaustive_14subsets: { bases: totalBases, no_outside_addable: noAddBases },
  summary, records
};
console.log(JSON.stringify(out, null, 1));
