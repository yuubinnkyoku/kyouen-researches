// atomdump123.js: inspect atom-level structure of (1,2,3) unions with triples.
// For each canonical union with >=1 covering triple, count valid 211s (v),
// valid 220s (w), covering triples (t). Expect v=2, w=1, t=1 everywhere.
'use strict';
function det4zero(pts) {
  const [[x1, y1], [x2, y2], [x3, y3], [x4, y4]] = pts;
  const a = [x1 * x1 + y1 * y1, x1, y1, 1], b = [x2 * x2 + y2 * y2, x2, y2, 1],
    c = [x3 * x3 + y3 * y3, x3, y3, 1], d = [x4 * x4 + y4 * y4, x4, y4, 1];
  const det = (r, s, t, u) =>
    r[0] * (s[1] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[1] * u[3] - t[3] * u[1]) + s[3] * (t[1] * u[2] - t[2] * u[1]))
    - r[1] * (s[0] * (t[2] * u[3] - t[3] * u[2]) - s[2] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[2] - t[2] * u[0]))
    + r[2] * (s[0] * (t[1] * u[3] - t[3] * u[1]) - s[1] * (t[0] * u[3] - t[3] * u[0]) + s[3] * (t[0] * u[1] - t[1] * u[0]))
    - r[3] * (s[0] * (t[1] * u[2] - t[2] * u[1]) - s[1] * (t[0] * u[2] - t[2] * u[0]) + s[2] * (t[0] * u[1] - t[1] * u[0]));
  return det(a, b, c, d) === 0;
}
const OTHERS = [[1, 2], [0, 2], [0, 1]];
const key211 = (m, r, p, q, x, y) => r * m * m * m * m + p * m * m * m + q * m * m + x * m + y;
function enumerate211(m) {
  const atoms = [];
  for (let R = 0; R < 3; R++) {
    const S = OTHERS[R][0], T = OTHERS[R][1];
    for (let p = 0; p < m; p++) for (let q = p + 1; q < m; q++)
      for (let x = 0; x < m; x++) for (let y = 0; y < m; y++)
        if (det4zero([[p, R], [q, R], [x, S], [y, T]])) atoms.push({ R, p, q, S, T, x, y, key: key211(m, R, p, q, x, y) });
  }
  return atoms;
}
let M = 0, VSET = null;
const uPts = new Int32Array(6);
function inspectU(rows, dk) {
  let nU = 0;
  for (let r = 0; r < 3; r++) { const rr = rows[r]; for (let i = 0; i < rr.length; i++) uPts[nU++] = r * 4096 + rr[i]; }
  let r3 = -1, r2 = -1, r1 = -1;
  for (let r = 0; r < 3; r++) { const L = rows[r].length; if (L === 3) r3 = r; else if (L === 2) r2 = r; else r1 = r; }
  const atoms = []; // {pts: [4 packed], w}
  let mn = Infinity;
  const push = (p0, p1, p2, p3, w, key) => {
    let mask = 0;
    for (let i = 0; i < nU; i++) { const v = uPts[i]; if (v === p0 || v === p1 || v === p2 || v === p3) mask |= (1 << i); }
    atoms.push({ mask, w }); if (key < mn) mn = key;
  };
  // (a) type-Y: pair = r2
  {
    const s = OTHERS[r2][0], t = OTHERS[r2][1];
    for (const xs of rows[s]) for (const yt of rows[t]) {
      const key = key211(M, r2, rows[r2][0], rows[r2][1], xs, yt);
      if (VSET.has(key)) push(r2 * 4096 + rows[r2][0], r2 * 4096 + rows[r2][1], s * 4096 + xs, t * 4096 + yt, 0, key);
    }
  }
  // (b) type-X: pair in r3
  {
    const S3 = OTHERS[r3][0], T3 = OTHERS[r3][1];
    const R3 = rows[r3];
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++) {
      const lo = Math.min(R3[i], R3[j]), hi = Math.max(R3[i], R3[j]);
      for (const xs of rows[S3]) for (const yt of rows[T3]) {
        const key = key211(M, r3, lo, hi, xs, yt);
        if (VSET.has(key)) push(r3 * 4096 + lo, r3 * 4096 + hi, S3 * 4096 + xs, T3 * 4096 + yt, 0, key);
      }
    }
  }
  if (mn !== dk) return null;
  // 220
  {
    const sum2 = rows[r2][0] + rows[r2][1];
    const R3 = rows[r3];
    for (let i = 0; i < 3; i++) for (let j = i + 1; j < 3; j++)
      if (R3[i] + R3[j] === sum2) push(r2 * 4096 + rows[r2][0], r2 * 4096 + rows[r2][1], r3 * 4096 + R3[i], r3 * 4096 + R3[j], 1, Infinity);
  }
  const full = (1 << nU) - 1;
  let t = 0, comps = [0, 0, 0, 0];
  for (let i = 0; i < atoms.length; i++) for (let j = i + 1; j < atoms.length; j++) {
    const mij = atoms[i].mask | atoms[j].mask;
    for (let k = j + 1; k < atoms.length; k++)
      if ((mij | atoms[k].mask) === full) { t++; comps[atoms[i].w + atoms[j].w + atoms[k].w]++; }
  }
  const v = atoms.filter(a => a.w === 0).length, w = atoms.length - v;
  return { v, w, t, comps, rows: rows.map(r => r.slice()), atoms };
}
const MMAX = parseInt(process.env.MMAX || '26', 10);
const hist = new Map();
let examples = [];
for (let m = 7; m <= MMAX; m++) {
  M = m; const atoms = enumerate211(m); VSET = new Set(atoms.map(a => a.key));
  const rows = [[], [], []];
  const seen = new Set();
  for (const a of atoms) {
    const { R, p, q, S, T, x, y, key } = a;
    // 4 branches as in counter123
    rows[R] = [p, q]; rows[T] = [y];
    for (let s2 = 0; s2 < m; s2++) { if (s2 === x) continue; for (let s3 = s2 + 1; s3 < m; s3++) { if (s3 === x) continue; rows[S] = [x, s2, s3]; visit(rows, key); } }
    rows[S] = [x];
    for (let t2 = 0; t2 < m; t2++) { if (t2 === y) continue; for (let t3 = t2 + 1; t3 < m; t3++) { if (t3 === y) continue; rows[T] = [y, t2, t3]; visit(rows, key); } }
    rows[T] = [y];
    for (let r3 = 0; r3 < m; r3++) { if (r3 === p || r3 === q) continue; rows[R] = [p, q, r3]; for (let s2 = 0; s2 < m; s2++) { if (s2 === x) continue; rows[S] = x < s2 ? [x, s2] : [s2, x]; visit(rows, key); } }
    rows[S] = [x];
    for (let r4 = 0; r4 < m; r4++) { if (r4 === p || r4 === q) continue; rows[R] = [p, q, r4]; for (let t2 = 0; t2 < m; t2++) { if (t2 === y) continue; rows[T] = y < t2 ? [y, t2] : [t2, y]; visit(rows, key); } }
  }
  function visit(rows, key) {
    const res = inspectU(rows, key);
    if (!res || res.t === 0) return;
    const sig = res.v + ',' + res.w + ',' + res.t + ',' + res.comps.join('');
    hist.set(sig, (hist.get(sig) || 0) + 1);
    if (examples.length < 6) {
      examples.push({ m, rows: res.rows, v: res.v, w: res.w, t: res.t, comps: res.comps, atoms: res.atoms.map(a => ({ w: a.w, mask: a.mask })) });
    }
  }
}
console.log('histogram (v,w,t,comps) -> count: ' + JSON.stringify(Array.from(hist.entries())));
for (const e of examples) console.log('EX ' + JSON.stringify(e));
