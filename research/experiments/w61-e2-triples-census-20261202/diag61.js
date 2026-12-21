// diag61.js: for a given q, group E2 orbits by the w61 key and dump full data of
// orbit representatives for keys that carry >1 orbit, to identify the missing invariant.
'use strict';
// ---- reuse w61 setup via require-less inline (copy of field/point code, trimmed) ----
const q = parseInt(process.argv[2], 10);
let P, DEG, modpoly;
function fieldSpec(q) {
  if (q === 2) return { P: 2, DEG: 1 };
  if (q === 3) return { P: 3, DEG: 1 };
  if (q === 5) return { P: 5, DEG: 1 };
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
const add = (a, b) => addT[a][b], sub = (a, b) => subT[a][b], mul = (a, b) => mulT[a][b], neg = (a) => negT[a];
const vadd = (u, w) => [add(u[0], w[0]), add(u[1], w[1]), add(u[2], w[2]), add(u[3], w[3])];
const Bfv = (u, w) => add(add(mul(u[0], w[2]), mul(u[1], w[3])), neg(add(mul(u[2], w[0]), mul(u[3], w[1]))));
const veq = (u, w) => u[0] === w[0] && u[1] === w[1] && u[2] === w[2] && u[3] === w[3];
const p0v = [0, 0, 0, 1];
const reps = [];
{
  const rec = (pos, v) => { if (pos === 4) { let k = 0; while (v[k] === 0) k++; if (v[k] === 1) reps.push(v.slice()); return; } for (let c = 0; c < q; c++) { v[pos] = c; rec(pos + 1, v); } };
  rec(0, [0, 0, 0, 0]);
}
const NP = reps.length;
const ridx = new Map();
for (let i = 0; i < NP; i++) ridx.set(reps[i].join(','), i);
const canonIdx = (vin) => { const v = [vin[0], vin[1], vin[2], vin[3]]; let k = 0; while (v[k] === 0) k++; if (v[k] !== 1) { const iv = invT[v[k]]; for (let i = 0; i < 4; i++) v[i] = mulT[v[i]][iv]; } return ridx.get(v.join(',')); };
function transvectionPerm(u) {
  const perm = new Int32Array(NP);
  for (let i = 0; i < NP; i++) { const p = reps[i], b = Bfv(p, u); perm[i] = b === 0 ? i : canonIdx(vadd(p, [mul(b, u[0]), mul(b, u[1]), mul(b, u[2]), mul(b, u[3])])); }
  return perm;
}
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
// radical r of U=span(A,B,z~): solve B(r,A)=B(r,B)=B(r,z~)=0 (r in V, up to scale)
function radicalOf(A, B, z) {
  // rows: coefficients of r s.t. B(r, A) = r0*A2 + r1*A3 - r2*A0 - r3*A1 = 0 etc.
  const rows = [A, B, z].map((w) => [w[2], w[3], negT[w[0]], negT[w[1]]]);
  // find null space of the 3x4 matrix
  const m = rows.map((r) => r.slice());
  let pivots = [];
  let rr = 0;
  for (let col = 0; col < 4 && rr < 3; col++) {
    let piv = -1; for (let r = rr; r < 3; r++) if (m[r][col] !== 0) { piv = r; break; }
    if (piv < 0) continue;
    const t = m[rr]; m[rr] = m[piv]; m[piv] = t;
    const iv = invT[m[rr][col]]; m[rr] = m[rr].map((x) => mul(x, iv));
    for (let r = 0; r < 3; r++) if (r !== rr && m[r][col] !== 0) { const f = m[r][col]; m[r] = m[r].map((x, j) => sub(x, mul(f, m[rr][j]))); }
    pivots.push(col); rr++;
  }
  if (rr === 4) return null; // no radical (impossible for 3 rows)
  const free = [0, 1, 2, 3].filter((c) => pivots.indexOf(c) < 0);
  if (free.length !== 1) throw new Error('radical dim ' + free.length);
  const f = free[0];
  const v = new Array(4).fill(0); v[f] = 1;
  for (let i = 0; i < pivots.length; i++) v[pivots[i]] = negT[m[i][f]];
  return v;
}
// ---- BFS over E2 triples, collect representatives per (key) ----
function main() {
  const C2 = new Float64Array(NX + 1);
  for (let n = 0; n <= NX; n++) C2[n] = n * (n - 1) / 2;
  const NTOT = C2[NX] * NH;
  const visited = new Uint8Array(NTOT);
  let stack = new Int32Array(1 << 20);
  const NG = ePermArr.length;
  const keyReps = new Map(); // key -> array of {a,b,hy}
  for (let r0 = 0; r0 < NTOT; r0++) {
    if (visited[r0]) continue;
    let lo = 0, hi = NX;
    while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (C2[mid] * NH <= r0) lo = mid; else hi = mid - 1; }
    const b00 = lo; let rem = r0 - C2[b00] * NH; const hy0 = rem % NH; const a00 = (rem - hy0) / NH;
    let sp = 0, count = 0;
    visited[r0] = 1; stack[sp++] = r0; stack[sp++] = a00; stack[sp++] = b00; stack[sp++] = hy0;
    while (sp) {
      sp -= 4; const a = stack[sp + 1], b = stack[sp + 2], hy = stack[sp + 3]; count++;
      for (let gi = 0; gi < NG; gi++) {
        const eP = ePermArr[gi], hP = hPermArr[gi];
        let a2 = eP[a], b2 = eP[b], t;
        if (a2 > b2) { t = a2; a2 = b2; b2 = t; }
        const nid = (C2[b2] + a2) * NH + hP[hy];
        if (!visited[nid]) { visited[nid] = 1; if (sp + 4 > stack.length) { const ns = new Int32Array(stack.length * 2); ns.set(stack); stack = ns; } stack[sp++] = nid; stack[sp++] = a2; stack[sp++] = b2; stack[sp++] = hP[hy]; }
      }
    }
    const key = tripleKey(a00, b00, hy0);
    let arr = keyReps.get(key); if (!arr) { arr = []; keyReps.set(key, arr); }
    arr.push({ a: a00, b: b00, hy: hy0, size: count });
  }
  for (const [key, arr] of [...keyReps.entries()].sort()) {
    if (arr.length < 2) continue;
    console.log('=== key ' + key + ' orbits=' + arr.length);
    for (const rep of arr) {
      const A = extLift[rep.a], Bv = extLift[rep.b];
      const z = hLift[rep.hy];
      const r = radicalOf(A, Bv, z);
      const alpha = Bfv(A, z), beta = Bfv(Bv, z), c = Bfv(A, Bv);
      const Brz = r ? Bfv(r, z) : 'n/a';
      // is r on the p0-line of z? r in span(p0, z)?
      let onLineZ = '?';
      if (r) {
        // solve r = a*p0 + b*z : coordinates 0..3: p0=(0,0,0,1), z known
        // r = (b*z0, b*z1, b*z2, a + b*z3)
        // find b from first nonzero of z
        let k = 0; while (z[k] === 0 && k < 3) k++;
        if (k < 3) { const bb = mulT[r[k]][invT[z[k]]]; const lhs = [0, 1, 2, 3].map((i) => sub(r[i], mul(bb, z[i]))); onLineZ = (lhs[0] === 0 && lhs[1] === 0 && lhs[2] === 0) ? 'inSpan_p0z(a=' + lhs[3] + ')' : 'NOTinSpan'; }
        else onLineZ = 'z=p0-case';
      }
      console.log('  rep a=' + rep.a + ' b=' + rep.b + ' hy=' + rep.hy + ' size=' + rep.size +
        ' A=' + JSON.stringify(A) + ' B=' + JSON.stringify(Bv) + ' z=' + JSON.stringify(z) +
        ' c=' + c + ' alpha=' + alpha + ' beta=' + beta + ' r=' + (r ? JSON.stringify(r) : 'null') + ' B(r,z)=' + Brz + ' ' + onLineZ);
    }
  }
}
main();