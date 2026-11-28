#!/usr/bin/env node
// AG(2,3) (STS(9)) anchored embedding search in PG(2,q) for q=4,5,7,8,9.
// Anchors: abstract a=(0,0),b=(1,0),d=(0,1) fixed to A=(1,0,0),B=(0,1,0),D=(0,0,1)
// (PGL(3,q) is transitive on ordered non-collinear point triples, so this is complete
// for non-degenerate embeddings: images of the abstract non-collinear triple (a,b,d)
// are non-collinear in any non-degenerate image).
// Derivation: c in line(A,B), g in line(A,D), e in line(c,g), then
// f = line(B,g) ∩ line(D,e), h = line(A,f) ∩ line(B,e), i = line(A,e) ∩ line(c,f),
// checks i in line(B,D), i in line(g,h), 9 distinct, every line meets S in {0,1,3}.
// NOTE: no 32-bit bitmasks (point count exceeds 31 for q>=7; bit 31 makes popcount
// loop non-terminating and bits >=32 alias low bits). All set ops are array-based.
'use strict';
function gfFrom(p, modCoeffs) {
  const k = modCoeffs.length - 1;
  const add = (a, b) => a.map((x, i) => (x + b[i]) % p);
  const mul = (a, b) => {
    const c = new Array(2 * k - 1).fill(0);
    for (let i = 0; i < k; i++) for (let j = 0; j < k; j++) c[i + j] = (c[i + j] + a[i] * b[j]) % p;
    for (let d = c.length - 1; d >= k; d--) {
      const v = c[d]; if (v === 0) continue;
      for (let t = 0; t <= k; t++) c[d - k + t] = (c[d - k + t] - (v * modCoeffs[t] % p) + p * 10) % p;
    }
    return c.slice(0, k);
  };
  const isZero = (a) => a.every(x => x === 0);
  const isOne = (a) => a[0] === 1 && a.slice(1).every(x => x === 0);
  const els = [];
  { const cur = []; const gen = d => { if (d === k) { els.push([...cur]); return; } for (let v = 0; v < p; v++) { cur.push(v); gen(d + 1); cur.pop(); } }; gen(0); }
  const nonzero = els.filter(e => !isZero(e));
  const inv = (a) => { for (const d of nonzero) { if (isOne(mul(a, d))) return d; } throw new Error('no inv'); };
  return { p, k, add, mul, isZero, isOne, els, nonzero, inv };
}
function buildPlane(f, q) {
  const { add, mul, inv, isZero, isOne } = f;
  const canonPt = v => { for (let i = 0; i < 3; i++) if (!isZero(v[i])) { const l = inv(v[i]); return [mul(l, v[0]), mul(l, v[1]), mul(l, v[2])]; } throw new Error('z'); };
  const keyOf = v => v.map(c => c.join('_')).join('|');
  const pts = []; const seen = new Set();
  for (const X of f.els) for (const Y of f.els) for (const Z of f.els) {
    if (isZero(X) && isZero(Y) && isZero(Z)) continue;
    const c = canonPt([X, Y, Z]); const key = keyOf(c);
    if (!seen.has(key)) { seen.add(key); pts.push(c); }
  }
  if (pts.length !== q * q + q + 1) throw new Error('pts ' + pts.length);
  const idx = new Map(); pts.forEach((p, i) => idx.set(keyOf(p), i));
  const N = pts.length;
  const lines = []; const lineSeen = new Set();
  for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) {
    const on = new Set();
    for (const a of f.els) for (const b of f.els) {
      if (isZero(a) && isZero(b)) continue;
      const v = [add(mul(a, pts[i][0]), mul(b, pts[j][0])), add(mul(a, pts[i][1]), mul(b, pts[j][1])), add(mul(a, pts[i][2]), mul(b, pts[j][2]))];
      if (isZero(v[0]) && isZero(v[1]) && isZero(v[2])) continue;
      on.add(idx.get(keyOf(canonPt(v))));
    }
    const arr = [...on].sort((x, y) => x - y);
    if (arr.length !== q + 1) throw new Error('line size');
    const key = arr.join(',');
    if (!lineSeen.has(key)) { lineSeen.add(key); lines.push(arr); }
  }
  if (lines.length !== q * q + q + 1) throw new Error('lines ' + lines.length);
  return { pts, lines, isOne, isZero };
}
function searchAG23(plane, q) {
  const { lines, isOne, isZero } = plane;
  const N = q * q + q + 1;
  const lineMap = new Map();
  lines.forEach(l => { for (let a = 0; a < l.length; a++) for (let b = a + 1; b < l.length; b++) lineMap.set(l[a] + ',' + l[b], l); });
  const lineOf = (i, j) => { const l = lineMap.get(Math.min(i, j) + ',' + Math.max(i, j)); if (!l) throw new Error('no line ' + i + ',' + j); return l; };
  const inter = (l1, l2) => { const s = new Set(l2); const r = l1.filter(x => s.has(x)); return r; };
  const A = plane.pts.findIndex(p => isOne(p[0]) && isZero(p[1]) && isZero(p[2]));
  const B = plane.pts.findIndex(p => isZero(p[0]) && isOne(p[1]) && isZero(p[2]));
  const D = plane.pts.findIndex(p => isZero(p[0]) && isZero(p[1]) && isOne(p[2]));
  const lineAB = lineOf(A, B), lineAD = lineOf(A, D), lineBD = lineOf(B, D);
  let solutions = 0; const solSets = [];
  let cCount = 0, gCount = 0, eCount = 0;
  for (const c of lineAB) { if (c === A || c === B) continue; cCount++;
    for (const g of lineAD) { if (g === A || g === D || g === c) continue; gCount++;
      const linecg = lineOf(c, g);
      for (const e of linecg) { if (e === c || e === g || e === A || e === B || e === D) continue; eCount++;
        const fr = inter(lineOf(B, g), lineOf(D, e));
        if (fr.length !== 1) continue;
        const fp = fr[0];
        const hr = inter(lineOf(A, fp), lineOf(B, e));
        if (hr.length !== 1) continue;
        const hp = hr[0];
        const ir = inter(lineOf(A, e), lineOf(c, fp));
        if (ir.length !== 1) continue;
        const ip = ir[0];
        if (!lineBD.includes(ip)) continue;
        if (!lineOf(g, hp).includes(ip)) continue;
        const set = [A, B, c, D, e, fp, g, hp, ip];
        if (new Set(set).size !== 9) continue;
        const inSet = new Set(set);
        let typeOK = true;
        for (const l of lines) { let cnt = 0; for (const pt of l) if (inSet.has(pt)) cnt++; if (cnt !== 0 && cnt !== 1 && cnt !== 3) { typeOK = false; break; } }
        if (!typeOK) continue;
        solutions++; if (solSets.length < 5) solSets.push(set);
      }
    }
  }
  const triples = N * (N - 1) * (N - q - 1);
  return { q, anchored_solutions: solutions, pg_ordered_noncollinear_triples: triples, derived_total: solutions * triples / 432, candidates: { c: cCount, g: gCount, e: eCount }, sample_first: solSets[0] || null };
}
function main() {
  const cfg = [[3, [0, 1], 3], [2, [1, 1, 1], 4], [5, [0, 1], 5], [7, [0, 1], 7], [2, [1, 0, 1, 1], 8], [3, [1, 0, 1], 9], [11, [0, 1], 11], [13, [0, 1], 13]];
  const arg = process.argv[2];
  const sel = arg ? cfg.filter(c => String(c[2]) === arg) : cfg;
  const out = sel.map(([p, mod, q]) => { const t0 = Date.now(); const f = gfFrom(p, mod); const plane = buildPlane(f, q); const r = searchAG23(plane, q); r.wall_s = (Date.now() - t0) / 1000; return r; });
  console.log(JSON.stringify(out, null, 1));
}
main();
