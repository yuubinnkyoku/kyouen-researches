// diag62.js: assign orbit ids to all E2 triples; for multi-orbit keys, fix the representative
// pair (a,b) and print, per orbit, the sorted set of alpha=B(A~,z~) values over z's that occur
// with that fixed pair inside the orbit. This reveals the (unordered-pair stabilizer) action
// on the z-parameter directly.
'use strict';
const q = parseInt(process.argv[2], 10);
let P, DEG, modpoly;
function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1 };
  if (q === 3) return { P: 3, DEG: 1 };
  if (q === 5) return { P: 5, DEG: 1 };
  if (q === 7) return { P: 7, DEG: 1 };
  if (q === 4) return { P: 2, DEG: 2, modpoly: [1, 1, 1] };
  throw new Error('unsupported q ' + q);
}
({ P, DEG, modpoly } = fieldSpec(q));
const digits = (x) => { const d = []; for (let i = 0; i < DEG; i++) { d.push(x % P); x = Math.floor(x / P); } return d; };
const fromDigits = (d) => { let v = 0; for (let i = DEG - 1; i >= 0; i--) v = v * P + d[i]; return v; };
const addT = [], subT = [], mulT = [], negT = new Array(q).fill(0), invT = new Array(q).fill(0);
for (let a = 0; a < q; a++) { addT.push(new Array(q).fill(0)); subT.push(new Array(q).fill(0)); mulT.push(new Array(q).fill(0)); }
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
    for (let i = r.length - 1; i >= DEG; i--) { const c = r[i]; if (c === 0) continue; for (let j = 0; j <= DEG; j++) r[i - DEG + j] = (r[i - DEG + j] - c * modpoly[j] + c * P * P) % P; }
    return fromDigits(r.slice(0, DEG));
  };
  for (let a = 0; a < q; a++) for (let b = 0; b < q; b++) mulT[a][b] = pmul(a, b);
}
for (let a = 1; a < q; a++) { for (let b = 1; b < q; b++) if (mulT[a][b] === 1) invT[a] = b; }
const add = (a, b) => addT[a][b], sub = (a, b) => subT[a][b], mul = (a, b) => mulT[a][b];
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), subT[0][addT[mul(u[2], w[0])][mul(u[3], w[1])]]);
const veq = (u, w) => u[0] === w[0] && u[1] === w[1] && u[2] === w[2] && u[3] === w[3];
const p0v = [0, 0, 0, 1];
const reps = [];
{ const rec = (pos, v) => { if (pos === 4) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) reps.push(v.slice()); return; } for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); } }; rec(0, [0, 0, 0, 0]); }
const NP = reps.length;
const ridx = new Map();
for (let i = 0; i < NP; i++) ridx.set(reps[i].join(','), i);
const canonIdx = (vin) => { const v = [vin[0], vin[1], vin[2], vin[3]]; let k = 0; while (v[k] === 0) k++; if (v[k] !== 1) { const iv = invT[v[k]]; for (let i = 0; i < 4; i++) v[i] = mulT[v[i]][iv]; } return ridx.get(v.join(',')); };
function transvectionPerm(u) { const perm = new Int32Array(NP); for (let i = 0; i < NP; i++) { const p = reps[i], b = Bfv(p, u); perm[i] = b === 0 ? i : canonIdx(vadd(p, [mul(b, u[0]), mul(b, u[1]), mul(b, u[2]), mul(b, u[3])])); } return perm; }
const gens = [];
for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) gens.push(transvectionPerm(reps[i]));
const extIdx = [], g2ext = new Int32Array(NP).fill(-1), extLift = [];
for (let i = 0; i < NP; i++) if (reps[i][1] !== 0) { g2ext[i] = extIdx.length; extIdx.push(i); }
for (const gi of extIdx) { const r = reps[gi], iv = invT[r[1]]; extLift.push([mul(r[0], iv), 1, mul(r[2], iv), mul(r[3], iv)]); }
const NX = extIdx.length;
const hPts = [], g2h = new Int32Array(NP).fill(-1);
for (let i = 0; i < NP; i++) if (Bfv(p0v, reps[i]) === 0) { g2h[i] = hPts.length; hPts.push(i); }
const NH = hPts.length;
let p0H = -1; for (let i = 0; i < NH; i++) if (veq(reps[hPts[i]], p0v)) p0H = i;
const hLift = [];
for (let i = 0; i < NH; i++) { const r = reps[hPts[i]]; let k = 3; while (r[k] === 0) k--; const iv = invT[r[k]]; hLift.push(r.map((x) => mul(x, iv))); }
const ePermArr = gens.map((g) => { const r = new Int32Array(NX); for (let X = 0; X < NX; X++) r[X] = g2ext[g[extIdx[X]]]; return r; });
const hPermArr = gens.map((g) => { const r = new Int32Array(NH); for (let Y = 0; Y < NH; Y++) r[Y] = g2h[g[hPts[Y]]]; return r; });
function matRank(vs) {
  const m = vs.map((v) => v.slice()); const n = m.length; let rank = 0;
  for (let col = 0; col < 4 && rank < n; col++) {
    let piv = -1; for (let r = rank; r < n; r++) if (m[r][col] !== 0) { piv = r; break; }
    if (piv < 0) continue;
    const t = m[rank]; m[rank] = m[piv]; m[piv] = t;
    const iv = invT[m[rank][col]]; m[rank] = m[rank].map((x) => mul(x, iv));
    for (let r = 0; r < n; r++) if (r !== rank && m[r][col] !== 0) { const f = m[r][col]; m[r] = m[r].map((x, j) => sub(x, mul(f, m[rank][j]))); }
    rank++;
  }
  return rank;
}
function pairOnP0Line(i, j) { const u = extLift[i], v = extLift[j]; return u[0] === v[0] && u[2] === v[2]; }
function zKeyLabel(xa, xb, hy) {
  if (hy === p0H) return 'p0';
  const z = hLift[hy];
  const alpha = Bfv(extLift[xa], z), beta = Bfv(extLift[xb], z);
  const r3 = matRank([extLift[xa], extLift[xb], z]);
  const r4 = matRank([extLift[xa], extLift[xb], z, p0v]);
  let rho = 'x'; if (alpha !== 0 && beta !== 0) rho = String(mulT[alpha][invT[beta]]);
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
  const C2 = new Float64Array(NX + 1);
  for (let n = 0; n <= NX; n++) C2[n] = n * (n - 1) / 2;
  const NTOT = C2[NX] * NH;
  const orbId = new Int32Array(NTOT).fill(-1);
  let stack = new Int32Array(1 << 20);
  const NG = ePermArr.length;
  const keyOrbits = new Map(); // key -> [{id, rep}]
  let nextId = 0;
  for (let r0 = 0; r0 < NTOT; r0++) {
    if (orbId[r0] >= 0) continue;
    let lo = 0, hi = NX;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C2[mid] * NH <= r0) lo = mid; else hi = mid - 1; }
    const b00 = lo; let rem = r0 - C2[b00] * NH; const hy0 = rem % NH; const a00 = (rem - hy0) / NH;
    const id = nextId++;
    let sp = 0;
    orbId[r0] = id; stack[sp++] = r0; stack[sp++] = a00; stack[sp++] = b00; stack[sp++] = hy0;
    while (sp) {
      sp -= 4; const a = stack[sp + 1], b = stack[sp + 2], hy = stack[sp + 3];
      for (let gi = 0; gi < NG; gi++) {
        const eP = ePermArr[gi], hP = hPermArr[gi];
        let a2 = eP[a], b2 = eP[b], t;
        if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
        const nid = (C2[b2] + a2) * NH + hP[hy];
        if (orbId[nid] < 0) { orbId[nid] = id; if (sp + 4 > stack.length) { const ns = new Int32Array(stack.length * 2); ns.set(stack); stack = ns; } stack[sp++] = nid; stack[sp++] = a2; stack[sp++] = b2; stack[sp++] = hP[hy]; }
      }
    }
    const key = tripleKey(a00, b00, hy0);
    let arr = keyOrbits.get(key); if (!arr) { arr = []; keyOrbits.set(key, arr); }
    arr.push({ id, a: a00, b: b00, hy: hy0 });
  }
  for (const [key, arr] of [...keyOrbits.entries()].sort()) {
    if (arr.length < 2) continue;
    console.log('=== key ' + key + ' orbits=' + arr.length);
    const ref = arr[0];
    for (const o of arr) {
      // collect alpha-sets for the FIXED pair (ref.a, ref.b): all hy with this pair in orbit o
      const setA = [], setB = [];
      const base = (C2[ref.b] + ref.a) * NH;
      for (let hy = 0; hy < NH; hy++) {
        if (orbId[base + hy] === o.id) {
          setA.push(String(Bfv(extLift[ref.a], hLift[hy])));
          setB.push(String(Bfv(extLift[ref.b], hLift[hy])));
        }
      }
      console.log('  orbit id=' + o.id + ' rep=(a=' + o.a + ',b=' + o.b + ',hy=' + o.hy + ')' +
        ' | pair(' + ref.a + ',' + ref.b + ') z-count=' + setA.length + ' alpha@' + ref.a + '={' + setA.sort().join(',') + '} alpha@' + ref.b + '={' + setB.sort().join(',') + '}');
    }
  }
}
main();