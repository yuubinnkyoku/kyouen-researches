// w45: W(3,11) pencil-family closed-form verification (fast lane w45, 2026-12-01)
// Verifies K1504 Theorem B/C (class multiplicities, b_class, X(q)) at q=11 by
// exhaustive enumeration + exact disk-based dedup, and Theorem A (duality)
// machine check on ALL instances. Also works for q<=9 (calibration vs K1504).
//
// Geometry adapted from w39gf.js (K1504 kit) verbatim; only fieldSpec gains q=11.
// usage:
//   node w44.js <q> pass <keysdir>     : single pass: counts, |W| check, blocking
//                                        sample, duality check on all instances,
//                                        writes with0 keys per k as raw binary
//   node w44.js <q> dedup <keysfile>    : chunked sort + merge; prints uniques
//   node w44.js <q> globalmerge <dir>   : merge per-k unique files (dedup outputs
//                                        named keys_k<N>.u), verify 2-multiplicity
//                                        (k and q-k sides) and global distinct = X
//   node w44.js <q> blockingfull <r0>   : full blocking check for all instances of
//                                        one root r0 (sanity sample)
'use strict';
const fs = require('fs');
const path = require('path');
const q = parseInt(process.argv[2]);
const mode = process.argv[3];

function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1, MODPOLY: 0 };
  if (q === 3) return { P: 3, DEG: 1, MODPOLY: 0 };
  if (q === 5) return { P: 5, DEG: 1, MODPOLY: 0 };
  if (q === 7) return { P: 7, DEG: 1, MODPOLY: 0 };
  if (q === 11) return { P: 11, DEG: 1, MODPOLY: 0 };
  if (q === 4) return { P: 2, DEG: 2, MODPOLY: 0b111 };
  if (q === 8) return { P: 2, DEG: 3, MODPOLY: 0b1011 };
  if (q === 9) return { P: 3, DEG: 2, MODPOLY: 1 };
  throw new Error('unsupported q ' + q);
}
const { P, DEG, MODPOLY } = fieldSpec(q);
const modpoly = q === 9 ? [1, 0, 1] : (DEG === 1 ? null : Array.from({ length: DEG + 1 }, (_, i) => (MODPOLY >> i) & 1));
function digits(x) { const d = []; for (let i = 0; i < DEG; i++) { d.push(x % P); x = Math.floor(x / P); } return d; }
function fromDigits(d) { let v = 0; for (let i = DEG - 1; i >= 0; i--) v = v * P + d[i]; return v; }
const addT = new Array(q).fill(0).map(() => new Array(q).fill(0));
const subT = new Array(q).fill(0).map(() => new Array(q).fill(0));
const mulT = new Array(q).fill(0).map(() => new Array(q).fill(0));
const negT = new Array(q).fill(0);
{
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
    const da = digits(a), db = digits(b);
    const ds = da.map((x, i) => (x + db[i]) % P);
    const dd = da.map((x, i) => (x - db[i] + P) % P);
    addT[a][b] = fromDigits(ds);
    subT[a][b] = fromDigits(dd);
  }
  for (let a = 0; a < q; a++) negT[a] = subT[0][a];
  if (DEG === 1) {
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = (a * b) % q;
  } else {
    const pmul = (a, b) => {
      const da = digits(a), db = digits(b);
      const r = new Array(2 * DEG).fill(0);
      for (let i = 0; i < DEG; i++) for (let j = 0; j < DEG; j++) r[i + j] = (r[i + j] + da[i] * db[j]) % P;
      for (let i = r.length - 1; i >= DEG; i--) {
        const c = r[i]; if (c === 0) continue;
        for (let j = 0; j <= DEG; j++) r[i - DEG + j] = (r[i - DEG + j] - c * modpoly[j] + c * P * P) % P;
      }
      return fromDigits(r.slice(0, DEG));
    };
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = pmul(a, b);
  }
  const invT = new Array(q).fill(0);
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) invT[a] = b; }
  for (let a = 1; a < q; a++) if (invT[a] === 0) throw new Error('no inverse ' + a);
  if (mulT[1][1] !== 1 || addT[0][1] !== 1) throw new Error('field identity broken');
  globalThis.invT = invT;
}
const add = (a, b) => addT[a][b];
const mul = (a, b) => mulT[a][b];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), subT[0][add(mul(u[2], w[0]), mul(u[3], w[1]))]);

// canonical projective points
const reps = [];
{
  const rec = (pos, v) => {
    if (pos === 4) {
      let k = 0; while (v[k] === 0) k++;
      if (v[k] === 1) reps.push(v.slice());
      return;
    }
    for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); }
  };
  rec(0, [0, 0, 0, 0]);
}
const NP = reps.length;
if (NP !== q * q * q + q * q + q + 1) throw new Error('NP mismatch ' + NP);
const ridx = new Map();
for (let i = 0; i < NP; i++) ridx.set(reps[i].join(','), i);
const canonIdx = (vin) => {
  const v = [vin[0], vin[1], vin[2], vin[3]];
  let k = 0; while (v[k] === 0) k++;
  if (v[k] !== 1) { const iv = globalThis.invT[v[k]]; for (let i = 0; i < 4; i++) v[i] = mulT[v[i]][iv]; }
  return ridx.get(v.join(','));
};
const lineOfPair = (i, j) => {
  const s = new Set();
  for (let t = 0; t < q; t++) {
    const v = reps[i].map((x, c) => add(x, mulT[t][reps[j][c]]));
    s.add(canonIdx(v));
  }
  s.add(j);
  return [...s].sort((a, b) => a - b);
};
const lines = [];
{
  const seen = new Set();
  for (let i = 0; i < NP; i++) for (let j = i + 1; j < NP; j++) {
    if (Bfv(reps[i], reps[j]) !== 0) continue;
    const L = lineOfPair(i, j);
    if (L.length !== q + 1) throw new Error('line size ' + L.length);
    const key = L.join(',');
    if (!seen.has(key)) { seen.add(key); lines.push(L); }
  }
  lines.sort((A, Bb) => { for (let t = 0; t < A.length; t++) { if (A[t] !== Bb[t]) return A[t] - Bb[t]; } return 0; });
}
if (lines.length !== NP) throw new Error('NL mismatch ' + lines.length);
{
  const deg = new Array(NP).fill(0);
  for (const L of lines) for (const p of L) deg[p]++;
  for (let p = 0; p < NP; p++) if (deg[p] !== q + 1) throw new Error('deg');
}
const Wn = Math.ceil(NP / 32);
const lineMask = lines.map(L => { const m = new Uint32Array(Wn); for (const p of L) m[p >> 5] |= 1 << (p & 31); return m; });
const popcnt32 = (v) => { v = v - ((v >> 1) & 0x55555555); v = (v & 0x33333333) + ((v >> 2) & 0x33333333); return (((v + (v >> 4)) & 0x0f0f0f0f) * 0x01010101) >> 24; };
const PiMask = new Array(NP);
for (let r = 0; r < NP; r++) {
  const m = new Uint32Array(Wn);
  for (let i = 0; i < NP; i++) if (Bfv(reps[r], reps[i]) === 0) m[i >> 5] |= 1 << (i & 31);
  PiMask[r] = m;
}
const K = q * q + q - 1;

// flat storage for per ordered pair (R,X): q entries x (Tm[Wn], m[Wn])
const PAIRW = 2 * Wn; // words per line entry
let pairBase = null, pairArr = null, pairCount = 0;
function allocPairStore() {
  if (pairArr !== null) return;
  let n = 0;
  for (let R = 0; R < NP; R++) { const Pm = PiMask[R]; for (let i = 0; i < NP; i++) if ((Pm[i >> 5] >>> (i & 31)) & 1) n++; n--; }
  pairBase = new Int32Array(NP * NP).fill(-1);
  pairArr = new Uint32Array(n * q * PAIRW);
}
function getPair(R, X) {
  const key = R * NP + X;
  if (pairBase[key] >= 0) return pairBase[key];
  const b = buildPair(R, X);
  pairBase[key] = b;
  return b;
}
function buildPair(R, X) {
  const Pm = PiMask[R];
  const Pi = [];
  for (let i = 0; i < NP; i++) if ((Pm[i >> 5] >>> (i & 31)) & 1) Pi.push(i);
  if (Pi.length !== q * q + q + 1) throw new Error('plane size ' + Pi.length);
  const arr = [];
  for (const y of Pi) {
    if (y === X || y === R) continue;
    if (Bfv(reps[X], reps[y]) === 0) continue;
    const T = lineOfPair(X, y);
    if (T.includes(R)) throw new Error('line contains R');
    if (!T.every(p => (Pm[p >> 5] >>> (p & 31)) & 1)) throw new Error('line leaves plane');
    const key = T.join(',');
    if (arr.some(e => e.key === key)) continue;
    let m = PiMask[T[0]].slice();
    for (let t = 1; t < T.length; t++) { const mt = PiMask[T[t]]; for (let w = 0; w < Wn; w++) m[w] &= mt[w]; }
    if (m.reduce((s, w) => s + popcnt32(w >>> 0), 0) !== q + 1) throw new Error('m size');
    if (!((m[R >> 5] >>> (R & 31)) & 1)) throw new Error('m misses R');
    arr.push({ T, m, key });
  }
  if (arr.length !== q) throw new Error('lines through X avoiding R: ' + arr.length);
  const base = pairCount * q * PAIRW; pairCount++;
  for (let e = 0; e < q; e++) {
    const TmOff = base + e * PAIRW; const mOff = TmOff + Wn;
    for (const p of arr[e].T) pairArr[TmOff + (p >> 5)] |= 1 << (p & 31);
    for (let w = 0; w < Wn; w++) pairArr[mOff + w] = arr[e].m[w];
  }
  return base;
}

// key buffer: Wn words
const KEYBYTES = Wn * 4;
function writeKey(fd, W, buf, state) {
  for (let w = 0; w < Wn; w++) buf.writeUInt32LE(W[w] >>> 0, state.off + w * 4);
  state.off += KEYBYTES;
  if (state.off + KEYBYTES > buf.length) { fs.writeSync(fd, buf, 0, state.off); state.off = 0; }
}

if (mode === 'pass') {
  allocPairStore();
  const dir = process.argv[4];
  fs.mkdirSync(dir, { recursive: true });
  const fds = [], bufs = [], states = [];
  for (let k = 1; k <= q - 1; k++) {
    fds.push(fs.openSync(path.join(dir, 'keys_k' + k + '.bin'), 'w'));
    bufs.push(Buffer.alloc(16 * 1024 * 1024));
    states.push({ off: 0, cap: 16 * 1024 * 1024 });
  }
  let instances = 0, with0tot = 0, dualOK = 0, bad = 0;
  const perK = new Array(q + 1).fill(0), with0K = new Array(q + 1).fill(0);
  let blockChecked = 0, blockBad = 0;
  const BLOCK_STRIDE = Math.max(1, Math.floor((q === 11 ? 35000000 : 100000) / 5000));
  let with0Seen = 0;
  const fullMask = (1 << q) - 1;
  const remT = new Uint32Array(Wn), W = new Uint32Array(Wn), remT2 = new Uint32Array(Wn), W2 = new Uint32Array(Wn);
  const t0 = Date.now();
  for (let r = 0; r < NP; r++) {
    const Pm = PiMask[r];
    const Pi = [];
    for (let i = 0; i < NP; i++) if ((Pm[i >> 5] >>> (i & 31)) & 1) Pi.push(i);
    const rbit = 1 << (r & 31), rword = r >> 5;
    for (const x of Pi) {
      if (x === r) continue;
      const base = getPair(r, x);
      const dB = getPair(x, r);
      const xbit = 1 << (x & 31), xword = x >> 5;
      // map: for each primal line e, the dual entry index whose Tm equals m_e
      const dualOf = new Int32Array(q).fill(-1);
      for (let e = 0; e < q; e++) {
        const mOff = base + e * PAIRW + Wn;
        for (let d = 0; d < q; d++) {
          const dTm = dB + d * PAIRW;
          let same = true;
          for (let w = 0; w < Wn; w++) if (pairArr[dTm + w] !== pairArr[mOff + w]) { same = false; break; }
          if (same) { dualOf[e] = d; break; }
        }
        if (dualOf[e] < 0) throw new Error('m_i not found among dual lines r=' + r + ' x=' + x);
      }
      for (let mask = 1; mask <= fullMask; mask++) {
        const k = popcnt32(mask);
        if (k === q) continue; // k in 1..q-1
        remT.fill(0);
        for (let e = 0; e < q; e++) if ((mask >> e) & 1) {
          const Tm = base + e * PAIRW;
          for (let w = 0; w < Wn; w++) remT[w] |= pairArr[Tm + w];
        }
        for (let w = 0; w < Wn; w++) W[w] = Pm[w] & ~remT[w];
        W[rword] &= ~rbit;
        for (let e = 0; e < q; e++) if ((mask >> e) & 1) {
          const mOff = base + e * PAIRW + Wn;
          for (let w = 0; w < Wn; w++) W[w] |= pairArr[mOff + w];
        }
        W[rword] &= ~rbit;
        let sz = 0; for (let w = 0; w < Wn; w++) sz += popcnt32(W[w] >>> 0);
        if (sz !== K) throw new Error('W size ' + sz + ' r=' + r + ' x=' + x + ' mask=' + mask);
        instances++; perK[k]++;
        // duality: dual combo = dual entries not in dualOf[e] for e in mask
        const dmask = fullMask & ~mask; // over dual entry indices? no: dualOf maps e->d; used dual = {dualOf[e]: e in mask}; dual combo = all minus used
        let usedDual = 0;
        for (let e = 0; e < q; e++) if ((mask >> e) & 1) usedDual |= 1 << dualOf[e];
        const dcombo = fullMask & ~usedDual;
        if (popcnt32(dcombo) !== q - k) throw new Error('dual combo size');
        remT2.fill(0);
        for (let d = 0; d < q; d++) if ((dcombo >> d) & 1) {
          const Tm = dB + d * PAIRW;
          for (let w = 0; w < Wn; w++) remT2[w] |= pairArr[Tm + w];
        }
        const PmX = PiMask[x];
        for (let w = 0; w < Wn; w++) W2[w] = PmX[w] & ~remT2[w];
        W2[xword] &= ~xbit;
        for (let d = 0; d < q; d++) if ((dcombo >> d) & 1) {
          const mOff = dB + d * PAIRW + Wn;
          for (let w = 0; w < Wn; w++) W2[w] |= pairArr[mOff + w];
        }
        W2[xword] &= ~xbit;
        let same = true;
        for (let w = 0; w < Wn; w++) if (W2[w] !== W[w]) { same = false; break; }
        if (same) dualOK++; else { bad++; if (bad <= 5) console.log('DUAL MISMATCH r=' + r + ' x=' + x + ' k=' + k + ' mask=' + mask); }
        if ((W[0] & 1) === 1) {
          with0tot++; with0K[k]++; with0Seen++;
          writeKey(fds[k - 1], W, bufs[k - 1], states[k - 1]);
          if (with0Seen % BLOCK_STRIDE === 1) {
            // blocking sample on with0 instance
            let ok = true;
            for (let li = 0; li < lineMask.length && ok; li++) {
              const M = lineMask[li];
              let hit = 0;
              for (let w = 0; w < Wn; w++) { hit = W[w] & M[w]; if (hit) break; }
              if (!hit) ok = false;
            }
            blockChecked++;
            if (!ok) { blockBad++; console.log('NOT BLOCKING r=' + r + ' x=' + x + ' k=' + k); }
          }
        }
      }
    }
    if (r % Math.max(1, Math.floor(NP / 20)) === 0) console.log('progress r=' + r + '/' + NP + ' inst=' + instances + ' t=' + Math.round((Date.now() - t0) / 1000) + 's mem=' + Math.round(process.memoryUsage().rss / 1e6) + 'MB');
  }
  for (let k = 1; k <= q - 1; k++) {
    fs.writeSync(fds[k - 1], bufs[k - 1], 0, states[k - 1].off);
    fs.closeSync(fds[k - 1]);
  }
  const out = {
    q, NP, NL: lines.length, K,
    instances, expected_instances: NP * (q * q + q) * ((1 << q) - 2),
    perK, with0K, with0tot,
    dual_equal: dualOK, dual_mismatches: bad,
    block_sample_checked: blockChecked, block_sample_bad: blockBad,
    wall_s: Math.round((Date.now() - t0) / 1000),
  };
  fs.writeFileSync(path.join(dir, 'pass_summary.json'), JSON.stringify(out, null, 1) + '\n');
  console.log(JSON.stringify(out));
  process.exit(0);
}

if (mode === 'blockingfull') {
  allocPairStore();
  const r0 = parseInt(process.argv[4]);
  const Pm = PiMask[r0];
  const Pi = [];
  for (let i = 0; i < NP; i++) if ((Pm[i >> 5] >>> (i & 31)) & 1) Pi.push(i);
  const rbit = 1 << (r0 & 31), rword = r0 >> 5;
  let instances = 0, bad = 0;
  const W = new Uint32Array(Wn), remT = new Uint32Array(Wn);
  const fullMask = (1 << q) - 1;
  for (const x of Pi) {
    if (x === r0) continue;
    const base = getPair(r0, x);
    for (let mask = 1; mask <= fullMask; mask++) {
      const k = popcnt32(mask);
      if (k === q) continue;
      remT.fill(0);
      for (let e = 0; e < q; e++) if ((mask >> e) & 1) { const Tm = base + e * PAIRW; for (let w = 0; w < Wn; w++) remT[w] |= pairArr[Tm + w]; }
      for (let w = 0; w < Wn; w++) W[w] = Pm[w] & ~remT[w];
      W[rword] &= ~rbit;
      for (let e = 0; e < q; e++) if ((mask >> e) & 1) { const mOff = base + e * PAIRW + Wn; for (let w = 0; w < Wn; w++) W[w] |= pairArr[mOff + w]; }
      W[rword] &= ~rbit;
      instances++;
      let ok = true;
      for (let li = 0; li < lineMask.length && ok; li++) {
        const M = lineMask[li];
        let hit = 0;
        for (let w = 0; w < Wn; w++) { hit = W[w] & M[w]; if (hit) break; }
        if (!hit) ok = false;
      }
      if (!ok) { bad++; console.log('NOT BLOCKING x=' + x + ' mask=' + mask); }
    }
  }
  console.log('blockingfull q=' + q + ' r=' + r0 + ' instances=' + instances + ' bad=' + bad);
  process.exit(0);
}

// dedup: chunked external sort + merge, count uniques; write unique stream to <file>.u
if (mode === 'dedup') {
  const file = process.argv[4];
  const st = fs.statSync(file);
  const n = st.size / KEYBYTES;
  if (!Number.isInteger(n)) throw new Error('file size not multiple of key');
  const CHUNK = Math.min(n, 1.5 * 1024 * 1024 | 0); // 1.5M keys ~ 276MB workspace for q=11
  const chunkFiles = [];
  const idx = new Uint32Array(CHUNK);
  for (let off = 0; off < n; off += CHUNK) {
    const m = Math.min(CHUNK, n - off);
    const buf = Buffer.alloc(m * KEYBYTES);
    fs.readSync(fs.openSync(file, 'r'), buf, 0, m * KEYBYTES, off * KEYBYTES);
    // load into pairArr region
    pairArr = new Uint32Array(m * Wn);
    for (let i = 0; i < m; i++) for (let w = 0; w < Wn; w++) pairArr[i * Wn + w] = buf.readUInt32LE(i * KEYBYTES + w * 4);
    for (let i = 0; i < m; i++) idx[i] = i;
    const sub = Array.from(idx.subarray(0, m)).sort((a, b) => {
      for (let w = 0; w < Wn; w++) { const d = pairArr[a * Wn + w] - pairArr[b * Wn + w]; if (d) return d < 0 ? -1 : 1; }
      return 0;
    });
    const cf = file + '.chunk' + chunkFiles.length;
    const wb = Buffer.alloc(KEYBYTES);
    const fd = fs.openSync(cf, 'w');
    const ob = Buffer.alloc(1024 * 1024 * 8); let oo = 0;
    let written = 0;
    for (let i = 0; i < m; i++) {
      const id = sub[i];
      if (i > 0) { const pv = sub[i - 1]; let eq = true; for (let w = 0; w < Wn; w++) if (pairArr[id * Wn + w] !== pairArr[pv * Wn + w]) { eq = false; break; } if (eq) continue; }
      for (let w = 0; w < Wn; w++) ob.writeUInt32LE(pairArr[id * Wn + w] >>> 0, oo + w * 4);
      oo += KEYBYTES; written++;
      if (oo + KEYBYTES > ob.length) { fs.writeSync(fd, ob, 0, oo); oo = 0; }
    }
    if (oo > 0) fs.writeSync(fd, ob, 0, oo);
    fs.closeSync(fd);
    chunkFiles.push({ f: cf, count: written });
    console.error('chunk ' + chunkFiles.length + ' sorted, uniques ' + written);
  }
  // k-way merge over sorted unique chunk files
  const readers = chunkFiles.map(c => ({ fd: fs.openSync(c.f, 'r'), left: c.count, cur: Buffer.alloc(KEYBYTES), has: false }));
  const readNext = (i) => { if (readers[i].left <= 0) { readers[i].has = false; return false; } fs.readSync(readers[i].fd, readers[i].cur, 0, KEYBYTES, null); readers[i].left--; readers[i].has = true; return true; };
  for (let i = 0; i < readers.length; i++) readNext(i);
  let uniques = 0; let last = null;
  const ufd = fs.openSync(file + '.u', 'w');
  const ub = Buffer.alloc(8 * 1024 * 1024); let uo = 0;
  const cmpBuf = (a, b) => { for (let w = 0; w < Wn; w++) { const d = a.readUInt32LE(w * 4) - b.readUInt32LE(w * 4); if (d) return d < 0 ? -1 : 1; } return 0; };
  for (;;) {
    let best = -1;
    for (let i = 0; i < readers.length; i++) {
      if (!readers[i].has) continue;
      if (best < 0 || cmpBuf(readers[i].cur, readers[best].cur) < 0) best = i;
    }
    if (best < 0) break;
    if (last === null || cmpBuf(readers[best].cur, last) !== 0) {
      uniques++;
      readers[best].cur.copy(ub, uo); uo += KEYBYTES;
      if (uo + KEYBYTES > ub.length) { fs.writeSync(ufd, ub, 0, uo); uo = 0; }
      if (last === null) last = Buffer.alloc(KEYBYTES);
      readers[best].cur.copy(last);
    } else throw new Error('duplicate across chunks should not happen (chunks pre-deduped)');
    readNext(best);
  }
  if (uo > 0) fs.writeSync(ufd, ub, 0, uo);
  fs.closeSync(ufd);
  for (const rd of readers) fs.closeSync(rd.fd);
  for (const c of chunkFiles) fs.unlinkSync(c.f);
  console.log('dedup ' + file + ' keys=' + n + ' uniques=' + uniques);
  process.exit(0);
}

// globalmerge: merge per-k unique streams, verify each key appears in exactly
// two k-files (k and q-k) and count global distinct
if (mode === 'globalmerge') {
  const dir = process.argv[4];
  const readers = [];
  for (let k = 1; k <= q - 1; k++) {
    const f = path.join(dir, 'keys_k' + k + '.bin.u');
    const st = fs.statSync(f);
    readers.push({ k, fd: fs.openSync(f, 'r'), left: st.size / KEYBYTES, cur: Buffer.alloc(KEYBYTES), has: false });
  }
  const readNext = (i) => { const rd = readers[i]; if (rd.left <= 0) { rd.has = false; return false; } fs.readSync(rd.fd, rd.cur, 0, KEYBYTES, null); rd.left--; rd.has = true; return true; };
  for (let i = 0; i < readers.length; i++) readNext(i);
  const cmpBuf = (a, b) => { for (let w = 0; w < Wn; w++) { const d = a.readUInt32LE(w * 4) - b.readUInt32LE(w * 4); if (d) return d < 0 ? -1 : 1; } return 0; };
  let global = 0, mult2 = 0, multHalf = 0, multOther = 0;
  let last = null, lastKs = [];
  const flush = () => {
    if (last === null) return;
    global++;
    if (lastKs.length === 2 && lastKs[0] + lastKs[1] === q) mult2++;
    else if (lastKs.length === 1 && 2 * lastKs[0] === q) multHalf++; // class {q/2}: both generating tuples have param q/2
    else { multOther++; if (multOther <= 5) console.log('BAD MULT k-set=' + JSON.stringify(lastKs)); }
  };
  for (;;) {
    let best = -1;
    for (let i = 0; i < readers.length; i++) {
      if (!readers[i].has) continue;
      if (best < 0 || cmpBuf(readers[i].cur, readers[best].cur) < 0) best = i;
    }
    if (best < 0) break;
    if (last === null || cmpBuf(readers[best].cur, last) !== 0) {
      flush();
      if (last === null) last = Buffer.alloc(KEYBYTES);
      readers[best].cur.copy(last);
      lastKs = [readers[best].k];
    } else {
      lastKs.push(readers[best].k);
    }
    readNext(best);
  }
  flush();
  for (const rd of readers) fs.closeSync(rd.fd);
  console.log('globalmerge q=' + q + ' distinct_with0_families=' + global + ' mult_k_and_qk=' + mult2 + ' mult_qhalf=' + multHalf + ' mult_other=' + multOther);
  process.exit(0);
}
console.error('unknown mode ' + mode);
process.exit(1);
