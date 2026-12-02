// w61: E2 triples (exactly 2 external points + 1 point of H, incl. p0) — G0-orbit census.
// Finite experiment companion to K1532 (external pairs) / K1533 (E3 external triples):
// no universal claims here; this measures orbit counts, orbit sizes, and tests a candidate
// complete structural invariant for E2 triples.
// Setting (identical to w59/w60): V=F_q^4, B alternating, p0=e3, H=p0^perp,
// G0=Sp(4,q)_{p0}, |G0|=q^4(q^2-1). External points = q^3, normalized lifts x1=1 (B(p0,x~)=-1).
// Candidate invariant for an unordered E2 triple {a,b (ext), z in H}:
//   - pair part (K1532, complete for pairs): onLine = (a,b on a common p0-line),
//     cclass = min(c, -c) with c = B(x~a, x~b)  [swap-invariant since B(y,x)=-B(x,y)]
//   - z part, per labeling (a,b): isP0; rank3 = rank(x~a, x~b, z~); rank4 = +p0;
//     (alpha,beta) = (B(x~a,z~), B(x~b,z~)) zero-pattern; rho = alpha/beta if both nonzero
//     (rho is independent of the z~ scaling). The z part is NOT symmetric in (a,b), so the
//     triple key uses the SORTED PAIR of labeling-keys over the 2 labelings.
// Completeness test: if every key value carries exactly one G0-orbit, the key is a candidate
// complete invariant. Sizes are also reported (orbit size = |G0|/|Stab(triple)|).
// Usage: node w61.js <q>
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
const sub = (a, b) => subT[a][b];
const mul = (a, b) => mulT[a][b];
const div = (a, b) => mulT[a][invT[b]];
const neg = (a) => negT[a];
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
function g0Gens(reps, NP, canonIdx) {
  const gens = [];
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) gens.push(transvectionPerm(reps[i], reps, NP, canonIdx));
  return gens;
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
    for (let qi = queue.length - 1; qi >= 0; qi--) if (queue[qi][0] > lv + 1) queue.splice(qi, 1);
    pushSchreiers(lv);
  }
  let order = 1n;
  for (const L of levels) { if (!L || L.base < 0) continue; order = order * BigInt(L.orbit.size); }
  return { order };
}

const { reps, NP, canonIdx } = buildPoints();
const gens = g0Gens(reps, NP, canonIdx);
const G0ORDER = schreierSimsOrder(gens, NP).order;
const EXPECT = BigInt(q) ** 4n * (BigInt(q) ** 2n - 1n);
if (G0ORDER !== EXPECT) throw new Error('|G0| mismatch ' + G0ORDER);
// external lifts
const extIdx = [];
const g2ext = new Int32Array(NP).fill(-1);
const extLift = [];
for (let i = 0; i < NP; i++) if (reps[i][1] !== 0) { g2ext[i] = extIdx.length; extIdx.push(i); extLift.push(null); }
for (let X = 0; X < extIdx.length; X++) {
  const r = reps[extIdx[X]], iv = invT[r[1]];
  extLift[X] = [mul(r[0], iv), 1, mul(r[2], iv), mul(r[3], iv)];
}
const NX = extIdx.length;
if (NX !== q * q * q) throw new Error('NX mismatch');
// H points (projective, incl. p0)
const hPts = [];
const g2h = new Int32Array(NP).fill(-1);
for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) { g2h[i] = hPts.length; hPts.push(i); }
const NH = hPts.length;
if (NH !== q * q + q + 1) throw new Error('NH mismatch');
let p0H = -1;
for (let i = 0; i < NH; i++) if (veq(reps[hPts[i]], p0v)) p0H = i;
if (p0H < 0) throw new Error('p0H');
// canonical lift of a projective H point: last nonzero coordinate scaled to 1
const hLift = [];
for (let i = 0; i < NH; i++) {
  const r = reps[hPts[i]];
  let k = 3; while (r[k] === 0) k--;
  const iv = invT[r[k]];
  hLift.push(r.map((x) => mul(x, iv)));
}
// minimal G0 generator subset spanning F_q over the prime field (w60 lesson)
let minGens = null;
{
  const cand = [];
  const genByPt = new Map();
  for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) genByPt.set(i, gens[genByPt.size]);
  const want = (v) => { let gi = -1; for (let i = 0; i < NP; i++) if (veq(reps[i], v)) gi = i; if (gi < 0 || !genByPt.has(gi)) throw new Error('gen vec'); cand.push(genByPt.get(gi)); };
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
    const cur = [gens[0]];
    for (const g of gens) { if (schreierSimsOrder(cur, NP).order === EXPECT) break; cur.push(g); }
    if (schreierSimsOrder(cur, NP).order !== EXPECT) throw new Error('min gens fail');
    minGens = cur;
  }
}
const ePermArr = minGens.map((g) => { const r = new Int32Array(NX); for (let X = 0; X < NX; X++) r[X] = g2ext[g[extIdx[X]]]; return r; });
const hPermArr = minGens.map((g) => { const r = new Int32Array(NH); for (let Y = 0; Y < NH; Y++) r[Y] = g2h[g[hPts[Y]]]; return r; });

// structural key
function matRank(vs) {
  const m = vs.map((v) => v.slice());
  const n = m.length;
  let rank = 0;
  for (let col = 0; col < 4 && rank < n; col++) {
    let piv = -1;
    for (let r = rank; r < n; r++) if (m[r][col] !== 0) { piv = r; break; }
    if (piv < 0) continue;
    const t = m[rank]; m[rank] = m[piv]; m[piv] = t;
    const iv = invT[m[rank][col]];
    m[rank] = m[rank].map((x) => mul(x, iv));
    for (let r = 0; r < n; r++) if (r !== rank && m[r][col] !== 0) {
      const f = m[r][col];
      m[r] = m[r].map((x, j) => sub(x, mul(f, m[rank][j])));
    }
    rank++;
  }
  return rank;
}
function pairOnP0Line(i, j) {
  const u = extLift[i], v = extLift[j];
  return u[0] === v[0] && u[2] === v[2];
}
function zKeyLabel(xa, xb, hy) {
  if (hy === p0H) return 'p0';
  const z = hLift[hy];
  const alpha = Bfv(extLift[xa], z), beta = Bfv(extLift[xb], z);
  const r3 = matRank([extLift[xa], extLift[xb], z]);
  const r4 = matRank([extLift[xa], extLift[xb], z, p0v]);
  let rho = 'x';
  if (alpha !== 0 && beta !== 0) rho = String(div(alpha, beta));
  return 'r' + r3 + 'r' + r4 + '|a' + (alpha === 0 ? 0 : 1) + 'b' + (beta === 0 ? 0 : 1) + '|rho' + rho;
}
function tripleKey(a, b, hy) {
  const c = Bfv(extLift[a], extLift[b]);
  const onLine = pairOnP0Line(a, b) ? 1 : 0;
  const cc = Math.min(c, negT[c]);
  const k1 = zKeyLabel(a, b, hy), k2 = zKeyLabel(b, a, hy);
  const zk = k1 <= k2 ? k1 + '&' + k2 : k2 + '&' + k1;
  return 'L' + onLine + 'c' + cc + '|' + zk;
}

function main() {
  const t0 = Date.now();
  const OUT = [];
  const say = (s) => { OUT.push(s); console.log(s); };
  say('w61 E2 q=' + q + ' NX=' + NX + ' NH=' + NH + ' |G0|=' + G0ORDER + ' minGens=' + minGens.length);
  const C2 = new Float64Array(NX + 1);
  for (let n = 0; n <= NX; n++) C2[n] = n * (n - 1) / 2;
  const NTOT = C2[NX] * NH; // rank = (C2(b)+a)*NH + hy, a<b
  const visited = new Uint8Array(NTOT);
  let stack = new Int32Array(1 << 20); // stride 4: rank,a,b,hy
  const NG = ePermArr.length;
  const keyMap = new Map();
  let totalOrbits = 0, totalTriples = 0, keyFail = 0, constFail = 0;
  for (let r0 = 0; r0 < NTOT; r0++) {
    if (visited[r0]) continue;
    let lo = 0, hi = NX;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C2[mid] * NH <= r0) lo = mid; else hi = mid - 1; }
    const b00 = lo;
    let rem = r0 - C2[b00] * NH;
    const hy0 = rem % NH;
    const a00 = (rem - hy0) / NH;
    if (a00 >= b00) throw new Error('unrank bad a>=b ' + a00 + ' ' + b00);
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
    totalOrbits++; totalTriples += count;
    const key = tripleKey(a00, b00, hy0);
    {
      const eP = ePermArr[0], hP = hPermArr[0];
      let a2 = eP[a00], b2 = eP[b00], t;
      if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
      if (tripleKey(a2, b2, hP[hy0]) !== key) { constFail++; say('KEY-CONSTANCY FAIL at rep ' + a00 + ',' + b00 + ',' + hy0 + ' key=' + key); }
    }
    let e = keyMap.get(key);
    if (!e) { e = { orbits: 0, sizes: [] }; keyMap.set(key, e); }
    e.orbits++; e.sizes.push(count);
    if (G0ORDER % BigInt(count) !== 0n) say('WARN orbit size not dividing |G0|: ' + count);
  }
  say('E2 triples total=' + totalTriples + ' expected=' + NTOT + ' ok=' + (totalTriples === NTOT));
  say('E2 total orbits=' + totalOrbits);
  for (const [k, e] of [...keyMap.entries()].sort()) {
    if (e.orbits !== 1) keyFail++;
    say('key ' + k + ' -> orbits=' + e.orbits + ' sizes=' + e.sizes.slice().sort((x, y) => x - y).join(','));
  }
  say('keys=' + keyMap.size + ' multi-orbit keys=' + keyFail + ' key-constancy failures=' + constFail);
  say('RESULT w61 q=' + q + ': ' + (totalTriples === NTOT && keyFail === 0 && constFail === 0 ? 'ALL PASS' : 'FAIL') + ' ms=' + (Date.now() - t0));
  fs.mkdirSync(path.join(__dirname, 'outputs'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'outputs', 'w61_q' + q + '.txt'), OUT.join('\n') + '\n');
}
main();