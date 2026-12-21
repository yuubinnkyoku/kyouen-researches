// w59: split triple families for the kyouen G0 action (successor of w58 / K1531).
// Setting (identical to w57/w58): V = F_q^4, B(u,w) = u0 w2 + u1 w3 - u2 w0 - u3 w1 (alternating),
// p0 = e3, H = p0^perp = {x1=0}, G0 = {g in Sp(4,q) : g p0 = p0}, |G0| = q^4 (q^2-1).
// w58 classified triples entirely inside H (K1531, families F1..F6).  w59 handles the
// "split" families that w58/K1531 left open: triples with at least one point outside H.
//
// Modes:
//   node w59.js e1 <q>      : triples with exactly one external (H-outside) point.
//                             Invariant dictionary: {p0 in pair?} / {H-pair same direction?} /
//                             perpendicular count (# of H-points y with B(x~,y)=0).
//                             Full predictions (orbit counts, sizes, stabilizer orders)
//                             from the transport theorem x~ -> e1, S = SL(2,q) on H:
//                             asserted. Invariant<->orbit bijections asserted for s0/d0.
//   node w59.js census <q>  : whole-space triple census by nExt (0/1/2/3).  nExt=2,3 keys
//                             include the c-class refinements (B(x~,x~') up to +-) and are
//                             EXPERIMENTAL (no completeness proof claimed; residual splits
//                             are recorded as open).  Memory: O(NP^3); use q<=7.
'use strict';
const fs = require('fs');
const path = require('path');

const MODE = process.argv[2];
const q = parseInt(process.argv[3], 10);

// ---------- field ----------
let P, DEG, modpoly;
function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1 };
  if (q === 3) return { P: 3, DEG: 1 };
  if (q === 5) return { P: 5, DEG: 1 };
  if (q === 7) return { P: 7, DEG: 1 };
  if (q === 11) return { P: 11, DEG: 1 };
  if (q === 13) return { P: 13, DEG: 1 };
  if (q === 4) return { P: 2, DEG: 2, modpoly: [1, 1, 1] };
  if (q === 8) return { P: 2, DEG: 3, modpoly: [1, 1, 0, 1] };
  if (q === 9) return { P: 3, DEG: 2, modpoly: [1, 0, 1] };
  if (q === 16) return { P: 2, DEG: 4, modpoly: [1, 1, 0, 0, 1] };
  if (q === 25) return { P: 5, DEG: 2, modpoly: [2, 0, 1] };
  if (q === 27) return { P: 3, DEG: 3, modpoly: [1, 2, 0, 1] };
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
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const vsub = (u, w) => [sub(u[0], w[0]), sub(u[1], w[1]), sub(u[2], w[2]), sub(u[3], w[3])];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));
const veq = (u, w) => u[0] === w[0] && u[1] === w[1] && u[2] === w[2] && u[3] === w[3];
const p0v = [0, 0, 0, 1];

// ---------- projective points ----------
function buildPoints() {
  const reps = [];
  const rec = (pos, v) => {
    if (pos === 4) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) reps.push(v.slice()); return; }
    for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); }
  };
  rec(0, [0, 0, 0, 0]);
  const NP = reps.length;
  if (NP !== q * q * q + q * q + q + 1) throw new Error('NP mismatch');
  const ridx = new Map();
  for (let i = 0; i < NP; i++) ridx.set(reps[i].join(','), i);
  const canonIdx = (vin) => {
    const v = [vin[0], vin[1], vin[2], vin[3]];
    let k = 0; while (v[k] === 0) k++;
    if (v[k] !== 1) { const iv = invT[v[k]]; for (let i = 0; i < 4; i++) v[i] = mulT[v[i]][iv]; }
    return ridx.get(v.join(','));
  };
  return { reps, NP, canonIdx };
}
function transvectionPerm(u, reps, NP, canonIdx) {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) {
    const p = reps[i], b = Bfv(p, u);
    perm[i] = b === 0 ? i : canonIdx(vadd(p, [mul(b, u[0]), mul(b, u[1]), mul(b, u[2]), mul(b, u[3])]));
  }
  return perm;
}
// G0 generators: transvections tau_u for all projective u in H (B(p0,u)=0).
// (tau_p0 = identity on the nose? no: tau_p0 fixes p0 and is in G0; included.)
function g0Gens(reps, NP, canonIdx) {
  const gens = [];
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) gens.push(transvectionPerm(reps[i], reps, NP, canonIdx));
  return gens;
}

// ---------- Schreier-Sims order (deterministic, from w58) ----------
function schreierSimsOrder(gens, n) {
  const levels = [];
  const identity = new Int32Array(n); for (let x = 0; x < n; x++) identity[x] = x;
  const permComp = (f, g) => { const r = new Int32Array(n); for (let x = 0; x < n; x++) r[x] = f[g[x]]; return r; };
  const permInv = (f) => { const r = new Int32Array(n); for (let x = 0; x < n; x++) r[f[x]] = x; return r; };
  const permEq = (f, g) => { for (let x = 0; x < n; x++) if (f[x] !== g[x]) return false; return true; };
  function buildLevel(gs) {
    let base = -1;
    outer: for (let x = 0; x < n; x++) { for (const g of gs) if (g[x] !== x) { base = x; break outer; } }
    if (base < 0) return { base: -1, gens: gs, orbit: null, trans: null };
    const orbit = new Map(); const trans = new Map();
    orbit.set(base, true); trans.set(base, identity);
    const queue = [base];
    while (queue.length) {
      const x = queue.shift();
      for (const g of gs) {
        const y = g[x];
        if (!orbit.has(y)) { orbit.set(y, true); trans.set(y, permComp(g, trans.get(x))); queue.push(y); }
      }
    }
    return { base, gens: gs, orbit, trans };
  }
  levels.push(buildLevel(gens.slice()));
  const queue = [];
  function pushSchreiers(i) {
    const L = levels[i];
    if (!L || L.base < 0) return;
    for (const [x] of L.orbit) {
      for (const g of L.gens) {
        const y = g[x];
        const ux = L.trans.get(x), uy = L.trans.get(y);
        queue.push([i + 1, permComp(permInv(uy), permComp(g, ux))]);
      }
    }
  }
  pushSchreiers(0);
  let ops = 0;
  while (queue.length) {
    const [startLevel, h] = queue.shift();
    if (++ops > 50000000) throw new Error('ss ops guard');
    let cur = h, failLevel = -1;
    for (let l = startLevel; l < levels.length; l++) {
      const L = levels[l];
      if (!L || L.base < 0) break;
      const y = cur[L.base];
      if (!L.orbit.has(y)) { failLevel = l; break; }
      cur = permComp(permInv(L.trans.get(y)), cur);
    }
    if (failLevel < 0 && permEq(cur, identity)) continue;
    const lv = failLevel < 0 ? levels.length : failLevel;
    while (levels.length < lv) levels.push(null);
    const oldGens = (levels[lv] && levels[lv].gens) ? levels[lv].gens.slice() : [];
    levels[lv] = buildLevel(oldGens.concat([cur]));
    levels.length = lv + 1;
    for (let qi = queue.length - 1; qi >= 0; qi--) if (queue[qi][0] > lv + 1) queue.splice(qi, 1);
    pushSchreiers(lv);
  }
  let order = 1n;
  for (const L of levels) { if (!L || L.base < 0) continue; order = order * BigInt(L.orbit.size); }
  return { order };
}

// ---------- shared setup ----------
const { reps, NP, canonIdx } = buildPoints();
const gens = g0Gens(reps, NP, canonIdx);
const G0ORDER = schreierSimsOrder(gens, NP).order;
const EXPECT = BigInt(q) ** 4n * (BigInt(q) ** 2n - 1n);
if (G0ORDER !== EXPECT) throw new Error('|G0| mismatch ' + G0ORDER);

// external (outside H) points: rep[1] !== 0.  normalized lift x~ with x1 = 1 (B(p0,x~) = -1).
const extIdx = [];            // local ext index -> global point index
const g2ext = new Int32Array(NP).fill(-1);
const extLift = [];           // local ext index -> [x0,1,x2,x3]
for (let i = 0; i < NP; i++) if (reps[i][1] !== 0) { g2ext[i] = extIdx.length; extIdx.push(i); extLift.push(null); }
for (let X = 0; X < extIdx.length; X++) {
  const r = reps[extIdx[X]];
  const iv = invT[r[1]];
  extLift[X] = [mul(r[0], iv), 1, mul(r[2], iv), mul(r[3], iv)];
}
// H points: local index 0..NH-2 = (d,h), NH-1 = p0.  matches w58 convention.
const p0i = (() => { for (let i = 0; i < NP; i++) if (veq(reps[i], p0v)) return i; throw new Error('p0'); })();
const dirs = [];
for (let s = 0; s < q; s++) dirs.push([1, s]);
dirs.push([0, 1]);
const ND = q + 1;
const NH = ND * q + 1;
const P0L = ND * q;
const hLoc = new Int32Array(NH);       // H local -> global
{
  let li = 0;
  for (let d = 0; d < ND; d++) for (let h = 0; h < q; h++) hLoc[d * q + h] = canonIdx([dirs[d][0], 0, dirs[d][1], h]);
  hLoc[P0L] = p0i;
}
const g2h = new Int32Array(NP).fill(-1);
for (let i = 0; i < NH; i++) g2h[hLoc[i]] = i;
{
  let cnt = 0;
  for (let i = 0; i < NP; i++) if (reps[i][1] === 0) { cnt++; if (g2h[i] < 0) throw new Error('H point missing'); }
  if (cnt !== NH) throw new Error('H count');
}
// H-local helpers
const dirOf = (l) => (l === P0L ? -1 : (l / q) | 0);
const hOf = (l) => (l === P0L ? 0 : l % q);
const isP0L = (l) => l === P0L;
// B(x~, y) for H point y by local index (uses canonical rep)
function bxH(xlift, hl) { return Bfv(xlift, reps[hLoc[hl]]); }
// local perms for the E1 space: ext perm and H perm per generator
const ePermArr = gens.map((g) => { const r = new Int32Array(extIdx.length); for (let X = 0; X < extIdx.length; X++) r[X] = g2ext[g[extIdx[X]]]; return r; });
const hPermArr = gens.map((g) => { const r = new Int32Array(NH); for (let i = 0; i < NH; i++) r[i] = g2h[g[hLoc[i]]]; return r; });

// ---------- E1 family classification (invariant dictionary) ----------
// key: 'p0'+pp | 's'+pp | 'd'+pp, pp = # of H-pair points y with B(x~,y)=0
function famE1(X, a, b) {
  const xl = extLift[X];
  if (isP0L(a) || isP0L(b)) {
    const y = isP0L(a) ? b : a;
    const pp = bxH(xl, y) === 0 ? 1 : 0;
    return 'p0' + pp;
  }
  const sd = dirOf(a) === dirOf(b);
  let pp = 0;
  if (bxH(xl, a) === 0) pp++;
  if (bxH(xl, b) === 0) pp++;
  if (sd) {
    if (pp === 2) throw new Error('s2 impossible');
    return 's' + pp;
  }
  return 'd' + pp;
}
// invariant class for s0: rho = B(x~,y)/B(x~,z) up to inversion (both nonzero)
function rhoClass(X, a, b) {
  const xl = extLift[X];
  const r1 = bxH(xl, a), r2 = bxH(xl, b);
  if (r1 === 0 || r2 === 0) throw new Error('rho zero');
  const rho = div(r1, r2);
  const inv_rho = div(r2, r1);
  return rho <= inv_rho ? rho : inv_rho;
}
// invariant class for d0: Delta = B(x~,y)B(x~,z)/B(y,z) up to sign (all nonzero)
function deltaClass(X, a, b) {
  const xl = extLift[X];
  const r1 = bxH(xl, a), r2 = bxH(xl, b);
  const b12 = Bfv(reps[hLoc[a]], reps[hLoc[b]]);
  if (r1 === 0 || r2 === 0 || b12 === 0) throw new Error('delta zero');
  const D = div(mul(r1, r2), b12);
  const nD = negT[D];
  return D <= nD ? D : nD;
}

// ---------- E1 mode ----------
function runE1() {
  const t0 = Date.now();
  const NX = extIdx.length;
  if (NX !== q * q * q) throw new Error('NX');
  const OUT = [];
  const say = (s) => { OUT.push(s); console.log(s); };
  say('w59 e1 q=' + q + ' NP=' + NP + ' NX=' + NX + ' NH=' + NH + ' |G0|=' + G0ORDER);
  // enumerate E1 triples in local space: id = (X*NH + a)*NH + b, a<b
  const famIds = new Map();
  let total = 0;
  for (let X = 0; X < NX; X++) {
    const base = X * NH * NH;
    for (let a = 0; a < NH; a++) {
      const row = base + a * NH;
      for (let b = a + 1; b < NH; b++) {
        const f = famE1(X, a, b);
        let arr = famIds.get(f);
        if (!arr) { arr = []; famIds.set(f, arr); }
        arr.push(row + b);
        total++;
      }
    }
  }
  const expTotal = NX * (NH * (NH - 1) / 2);
  say('E1 triples total=' + total + ' expected=' + expTotal + ' ok=' + (total === expTotal));
  if (total !== expTotal) throw new Error('total');
  // predictions
  const C2 = (n) => n * (n - 1) / 2;
  const odd = q % 2 === 1;
  const pred = {
    p00: { size: NX * (q * q - 1), orbits: 1, stab: q, sizes: { [NX * (q * q - 1)]: 1 } },
    p01: { size: NX * (q + 1), orbits: 1, stab: q * (q - 1), sizes: { [NX * (q + 1)]: 1 } },
    s1: { size: NX * (q * q - 1), orbits: 1, stab: q, sizes: { [NX * (q * q - 1)]: 1 } },
    s0: null, d2: { size: NX * (q + 1) * q / 2, orbits: 1, stab: 2 * (q - 1), sizes: { [NX * (q + 1) * q / 2]: 1 } },
    d1: { size: NX * (q + 1) * q * (q - 1), orbits: 1, stab: 1, sizes: { [NX * (q + 1) * q * (q - 1)]: 1 } },
    d0: null,
  };
  // s0: heights both nonzero, distinct, same direction. rho in F_q*\{1} up to inversion.
  {
    const sz = NX * (q + 1) * (q - 1) * (q - 2) / 2;
    const classes = [];
    for (let r = 1; r < q; r++) {
      if (r === 1) continue;
      const ir = div(1, r);
      if (ir < r) continue; // representative r of {r, 1/r}
      classes.push(r);
    }
    const orbits = classes.length;
    const sizes = {};
    if (odd && invT[1] !== undefined) {
      // rho=-1 class (fixed by inversion) has half-size orbit
      let hasMinusOne = false;
      for (const r of classes) if (mul(r, r) === 1) hasMinusOne = true;
      for (const r of classes) {
        if (mul(r, r) === 1) sizes[NX * (q + 1) * (q - 1) / 2] = (sizes[NX * (q + 1) * (q - 1) / 2] || 0) + 1;
        else sizes[NX * (q + 1) * (q - 1)] = (sizes[NX * (q + 1) * (q - 1)] || 0) + 1;
      }
      if (!hasMinusOne) throw new Error('expect -1 class for odd q');
    } else {
      sizes[NX * (q + 1) * (q - 1)] = orbits;
    }
    pred.s0 = { size: sz, orbits, stab: null, sizes };
  }
  // d0: Delta in F_q* up to sign.
  {
    const sz = NX * ((q + 1) * q / 2) * (q - 1) * (q - 1);
    let orbits;
    const sizes = {};
    if (odd) { orbits = (q - 1) / 2; sizes[NX * (q + 1) * q * (q - 1)] = orbits; }
    else { orbits = q - 1; sizes[NX * (q + 1) * q * (q - 1) / 2] = orbits; }
    pred.d0 = { size: sz, orbits, stab: null, sizes };
  }
  // BFS machinery over local E1 space
  const MAXID = NX * NH * NH;
  const visited = new Uint8Array(MAXID);
  const infam = new Uint8Array(MAXID);
  function bfs(famKey, ids) {
    for (const id of ids) infam[id] = 1;
    const orbits = [];
    const stack = new Int32Array(Math.max(1, ids.length));
    for (const id0 of ids) {
      if (visited[id0]) continue;
      let sp = 0; stack[sp++] = id0; visited[id0] = 1; let count = 0;
      while (sp) {
        const cur = stack[--sp]; count++;
        const X = (cur / (NH * NH)) | 0;
        const a = ((cur / NH) | 0) % NH;
        const b = cur % NH;
        for (let gi = 0; gi < gens.length; gi++) {
          const eP = ePermArr[gi], hP = hPermArr[gi];
          const X2 = eP[X];
          let a2 = hP[a], b2 = hP[b];
          if (a2 > b2) { const t = a2; a2 = b2; b2 = t; }
          const nid = (X2 * NH + a2) * NH + b2;
          if (!visited[nid]) {
            if (!infam[nid]) throw new Error('family impure fam=' + famKey);
            visited[nid] = 1; stack[sp++] = nid;
          }
        }
      }
      orbits.push(count);
    }
    for (const id of ids) { infam[id] = 0; visited[id] = 0; }
    orbits.sort((x, y) => x - y);
    return orbits;
  }
  // per-family check
  let allOK = true;
  const orderOf = ['p00', 'p01', 's1', 's0', 'd2', 'd1', 'd0'];
  const famByKey = {};
  for (const [f, arr] of famIds) famByKey[f] = arr;
  for (const key of orderOf) {
    const arr = famByKey[key] || [];
    const p = pred[key];
    const count = arr.length;
    const cntOK = count === p.size;
    if (!cntOK) allOK = false;
    if (count === 0) {
      if (p.size !== 0) throw new Error('empty but predicted nonzero ' + key);
      say(key + ': count=0 (predicted 0) OK');
      continue;
    }
    const orbits = bfs(key, arr);
    const sizes = {};
    for (const o of orbits) sizes[o] = (sizes[o] || 0) + 1;
    const orbOK = orbits.length === p.orbits;
    const sizeOK = JSON.stringify(sizes) === JSON.stringify(p.sizes);
    const stabOK = orbits.every((sz) => G0ORDER % BigInt(sz) === 0n);
    const stabs = orbits.map((sz) => (G0ORDER / BigInt(sz)).toString());
    const stabOK2 = p.stab === null || orbits.every((sz) => Number(G0ORDER / BigInt(sz)) === p.stab);
    if (!orbOK || !sizeOK || !stabOK || !stabOK2) allOK = false;
    say(key + ': count=' + count + ' (pred ' + p.size + (cntOK ? ' OK' : ' MISMATCH') + ') orbits=' + orbits.length + ' (pred ' + p.orbits + (orbOK ? ' OK' : ' MISMATCH') + ') sizes=' + JSON.stringify(sizes) + ' (pred ' + JSON.stringify(p.sizes) + (sizeOK ? ' OK' : ' MISMATCH') + ') stab=' + stabs.join(',') + ' stabOK=' + (stabOK && stabOK2));
  }
  // invariant bijection checks: s0 (rho class), d0 (Delta class)
  for (const [key, clsFn] of [['s0', rhoClass], ['d0', deltaClass]]) {
    const arr = famByKey[key] || [];
    if (!arr.length) continue;
    const byCls = new Map();
    for (const id of arr) {
      const X = (id / (NH * NH)) | 0;
      const a = ((id / NH) | 0) % NH;
      const b = id % NH;
      const c = clsFn(X, a, b);
      if (!byCls.has(c)) byCls.set(c, []);
      byCls.get(c).push(id);
    }
    const clsOrbits = [...byCls.keys()].sort((x, y) => x - y).map((c) => bfs(key, byCls.get(c)));
    const totOrb = clsOrbits.reduce((s, o) => s + o.length, 0);
    const globalOrb = bfs(key, arr).length;
    const bijOK = clsOrbits.every((o) => o.length === 1) && totOrb === globalOrb;
    if (!bijOK) allOK = false;
    say(key + ': classes=' + byCls.size + ' per-class orbits=' + JSON.stringify(clsOrbits.map((o) => o.length)) + ' class-counts=' + JSON.stringify([...byCls.entries()].sort((x, y) => x[0] - y[0]).map((e) => e[1].length)) + ' bijection=' + (bijOK ? 'OK' : 'FAIL'));
  }
  say('RESULT w59 e1 q=' + q + ': ' + (allOK ? 'ALL PASS' : 'FAIL') + ' ms=' + (Date.now() - t0));
  return { ok: allOK, out: OUT };
}

// ---------- census mode ----------
function runCensus() {
  const t0 = Date.now();
  const OUT = [];
  const say = (s) => { OUT.push(s); console.log(s); };
  say('w59 census q=' + q + ' NP=' + NP + ' |G0|=' + G0ORDER);
  // global det4
  function det4(a, b, c, d) {
    const m = [a, b, c, d].map((v) => v.slice());
    let det = 1;
    for (let col = 0; col < 4; col++) {
      let piv = -1;
      for (let r = col; r < 4; r++) if (m[r][col] !== 0) { piv = r; break; }
      if (piv < 0) return 0;
      if (piv !== col) { const t = m[col]; m[col] = m[piv]; m[piv] = t; det = negT[det]; }
      det = mul(det, m[col][col]);
      const iv = invT[m[col][col]];
      m[col] = m[col].map((x) => mul(x, iv));
      for (let r = 0; r < 4; r++) if (r !== col && m[r][col] !== 0) {
        const f = m[r][col];
        m[r] = m[r].map((x, j) => sub(x, mul(f, m[col][j])));
      }
    }
    return det;
  }
  // normalized external lift from global index
  const lift = new Array(NP).fill(null);
  for (let i = 0; i < NP; i++) {
    const r = reps[i];
    if (r[1] !== 0) { const iv = invT[r[1]]; lift[i] = [mul(r[0], iv), 1, mul(r[2], iv), mul(r[3], iv)]; }
  }
  // classify a global triple i<j<k into (nExt, key)
  const isExt = new Uint8Array(NP);
  for (let i = 0; i < NP; i++) isExt[i] = reps[i][1] !== 0 ? 1 : 0;
  function throughP0(i, j) { // both external: line through p0 iff x~-x~' prop p0
    const w = vsub(lift[i], lift[j]);
    // prop p0 iff (w0,w1,w2)=(0,0,0)... w1 = 0 always; check w0=w2=0 and w3!=0? w=x~-x~' with both x1=1: w1=0. prop p0 iff w0==0&&w2==0&&w3!=0
    return w[0] === 0 && w[2] === 0 && w[3] !== 0;
  }
  function classify(i, j, k) {
    const e = [isExt[i], isExt[j], isExt[k]];
    const nE = e[0] + e[1] + e[2];
    if (nE === 0) return { nE, key: 'H' };
    if (nE === 1) {
      const X = e[0] ? i : (e[1] ? j : k);
      const hs = [i, j, k].filter((x) => !isExt[x]);
      const a = g2h[hs[0]], b = g2h[hs[1]];
      const Xl = g2ext[X] >= 0 ? extLift[g2ext[X]] : (() => { const r = reps[X]; const iv = invT[r[1]]; return [mul(r[0], iv), 1, mul(r[2], iv), mul(r[3], iv)]; })();
      // reuse famE1 logic with local ext index
      const Xloc = g2ext[X];
      return { nE, key: famE1(Xloc, a, b) };
    }
    if (nE === 2) {
      const exts = [i, j, k].filter((x) => isExt[x]);
      const y = [i, j, k].find((x) => !isExt[x]);
      const yl = g2h[y];
      const yIsP0 = yl === P0L ? 1 : 0;
      const tp = throughP0(exts[0], exts[1]) ? 1 : 0;
      let pp = 0;
      if (Bfv(lift[exts[0]], reps[y]) === 0) pp++;
      if (Bfv(lift[exts[1]], reps[y]) === 0) pp++;
      let cc = Bfv(lift[exts[0]], lift[exts[1]]);
      if (cc !== 0) { const ncc = negT[cc]; if (ncc < cc) cc = ncc; }
      return { nE, key: 'E2:' + yIsP0 + ',' + tp + ',' + pp + ',c' + cc };
    }
    // nE === 3
    const L = [lift[i], lift[j], lift[k]];
    const B01 = Bfv(L[0], L[1]), B02 = Bfv(L[0], L[2]), B12 = Bfv(L[1], L[2]);
    let z2 = 0;
    if (B01 === 0) z2++; if (B02 === 0) z2++; if (B12 === 0) z2++;
    let nTp = 0;
    if (throughP0(i, j)) nTp++;
    if (throughP0(i, k)) nTp++;
    if (throughP0(j, k)) nTp++;
    const p0InSpan = det4(L[0], L[1], L[2], p0v) === 0 ? 1 : 0;
    let ccl = [];
    if (B01 === 0) ccl.push(0); else { const n = negT[B01]; ccl.push(n < B01 ? n : B01); }
    if (B02 === 0) ccl.push(0); else { const n = negT[B02]; ccl.push(n < B02 ? n : B02); }
    if (B12 === 0) ccl.push(0); else { const n = negT[B12]; ccl.push(n < B12 ? n : B12); }
    ccl.sort((x, y) => x - y);
    return { nE, key: 'E3:' + z2 + ',' + nTp + ',' + p0InSpan + ',(' + ccl.join(';') + ')' };
  }
  // enumerate all triples
  const famIds = new Map();
  let total = 0;
  for (let i = 0; i < NP; i++) for (let j = i + 1; j < NP; j++) for (let k = j + 1; k < NP; k++) {
    const { nE, key } = classify(i, j, k);
    const fkey = nE + '|' + key;
    let arr = famIds.get(fkey);
    if (!arr) { arr = []; famIds.set(fkey, arr); }
    arr.push((i * NP + j) * NP + k);
    total++;
  }
  const expTotal = NP * (NP - 1) * (NP - 2) / 6;
  say('all triples=' + total + ' expected=' + expTotal + ' ok=' + (total === expTotal));
  // expected H count and E1 counts (cross-check with E1 mode predictions)
  const NH3 = NH;
  const hCount = NH3 * (NH3 - 1) * (NH3 - 2) / 6;
  const cH = famIds.get('0|H') || [];
  say('nExt=0 (H): count=' + cH.length + ' expected=' + hCount + ' ok=' + (cH.length === hCount));
  // BFS per family (global triple space) - skip H family (done in w58)
  const MAXID = NP * NP * NP;
  const visited = new Uint8Array(MAXID);
  const infam = new Uint8Array(MAXID);
  function bfs(famKey, ids) {
    for (const id of ids) infam[id] = 1;
    const orbits = [];
    const stack = new Int32Array(Math.max(1, ids.length));
    for (const id0 of ids) {
      if (visited[id0]) continue;
      let sp = 0; stack[sp++] = id0; visited[id0] = 1; let count = 0;
      while (sp) {
        const cur = stack[--sp]; count++;
        const A = (cur / (NP * NP)) | 0, B = ((cur / NP) | 0) % NP, C = cur % NP;
        for (let gi = 0; gi < gens.length; gi++) {
          const g = gens[gi];
          let a2 = g[A], b2 = g[B], c2 = g[C];
          let t;
          if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
          if (b2 > c2) { t = b2; b2 = c2; c2 = t; }
          if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
          const nid = (a2 * NP + b2) * NP + c2;
          if (!visited[nid]) {
            if (!infam[nid]) throw new Error('family impure fam=' + famKey);
            visited[nid] = 1; stack[sp++] = nid;
          }
        }
      }
      orbits.push(count);
    }
    for (const id of ids) { infam[id] = 0; visited[id] = 0; }
    orbits.sort((x, y) => x - y);
    return orbits;
  }
  let allOK = true;
  const keys = [...famIds.keys()].sort();
  for (const fkey of keys) {
    const arr = famIds.get(fkey);
    if (fkey === '0|H') continue;
    if (fkey.startsWith('1|')) {
      // count cross-check only (full check in e1 mode)
      say(fkey + ': count=' + arr.length);
      continue;
    }
    const orbits = bfs(fkey, arr);
    const sizes = {};
    for (const o of orbits) sizes[o] = (sizes[o] || 0) + 1;
    const stabOK = orbits.every((sz) => G0ORDER % BigInt(sz) === 0n);
    if (!stabOK) allOK = false;
    say(fkey + ': count=' + arr.length + ' orbits=' + orbits.length + ' sizes=' + JSON.stringify(sizes) + ' stab=' + orbits.map((s) => (G0ORDER / BigInt(s)).toString()).join(',') + ' stab-div=' + stabOK);
  }
  say('RESULT w59 census q=' + q + ': ' + (allOK ? 'ALL PASS (stab divisibility)' : 'FAIL') + ' ms=' + (Date.now() - t0));
  return { ok: allOK, out: OUT };
}


// ---------- pair mode: unordered external pairs ----------
function runPairs() {
  const t0 = Date.now();
  const OUT = [];
  const say = (s) => { OUT.push(s); console.log(s); };
  const NX = extIdx.length;
  say('w59 pairs q=' + q + ' NX=' + NX + ' |G0|=' + G0ORDER);
  // classify unordered external pair (X1<X2)
  // throughP0: x~2 - x~1 prop p0 (equivalently difference has zero W'-part); c = B(x~1,x~2)
  function classifyPair(X1, X2) {
    const w = vsub(extLift[X1], extLift[X2]);
    const tp = (w[0] === 0 && w[2] === 0 && w[3] !== 0) ? 1 : 0;
    let c = Bfv(extLift[X1], extLift[X2]);
    if (c !== 0) { const nc = negT[c]; if (nc < c) c = nc; }
    return (tp ? 'tp1' : 'tp0') + 'c' + c;
  }
  const famIds = new Map();
  let total = 0;
  for (let X1 = 0; X1 < NX; X1++) for (let X2 = X1 + 1; X2 < NX; X2++) {
    const f = classifyPair(X1, X2);
    let arr = famIds.get(f);
    if (!arr) { arr = []; famIds.set(f, arr); }
    arr.push(X1 * NX + X2);
    total++;
  }
  const expTotal = NX * (NX - 1) / 2;
  say('pairs total=' + total + ' expected=' + expTotal + ' ok=' + (total === expTotal));
  const odd = q % 2 === 1;
  // predictions: tp1 (line through p0): c in F_q* up to +-; tp0: c in F_q up to +-
  const pred = {};
  for (let c = 1; c < q; c++) {
    const nc = negT[c];
    const cls = c <= nc ? c : nc;
    if (pred['tp1c' + cls] === undefined) {
      pred['tp1c' + cls] = { size: NX * (q - 1) / (odd ? (q - 1) / 2 * 2 : 2) * 2 / 2, stab: odd ? q * (q * q - 1) : 2 * q * (q * q - 1) };
    }
  }
  // simpler: compute sizes directly
  for (const k of Object.keys(pred)) delete pred[k];
  {
    const classes1 = new Set(), classes0 = new Set();
    for (let c = 1; c < q; c++) { const nc = negT[c]; classes1.add(c <= nc ? c : nc); }
    for (let c = 0; c < q; c++) { const nc = negT[c]; classes0.add(c <= nc ? c : nc); }
    const n1 = classes1.size, n0 = classes0.size;
    // per-class predicted sizes:
    // tp1 (through p0): odd: class {+-c}: partners per x = 2 -> size NX; even: partners 1 -> size NX/2
    // tp0 (not through): c=0: partners q^2-1 -> size NX*(q*q-1)/2;
    //   c!=0 odd: class {+-c}: partners 2(q^2-1) -> size NX*(q*q-1); even: partners q^2-1 -> NX*(q*q-1)/2
    for (const cls of classes1) pred['tp1c' + cls] = { size: odd ? NX : NX / 2 };
    for (const cls of classes0) pred['tp0c' + cls] = { size: cls === 0 ? NX * (q * q - 1) / 2 : (odd ? NX * (q * q - 1) : NX * (q * q - 1) / 2) };
    say('predicted: tp1 classes=' + n1 + ' ; tp0 classes=' + n0 + ' (per-class sizes as derived)');
  }
  const visited = new Uint8Array(NX * NX);
  const infam = new Uint8Array(NX * NX);
  function bfs(famKey, ids) {
    for (const id of ids) infam[id] = 1;
    const orbits = [];
    const stack = new Int32Array(Math.max(1, ids.length));
    for (const id0 of ids) {
      if (visited[id0]) continue;
      let sp = 0; stack[sp++] = id0; visited[id0] = 1; let count = 0;
      while (sp) {
        const cur = stack[--sp]; count++;
        const A = (cur / NX) | 0, Bc = cur % NX;
        for (let gi = 0; gi < gens.length; gi++) {
          const eP = ePermArr[gi];
          let a2 = eP[A], b2 = eP[Bc];
          if (a2 > b2) { const t = a2; a2 = b2; b2 = t; }
          const nid = a2 * NX + b2;
          if (!visited[nid]) {
            if (!infam[nid]) throw new Error('family impure fam=' + famKey);
            visited[nid] = 1; stack[sp++] = nid;
          }
        }
      }
      orbits.push(count);
    }
    for (const id of ids) { infam[id] = 0; visited[id] = 0; }
    orbits.sort((x, y) => x - y);
    return orbits;
  }
  let allOK = true;
  for (const key of [...famIds.keys()].sort()) {
    const arr = famIds.get(key);
    const p = pred[key];
    if (!p) { say(key + ': NO PREDICTION count=' + arr.length); allOK = false; continue; }
    const orbits = bfs(key, arr);
    const cntOK = arr.length === p.size;
    const orbOK = orbits.length === 1;
    const stabOK = orbits.every((sz) => G0ORDER % BigInt(sz) === 0n);
    if (!cntOK || !orbOK || !stabOK) allOK = false;
    say(key + ': count=' + arr.length + ' (pred ' + p.size + (cntOK ? ' OK' : ' MISMATCH') + ') orbits=' + orbits.length + (orbOK ? ' OK' : ' MISMATCH') + ' stab=' + orbits.map((s) => (G0ORDER / BigInt(s)).toString()).join(',') + ' stab-div=' + stabOK);
  }
  say('RESULT w59 pairs q=' + q + ': ' + (allOK ? 'ALL PASS' : 'FAIL') + ' ms=' + (Date.now() - t0));
  return { ok: allOK, out: OUT };
}

let r;
if (MODE === 'pairs') r = runPairs();
else if (MODE === 'e1') r = runE1();
else if (MODE === 'census') r = runCensus();
else throw new Error('mode');
if (!r.ok) process.exitCode = 1;
try {
  fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w59_' + MODE + '_q' + q + '.txt'), r.out.join('\n') + '\n');
} catch (e) { console.log('output write failed: ' + e.message); }