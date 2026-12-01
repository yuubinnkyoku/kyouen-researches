'use strict';
// Pencil family (K1490 construction) enumeration + membership test + all-instance blocking verification,
// in the independent Model A of w37kit.js.
// B = (Pi \ (T1 u ... u Tk u {r})) u (M1\{r}) u ... u (Mk\{r}),
//   Pi = r^perp (plane), x in Pi\{r}, T_i distinct PG-lines in Pi through x avoiding r, M_i = T_i^perp (PG line through r, meets Pi only at r).
const { buildModel, fA } = require('./w37kit.js');

function solvePerp2(F, t1, t2) {
  const rows = [
    [F.neg(t1[1]), t1[0], F.neg(t1[3]), t1[2]],
    [F.neg(t2[1]), t2[0], F.neg(t2[3]), t2[2]],
  ];
  const A = rows.map((r) => r.slice());
  const piv = [];
  let rr = 0;
  for (let c = 0; c < 4 && rr < 2; c++) {
    let p = -1;
    for (let i = rr; i < 2; i++) if (A[i][c] !== 0) { p = i; break; }
    if (p === -1) continue;
    [A[rr], A[p]] = [A[p], A[rr]];
    const inv = F.inv(A[rr][c]);
    for (let j = 0; j < 4; j++) A[rr][j] = F.mul(A[rr][j], inv);
    for (let i = 0; i < 2; i++) if (i !== rr && A[i][c] !== 0) {
      const f = A[i][c];
      for (let j = 0; j < 4; j++) A[i][j] = F.sub(A[i][j], F.mul(f, A[rr][j]));
    }
    piv.push(c); rr++;
  }
  const free = [];
  for (let c = 0; c < 4; c++) if (!piv.includes(c)) free.push(c);
  const basis = [];
  for (const fc of free) {
    const v = [0, 0, 0, 0];
    v[fc] = 1;
    for (let i = 0; i < piv.length; i++) v[piv[i]] = F.neg(A[i][fc]);
    basis.push(v);
  }
  return basis;
}
function ptIdxOf(m, v) {
  let lead = 0; while (v[lead] === 0) lead++;
  const s = m.F.inv(v[lead]);
  const r = m.idx.get(v.map((x) => m.F.mul(x, s)).join(','));
  if (r === undefined) throw new Error('point not found');
  return r;
}
function kSubsets(n, k) {
  const res = [];
  const cur = [];
  function rec(s) {
    if (cur.length === k) { res.push(cur.slice()); return; }
    for (let i = s; i < n; i++) { cur.push(i); rec(i + 1); cur.pop(); }
  }
  rec(0);
  return res;
}

function enumerate(m, k, onInstance) {
  const F = m.F, n = m.pts.length;
  let count = 0;
  for (let r = 0; r < n; r++) {
    const rv = m.pts[r];
    const piPts = [];
    for (let p = 0; p < n; p++) if (fA(F, m.pts[p], rv) === 0) piPts.push(p);
    if (piPts.length !== m.q * m.q + m.q + 1) throw new Error('plane size');
    const piSet = new Set(piPts);
    for (const x of piPts) {
      if (x === r) continue;
      const xv = m.pts[x];
      const groups = new Set();
      const lines = [];
      for (const y of piPts) {
        if (y === x) continue;
        const yv = m.pts[y];
        const pts = [];
        for (let a = 0; a < m.q; a++) for (let b = 0; b < m.q; b++) {
          if (!a && !b) continue;
          const w = [0, 0, 0, 0];
          for (let t = 0; t < 4; t++) w[t] = F.add(F.mul(a, xv[t]), F.mul(b, yv[t]));
          if (w.every((c) => c === 0)) continue;
          pts.push(ptIdxOf(m, w));
        }
        const u = [...new Set(pts)].sort((a, b) => a - b);
        const key = u.join(',');
        if (!groups.has(key)) { groups.add(key); lines.push(u); }
      }
      const cand = [];
      for (const L of lines) {
        if (L.length !== m.q + 1) throw new Error('PG line size');
        if (L.includes(r)) continue;
        cand.push(L);
      }
      if (cand.length !== m.q) throw new Error('cand count');
      const linesM = [];
      for (const T of cand) {
        let yv = null;
        for (const p of T) { if (p !== x) { yv = m.pts[p]; break; } }
        const basis = solvePerp2(F, xv, yv);
        if (basis.length !== 2) throw new Error('perp dim');
        const M = [];
        for (let a = 0; a < m.q; a++) for (let b = 0; b < m.q; b++) {
          if (!a && !b) continue;
          const w = [0, 0, 0, 0];
          for (let t = 0; t < 4; t++) w[t] = F.add(F.mul(a, basis[0][t]), F.mul(b, basis[1][t]));
          if (w.every((c) => c === 0)) continue;
          M.push(ptIdxOf(m, w));
        }
        const Mu = [...new Set(M)].sort((a, b) => a - b);
        if (Mu.length !== m.q + 1) throw new Error('M size');
        if (!Mu.includes(r)) throw new Error('M missing r');
        for (const p of Mu) if (p !== r && piSet.has(p)) throw new Error('M meets Pi beyond r');
        linesM.push(Mu.filter((p) => p !== r));
      }
      const combos = kSubsets(cand.length, k);
      for (const combo of combos) {
        const set = new Set();
        for (const p of piPts) if (p !== r) set.add(p);
        for (const j of combo) {
          for (const p of cand[j]) set.delete(p);
          for (const p of linesM[j]) set.add(p);
        }
        onInstance([...set].sort((a, b) => a - b), { r, x, combo });
        count++;
      }
    }
  }
  return count;
}

function membershipTest(q, witnesses, opts) {
  opts = opts || {};
  const verifyMode = opts.verify || 'all'; // 'all' | 'k1' | 'none'
  const m = buildModel(q, 'A');
  const n = m.pts.length;
  const ptLines = Array.from({ length: n }, () => []);
  m.lines.forEach((ln, li) => ln.forEach((p) => ptLines[p].push(li)));
  const ws = witnesses.map((w) => [...w].sort((a, b) => a - b));
  const wSums = ws.map((w) => w.reduce((a, b) => a + b, 0));
  const found = new Array(witnesses.length).fill(null);
  const hist = new Map();
  const cover = new Int32Array(m.lines.length);
  let total = 0, verified = 0, allBlock = true, allSize = true;
  for (let k = 1; k <= q - 1; k++) {
    const doVerify = verifyMode === 'all' || (verifyMode === 'k1' && k === 1);
    enumerate(m, k, (inst, info) => {
      total++;
      if (inst.length !== q * q + q - 1) allSize = false;
      if (doVerify) {
        verified++;
        cover.fill(0);
        for (const p of inst) for (const li of ptLines[p]) cover[li]++;
        const h = {};
        for (let li = 0; li < cover.length; li++) { const c = cover[li]; if (c === 0) allBlock = false; h[c] = (h[c] || 0) + 1; }
        const hk = k + ':' + JSON.stringify(h);
        hist.set(hk, (hist.get(hk) || 0) + 1);
      }
      const sum = inst.reduce((a, b) => a + b, 0);
      for (let i = 0; i < ws.length; i++) {
        if (found[i]) continue;
        if (sum !== wSums[i] || inst.length !== ws[i].length) continue;
        if (inst.every((p, j) => p === ws[i][j])) found[i] = { k, info };
      }
    });
  }
  return { q, total, verified, allBlock, allSize, found, histDistinct: hist.size, hist: [...hist.entries()].map(([h, c]) => ({ h, c })) };
}

if (require.main === module) {
  const q = +process.argv[2];
  const witnesses = JSON.parse(process.argv[3]);
  const verify = process.argv[4] || 'all';
  const t0 = Date.now();
  const r = membershipTest(q, witnesses, { verify });
  console.log('PENCIL ' + JSON.stringify({
    q, total: r.total, verified: r.verified, allBlock: r.allBlock, allSize: r.allSize,
    found: r.found.map((f) => f ? { k: f.k, r: f.info.r, x: f.info.x } : null),
    histDistinct: r.histDistinct, hist: r.hist, ms: Date.now() - t0,
  }));
}
module.exports = { enumerate, membershipTest, solvePerp2 };
