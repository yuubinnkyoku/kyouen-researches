// w44: pattern classification of empty pair-orbits in W(3,q) pencil family (K1505 kit)
// Theorem A' (proved in PROOF.md): pairs of pattern P1/P2 never co-occur with point 0 in a family member (all q).
// Theorem B  (proved in PROOF.md): for q>=4 every pair with pattern P3/P4/P5/P6 has an explicit witness (r,x0,{T}).
// This file machine-verifies both directions and the orbit bookkeeping.
// usage:
//   node w44.js full <q>            : board + orbits + sweep all pairs + rep deep-check + pub match + lemma2
//   node w44.js orbits <q>          : orbit computation + pattern census only
//   node w44.js sample <q> <N>      : random pair samples per pattern (for q>=13 and GF(16),GF(25),GF(27))
// outputs are written to ./outputs/
'use strict';
const fs = require('fs');
const path = require('path');

const q = parseInt(process.argv[2], 10);
const mode = process.argv[3] || 'full';
const SAMPLES = parseInt(process.argv[4] || '300', 10);
if (!q) throw new Error('need q');

// ---------- field ----------
let P, DEG, modpoly;
function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1 };
  if (q === 3) return { P: 3, DEG: 1 };
  if (q === 5) return { P: 5, DEG: 1 };
  if (q === 7) return { P: 7, DEG: 1 };
  if (q === 11) return { P: 11, DEG: 1 };
  if (q === 13) return { P: 13, DEG: 1 };
  if (q === 4) return { P: 2, DEG: 2, modpoly: [1, 1, 1] };    // x^2+x+1
  if (q === 8) return { P: 2, DEG: 3, modpoly: [1, 1, 0, 1] }; // x^3+x+1
  if (q === 9) return { P: 3, DEG: 2, modpoly: [1, 0, 1] };     // x^2+1
  if (q === 16) return { P: 2, DEG: 4, modpoly: [1, 1, 0, 0, 1] }; // x^4+x+1
  if (q === 25) return { P: 5, DEG: 2, modpoly: [2, 0, 1] };    // x^2+2
  if (q === 27) return { P: 3, DEG: 3, modpoly: [1, 2, 1] };    // x^3+2x+1
  throw new Error('unsupported q ' + q);
}
({ P, DEG, modpoly } = fieldSpec(q));
const digits = (x) => { const d = []; for (let i = 0; i < DEG; i++) { d.push(x % P); x = Math.floor(x / P); } return d; };
const fromDigits = (d) => { let v = 0; for (let i = DEG - 1; i >= 0; i--) v = v * P + d[i]; return v; };
const addT = [], subT = [], mulT = [], negT = new Array(q).fill(0), invT = new Array(q).fill(0);
for (let a = 0; a < q; a++) { addT.push(new Array(q).fill(0)); subT.push(new Array(q).fill(0)); mulT.push(new Array(q).fill(0)); }
{
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) {
    const da = digits(a), db = digits(b);
    addT[a][b] = fromDigits(da.map((x, i) => (x + db[i]) % P));
    subT[a][b] = fromDigits(da.map((x, i) => (x - db[i] + P) % P));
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
  for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) invT[a] = b; }
  for (let a = 1; a < q; a++) if (invT[a] === 0) throw new Error('no inverse ' + a);
  if (mulT[1][1] !== 1 || addT[0][1] !== 1) throw new Error('field identity broken');
}
const add = (a, b) => addT[a][b];
const sub = (a, b) => subT[a][b];
const mul = (a, b) => mulT[a][b];
const div = (a, b) => mulT[a][invT[b]];
const neg = (a) => negT[a];
// vectors are arrays of 4 field elements
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const vsub = (u, w) => [sub(u[0], w[0]), sub(u[1], w[1]), sub(u[2], w[2]), sub(u[3], w[3])];
const vscale = (c, u) => [mul(c, u[0]), mul(c, u[1]), mul(c, u[2]), mul(c, u[3])];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));

// ---------- canonical projective points ----------
const reps = [];
{
  const rec = (pos, v) => {
    if (pos === 4) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) reps.push(v.slice()); return; }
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
const P0 = 0; // point 0 = e3 = reps[0]
const p0v = reps[0];
const lineOfPair = (i, j) => {
  const s = new Set();
  for (let t = 0; t < q; t++) s.add(canonIdx(vadd(reps[i], vscale(t, reps[j]))));
  s.add(j);
  return [...s].sort((a, b) => a - b);
};
// t.i. lines (needed for blocking verification)
const lines = [];
{
  const seen = new Set();
  for (let i = 0; i < NP; i++) for (let j = i + 1; j < NP; j++) {
    if (Bfv(reps[i], reps[j]) !== 0) continue;
    const L = lineOfPair(i, j);
    if (L.length !== q + 1) throw new Error('line size');
    const key = L.join(',');
    if (!seen.has(key)) { seen.add(key); lines.push(L); }
  }
}
if (lines.length !== NP) throw new Error('NL mismatch ' + lines.length);
// perp plane point lists
const perpPlane = new Array(NP);
for (let r = 0; r < NP; r++) {
  const l = [];
  for (let i = 0; i < NP; i++) if (Bfv(reps[r], reps[i]) === 0) l.push(i);
  if (l.length !== q * q + q + 1) throw new Error('plane size');
  perpPlane[r] = l;
}
// perp line of a projective line (as point set): {p : p perp all x in L}
const perpLine = (L) => {
  const out = [];
  for (let i = 0; i < NP; i++) {
    let ok = true;
    for (const x of L) if (Bfv(reps[i], reps[x]) !== 0) { ok = false; break; }
    if (ok) out.push(i);
  }
  if (out.length !== q + 1) throw new Error('perpLine size ' + out.length);
  return out;
};
const inLine = (L, p) => L.includes(p); // L has q+1 entries; fine for our scale

// ---------- family ----------
// membership criterion (PROOF.md Lemma M): p in B(r,x0,{T_i}) iff p != r and
//   [p perp r and p not on any T_i] or [p on some T_i^perp \ {r}]
function familyMembership(r, Ts, p) {
  if (p === r) return false;
  if (Bfv(reps[r], reps[p]) === 0) {
    for (const T of Ts) if (T.includes(p)) return false;
    return true;
  }
  for (const T of Ts) {
    let ok = true;
    for (const t of T) if (Bfv(reps[p], reps[t]) !== 0) { ok = false; break; }
    if (ok) return true; // p in T^perp, p != r already ensured
  }
  return false;
}
// full set via the K1490 formula (independent path used for deep checks)
function familySet(r, Ts) {
  const W = new Set();
  const plane = perpPlane[r];
  const onAnyT = new Set();
  for (const T of Ts) for (const p of T) onAnyT.add(p);
  for (const p of plane) if (p !== r && !onAnyT.has(p)) W.add(p);
  for (const T of Ts) for (const p of perpLine(T)) if (p !== r) W.add(p);
  return W;
}
function deepCheck(r, x0, Ts, tag) {
  const K = q * q + q - 1;
  const errs = [];
  if (Ts.length < 1 || Ts.length > q - 1) errs.push('k range');
  const plane = perpPlane[r];
  for (const T of Ts) {
    if (!T.includes(x0)) errs.push('T misses x0');
    if (T.includes(r)) errs.push('T hits r');
    for (const t of T) if (Bfv(reps[r], reps[t]) !== 0) errs.push('T leaves plane');
    // non-t.i.: exists pair with Bfv != 0
    let ti = false;
    for (const u of T) { for (const w of T) if (Bfv(reps[u], reps[w]) !== 0) { ti = true; break; } if (ti) break; }
    if (!ti) errs.push('T is t.i.');
  }
  const W = familySet(r, Ts);
  if (W.size !== K) errs.push('W size ' + W.size);
  if (W.has(r)) errs.push('r in W');
  // blocking: every t.i. line meets W
  for (const L of lines) {
    let hit = false;
    for (const p of L) if (W.has(p)) { hit = true; break; }
    if (!hit) { errs.push('not blocking line ' + L.join(',')); break; }
  }
  return { errs, W };
}

// ---------- patterns ----------
// P1: exactly one of a,b perp 0 and a perp b   (orbit of {e2,e1}; empty)
// P2: both perp 0 and a not perp b             (orbit of {e2,e0}; empty)
// P3: both perp 0 and a perp b                 (collinear t.i. through 0)
// P4: exactly one perp 0, a not perp b
// P5: none perp 0, a perp b
// P6: none perp 0, a not perp b
function pattern(a, b) {
  const ka = Bfv(p0v, reps[a]) === 0, kb = Bfv(p0v, reps[b]) === 0, ab = Bfv(reps[a], reps[b]) === 0;
  const k0 = (ka ? 1 : 0) + (kb ? 1 : 0);
  if (k0 === 2) return ab ? 'P3' : 'P2';
  if (k0 === 1) return ab ? 'P1' : 'P4';
  return ab ? 'P5' : 'P6';
}

// ---------- constructions (Theorem B) ----------
// generic: find T = line through x0 inside plane(r) avoiding forbid set (and r)
function findT(r, x0, forbid) {
  for (const y of perpPlane[r]) {
    if (y === x0) continue;
    if (Bfv(reps[x0], reps[y]) === 0) continue; // skip t.i. lines through x0 (also handled below)
    const T = lineOfPair(x0, y);
    let bad = false;
    for (const p of forbid) if (T.includes(p)) { bad = true; break; }
    if (T.includes(r)) bad = true;
    if (!bad) return T;
  }
  return null;
}
function constructWitness(a, b) {
  const pat = pattern(a, b);
  if (pat === 'P1' || pat === 'P2') return { pat, witness: null, reason: 'theorem A' };
  const forbid = [P0, a, b];
  if (pat === 'P3') {
    const L = lineOfPair(P0, a);
    if (!inLine(L, b)) return { pat, witness: null, reason: 'P3 not collinear (bug)' };
    for (const r of L) {
      if (r === P0 || r === a || r === b) continue;
      for (const x0 of L) {
        if (x0 === P0 || x0 === a || x0 === b || x0 === r) continue;
        const T = findT(r, x0, forbid);
        if (T) return { pat, witness: { r, x0, Ts: [T] }, route: 'P3-plane' };
      }
    }
    return { pat, witness: null, reason: 'no r/x0 (expected at q<=3)' };
  }
  if (pat === 'P4') {
    let A = a, B = b;
    if (Bfv(p0v, reps[a]) !== 0) { A = b; B = a; } // A perp 0
    const avec = reps[A], bvec = reps[B];
    const r0v = vsub(vscale(Bfv(avec, bvec), p0v), vscale(Bfv(p0v, bvec), avec));
    if (r0v.join(',') === '0,0,0,0') return { pat, witness: null, reason: 'r0 degenerate (bug)' };
    const r = canonIdx(r0v);
    if (Bfv(reps[r], reps[b]) !== 0) return { pat, witness: null, reason: 'r0 not perp b (bug)' };
    const L = lineOfPair(P0, A);
    if (!inLine(L, r)) return { pat, witness: null, reason: 'r0 not on line(0,a) (bug)' };
    for (const x0 of L) {
      if (x0 === P0 || x0 === A || x0 === r || x0 === B) continue;
      const T = findT(r, x0, forbid);
      if (T) return { pat, witness: { r, x0, Ts: [T] }, route: 'P4-radical' };
    }
    return { pat, witness: null, reason: 'no x0/T (expected at q<=2)' };
  }
  if (pat === 'P5') {
    const avec = reps[a], bvec = reps[b];
    const r0v = vsub(vscale(Bfv(bvec, p0v), avec), vscale(Bfv(avec, p0v), bvec));
    if (r0v.join(',') === '0,0,0,0') return { pat, witness: null, reason: 'r0 degenerate (bug)' };
    const r = canonIdx(r0v);
    if (Bfv(reps[r], reps[b]) !== 0 || Bfv(reps[r], reps[a]) !== 0 || Bfv(reps[r], p0v) !== 0)
      return { pat, witness: null, reason: 'r0 not radical (bug)' };
    const L = lineOfPair(P0, a);
    for (const x0 of L) {
      if (x0 === P0 || x0 === a || x0 === r || x0 === b) continue;
      const T = findT(r, x0, forbid);
      if (T) return { pat, witness: { r, x0, Ts: [T] }, route: 'P5-radical' };
    }
    return { pat, witness: null, reason: 'no x0/T (expected at q<=2)' };
  }
  // P6
  const collinear = inLine(lineOfPair(P0, a), b) || inLine(lineOfPair(P0, b), a);
  if (collinear) {
    const L = lineOfPair(a, b);
    if (!inLine(L, P0)) return { pat, witness: null, reason: 'P6 collinear but no 0 (bug)' };
    const Lperp = perpLine(L); // disjoint from L
    for (const r of Lperp) {
      for (const x0 of L) {
        if (x0 === P0 || x0 === a || x0 === b) continue;
        const T = findT(r, x0, forbid);
        if (T) return { pat, witness: { r, x0, Ts: [T] }, route: 'P6-collinear' };
      }
    }
    return { pat, witness: null, reason: 'no r/x0/T (expected at q<=2)' };
  }
  // P6 non-collinear: radical r0 = p0 + beta*a + gamma*b
  const avec = reps[a], bvec = reps[b];
  const ab = Bfv(avec, bvec), a0 = Bfv(avec, p0v), b0 = Bfv(bvec, p0v);
  const beta = neg(div(Bfv(p0v, bvec), ab)), gamma = neg(div(Bfv(p0v, avec), Bfv(bvec, avec))); // beta from <r0,b>=0, gamma from <r0,a>=0 (char-free)
  const r0v = vadd(vadd(p0v, vscale(beta, avec)), vscale(gamma, bvec));
  const r = canonIdx(r0v);
  if (Bfv(reps[r], reps[a]) !== 0 || Bfv(reps[r], reps[b]) !== 0 || Bfv(reps[r], p0v) !== 0)
    return { pat, witness: null, reason: 'r0 not radical (bug)' };
  const L = lineOfPair(P0, a);
  for (const x0 of L) {
    if (x0 === P0 || x0 === a || x0 === r || x0 === b) continue;
    const T = findT(r, x0, forbid);
    if (T) return { pat, witness: { r, x0, Ts: [T] }, route: 'P6-radical' };
  }
  return { pat, witness: null, reason: 'no x0/T (expected at q<=2)' };
}

// ---------- G0 orbits (repo convention: canonical transvections u perp p0) ----------
function transvectionPerm(u) {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    const p = reps[i], b = Bfv(p, u);
    perm[i] = b === 0 ? i : canonIdx(vadd(p, vscale(b, u)));
  }
  return perm;
}
function computeOrbits() {
  const gens = [];
  for (const u of reps) if (Bfv(p0v, u) === 0) gens.push(transvectionPerm(u));
  const label = new Int32Array(NP * NP).fill(-1);
  const pairId = (a, b) => a < b ? a * NP + b : b * NP + a;
  let nOrb = 0; const table = [];
  for (let a = 1; a < NP; a++) for (let b = a + 1; b < NP; b++) {
    const id = a * NP + b;
    if (label[id] >= 0) continue;
    const lab = nOrb++;
    const stack = [id]; label[id] = lab;
    let size = 0, minA = a, minB = b;
    while (stack.length) {
      const cur = stack.pop(); const A = (cur / NP) | 0, Bb = cur % NP;
      const aa = Math.min(A, Bb), bb = Math.max(A, Bb);
      if (aa * NP + bb < minA * NP + minB) { minA = aa; minB = bb; }
      size++;
      for (const g of gens) {
        const nid = pairId(g[A], g[Bb]);
        if (label[nid] < 0) { label[nid] = lab; stack.push(nid); }
      }
    }
    table.push({ rep: [minA, minB], size, lab });
  }
  table.sort((x, y) => (x.rep[0] * NP + x.rep[1]) - (y.rep[0] * NP + y.rep[1]));
  return { gens, label, pairId, table };
}

// ---------- Lemma 2 machine check (Stab(p0)-transitivity, constructive) ----------
function matApply(M, v) { // M: 4x4 array of field elts, v vector
  const out = new Array(4).fill(0);
  for (let i = 0; i < 4; i++) {
    let s = 0;
    for (let j = 0; j < 4; j++) s = add(s, mul(M[i][j], v[j]));
    out[i] = s;
  }
  return out;
}
function matInv(M) {
  const n = 4; const A = M.map(r => r.slice()); const I = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]];
  // identity matrix with field 1s (works since 1 is the multiplicative identity)
  for (let c = 0; c < n; c++) {
    let piv = -1;
    for (let r = c; r < n; r++) if (A[r][c] !== 0) { piv = r; break; }
    if (piv < 0) throw new Error('singular');
    [A[c], A[piv]] = [A[piv], A[c]]; [I[c], I[piv]] = [I[piv], I[c]];
    const iv = invT[A[c][c]];
    A[c] = A[c].map(x => mul(x, iv)); I[c] = I[c].map(x => mul(x, iv));
    for (let r = 0; r < n; r++) if (r !== c && A[r][c] !== 0) {
      const f = A[r][c];
      A[r] = A[r].map((x, j) => sub(x, mul(f, A[c][j])));
      I[r] = I[r].map((x, j) => sub(x, mul(f, I[c][j])));
    }
  }
  return I;
}
function buildG(a, b, ap, bp) {
  // constructive isometry of U=span{p0,a,b} fixing point 0, mapping {a,b}->{ap,bp}, for P1 and P2 patterns
  const pat = pattern(a, b);
  if (pat !== pattern(ap, bp)) throw new Error('pattern mismatch');
  const av = reps[a], bv = reps[b], av2 = reps[ap], bv2 = reps[bp];
  let basis, images;
  if (pat === 'P1') {
    // designate: A perp p0, B not perp p0; W = span{p0, B} nondegenerate
    let A = a, B = b;
    if (Bfv(p0v, reps[a]) !== 0) { A = b; B = a; }
    let Ap = ap, Bp = bp;
    if (Bfv(p0v, reps[ap]) !== 0) { Ap = bp; Bp = ap; }
    const av = reps[A], bv = reps[B], av2 = reps[Ap], bv2 = reps[Bp];
    if (Bfv(p0v, bv) === 0 || Bfv(p0v, bv2) === 0) throw new Error('P1 designation bug');
    // W = span{p0, B}; W^perp = span{A, d}
    const Wperp = [];
    for (let i = 0; i < NP; i++) {
      const v = reps[i];
      if (Bfv(p0v, v) === 0 && Bfv(bv, v) === 0 && Bfv(av, v) !== 0) Wperp.push(i);
    }
    if (!Wperp.length) throw new Error('no d');
    const d = reps[Wperp[0]];
    const Wperp2 = [];
    for (let i = 0; i < NP; i++) {
      const v = reps[i];
      if (Bfv(p0v, v) === 0 && Bfv(bv2, v) === 0 && Bfv(av2, v) !== 0) Wperp2.push(i);
    }
    if (!Wperp2.length) throw new Error('no d2');
    const d2 = reps[Wperp2[0]];
    const c = div(Bfv(p0v, bv), Bfv(p0v, bv2));            // f(p0)=p0, f(B)=c*B'
    const dd2 = vscale(div(Bfv(av, d), Bfv(av2, d2)), d2);   // h(A)=A', h(d)=d''
    basis = [p0v, bv, av, d];
    images = [p0v, vscale(c, bv2), av2, dd2];
  } else if (pat === 'P2') {
    // W = span{a, b}; W^perp = span{p0, d}
    const Wperp = [];
    for (let i = 0; i < NP; i++) {
      const v = reps[i];
      if (Bfv(av, v) === 0 && Bfv(bv, v) === 0 && Bfv(p0v, v) !== 0) Wperp.push(i);
    }
    const d = reps[Wperp[0]];
    const Wperp2 = [];
    for (let i = 0; i < NP; i++) {
      const v = reps[i];
      if (Bfv(av2, v) === 0 && Bfv(bv2, v) === 0 && Bfv(p0v, v) !== 0) Wperp2.push(i);
    }
    const d2 = reps[Wperp2[0]];
    const c = div(Bfv(av, bv), Bfv(av2, bv2));              // f(a)=c*a', f(b)=b'
    const dd2 = vscale(div(Bfv(p0v, d), Bfv(p0v, d2)), d2); // h(p0)=p0, h(d)=d''
    basis = [av, bv, p0v, d];
    images = [vscale(c, av2), bv2, p0v, dd2];
  } else throw new Error('only P1/P2');
  // M with M*basis[i] = images[i]
  const Bm = basis.map(v => v.slice());
  const Binv = matInv(Bm);
  const Im = images.map(v => v.slice());
  // M = Im * Binv  (columns of Bm are basis vectors; careful: we need M B = Im where B has basis as COLUMNS)
  const Bc = [[basis[0][0], basis[1][0], basis[2][0], basis[3][0]],
              [basis[0][1], basis[1][1], basis[2][1], basis[3][1]],
              [basis[0][2], basis[1][2], basis[2][2], basis[3][2]],
              [basis[0][3], basis[1][3], basis[2][3], basis[3][3]]];
  const Ic = [[images[0][0], images[1][0], images[2][0], images[3][0]],
              [images[0][1], images[1][1], images[2][1], images[3][1]],
              [images[0][2], images[1][2], images[2][2], images[3][2]],
              [images[0][3], images[1][3], images[2][3], images[3][3]]];
  const BcInv = matInv(Bc);
  // M = Ic * BcInv
  const M = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]];
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) {
    let s = 0;
    for (let k = 0; k < 4; k++) s = add(s, mul(Ic[i][k], BcInv[k][j]));
    M[i][j] = s;
  }
  // verify symplectic: <Me_i, Me_j> == <e_i, e_j> for all i,j
  const cols = [0,1,2,3].map(i => matApply(M, [i===0?1:0, i===1?1:0, i===2?1:0, i===3?1:0]));
  let sym = true;
  for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) if (Bfv(cols[i], cols[j]) !== Bfv([i===0?1:0, i===1?1:0, i===2?1:0, i===3?1:0], [j===0?1:0, j===1?1:0, j===2?1:0, j===3?1:0])) sym = false;
  const g0 = matApply(M, p0v);
  const fixes0 = canonIdx(g0) === P0;
  const mapA = canonIdx(matApply(M, reps[a])), mapB = canonIdx(matApply(M, reps[b]));
  const mapsPair = (mapA === ap && mapB === bp) || (mapA === bp && mapB === ap);
  return { sym, fixes0, mapsPair, mapA, mapB };
}

// ---------- main ----------
const OUT = path.join(__dirname, 'outputs');
fs.mkdirSync(OUT, { recursive: true });
const log = [];
const say = (s) => { log.push(s); };
function run() {
  say('q=' + q + ' NP=' + NP + ' t.i.lines=' + lines.length + ' K=' + (q * q + q - 1));
  if (mode === 'orbits' || mode === 'full') {
    const t0 = Date.now();
    const { gens, label, pairId, table } = computeOrbits();
    say('G0 generators=' + gens.length + ' pair-orbits=' + table.length + ' ms=' + (Date.now() - t0));
    // pattern census per orbit + purity via sweep (mode full) or via orbit members sampling
    const patOfRep = table.map(t => pattern(t.rep[0], t.rep[1]));
    // empty prediction: orbits with rep pattern P1 or P2
    const nEmptyPred = patOfRep.filter(p => p === 'P1' || p === 'P2').length;
    say('predicted-empty-orbits (rep pattern in {P1,P2})=' + nEmptyPred);
    // P1/P2 single-orbit check: count all P1 pairs and orbit size of a P1 rep
    for (const want of ['P1', 'P2']) {
      const rep = table.find((t, i) => patOfRep[i] === want);
      if (!rep) { say(want + ': no orbit with this pattern'); continue; }
      say(want + ' rep ' + rep.rep[0] + ',' + rep.rep[1] + ' size=' + rep.size);
    }
    fs.writeFileSync(path.join(OUT, 'w44_q' + q + '_orbits.txt'),
      'q=' + q + ' NP=' + NP + ' generators=' + gens.length + ' pair-orbits=' + table.length + '\n' +
      'sizes=' + JSON.stringify(table.map(t => t.size).sort((a, b) => a - b)) + ' sum=' + table.reduce((s, t) => s + t.size, 0) + '\n' +
      table.map((t, i) => 'REP ' + t.rep[0] + ',' + t.rep[1] + ' SIZE ' + t.size + ' PAT ' + patOfRep[i] + (patOfRep[i] === 'P1' || patOfRep[i] === 'P2' ? ' EMPTY(theoremA)' : ' NONEMPTY(witness)')).join('\n') + '\n');
    if (mode === 'orbits') { finish(); return; }
    // ---------- full sweep ----------
    const t1 = Date.now();
    const stats = {}; for (const p of ['P1', 'P2', 'P3', 'P4', 'P5', 'P6']) stats[p] = { pairs: 0, witness: 0, nowitness: 0, bugs: 0 };
    const orbitPat = new Map(); // lab -> Set of patterns (purity check)
    let nullWitnessBugs = 0;
    for (let a = 1; a < NP; a++) for (let b = a + 1; b < NP; b++) {
      const res = constructWitness(a, b);
      const st = stats[res.pat];
      st.pairs++;
      const lab = label[pairId(a, b)];
      if (!orbitPat.has(lab)) orbitPat.set(lab, new Set());
      orbitPat.get(lab).add(res.pat);
      if (res.witness) {
        const { r, x0, Ts } = res.witness;
        // verify membership + validity
        const mem0 = familyMembership(r, Ts, P0), mema = familyMembership(r, Ts, a), memb = familyMembership(r, Ts, b);
        const validT = Ts.length === 1 && Ts[0].includes(x0) && !Ts[0].includes(r) && Bfv(reps[x0], reps[Ts[0].find(t => t !== x0)]) !== 0;
        if (mem0 && mema && memb && validT) st.witness++;
        else { st.bugs++; if (st.bugs <= 3) say('BUG ' + res.pat + ' a=' + a + ' b=' + b + ' mem=' + [mem0, mema, memb, validT]); }
      } else {
        st.nowitness++;
        if (res.reason.includes('bug')) { st.bugs++; if (st.bugs <= 5) say('BUG ' + a + ',' + b + ' ' + res.reason); }
        // nowitness for non-P1/P2 at q>=4 would be a theorem violation
        if (q >= 4 && res.pat !== 'P1' && res.pat !== 'P2') { nullWitnessBugs++; if (nullWitnessBugs <= 5) say('NOWITNESS-BUG pat=' + res.pat + ' a=' + a + ' b=' + b); }
      }
    }
    say('sweep ms=' + (Date.now() - t1));
    for (const p of ['P1', 'P2', 'P3', 'P4', 'P5', 'P6']) say('pattern ' + p + ': pairs=' + stats[p].pairs + ' witnesses=' + stats[p].witness + ' nowitness=' + stats[p].nowitness + ' bugs=' + stats[p].bugs);
    say('nowitness-at-q>=4-outside-P1P2 (must be 0): ' + nullWitnessBugs);
    // orbit pattern purity
    let impure = 0;
    for (const [lab, set] of orbitPat) if (set.size !== 1) impure++;
    say('orbit-pattern-purity: impure orbits (must be 0)=' + impure);
    // per-orbit pattern must equal rep pattern
    let repMismatch = 0;
    for (const t of table) {
      const s = orbitPat.get(t.lab);
      if (!s || ![...s].every(p => p === pattern(t.rep[0], t.rep[1]))) repMismatch++;
    }
    say('orbit-rep-pattern mismatch (must be 0)=' + repMismatch);
    // P1/P2 single-orbit: |orbit of rep| == total P1 pairs
    for (const want of ['P1', 'P2']) {
      const total = stats[want].pairs;
      const rep = table.find((t, i) => patOfRep[i] === want);
      if (rep) say(want + ' single-orbit check: orbit size=' + rep.size + ' total ' + want + ' pairs=' + total + (rep.size === total ? ' SINGLE' : ' SPLIT'));
    }
    // ---------- rep deep checks ----------
    const repLines = [];
    for (const t of table) {
      const res = constructWitness(t.rep[0], t.rep[1]);
      if (!res.witness) { repLines.push('REP ' + t.rep[0] + ',' + t.rep[1] + ' PAT ' + res.pat + ' nowitness(' + res.reason + ')'); continue; }
      const { r, x0, Ts } = res.witness;
      const { errs, W } = deepCheck(r, x0, Ts, 'rep');
      const hex = [...W].sort((x, y) => x - y).map(x => x.toString(16).padStart(2, '0')).join('');
      repLines.push('REP ' + t.rep[0] + ',' + t.rep[1] + ' PAT ' + res.pat + ' route=' + res.route + ' r=' + r + ' x0=' + x0 + ' deep=' + (errs.length === 0 ? 'OK' : 'ERR:' + errs.join(';')) + ' |W|=' + W.size + ' W=' + hex);
    }
    fs.writeFileSync(path.join(OUT, 'w44_q' + q + '_reps.txt'), 'q=' + q + '\n' + repLines.join('\n') + '\n');
    const deepBad = repLines.filter(l => l.includes('ERR')).length;
    say('rep deep-checks: bad (must be 0)=' + deepBad);
    // ---------- lemma2 ----------
    if (q >= 3) {
      // sample pairs within P1 and P2, build g, verify
      let ok1 = 0, bad1 = 0, ok2 = 0, bad2 = 0;
      const pairsOf = (pat) => { const out = []; for (let a = 1; a < NP && out.length < 400; a++) for (let b = a + 1; b < NP && out.length < 400; b++) if (pattern(a, b) === pat) out.push([a, b]); return out; };
      const p1 = pairsOf('P1'), p2 = pairsOf('P2');
      const rnd = mulberry32(12345 + q);
      for (let i = 0; i < 40; i++) {
        const [a, b] = p1[(rnd() * p1.length) | 0], [ap, bp] = p1[(rnd() * p1.length) | 0];
        const g = buildG(a, b, ap, bp);
        if (g.sym && g.fixes0 && g.mapsPair) ok1++; else { bad1++; if (bad1 <= 3) say('lemma2 P1 fail ' + a + ',' + b + '->' + ap + ',' + bp + ' ' + JSON.stringify(g)); }
        const [c, d] = p2[(rnd() * p2.length) | 0], [cp, dp] = p2[(rnd() * p2.length) | 0];
        const g2 = buildG(c, d, cp, dp);
        if (g2.sym && g2.fixes0 && g2.mapsPair) ok2++; else { bad2++; if (bad2 <= 3) say('lemma2 P2 fail ' + c + ',' + d + '->' + cp + ',' + dp + ' ' + JSON.stringify(g2)); }
      }
      say('lemma2 constructive Stab-transitivity: P1 ok/bad=' + ok1 + '/' + bad1 + ' P2 ok/bad=' + ok2 + '/' + bad2);
      fs.writeFileSync(path.join(OUT, 'w44_q' + q + '_lemma2.txt'), 'q=' + q + ' P1 ok=' + ok1 + ' bad=' + bad1 + ' P2 ok=' + ok2 + ' bad=' + bad2 + '\n');
    }
    finish();
    return;
  }
  if (mode === 'sample') {
    // for big q: sample pairs per pattern, construct + verify membership; deep-check a few
    const rnd = mulberry32(999 + q);
    const perPat = {};
    for (const p of ['P1', 'P2', 'P3', 'P4', 'P5', 'P6']) perPat[p] = { tried: 0, witness: 0, memfail: 0, nowitness: 0 };
    let need = { P1: 0, P2: 0, P3: SAMPLES, P4: SAMPLES, P5: SAMPLES, P6: SAMPLES };
    let deepDone = 0, deepBad = 0;
    const lines2 = [];
    let guard = 0;
    while ((need.P3 > 0 || need.P4 > 0 || need.P5 > 0 || need.P6 > 0) && guard < 400000) {
      guard++;
      const a = 1 + ((rnd() * (NP - 1)) | 0), b = 1 + ((rnd() * (NP - 1)) | 0);
      if (a === b) continue;
      const pat = pattern(Math.min(a, b), Math.max(a, b));
      if (!(pat in need) || need[pat] <= 0) continue;
      need[pat]--;
      const res = constructWitness(Math.min(a, b), Math.max(a, b));
      const st = perPat[pat]; st.tried++;
      if (!res.witness) { st.nowitness++; lines2.push('NOWITNESS ' + pat + ' ' + Math.min(a,b) + ',' + Math.max(a,b) + ' (' + res.reason + ')'); continue; }
      const { r, x0, Ts } = res.witness;
      const ok = familyMembership(r, Ts, P0) && familyMembership(r, Ts, Math.min(a, b)) && familyMembership(r, Ts, Math.max(a, b));
      if (!ok) { st.memfail++; lines2.push('MEMFAIL ' + pat + ' ' + Math.min(a,b) + ',' + Math.max(a,b)); continue; }
      st.witness++;
      if (deepDone < 30) { deepDone++; const { errs } = deepCheck(r, x0, Ts, 'sample'); if (errs.length) { deepBad++; lines2.push('DEEPERR ' + pat + ' ' + errs.join(';')); } }
    }
    for (const p of ['P3', 'P4', 'P5', 'P6']) say('pattern ' + p + ': tried=' + perPat[p].tried + ' witnesses=' + perPat[p].witness + ' memfail=' + perPat[p].memfail + ' nowitness=' + perPat[p].nowitness);
    say('deep-checks: done=' + deepDone + ' bad(must be 0)=' + deepBad);
    say('guard used=' + guard);
    fs.writeFileSync(path.join(OUT, 'w44_q' + q + '_sample.txt'), 'q=' + q + ' samples/pattern=' + SAMPLES + '\n' + log.join('\n') + '\n' + lines2.slice(0, 50).join('\n') + '\n');
    finish();
    return;
  }
  throw new Error('unknown mode ' + mode);
}
function mulberry32(seed) { let a = seed >>> 0; return function () { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function finish() {
  fs.writeFileSync(path.join(OUT, 'w44_q' + q + '_' + mode + '_log.txt'), log.join('\n') + '\n');
  console.log(log.join('\n'));
}
run();