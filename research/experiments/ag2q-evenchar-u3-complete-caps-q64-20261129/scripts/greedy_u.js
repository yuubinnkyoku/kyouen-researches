// greedy_u.js — faithful Node port of K1425 scripts/greedy_u.py (same greedy algorithm,
// same Python MT19937 + random.Random(seed).shuffle order), for fast q=64 sampling.
// Calibration: q16 (0x13, 20000, seed 42) and q32 (0x25, 4000, seed 43) must reproduce
// the published K1425 out_greedy_u.json values exactly (parsed-JSON equality).
'use strict';
const fs = require('fs');

// ---- Python MT19937 (random.Random), seeding via init_by_array, exact ----
class PyRandom {
  constructor(seed) { this.mt = new Array(624); this.idx = 625;
    // CPython random_seed -> init_by_array with key = little-endian 32-bit words of abs(seed)
    const key = [seed >>> 0];
    const mt = this.mt;
    const init_genrand = (s) => { mt[0] = s >>> 0;
      for (let i = 1; i < 624; i++) mt[i] = (Math.imul(mt[i - 1] ^ (mt[i - 1] >>> 30), 1812433253) + i) >>> 0; };
    init_genrand(19650218);
    let i = 1, j = 0;
    let k = 624 > key.length ? 624 : key.length;
    for (; k; k--) {
      mt[i] = ((mt[i] ^ Math.imul(mt[i - 1] ^ (mt[i - 1] >>> 30), 1664525)) + key[j] + j) >>> 0;
      i++; j++;
      if (i >= 624) { mt[0] = mt[623]; i = 1; }
      if (j >= key.length) j = 0;
    }
    for (k = 623; k; k--) {
      mt[i] = ((mt[i] ^ Math.imul(mt[i - 1] ^ (mt[i - 1] >>> 30), 1566083941)) - i) >>> 0;
      i++;
      if (i >= 624) { mt[0] = mt[623]; i = 1; }
    }
    mt[0] = 0x80000000;
    this.idx = 624;
  }
  _twist() { const mt = this.mt;
    for (let i = 0; i < 624; i++) { const y = (mt[i] & 0x80000000) | (mt[(i + 1) % 624] & 0x7fffffff);
      mt[i] = mt[(i + 397) % 624] ^ (y >>> 1); if (y & 1) mt[i] = mt[i] ^ 0x9908b0df; }
    this.idx = 0;
  }
  _int32() { if (this.idx >= 624) this._twist();
    let y = this.mt[this.idx++]; y = y ^ (y >>> 11); y = y ^ ((y << 7) & 0x9d2c5680);
    y = y ^ ((y << 15) & 0xefc60000); y = y ^ (y >>> 18); return y >>> 0; }
  getrandbits(k) { // k <= 32 (CPython: only k<=32 fast path needed here)
    if (k === 32) return this._int32();
    const v = this._int32() >>> (32 - k); return v >>> 0;
  }
  _randbelow(n) { // CPython _randbelow_with_getrandbits
    if (n <= 0) throw new Error('n<=0');
    const k = n.toString(2).length; // bit_length
    let r;
    do { r = this.getrandbits(k); } while (r >= n);
    return r;
  }
  shuffle(x) { // CPython random.shuffle
    for (let i = x.length - 1; i > 0; i--) { const j = this._randbelow(i + 1);
      const t = x[i]; x[i] = x[j]; x[j] = t; }
  }
}

// ---- GF(2^e) ----
function gf(e, modulus) {
  const q = 1 << e;
  const mulTable = new Uint16Array(q * q);
  for (let a = 0; a < q; a++) {
    for (let b = 0; b < q; b++) {
      let r = 0, aa = a, bb = b;
      while (bb) { if (bb & 1) r ^= aa; bb >>= 1; aa <<= 1; if (aa & q) aa ^= modulus; }
      mulTable[a * q + b] = r;
    }
  }
  return { q, mul: (a, b) => mulTable[a * q + b] };
}

function run(e, modulus, restarts, seed, collectWitnesses) {
  const { q, mul } = gf(e, modulus);
  const N = q * q;
  // direction d in 0..q : d<q slope d, d=q vertical
  // line key: d*QK + b, b in 0..q-1 (b = y ^ mul(d,x)); vertical key: q*QK + x
  const QK = q;
  const cnt = new Uint8Array((q + 1) * QK);
  const secantDir = new Uint8Array(q + 1); // secantDir[d] = 1 iff some line of dir d has cnt>=2
  const rng = new PyRandom(seed);
  const order = new Int32Array(N);
  const lineKeys = new Int32Array(N * (q + 1)); // precompute lines_of(p) keys
  for (let x = 0; x < q; x++) for (let y = 0; y < q; y++) {
    const i = x * q + y; // NOTE: python pts = [(x,y) for x in range(q) for y in range(q)] -> index i = x*q+y
    for (let d = 0; d < q; d++) lineKeys[i * (q + 1) + d] = d * QK + (y ^ mul(d, x));
    lineKeys[i * (q + 1) + q] = q * QK + x;
  }
  const uHist = new Map();
  const sizeU = new Map();
  const witnesses = { u1: [], u2: [], u3: [], min: null };
  for (let t = 0; t < restarts; t++) {
    cnt.fill(0); secantDir.fill(0);
    const inS = new Uint8Array(N);
    const S = [];
    for (let i = 0; i < N; i++) order[i] = i;
    rng.shuffle(order); // shuffle over full array; note: python shuffles a list copy
    let changed = true;
    while (changed) {
      changed = false;
      for (let oi = 0; oi < N; oi++) {
        const i = order[oi];
        if (inS[i]) continue;
        const base = i * (q + 1);
        let bad = false;
        for (let d = 0; d <= q; d++) if (cnt[lineKeys[base + d]] >= 2) { bad = true; break; }
        if (bad) continue;
        inS[i] = 1; S.push(i); changed = true;
        for (let d = 0; d <= q; d++) {
          const k = lineKeys[base + d];
          if (++cnt[k] === 2) secantDir[d] = 1;
        }
      }
    }
    const m = S.length;
    let u = 0;
    for (let d = 0; d <= q; d++) if (!secantDir[d]) u++;
    uHist.set(u, (uHist.get(u) || 0) + 1);
    if (!sizeU.has(m)) sizeU.set(m, new Map());
    const su = sizeU.get(m);
    su.set(u, (su.get(u) || 0) + 1);
    if (collectWitnesses) {
      if (u >= 3 && witnesses.u3.length < 3) witnesses.u3.push({ u, size: m, points: S.slice().map(i => [Math.floor(i / q), i % q]) });
      else if (u === 1 && witnesses.u1.length < 3) witnesses.u1.push({ u, size: m, points: S.slice().map(i => [Math.floor(i / q), i % q]) });
      else if (u === 2 && witnesses.u2.length < 3) witnesses.u2.push({ u, size: m, points: S.slice().map(i => [Math.floor(i / q), i % q]) });
      if (!witnesses.min || m < witnesses.min.size) witnesses.min = { u, size: m, points: S.slice().map(i => [Math.floor(i / q), i % q]) };
    }
  }
  const sizeUObj = {};
  for (const k of [...sizeU.keys()].sort((a, b) => a - b)) {
    const inner = {};
    for (const u of [...sizeU.get(k).keys()].sort((a, b) => a - b)) inner[String(u)] = sizeU.get(k).get(u);
    sizeUObj[String(k)] = inner;
  }
  const uHistObj = {};
  for (const u of [...uHist.keys()].sort((a, b) => a - b)) uHistObj[String(u)] = uHist.get(u);
  return { e, q, restarts, seed, u_hist: uHistObj, size_u: sizeUObj, witnesses: collectWitnesses ? witnesses : undefined };
}

const args = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = [];
for (const a of args.runs) {
  out.push(run(a.e, a.modulus, a.restarts, a.seed, !!a.witnesses));
}
fs.writeFileSync(args.out, JSON.stringify(out, null, 1));
console.log('OK', args.out);
