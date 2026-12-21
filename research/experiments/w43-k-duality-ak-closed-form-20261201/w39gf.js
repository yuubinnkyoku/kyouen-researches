// w39gf: pencil-family orbit targets in W(3,q) over general finite fields
// GF(p^m): q=4 (x^2+x+1), q=8 (x^3+x+1), q=9 (x^2+1 over F_3); primes 2,3,5,7 also work.
// usage: node w39gf.js <q> board <file> | orbits | family <dir>
'use strict';
const fs = require('fs');
const q = parseInt(process.argv[2]);
const mode = process.argv[3];

// ---------- field ----------
let P, DEG, MODPOLY; // P^DEG = q
function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1, MODPOLY: 0 };
  if (q === 3) return { P: 3, DEG: 1, MODPOLY: 0 };
  if (q === 5) return { P: 5, DEG: 1, MODPOLY: 0 };
  if (q === 7) return { P: 7, DEG: 1, MODPOLY: 0 };
  if (q === 4) return { P: 2, DEG: 2, MODPOLY: 0b111 };   // x^2+x+1
  if (q === 8) return { P: 2, DEG: 3, MODPOLY: 0b1011 };  // x^3+x+1
  if (q === 9) return { P: 3, DEG: 2, MODPOLY: (2 * 3 + 1) % 9 === 1 ? 1 : 1 }; // x^2+1: coeffs [1,0,1]
  throw new Error('unsupported q ' + q);
}
({ P, DEG, MODPOLY } = fieldSpec(q));
// represent x^2+1 for GF(9) properly: poly coeffs low->high as digits base P, degree DEG
const modpoly = q === 9 ? [1, 0, 1] : (DEG === 1 ? null : Array.from({ length: DEG + 1 }, (_, i) => (MODPOLY >> i) & 1));
// element encoding: integer sum c_i * P^i  (c_i digits base P)
function digits(x) { const d = []; for (let i = 0; i < DEG; i++) { d.push(x % P); x = Math.floor(x / P); } return d; }
function fromDigits(d) { let v = 0; for (let i = DEG - 1; i >= 0; i--) v = v * P + d[i]; return v; }
const addT = new Array(q).fill(0).map(() => new Array(q).fill(0));
const subT = new Array(q).fill(0).map(() => new Array(q).fill(0));
const mulT = new Array(q).fill(0).map(() => new Array(q).fill(0));
const negT = new Array(q).fill(0);
const invT = new Array(q).fill(0);
{
  // addition/subtraction digit-wise mod P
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
    // polynomial multiplication mod modpoly over F_P
    const pmul = (a, b) => {
      const da = digits(a), db = digits(b);
      const r = new Array(2 * DEG).fill(0);
      for (let i = 0; i < DEG; i++) for (let j = 0; j < DEG; j++) r[i + j] = (r[i + j] + da[i] * db[j]) % P;
      // reduce mod modpoly (degree DEG)
      for (let i = r.length - 1; i >= DEG; i--) {
        const c = r[i]; if (c === 0) continue;
        for (let j = 0; j <= DEG; j++) r[i - DEG + j] = (r[i - DEG + j] - c * modpoly[j] + c * P * P) % P;
      }
      return fromDigits(r.slice(0, DEG));
    };
    for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = pmul(a, b);
  }
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) invT[a] = b; }
  for (let a = 1; a < q; a++) if (invT[a] === 0) throw new Error('no inverse ' + a);
  if (mulT[1][1] !== 1 || addT[0][1] !== 1) throw new Error('field identity broken');
}
const add = (a, b) => addT[a][b];
const sub = (a, b) => subT[a][b];
const mul = (a, b) => mulT[a][b];
const Bf = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), add(negT[mul(u[2], w[0])], negT[mul(u[3], w[1])]));
// careful: -A + -B = -(A+B); in char 2 equals A+B
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), negT[add(mul(u[2], w[0]), mul(u[3], w[1]))]);

// ---------- canonical projective points ----------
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
  if (v[k] !== 1) { const iv = invT[v[k]]; for (let i = 0; i < 4; i++) v[i] = mulT[v[i]][iv]; }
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
  const coll = Array.from({ length: NP }, () => new Set());
  for (const L of lines) for (const p of L) { deg[p]++; for (const x of L) if (x !== p) coll[p].add(x); }
  for (let p = 0; p < NP; p++) { if (deg[p] !== q + 1) throw new Error('deg'); if (coll[p].size !== q * (q + 1)) throw new Error('coll size'); }
  for (let i = 0; i < NP; i++) for (let j = i + 1; j < NP; j++) {
    let cn = 0; for (const x of coll[i]) if (coll[j].has(x)) cn++;
    const col = coll[i].has(j) ? 1 : 0;
    if (!(col === 1 && cn === q - 1) && !(col === 0 && cn === q + 1)) throw new Error('srg ' + i + ' ' + j + ' col=' + col + ' cn=' + cn);
  }
  for (const L of lines) for (let p = 0; p < NP; p++) {
    if (L.includes(p)) continue;
    let c = 0; for (const x of L) if (Bfv(reps[p], reps[x]) === 0) c++;
    if (c !== 1) throw new Error('GQ axiom');
  }
}
const Wn = Math.ceil(NP / 32);
const lineMask = lines.map(L => { const m = new Uint32Array(Wn); for (const p of L) m[p >> 5] |= 1 << (p & 31); return m; });
const popcnt32 = (v) => { v = v - ((v >> 1) & 0x55555555); v = (v & 0x33333333) + ((v >> 2) & 0x33333333); return (((v + (v >> 4)) & 0x0f0f0f0f) * 0x01010101) >> 24; };

if (mode === 'board') {
  const out = [NP + ' ' + lines.length];
  for (const L of lines) out.push(L.join(' '));
  fs.writeFileSync(process.argv[4], out.join('\n') + '\n');
  console.log('board written: q=' + q + ' NP=' + NP + ' NL=' + lines.length);
  process.exit(0);
}

const PiMask = new Array(NP);
for (let r = 0; r < NP; r++) {
  const m = new Uint32Array(Wn);
  for (let i = 0; i < NP; i++) if (Bfv(reps[r], reps[i]) === 0) m[i >> 5] |= 1 << (i & 31);
  PiMask[r] = m;
}
function transvectionPerm(u) {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    const p = reps[i], b = Bfv(p, u);
    perm[i] = b === 0 ? i : canonIdx(p.map((x, c) => add(x, mulT[b][u[c]])));
  }
  return perm;
}
const gensArr = [], gensLenRef = { n: 0 };
if (mode === 'orbits' || mode === 'constcheck') {
  const p0 = reps[0];
  const gens = [];
  for (const u of reps) if (Bfv(p0, u) === 0) gens.push(transvectionPerm(u));
  gensArr.push(...gens); gensLenRef.n = gens.length;
  if (mode === 'constcheck') {
    // fall through to the constcheck block below
  } else {
  const label = new Int32Array(NP * NP).fill(-1);
  const pairId = (a, b) => a < b ? a * NP + b : b * NP + a;
  let nOrb = 0;
  const table = [];
  for (let a = 1; a < NP; a++) for (let b = a + 1; b < NP; b++) {
    const id = pairId(a, b);
    if (label[id] >= 0) continue;
    const lab = nOrb++;
    const stack = [id];
    label[id] = lab;
    let size = 0, minA = a, minB = b;
    while (stack.length) {
      const cur = stack.pop();
      const A = (cur / NP) | 0, Bb = cur % NP;
      const aa = Math.min(A, Bb), bb = Math.max(A, Bb);
      if (aa * NP + bb < minA * NP + minB) { minA = aa; minB = bb; }
      size++;
      for (const g of gens) {
        const nid = pairId(g[A], g[Bb]);
        if (label[nid] < 0) { label[nid] = lab; stack.push(nid); }
      }
    }
    table.push({ rep: [minA, minB], size });
  }
  table.sort((x, y) => (x.rep[0] * NP + x.rep[1]) - (y.rep[0] * NP + y.rep[1]));
  console.log('q=' + q + ' NP=' + NP + ' generators=' + gens.length + ' pair-orbits=' + table.length);
  console.log('sizes=' + JSON.stringify(table.map(t => t.size).sort((a, b) => a - b)) + ' sum=' + table.reduce((s, t) => s + t.size, 0));
  for (const t of table) console.log('REP ' + t.rep[0] + ',' + t.rep[1] + ' SIZE ' + t.size);
  {
    const allGens = reps.map(transvectionPerm);
    const orb = new Set([0]); const st = [0];
    while (st.length) { const x = st.pop(); for (const g of allGens) { const y = g[x]; if (!orb.has(y)) { orb.add(y); st.push(y); } } }
    console.log('orbit_of_0_under_all_transvections=' + orb.size + ' (transitive iff ' + NP + ')');
  }
  }
  if (mode === 'orbits') process.exit(0);
}

if (mode === 'constcheck') {
  // usage: node w39gf.js <q> constcheck <keys0-unique-file> [orbits-file]
  const file = process.argv[4];
  const sets = fs.readFileSync(file, 'utf8').trim().split('\n').filter(Boolean).map(l => {
    const m = new Uint32Array(Wn);
    for (let w = 0; w < Wn; w++) m[w] = parseInt(l.substr(w * 8, 8), 16) >>> 0;
    return m;
  });
  const countN = (a, b) => {
    const ba = 1 << (a & 31), bb = 1 << (b & 31), wa = a >> 5, wb = b >> 5;
    let n = 0;
    for (const m of sets) if ((m[wa] & ba) !== 0 && (m[wb] & bb) !== 0) n++;
    return n;
  };
  let reps = null;
  if (process.argv[5]) {
    reps = [];
    for (const line of fs.readFileSync(process.argv[5], 'utf8').trim().split('\n')) {
      const m = line.match(/^REP (\d+),(\d+) SIZE (\d+)$/);
      if (m) reps.push([+m[1], +m[2]]);
    }
  } else {
    reps = { 3: [[1,2],[1,4],[1,13],[1,22],[4,5],[4,7],[4,8]], 5: [[1,2],[1,6],[1,31],[1,56],[6,7],[6,8],[6,11],[6,12],[6,13]], 7: [[1,2],[1,8],[1,57],[1,106],[8,9],[8,10],[8,11],[8,15],[8,16],[8,17],[8,18]] }[q];
  }
  let bad = 0, checked = 0;
  for (const [a, b] of reps) {
    const n = countN(a, b);
    const step = Math.max(1, Math.floor(gensArr.length / 5));
    for (let gi = 0; gi < gensArr.length; gi += step) {
      const g = gensArr[gi];
      const na = g[a], nb = g[b];
      if (na === 0 || nb === 0 || na === nb) continue;
      const n2 = countN(Math.min(na, nb), Math.max(na, nb));
      checked++;
      if (n2 !== n) { bad++; console.log('MISMATCH rep ' + a + ',' + b + ' n=' + n + ' gen' + gi + ' -> ' + na + ',' + nb + ' n=' + n2); }
    }
  }
  console.log('q=' + q + ' checked=' + checked + ' mismatches=' + bad + ' -> ' + (bad === 0 ? 'ALL_CONST' : 'NOT_CONST'));
  process.exit(0);
}

if (mode === 'family') {
  const dir = process.argv[4];
  fs.mkdirSync(dir, { recursive: true });
  const skipAll = process.env.SKIPALL === '1';
  const sAll = skipAll ? null : fs.createWriteStream(dir + '/keys_all.txt');
  const s0 = fs.createWriteStream(dir + '/keys0.txt', { flags: 'a' });
  const s0k = fs.createWriteStream(dir + '/keys0k.txt', { flags: 'a' });
  let bufAll = [], buf0 = [];
  let instances = 0, blocking = 0, with0 = 0;
  const perK = {};
  const K = q * q + q - 1;
  const combos = (arr, k) => { const res = []; const rec = (start, cur) => { if (cur.length === k) { res.push(cur.slice()); return; } for (let i = start; i < arr.length; i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); } }; rec(0, []); return res; };
  const R0 = parseInt(process.env.R0 || '0'), R1 = parseInt(process.env.R1 || String(NP));
  for (let r = R0; r < R1; r++) {
    const Pm = PiMask[r];
    const PiList = [];
    for (let i = 0; i < NP; i++) if ((Pm[i >> 5] >>> (i & 31)) & 1) PiList.push(i);
    if (PiList.length !== q * q + q + 1) throw new Error('plane size ' + PiList.length);
    const rbit = 1 << (r & 31), rword = r >> 5;
    for (const x of PiList) {
      if (x === r) continue;
      const lineKeys = new Map();
      for (const y of PiList) {
        if (y === x || y === r) continue;
        if (Bfv(reps[x], reps[y]) === 0) continue;
        const T = lineOfPair(x, y);
        if (T.includes(r)) throw new Error('line contains r');
        if (!T.every(p => (Pm[p >> 5] >>> (p & 31)) & 1)) throw new Error('line leaves plane');
        const key = T.join(',');
        if (lineKeys.has(key)) continue;
        let m = PiMask[T[0]].slice();
        for (let t = 1; t < T.length; t++) { const mt = PiMask[T[t]]; for (let w = 0; w < Wn; w++) m[w] &= mt[w]; }
        if (m.reduce((s, w) => s + popcnt32(w >>> 0), 0) !== q + 1) throw new Error('m size');
        if (!((m[rword] >>> (r & 31)) & 1)) throw new Error('m misses r');
        const Tm = new Uint32Array(Wn);
        for (const p of T) Tm[p >> 5] |= 1 << (p & 31);
        lineKeys.set(key, { Tm, m });
      }
      if (lineKeys.size !== q) throw new Error('lines through x avoiding r: ' + lineKeys.size);
      const entries = [...lineKeys.values()];
      for (let k = 1; k <= q - 1; k++) {
        for (const combo of combos(entries, k)) {
          const remT = new Uint32Array(Wn);
          let pc = 0;
          for (const e of combo) for (let w = 0; w < Wn; w++) remT[w] |= e.Tm[w];
          for (let w = 0; w < Wn; w++) pc += popcnt32(remT[w] >>> 0);
          if (pc !== k * q + 1) throw new Error('remT popcount ' + pc);
          const W = new Uint32Array(Wn);
          for (let w = 0; w < Wn; w++) W[w] = Pm[w] & ~remT[w];
          W[rword] &= ~rbit;
          for (const e of combo) for (let w = 0; w < Wn; w++) W[w] |= e.m[w];
          W[rword] &= ~rbit;
          let sz = 0; for (let w = 0; w < Wn; w++) sz += popcnt32(W[w] >>> 0);
          if (sz !== K) throw new Error('W size ' + sz);
          let ok = true;
          for (let li = 0; li < lineMask.length && ok; li++) {
            const M = lineMask[li];
            let hit = 0;
            for (let w = 0; w < Wn; w++) { hit = W[w] & M[w]; if (hit) break; }
            if (!hit) ok = false;
          }
          if (!ok) throw new Error('NOT BLOCKING r=' + r + ' x=' + x + ' k=' + k);
          blocking++; instances++;
          perK[k] = (perK[k] || 0) + 1;
          const hex = Array.from(W, w => (w >>> 0).toString(16).padStart(8, '0')).join('');
          if (!skipAll) { bufAll.push(hex); if (bufAll.length >= 20000) { sAll.write(bufAll.join('\n') + '\n'); bufAll = []; } }
          if ((W[0] & 1) === 1) { with0++; buf0.push(hex); if (buf0.length >= 20000) { s0.write(buf0.join('\n') + '\n'); buf0 = []; } s0k.write(k + ' ' + hex + '\n'); if (process.env.DBG === '1') s0k.write('DBG ' + r + ' ' + x + ' ' + k + ' ' + hex + '\n'); }
        }
      }
    }
  }
  if (!skipAll) { sAll.write(bufAll.join('\n') + '\n'); sAll.end(); }
  s0.write(buf0.join('\n') + '\n'); s0.end();
  s0k.end();
  console.log('q=' + q + ' instances=' + instances + ' blocking=' + blocking + ' perK=' + JSON.stringify(perK) + ' instances_with0=' + with0);
  const fin = skipAll ? Promise.resolve() : new Promise(rs => sAll.on('finish', rs));
  Promise.all([fin, new Promise(rs => s0k.on('finish', rs))]).then(() => process.exit(0));
  return;
}

// mode familydbg: dump (r x k hex) for with0 instances

if (mode === 'familydbg') {
  // dump r,x,k,hex for every with0 instance (small q only)
  const dir = process.argv[4];
  fs.mkdirSync(dir, { recursive: true });
  const out = [];
  for (let r = 0; r < NP; r++) {
    const Pm = PiMask[r];
    const PiList = [];
    for (let i = 0; i < NP; i++) if ((Pm[i >> 5] >>> (i & 31)) & 1) PiList.push(i);
    const rbit = 1 << (r & 31), rword = r >> 5;
    for (const x of PiList) {
      if (x === r) continue;
      const lineKeys = new Map();
      for (const y of PiList) {
        if (y === x || y === r) continue;
        if (Bfv(reps[x], reps[y]) === 0) continue;
        const T = lineOfPair(x, y);
        const key = T.join(',');
        if (lineKeys.has(key)) continue;
        let m = PiMask[T[0]].slice();
        for (let t = 1; t < T.length; t++) { const mt = PiMask[T[t]]; for (let w = 0; w < Wn; w++) m[w] &= mt[w]; }
        const Tm = new Uint32Array(Wn);
        for (const p of T) Tm[p >> 5] |= 1 << (p & 31);
        lineKeys.set(key, { Tm, m, T });
      }
      const entries = [...lineKeys.values()];
      // sort entries canonically by their smallest point index to identify lines
      const combos = (arr, k) => { const res = []; const rec = (start, cur) => { if (cur.length === k) { res.push(cur.slice()); return; } for (let i = start; i < arr.length; i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); } }; rec(0, []); return res; };
      for (let k = 1; k <= q - 1; k++) {
        for (const combo of combos(entries, k)) {
          const remT = new Uint32Array(Wn);
          for (const e of combo) for (let w = 0; w < Wn; w++) remT[w] |= e.Tm[w];
          const W = new Uint32Array(Wn);
          for (let w = 0; w < Wn; w++) W[w] = Pm[w] & ~remT[w];
          W[rword] &= ~rbit;
          for (const e of combo) for (let w = 0; w < Wn; w++) W[w] |= e.m[w];
          W[rword] &= ~rbit;
          if ((W[0] & 1) !== 1) continue;
          const hex = Array.from(W, w => (w >>> 0).toString(16).padStart(8, '0')).join('');
          // line identity: min point of each T
          const lset = combo.map(e => Math.min(...e.T)).sort((a, b) => a - b);
          out.push(r + ' ' + x + ' ' + k + ' [' + lset.join(',') + '] ' + hex);
        }
      }
    }
  }
  fs.writeFileSync(dir + '/gen.txt', out.join('\n') + '\n');
  console.log('familydbg q=' + q + ' gens_with0=' + out.length);
  process.exit(0);
}
if (mode === 'dualcheck') {
  // Theorem A machine check: for EVERY pencil instance (r,x,S), the dual tuple
  // (root=x, x0'=r, T*-set = q lines through r in Pi_x avoiding x, minus the m_i of S)
  // yields the SAME point set. Instance-level, exhaustive.
  let instances = 0, dualOK = 0, bad = 0;
  const K = q * q + q - 1;
  const combos = (arr, k) => { const res = []; const rec = (start, cur) => { if (cur.length === k) { res.push(cur.slice()); return; } for (let i = start; i < arr.length; i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); } }; rec(0, []); return res; };
  // precompute per ordered pair (R, X): the q lines through X in Pi_R avoiding R, with Tm, m
  const pairLines = new Map(); // key R*NP+X -> [{Tm,m,minp}]
  for (let R = 0; R < NP; R++) {
    const PmR = PiMask[R];
    const PiR = [];
    for (let i = 0; i < NP; i++) if ((PmR[i >> 5] >>> (i & 31)) & 1) PiR.push(i);
    for (const X of PiR) {
      if (X === R) continue;
      const arr = [];
      for (const y of PiR) {
        if (y === X || y === R) continue;
        if (Bfv(reps[X], reps[y]) === 0) continue;
        const T = lineOfPair(X, y);
        if (T.includes(R)) throw new Error('dual line contains R');
        if (!T.every(p => (PmR[p >> 5] >>> (p & 31)) & 1)) throw new Error('dual line leaves plane');
        const key = T.join(',');
        if (arr.some(e => e.key === key)) continue;
        let m = PiMask[T[0]].slice();
        for (let t = 1; t < T.length; t++) { const mt = PiMask[T[t]]; for (let w = 0; w < Wn; w++) m[w] &= mt[w]; }
        const Tm = new Uint32Array(Wn);
        for (const p of T) Tm[p >> 5] |= 1 << (p & 31);
        arr.push({ Tm, m, key, minp: Math.min(...T) });
      }
      if (arr.length !== q) throw new Error('dual line count ' + arr.length);
      pairLines.set(R * NP + X, arr);
    }
  }
  // same instance enumeration as family, plus dual construction
  for (let r = 0; r < NP; r++) {
    const Pm = PiMask[r];
    const PiList = [];
    for (let i = 0; i < NP; i++) if ((Pm[i >> 5] >>> (i & 31)) & 1) PiList.push(i);
    const rbit = 1 << (r & 31), rword = r >> 5;
    for (const x of PiList) {
      if (x === r) continue;
      const entries = pairLines.get(r * NP + x);
      const dualEntries = pairLines.get(x * NP + r); // lines through r in Pi_x avoiding x
      const dualMin = new Set();
      const dualByKey = new Map();
      for (const e of dualEntries) { dualByKey.set(e.key, e); }
      for (let k = 1; k <= q - 1; k++) {
        for (const combo of combos(entries, k)) {
          // build W as in family
          const remT = new Uint32Array(Wn);
          for (const e of combo) for (let w = 0; w < Wn; w++) remT[w] |= e.Tm[w];
          const W = new Uint32Array(Wn);
          for (let w = 0; w < Wn; w++) W[w] = Pm[w] & ~remT[w];
          W[rword] &= ~rbit;
          for (const e of combo) for (let w = 0; w < Wn; w++) W[w] |= e.m[w];
          W[rword] &= ~rbit;
          let sz = 0; for (let w = 0; w < Wn; w++) sz += popcnt32(W[w] >>> 0);
          if (sz !== K) throw new Error('W size');
          instances++;
          // dual: T*-set = dualEntries minus the m-lines of combo.
          // identify each m_i (mask e.m is a line through r in Pi_x) among dualEntries
          const dualCombo = [];
          const usedM = new Set();
          for (const e of combo) {
            // find dual entry whose Tm equals e.m
            let found = -1;
            for (let di = 0; di < dualEntries.length; di++) {
              if (usedM.has(di)) continue;
              const de = dualEntries[di];
              let same = true;
              for (let w = 0; w < Wn; w++) if (de.Tm[w] !== e.m[w]) { same = false; break; }
              if (same) { found = di; break; }
            }
            if (found < 0) throw new Error('m_i not found among dual lines r=' + r + ' x=' + x);
            usedM.add(found);
          }
          for (let di = 0; di < dualEntries.length; di++) if (!usedM.has(di)) dualCombo.push(dualEntries[di]);
          if (dualCombo.length !== q - k) throw new Error('dual combo size');
          // build W* with root x, x0' = r
          const PmX = PiMask[x];
          const xbit = 1 << (x & 31), xword = x >> 5;
          const remT2 = new Uint32Array(Wn);
          for (const e of dualCombo) for (let w = 0; w < Wn; w++) remT2[w] |= e.Tm[w];
          const W2 = new Uint32Array(Wn);
          for (let w = 0; w < Wn; w++) W2[w] = PmX[w] & ~remT2[w];
          W2[xword] &= ~xbit;
          for (const e of dualCombo) for (let w = 0; w < Wn; w++) W2[w] |= e.m[w];
          W2[xword] &= ~xbit;
          let same = true;
          for (let w = 0; w < Wn; w++) if (W2[w] !== W[w]) { same = false; break; }
          if (same) dualOK++; else { bad++; if (bad <= 5) console.log('DUAL MISMATCH r=' + r + ' x=' + x + ' k=' + k); }
        }
      }
    }
  }
  console.log('dualcheck q=' + q + ' instances=' + instances + ' dual_equal=' + dualOK + ' mismatches=' + bad + (bad === 0 ? ' ALL_DUAL_OK' : ' FAILED'));
  process.exit(0);
}
throw new Error('unknown mode ' + mode);
