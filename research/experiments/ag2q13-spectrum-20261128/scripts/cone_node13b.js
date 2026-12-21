// Independent memory-lean JS (Uint32 typed-array, open addressing) full cone
// DP for AG(2,q) s=2, q prime in {5,7,11,13} (GF(9) tables not included).
// Same output shape as cone192 (impl "node2").
// Amendment context (ag2q13-spectrum-20261128): the declared node BigInt
// implementation needs >1GB heap for the q13 cone (10.85M Map entries with
// BigInt keys/values) and cannot run inside this sandbox's 1.04GB cgroup
// limit; this lean reimplementation is the substitute independent
// implementation for gate 6 (disclosed in COMPLETION.md).
// Flat-stack DFS, no per-call allocations.
// Usage: node cone_node13b.js <q> <F0,F1,F2> <out.json>
"use strict";
const fs = require("fs");

const HBITS = 24, HSIZE = 1 << HBITS, HMASK = HSIZE - 1, NW = 6;

function main() {
  const q = parseInt(process.argv[2], 10);
  const F = process.argv[3].split(",").map(Number).sort((a, b) => a - b);
  const N = q * q;

  const PL = new Uint32Array(N * N * NW);
  const FULL = new Uint32Array(NW);
  for (let i = 0; i < N; i++) {
    const x1 = (i / q) | 0, y1 = i % q;
    for (let j = i + 1; j < N; j++) {
      const x2 = (j / q) | 0, y2 = j % q;
      const dx = (x2 - x1 + q) % q, dy = (y2 - y1 + q) % q;
      const b1 = (i * N + j) * NW, b2 = (j * N + i) * NW;
      for (let t = 0; t < q; t++) {
        const X = (t * dx + x1) % q, Y = (t * dy + y1) % q;
        const idx = X * q + Y, w = idx >>> 5;
        PL[b1 + w] |= 1 << (idx & 31);
        PL[b2 + w] |= 1 << (idx & 31);
      }
      PL[b1 + (i >>> 5)] &= ~(1 << (i & 31));
      PL[b1 + (j >>> 5)] &= ~(1 << (j & 31));
      PL[b2 + (i >>> 5)] &= ~(1 << (i & 31));
      PL[b2 + (j >>> 5)] &= ~(1 << (j & 31));
    }
  }
  for (let i = 0; i < N; i++) FULL[i >>> 5] |= 1 << (i & 31);

  const KM = new Uint32Array(HSIZE * NW);
  const MM = new Uint32Array(HSIZE);
  const GM = new Uint8Array(HSIZE);   // bits0-2 g, bit6 computed, bit7 maxi
  const HV = new Int32Array(HSIZE);
  HV.fill(-1);
  let npos = 0;

  function hashSrc(A, b) {
    let h = (Math.imul(A[b] ^ 0x9e3779b9, 0x85ebca6b) ^ Math.imul(A[b+1] ^ 0xc2b2ae35, 0x27d4eb2f) ^
             Math.imul(A[b+2] ^ 0x165667b1, 0x9e3779b1) ^ Math.imul(A[b+3] ^ 0x7f4a7c15, 0x85ebca6b) ^
             Math.imul(A[b+4] ^ 0x2545f491, 0xc2b2ae35) ^ Math.imul(A[b+5] ^ 0x9e3779b9, 0x27d4eb2f)) >>> 0;
    h ^= h >>> 16; h = Math.imul(h, 0x45d9f3b) >>> 0; h ^= h >>> 16;
    return h & HMASK;
  }

  const MAXD = 40;
  const MS = new Uint32Array(MAXD * NW);   // mask stack
  const CS = new Uint32Array(MAXD * NW);   // candidate stack
  const PS = new Int32Array(MAXD * 16);     // points stack per depth
  const SN = new Uint8Array(MAXD * 8);     // seen g per depth

  function dfs(d) {
    const mb = d * NW;
    let h = hashSrc(MS, mb);
    let s = -1;
    for (;;) {
      const v = HV[h];
      if (v < 0) break;
      const kb = v * NW;
      if (KM[kb] === MS[mb] && KM[kb+1] === MS[mb+1] && KM[kb+2] === MS[mb+2] &&
          KM[kb+3] === MS[mb+3] && KM[kb+4] === MS[mb+4] && KM[kb+5] === MS[mb+5]) { s = v; break; }
      h = (h + 1) & HMASK;
    }
    if (s >= 0 && (GM[s] & 0x40)) return s;
    if (s < 0) {
      s = npos++;
      const kb = s * NW;
      KM[kb] = MS[mb]; KM[kb+1] = MS[mb+1]; KM[kb+2] = MS[mb+2];
      KM[kb+3] = MS[mb+3]; KM[kb+4] = MS[mb+4]; KM[kb+5] = MS[mb+5];
      HV[h] = s;
    }
    // points
    let np = 0;
    const pb = d * 16;
    for (let wi = 0; wi < NW; wi++) {
      let m = MS[mb + wi];
      while (m) {
        const lb = m & -m;
        m ^= lb;
        PS[pb + np++] = (wi << 5) + (31 - Math.clz32(lb));
      }
    }
    // candidates
    const cb = d * NW;
    CS[cb] = FULL[0] & ~MS[mb]; CS[cb+1] = FULL[1] & ~MS[mb+1]; CS[cb+2] = FULL[2] & ~MS[mb+2];
    CS[cb+3] = FULL[3] & ~MS[mb+3]; CS[cb+4] = FULL[4] & ~MS[mb+4]; CS[cb+5] = FULL[5] & ~MS[mb+5];
    for (let a = 0; a < np; a++)
      for (let b2 = a + 1; b2 < np; b2++) {
        const base = (PS[pb + a] * N + PS[pb + b2]) * NW;
        CS[cb] &= ~PL[base]; CS[cb+1] &= ~PL[base+1]; CS[cb+2] &= ~PL[base+2];
        CS[cb+3] &= ~PL[base+3]; CS[cb+4] &= ~PL[base+4]; CS[cb+5] &= ~PL[base+5];
      }
    let g = 0, mm = 0, maxi = 0;
    if ((CS[cb] | CS[cb+1] | CS[cb+2] | CS[cb+3] | CS[cb+4] | CS[cb+5]) === 0) {
      mm = 1 << np; maxi = 1;
    } else {
      const sb = d * 8;
      SN[sb] = 0; SN[sb+1] = 0; SN[sb+2] = 0; SN[sb+3] = 0; SN[sb+4] = 0; SN[sb+5] = 0; SN[sb+6] = 0; SN[sb+7] = 0;
      for (let p = 0; p < N; p++) {
        if (!((CS[cb + (p >>> 5)] >>> (p & 31)) & 1)) continue;
        const nb2 = (d + 1) * NW;
        MS[nb2] = MS[mb]; MS[nb2+1] = MS[mb+1]; MS[nb2+2] = MS[mb+2];
        MS[nb2+3] = MS[mb+3]; MS[nb2+4] = MS[mb+4]; MS[nb2+5] = MS[mb+5];
        MS[nb2 + (p >>> 5)] |= 1 << (p & 31);
        const ch = dfs(d + 1);
        const cg = GM[ch] & 7;
        SN[sb + cg] = 1;
        mm |= MM[ch];
      }
      while (SN[sb + g]) g++;
    }
    MM[s] = mm;
    GM[s] = (g & 7) | 0x40 | (maxi ? 0x80 : 0);
    return s;
  }

  for (const p of F) MS[p >>> 5] |= 1 << (p & 31);
  dfs(0);

  const bykg = {}, sig = new Map(), conemax = {};
  let maxg = 0, viol = 0;
  for (let s = 0; s < npos; s++) {
    const kb = s * NW;
    let k = 0;
    for (let wi = 0; wi < NW; wi++) { let m = KM[kb + wi]; while (m) { m &= m - 1; k++; } }
    const g = GM[s] & 7, mm = MM[s];
    const kk = String(k), gg = String(g);
    (bykg[kk] = bykg[kk] || {})[gg] = ((bykg[kk][gg]) || 0) + 1;
    if (g > maxg) maxg = g;
    let key = kk + "|", b0 = 1;
    for (let t = 1; t < 32; t++) if (mm & (1 << t)) { key += (b0 ? "" : ".") + t; b0 = 0; }
    if (!sig.has(key)) sig.set(key, {});
    const sh = sig.get(key);
    sh[gg] = (sh[gg] || 0) + 1;
    if (GM[s] & 0x80) conemax[kk] = (conemax[kk] || 0) + 1;
    if (mm && (mm & (mm - 1)) === 0) {
      const t = 31 - Math.clz32(mm);
      if (g !== (((t - k) % 2 + 2) % 2)) viol++;
    }
  }
  const out = {
    cone_maximal_counts: conemax,
    cone_size: npos,
    impl: "node2",
    max_g: maxg,
    positions_by_k_g: bykg,
    signature_g: Object.fromEntries([...sig.entries()].sort()),
    uniform_parity_violations: viol,
    mixed_signatures: [...sig.entries()].filter(([, h]) => Object.keys(h).length > 1).map(([k2]) => k2).sort(),
    F,
    q,
  };
  fs.writeFileSync(process.argv[4], JSON.stringify(out, null, 1) + "\n");
  console.log(`q=${q} F=${F} cone=${npos} maxg=${maxg} viol=${viol}`);
  console.log(`rss=${(process.memoryUsage().rss / 1e6).toFixed(0)}MB`);
}

main();
