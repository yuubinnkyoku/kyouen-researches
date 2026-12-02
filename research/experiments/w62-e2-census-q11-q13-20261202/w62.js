// w62: E2 triples census extended to q=11 and q=13 (finite complete enumeration).
// Companion to w61 (q=2..9). Purpose: the w61 conjectured closed forms
//   - total E2 orbit count: odd char q(q+2), char 2 (3q^2+8q-6)/2
//   - per external-pair class (pair part (onLine, cclass), K1532-complete):
//       L1 (onLine=1): n_P = 3 for every pair orbit
//       L0 c=0:        n_P = q+2
//       L0 c!=0 odd:   n_P = 2q+1 for every pair orbit
//     (char 2 analogues per w61)
// were only tested for q<=9; w61 lesson (3) mandates q=11,13 before any
// promotion. Here we test both at q=11,13 by:
//   (a) full BFS orbit decomposition of ALL E2 triples (exhaustive),
//   (b) per-pair-orbit attribution: each triple orbit is projected to the
//       G0-orbit of its external pair (computed independently by pair BFS),
//       giving n_P = number of triple orbits above each pair orbit,
//   (c) class aggregates vs the closed forms above.
// No universal claims: this is a finite complete enumeration for q=11,13
// (plus regression vs w61 published values at q=2,3,4,5,7,8,9).
// Setting identical to w61: V=F_q^4, B alternating, p0=e3, H=p0^perp,
// G0=Sp(4,q)_{p0}, |G0|=q^4(q^2-1), external lifts x1=1, a<b pair ranks.
// Usage: node w62.js <q>
'use strict';
const fs = require('fs');
const path = require('path');
const q = parseInt(process.argv[2], 10);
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
  if (DEG === 1) { for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = (a * b) % q; }
  else {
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
}
const add = (a, b) => addT[a][b];
const neg = (a) => negT[a];
const mul = (a, b) => mulT[a][b];
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));
const veq = (u, w) => u[0] === w[0] && u[1] === w[1] && u[2] === w[2] && u[3] === w[3];
const p0v = [0, 0, 0, 1];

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
    for (const [x] of L.orbit) for (const g of L.gens) {
      const y = g[x];
      queue.push([i + 1, permComp(permInv(L.trans.get(y)), permComp(g, L.trans.get(x)))]);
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
    for (let qi = queue.length - 1; qi >= 0; qi--) if (queue[qi][0] > lv + 1) queue.splice(qi, 0);
    pushSchreiers(lv);
  }
  let order = 1n;
  for (const L of levels) { if (!L || L.base < 0) continue; order = order * BigInt(L.orbit.size); }
  return { order };
}

const { reps, NP, canonIdx } = buildPoints();
const allGens = [];
for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) allGens.push(transvectionPerm(reps[i], reps, NP, canonIdx));
const G0ORDER = schreierSimsOrder(allGens, NP).order;
const EXPECT = BigInt(q) ** 4n * (BigInt(q) ** 2n - 1n);
if (G0ORDER !== EXPECT) throw new Error('|G0| mismatch ' + G0ORDER);
// external lifts
const extIdx = [];
const extLift = [];
for (let i = 0; i < NP; i++) if (reps[i][1] !== 0) { extIdx.push(i); }
for (let X = 0; X < extIdx.length; X++) {
  const r = reps[extIdx[X]], iv = invT[r[1]];
  extLift.push([mul(r[0], iv), 1, mul(r[2], iv), mul(r[3], iv)]);
}
const NX = extIdx.length;
if (NX !== q * q * q) throw new Error('NX mismatch');
// H points (projective, incl. p0)
const hPts = [];
const g2h = new Int32Array(NP).fill(-1);
for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) { g2h[i] = hPts.length; hPts.push(i); }
const NH = hPts.length;
if (NH !== q * q + q + 1) throw new Error('NH mismatch');

// minimal G0 generator subset (same recipe as w60/w61)
let minGens = null;
{
  const genByPt = new Map();
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) genByPt.set(i, allGens[genByPt.size]);
  const cand = [];
  const want = (v) => {
    let gi = -1;
    for (let i = 0; i < NP; i++) if (veq(reps[i], v)) gi = i;
    if (gi < 0 || !genByPt.has(gi)) throw new Error('gen vec');
    cand.push(genByPt.get(gi));
  };
  want([1, 0, 0, 0]);
  want([0, 0, 1, 0]);
  want([0, 0, 0, 1]);
  for (let j = 0; j < DEG; j++) {
    const lam = Math.pow(P, j);
    want([1, 0, 0, invT[lam]]);
    if (lam !== 1) want([1, 0, lam, 0]);
  }
  if (schreierSimsOrder(cand, NP).order === EXPECT) minGens = cand;
  else {
    const cur = [allGens[0]];
    for (const g of allGens) { if (schreierSimsOrder(cur, NP).order === EXPECT) break; cur.push(g); }
    if (schreierSimsOrder(cur, NP).order !== EXPECT) throw new Error('min gens fail');
    minGens = cur;
  }
}
const ePermArr = minGens.map((g) => { const r = new Int32Array(NX); for (let X = 0; X < NX; X++) r[X] = 0; return r; });
// ePerm maps external index -> external index
const g2ext = new Int32Array(NP).fill(-1);
for (let X = 0; X < NX; X++) g2ext[extIdx[X]] = X;
for (let gi = 0; gi < minGens.length; gi++) {
  const g = minGens[gi], r = new Int32Array(NX);
  for (let X = 0; X < NX; X++) r[X] = g2ext[g[extIdx[X]]];
  ePermArr[gi] = r;
}
const hPermArr = minGens.map((g) => { const r = new Int32Array(NH); for (let Y = 0; Y < NH; Y++) r[Y] = g2h[g[hPts[Y]]]; return r; });

function pairOnP0Line(i, j) {
  const u = extLift[i], v = extLift[j];
  return u[0] === v[0] && u[2] === v[2];
}
function pairClass(a, b) {
  const c = Bfv(extLift[a], extLift[b]);
  const onLine = pairOnP0Line(a, b) ? 1 : 0;
  const cc = Math.min(c, negT[c]);
  return onLine + ':' + cc;
}

function main() {
  const t0 = Date.now();
  const OUT = [];
  const say = (s) => { OUT.push(s); console.log(s); };
  say('w62 E2 q=' + q + ' NX=' + NX + ' NH=' + NH + ' |G0|=' + G0ORDER + ' minGens=' + minGens.length);
  const NG = minGens.length;
  const C2 = new Float64Array(NX + 1);
  for (let n = 0; n <= NX; n++) C2[n] = n * (n - 1) / 2;
  const NPAIR = C2[NX]; // number of unordered external pairs, a<b

  // ---- stage 1: pair orbit BFS (labels every pair with its G0-orbit id) ----
  const pairLabel = new Int32Array(NPAIR).fill(-1);
  let pstack = new Int32Array(1 << 20); // stride 3: rank,a,b
  let nPairOrbits = 0;
  const pairClassOfOrbit = [];
  const pairOrbitSize = [];
  for (let r0 = 0; r0 < NPAIR; r0++) {
    if (pairLabel[r0] >= 0) continue;
    let lo = 0, hi = NX;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C2[mid] <= r0) lo = mid; else hi = mid - 1; }
    const b0 = lo, a0 = r0 - C2[b0];
    if (a0 >= b0) throw new Error('pair unrank bad');
    const id = nPairOrbits++;
    pairClassOfOrbit.push(pairClass(a0, b0));
    let sp = 0, cnt = 0;
    pairLabel[r0] = id; pstack[sp++] = r0; pstack[sp++] = a0; pstack[sp++] = b0;
    while (sp) {
      sp -= 3;
      const a = pstack[sp + 1], b = pstack[sp + 2];
      cnt++;
      for (let gi = 0; gi < NG; gi++) {
        const eP = ePermArr[gi];
        let a2 = eP[a], b2 = eP[b], t;
        if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
        const nid = C2[b2] + a2;
        if (pairLabel[nid] < 0) {
          pairLabel[nid] = id;
          if (sp + 3 > pstack.length) { const ns = new Int32Array(pstack.length * 2); ns.set(pstack); pstack = ns; }
          pstack[sp++] = nid; pstack[sp++] = a2; pstack[sp++] = b2;
        }
      }
    }
    pairOrbitSize.push(cnt);
  }
  say('pair orbits total=' + nPairOrbits + ' (all=' + NPAIR + ' covered=' + (pairOrbitSize.reduce((s, x) => s + x, 0) === NPAIR) + ')');
  // per-class pair-orbit counts
  const classPairOrbits = new Map();
  for (let id = 0; id < nPairOrbits; id++) {
    const k = pairClassOfOrbit[id];
    classPairOrbits.set(k, (classPairOrbits.get(k) || 0) + 1);
  }

  // ---- stage 2: E2 triple orbit BFS with per-pair-orbit attribution ----
  const NTOT = NPAIR * NH;
  if (NTOT >= 2147483647) throw new Error('NTOT overflow ' + NTOT);
  say('E2 triples total (to enumerate) = ' + NTOT);
  const visited = new Uint8Array(NTOT);
  const nP = new Int32Array(nPairOrbits);
  let stack = new Int32Array(1 << 20); // stride 4: rank,a,b,hy
  let totalOrbits = 0, totalTriples = 0, sizeNotDividing = 0;
  for (let r0 = 0; r0 < NTOT; r0++) {
    if (visited[r0]) continue;
    let lo = 0, hi = NX;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C2[mid] * NH <= r0) lo = mid; else hi = mid - 1; }
    const b00 = lo;
    let rem = r0 - C2[b00] * NH;
    const hy0 = rem % NH;
    const a00 = (rem - hy0) / NH;
    if (a00 >= b00) throw new Error('unrank bad a>=b');
    let sp = 0, count = 0;
    visited[r0] = 1; stack[sp++] = r0; stack[sp++] = a00; stack[sp++] = b00; stack[sp++] = hy0;
    while (sp) {
      sp -= 4;
      const a = stack[sp + 1], b = stack[sp + 2], hy = stack[sp + 3];
      count++;
      for (let gi = 0; gi < NG; gi++) {
        const eP = ePermArr[gi], hP = hPermArr[gi];
        let a2 = eP[a], b2 = eP[b], t;
        if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
        const nid = (C2[b2] + a2) * NH + hP[hy];
        if (!visited[nid]) {
          visited[nid] = 1;
          if (sp + 4 > stack.length) { const ns = new Int32Array(stack.length * 2); ns.set(stack); stack = ns; }
          stack[sp++] = nid; stack[sp++] = a2; stack[sp++] = b2; stack[sp++] = hP[hy];
        }
      }
    }
    totalOrbits++;
    totalTriples += count;
    if (G0ORDER % BigInt(count) !== 0n) sizeNotDividing++;
    // attribute: pair orbit of the rep pair
    const pl = pairLabel[C2[b00] + a00];
    if (pl < 0) throw new Error('pair label missing');
    nP[pl]++;
  }
  say('E2 triples total=' + totalTriples + ' expected=' + NTOT + ' ok=' + (totalTriples === NTOT));
  say('E2 total orbits=' + totalOrbits + ' sizes not dividing |G0|=' + sizeNotDividing);

  // ---- stage 3: per-class aggregation and closed-form comparison ----
  const classTripleOrbits = new Map(); // pair class -> triple orbits above it
  const classNPset = new Map(); // pair class -> set of nP values
  for (let id = 0; id < nPairOrbits; id++) {
    const k = pairClassOfOrbit[id];
    classTripleOrbits.set(k, (classTripleOrbits.get(k) || 0) + nP[id]);
    let s = classNPset.get(k); if (!s) { s = new Set(); classNPset.set(k, s); }
    s.add(nP[id]);
  }
  const isOdd = (P !== 2);
  let classFormulaOk = true;
  const classLines = [];
  for (const k of [...classTripleOrbits.keys()].sort()) {
    const npo = classPairOrbits.get(k);
    const nto = classTripleOrbits.get(k);
    const nps = [...classNPset.get(k)].sort((x, y) => x - y);
    // candidate per-pair-orbit count from w61 breakdown
    let cand = null;
    if (k.startsWith('1:')) cand = 3;
    else if (k.endsWith(':0')) cand = isOdd ? q + 2 : (3 * q + 2) / 2;
    else cand = isOdd ? 2 * q + 1 : (3 * q + 2) / 2;
    const uniform = (nps.length === 1);
    const ok = uniform && nps[0] === cand;
    if (!ok) classFormulaOk = false;
    classLines.push('class ' + k + ': pairOrbits=' + npo + ' tripleOrbits=' + nto + ' nP values=' + nps.join(',') + ' cand=' + cand + (ok ? ' OK' : ' MISMATCH'));
  }
  for (const l of classLines) say(l);
  // totals check
  const candTotal = isOdd ? q * (q + 2) : (3 * q * q + 8 * q - 6) / 2;
  say('total orbits=' + totalOrbits + ' candidate=' + candTotal + ' match=' + (totalOrbits === candTotal));
  // identity: total = sum over pair orbits of nP
  let s1 = 0; for (let id = 0; id < nPairOrbits; id++) s1 += nP[id];
  say('sum nP over pair orbits=' + s1 + ' identity ok=' + (s1 === totalOrbits));
  const pass = (totalTriples === NTOT) && (s1 === totalOrbits) && (sizeNotDividing === 0) && classFormulaOk && (totalOrbits === candTotal);
  say('RESULT w62 q=' + q + ': ' + (pass ? 'ALL PASS' : 'FAIL (see MISMATCH lines)') + ' ms=' + (Date.now() - t0));
  fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w62_q' + q + '.txt'), OUT.join('\n') + '\n');
}
main();