// 4 x m, q=8: minimal size of maximal safe configurations mu(4,m).
// Framework: maximal safe S <-> E = board \ S with
//  (safety)  every catalog circle has >=1 cell in E; every row has >= m-7 cells in E (m>=8)
//  (maximality) every cell x in E is blocked:
//     row-blocked (its row has exactly m-7 E-cells) or circle-blocked
//     (some catalog circle C through x has C /\ E = {x}  "unit circle serving x")
// Catalog (verified independently by catalog.py, K0317 census): local circles
//   C_k (k=1..m-3): row0 {k,k+1}, row1 {k-1,k+2}, row2 {k-1,k+2}, row3 {k,k+1}
//   exactly 8 board points each; none other for m<=12 (m<=72 per K0317).
'use strict';

function circlesFor(m) {
  const cs = [];
  for (let k = 1; k <= m - 3; k++) {
    const cells = [];
    for (const y of [0, 3]) { cells.push([y, k]); cells.push([y, k + 1]); }
    for (const y of [1, 2]) { cells.push([y, k - 1]); cells.push([y, k + 2]); }
    cs.push(cells);
  }
  return cs;
}
const cellId = (m, y, x) => y * m + x;

// ---- brute force over E subsets of the circle-union (m=4..7) ----
function bruteForce(m) {
  const circles = circlesFor(m);
  const union = new Set();
  for (const c of circles) for (const [y, x] of c) union.add(cellId(m, y, x));
  const unionList = [...union];
  const N = unionList.length;
  const circMasks = circles.map(c => {
    let mask = 0n;
    for (const [y, x] of c) mask |= 1n << BigInt(cellId(m, y, x));
    return mask;
  });
  // cell -> list of circle indices
  const cellCircles = new Map();
  circles.forEach((c, ci) => { for (const [y, x] of c) {
    const id = cellId(m, y, x);
    if (!cellCircles.has(id)) cellCircles.set(id, []);
    cellCircles.get(id).push(ci);
  }});
  const hist = new Map(); // |E| -> count
  let maxE = -1; let maxWitnesses = [];
  for (let bits = 0; bits < (1 << N); bits++) {
    let E = 0n;
    for (let i = 0; i < N; i++) if (bits & (1 << i)) E |= 1n << BigInt(unionList[i]);
    // coverage
    let ok = true;
    const unitCircles = [];
    for (let ci = 0; ci < circMasks.length && ok; ci++) {
      const cnt = popcount(E & circMasks[ci]);
      if (cnt === 0) ok = false;
      else if (cnt === 1) unitCircles.push(ci);
    }
    if (!ok) continue;
    // serving: every E-cell on some unit circle
    let served = true;
    const unitMask = unitCircles.reduce((a, ci) => a | circMasks[ci], 0n);
    if ((E & ~unitMask) !== 0n) served = false; // some E-cell on no unit circle
    if (!served) continue;
    const size = popcount(E);
    hist.set(size, (hist.get(size) || 0) + 1);
    if (size > maxE) { maxE = size; maxWitnesses = []; }
    if (size === maxE && maxWitnesses.length < 2000) maxWitnesses.push(bitsToList(bits, unionList));
  }
  return { maxE, hist: Object.fromEntries([...hist].sort((a,b)=>a[0]-b[0])), nWitness: hist.get(maxE), witnesses: maxWitnesses };
}
function popcount(x) { let c = 0n; while (x) { c += x & 1n; x >>= 1n; } return Number(c); }
function bitsToList(bits, unionList) { const l = []; for (let i = 0; i < unionList.length; i++) if (bits & (1 << i)) l.push(unionList[i]); return l; }

// ---- framework search (m=4..12) ----
// Rows partitioned: X-rows (cells need unit service), Y-rows (exact, e_r = m-7, row-blocked).
function frameworkSearch(m, vectors, opts) {
  // vectors: array of [e0,e1,e2,e3]
  const circles = circlesFor(m);
  const NC = circles.length;
  // circle masks as arrays of cell ids; cell -> circles
  const circCells = circles.map(c => c.map(([y, x]) => cellId(m, y, x)));
  const cellCircles = new Map();
  circCells.forEach((cl, ci) => { for (const id of cl) {
    if (!cellCircles.has(id)) cellCircles.set(id, []);
    cellCircles.get(id).push(ci);
  }});
  // circle-covered cells per row
  const rowCovered = [];
  for (let y = 0; y < 4; y++) {
    const s = new Set();
    for (const [yy, xx] of circles.flat()) if (yy === y) s.add(xx);
    rowCovered.push(s);
  }
  const results = []; // {vector, E-list} for valid E (dedup by key)
  const seen = new Set();
  for (const vec of vectors) {
    const xRows = [], yRows = [];
    for (let r = 0; r < 4; r++) {
      if (vec[r] > Math.max(0, m - 7)) xRows.push(r);
      else yRows.push(r); // e_r = m-7 (for m<=7, e_r=0 rows land here with no cells)
    }
    // enumerate X cells per X-row (circle-covered cells only)
    const xChoices = xRows.map(r => combinations([...rowCovered[r]].sort((a,b)=>a-b), vec[r]));
    const xProd = cartesian(xChoices);
    for (const xAssign of xProd) {
      const X = xAssign.flat(); // column values; need row context
      const Xcells = [];
      xRows.forEach((r, i) => { for (const c of xAssign[i]) Xcells.push(cellId(m, r, c)); });
      // serving assignment backtracking
      const serve = tryServing(Xcells, cellCircles, circCells, NC);
      for (const s of serve) {
        // s: array circle index per X-cell; unit circles U = s values; unique cells = Xcells
        const unitSet = new Set(s);
        // forbidden cells F = union of U-circles' cells minus Xcells
        const F = new Set();
        for (const ci of unitSet) for (const id of circCells[ci]) F.add(id);
        for (const id of Xcells) F.delete(id);
        // X must not hit F (X-cell on another unit circle)
        let bad = false;
        for (const id of Xcells) if (F.has(id)) { bad = true; break; }
        if (bad) continue;
        // Y rows: choose e_r = m-7 cells per Y-row from row cells minus F
        const yChoices = yRows.map(r => {
          const allowed = [];
          for (let c = 0; c < m; c++) { const id = cellId(m, r, c); if (!F.has(id)) allowed.push(c); }
          return combinations(allowed, Math.max(0, m - 7));
        });
        const yProd = cartesian(yChoices);
        for (const yAssign of yProd) {
          const Ycells = [];
          yRows.forEach((r, i) => { for (const c of yAssign[i]) Ycells.push(cellId(m, r, c)); });
          const E = [...Xcells, ...Ycells];
          // coverage
          const Eset = new Set(E);
          let covered = true;
          for (let ci = 0; ci < NC; ci++) {
            if (unitSet.has(ci)) continue;
            let hit = false;
            for (const id of circCells[ci]) if (Eset.has(id)) { hit = true; break; }
            if (!hit) { covered = false; break; }
          }
          if (!covered) continue;
          const key = E.slice().sort((a, b) => a - b).join(',');
          if (seen.has(key)) continue;
          seen.add(key);
          results.push({ vector: vec.slice(), E: key.split(',').map(Number) });
          if (opts && opts.firstOnly) return results;
        }
      }
    }
  }
  return results;
}

function tryServing(Xcells, cellCircles, circCells, NC) {
  // returns list of assignments (array of circle index per X-cell), injective,
  // with X ∩ s(x) = {x} for each x.
  const out = [];
  const used = new Set();
  function bt(i, assign) {
    if (i === Xcells.length) { out.push(assign.slice()); return; }
    const x = Xcells[i];
    for (const ci of (cellCircles.get(x) || [])) {
      if (used.has(ci)) continue;
      // no other X-cell on circle ci
      let ok = true;
      for (const id of circCells[ci]) { if (id !== x && Xcells.includes(id)) { ok = false; break; } }
      if (!ok) continue;
      used.add(ci); assign.push(ci);
      bt(i + 1, assign);
      assign.pop(); used.delete(ci);
      if (out.length > 40000) return; // safety cap
    }
  }
  bt(0, []);
  return out;
}

function combinations(arr, k) {
  const res = [];
  if (k === 0) { res.push([]); return res; }
  function rec(start, cur) {
    if (cur.length === k) { res.push(cur.slice()); return; }
    for (let i = start; i <= arr.length - (k - cur.length); i++) { cur.push(arr[i]); rec(i + 1, cur); cur.pop(); }
  }
  rec(0, []);
  return res;
}
function cartesian(arrays) {
  if (arrays.length === 0) return [[]];
  let out = [[]];
  for (const a of arrays) {
    const next = [];
    for (const pre of out) for (const item of a) next.push([...pre, item]);
    out = next;
    if (out.length > 5e7) throw new Error('cartesian overflow');
  }
  return out;
}

// ---- vector enumeration for m>=8 deficient search ----
function deficientVectors(m, targetE) {
  // all [e0..e3]: e_r >= m-7, at least one e_r > m-7, sum = targetE,
  // sum over e_r > m-7 <= m-3 (unit-circle counting bound)
  const out = [];
  const min = m - 7;
  const rec = (r, rem, vec, xSum) => {
    if (r === 4) { if (rem === 0 && xSum <= m - 3) out.push(vec.slice()); return; }
    for (let e = min; e <= rem - (3 - r) * min; e++) {
      vec.push(e);
      rec(r + 1, rem - e, vec, xSum + (e > min ? e : 0));
      vec.pop();
    }
  };
  rec(0, targetE, [], 0);
  return out;
}

// ---- main ----
const mode = process.argv[2];
if (mode === 'brute') {
  const m = parseInt(process.argv[3]);
  const t0 = Date.now();
  const r = bruteForce(m);
  console.log(JSON.stringify({ m, ms: Date.now() - t0, ...r }, null, 1));
} else if (mode === 'fw') {
  // fw <m> <targetE> [firstOnly]
  const m = parseInt(process.argv[3]);
  const targetE = parseInt(process.argv[4]);
  const firstOnly = process.argv[5] === 'first';
  const t0 = Date.now();
  const vectors = deficientVectors(m, targetE);
  let res;
  try { res = frameworkSearch(m, vectors, { firstOnly }); }
  catch (e) { console.log(JSON.stringify({ m, targetE, error: String(e) })); process.exit(0); }
  console.log(JSON.stringify({ m, targetE, nVectors: vectors.length, nValid: res.length, ms: Date.now() - t0,
    witnesses: res.slice(0, 20).map(r => r.E) }));
} else if (mode === 'dump') {
  // dump all mu-level witnesses (m=4..7 brute max level, m=8..10 framework at mu level) as JSONL (one per line)
  const out = [];
  for (const m of [4,5,6,7]) {
    const r = bruteForce(m);
    for (const w of r.witnesses) out.push({ m, E: w.map(id => [Math.floor(id/m), id % m]) });
    console.error(`m=${m}: ${r.witnesses.length} witnesses (maxE=${r.maxE})`);
  }
  const levels = { 8: 7, 9: 10, 10: 13 };
  for (const m of [8,9,10]) {
    const t = levels[m];
    const vectors = deficientVectors(m, t);
    const res = frameworkSearch(m, vectors, {});
    for (const r of res) out.push({ m, E: r.E.map(id => [Math.floor(id/m), id % m]) });
    console.error(`m=${m}: ${res.length} witnesses (|E|=${t})`);
  }
  for (const o of out) console.log(JSON.stringify(o));
} else if (mode === 'fwall') {
  // enumerate all E for m<=7 via framework with sum <= m-3 (theorem-baked)
  const m = parseInt(process.argv[3]);
  const t0 = Date.now();
  const vectors = [];
  const rec = (r, rem, vec) => {
    if (r === 4) { if (true) vectors.push(vec.slice()); return; }
    for (let e = 0; e <= rem; e++) { vec.push(e); rec(r + 1, rem - e, vec); vec.pop(); }
  };
  rec(0, m - 3, []);
  const res = frameworkSearch(m, vectors, {});
  const hist = new Map();
  for (const r of res) { const s = r.E.length; hist.set(s, (hist.get(s) || 0) + 1); }
  console.log(JSON.stringify({ m, nValid: res.length, hist: Object.fromEntries([...hist].sort((a,b)=>a[0]-b[0])), ms: Date.now() - t0 }));
}
