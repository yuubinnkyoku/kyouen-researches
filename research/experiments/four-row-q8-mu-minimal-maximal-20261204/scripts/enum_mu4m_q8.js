// Primary enumerator for mu(4,m), q=8 (4 x m board, forbid 8 collinear or
// cocircular points), m = 1..10.  mu(4,m) = min size of a maximal safe
// configuration = 4m - max{|E| : E valid}, where E is the empty-cell set of a
// maximal safe configuration (E-bijection, see README).
//
// The 8-point circles of the 4 x m board (m <= 12) are exactly the K0077
// local shape C_t (t = 0..m-4); completeness is re-derived from scratch by
// scripts/brute_mu4m_q8.py (catalog mode) and the geometric verifier.
//   C_t: rows 0,3: {t+1, t+2};  rows 1,2: {t, t+3}
// 8-point lines are exactly the rows (m >= 8); none for m <= 7.
//
// Modes (all output deterministic):
//   node enum_mu4m_q8.js small          m=1..7 union-subset brute
//                                       (m=7: |E| <= 8 cap, justified by the
//                                        injection lemma |E| <= m-3 = 4)
//                                       -> output/enum_small.json
//   node enum_mu4m_q8.js prod M T       m in {8,9,10}: PRUNING-FREE direct
//                                       product enumeration of all valid E
//                                       with |E| = T, over all compositions
//                                       (s0..s3) with s_y in [m-7, m],
//                                       excluding all-exact (row-full,
//                                       28 stones, irrelevant to the min),
//                                       excluding injection-infeasible
//                                       compositions (sum of deficient-row
//                                       sizes > m-3, proved lemma).
//                                       -> output/enum_prod_M_T.json
//   node enum_mu4m_q8.js agg            merge into output/mu4m_q8_results.json
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, '..', 'output');

function catalog(m) {
  const nC = Math.max(0, m - 3);
  const circ = [];
  for (let t = 0; t < nC; t++) {
    const pts = [[t+1,0],[t+2,0],[t,1],[t+3,1],[t,2],[t+3,2],[t+1,3],[t+2,3]];
    circ.push(pts);
  }
  return circ;
}
function cellCircles(m) {
  const circ = catalog(m);
  const cc = Array.from({length: m}, () => [[], [], [], []]);
  for (let t = 0; t < circ.length; t++)
    for (const [x, y] of circ[t]) cc[x][y].push(t);
  return cc;
}
const key = (x, y) => x + ',' + y;

// ---------- m = 1..7: union-subset brute ----------
function smallAll() {
  const out = {};
  for (let m = 1; m <= 7; m++) {
    const circ = catalog(m);
    if (circ.length === 0) {
      out[m] = { m, unionSize: 0, maxE: 0, mu: 4 * m, hist: { 0: 1 },
                 witnessCountAtMax: 1, witnessesAtMax: [[]] };
      continue;
    }
    const cc = cellCircles(m);
    const inUnion = [], idx = new Map();
    for (let t = 0; t < circ.length; t++)
      for (const [x, y] of circ[t]) {
        const k = key(x, y);
        if (!idx.has(k)) { idx.set(k, inUnion.length); inUnion.push([x, y]); }
      }
    const U = inUnion.length;
    const circMask = circ.map(pts => pts.reduce((a, [x, y]) => a | (1 << idx.get(key(x, y))), 0));
    const cellCirc = inUnion.map(([x, y]) => cc[x][y]);
    const cap = m === 7 ? 8 : U;   // injection lemma: |E| <= m-3 = 4 for m=7
    const hist = {};
    const witAt = new Map();
    const rec = (start, size, mask) => {
      if (size > cap) return;
      if (size > 0) {
        const cnt = circMask.map(cm => popcount(mask & cm));
        let ok = cnt.every(c => c > 0);
        if (ok) {
          outer: for (let i = 0; i < U; i++) {
            if (!(mask >> i & 1)) continue;
            let wit = false;
            for (const t of cellCirc[i]) if (cnt[t] === 1) { wit = true; break; }
            if (!wit) { ok = false; break outer; }
          }
        }
        if (ok) {
          hist[size] = (hist[size] || 0) + 1;
          if (!witAt.has(size)) witAt.set(size, []);
          if (witAt.get(size).length < 200000) {
            const cells = [];
            for (let i = 0; i < U; i++) if (mask >> i & 1) cells.push(key(inUnion[i][0], inUnion[i][1]));
            witAt.get(size).push(cells.sort());
          }
        }
      }
      for (let i = start; i < U; i++) rec(i + 1, size + 1, mask | (1 << i));
    };
    rec(0, 0, 0);
    const sizes = Object.keys(hist).map(Number);
    const maxE = Math.max(...sizes);
    out[m] = { m, unionSize: U, maxE, mu: 4 * m - maxE, hist,
               witnessCountAtMax: hist[maxE], witnessesAtMax: witAt.get(maxE) };
  }
  fs.writeFileSync(path.join(OUT, 'enum_small.json'), JSON.stringify(out, null, 1));
  for (const m of Object.keys(out)) {
    const r = out[m];
    console.log('m=' + m + ': mu=' + r.mu + ' maxE=' + r.maxE + ' hist=' + JSON.stringify(r.hist) + ' wit=' + r.witnessCountAtMax);
  }
}
function popcount(v) { let c = 0; while (v) { c += v & 1; v >>>= 1; } return c; }

// ---------- m = 8..10: pruning-free product enumeration ----------
function productEnum(m, T) {
  const lo = m - 7;
  const nC = m - 3;
  const cc = cellCircles(m);
  // compositions with the given total; exclude all-exact; injection filter
  const comps = [];
  for (let a = lo; a <= m; a++) for (let b = lo; b <= m; b++)
  for (let c = lo; c <= m; c++) for (let d = lo; d <= m; d++) {
    if (a + b + c + d !== T) continue;
    if (a === lo && b === lo && c === lo && d === lo) continue;   // row-full
    const defSum = [a, b, c, d].filter(s => s > lo).reduce((x, y) => x + y, 0);
    if (defSum > nC) continue;                                     // injection lemma
    comps.push([a, b, c, d]);
  }
  // per-row subsets by size (s >= lo: row safety)
  const rowSubs = [], cntArr = [];
  for (let y = 0; y < 4; y++) {
    const bySize = Array.from({length: m + 1}, () => []);
    const cmap = new Map();
    for (let s = 0; s < (1 << m); s++) {
      let sz = 0; for (let x = 0; x < m; x++) if (s >> x & 1) sz++;
      if (sz < lo || sz > m) continue;
      const c = new Int8Array(nC);
      for (let x = 0; x < m; x++) if (s >> x & 1) for (const t of cc[x][y]) c[t]++;
      bySize[sz].push(s);
      cmap.set(s, c);
    }
    rowSubs.push(bySize); cntArr.push(cmap);
  }
  let count = 0;
  const witnesses = [];
  for (const [s0, s1, s2, s3] of comps) {
    const subs = [rowSubs[0][s0], rowSubs[1][s1], rowSubs[2][s2], rowSubs[3][s3]];
    const cnts = subs.map((arr, y) => arr.map(s => cntArr[y].get(s)));
    const cellLists = subs.map(arr => arr.map(s => {
      const e = [];
      for (let x = 0; x < m; x++) if (s >> x & 1) e.push(x);
      return e;
    }));
    const sizes = [s0, s1, s2, s3];
    for (let i = 0; i < subs[0].length; i++) {
      const a0 = cnts[0][i];
      for (let j = 0; j < subs[1].length; j++) {
        const a1 = cnts[1][j];
        for (let k = 0; k < subs[2].length; k++) {
          const a2 = cnts[2][k];
          for (let l = 0; l < subs[3].length; l++) {
            const a3 = cnts[3][l];
            let safe = true;
            for (let t = 0; t < nC; t++)
              if (a0[t] + a1[t] + a2[t] + a3[t] === 0) { safe = false; break; }
            if (!safe) continue;
            let ok = true;
            for (let y = 0; y < 4 && ok; y++) {
              if (sizes[y] === lo) continue;          // row-blocked
              const cells = cellLists[y][[i, j, k, l][y]];
              const arrs = [a0, a1, a2, a3];
              for (let q = 0; q < cells.length; q++) {
                const x = cells[q];
                let wit = false;
                for (const t of cc[x][y])
                  if (arrs[0][t] + arrs[1][t] + arrs[2][t] + arrs[3][t] === 1) { wit = true; break; }
                if (!wit) { ok = false; break; }
              }
            }
            if (!ok) continue;
            count++;
            if (witnesses.length < 200000) {
              const cells = [];
              for (let y = 0; y < 4; y++)
                for (const x of cellLists[y][[i, j, k, l][y]]) cells.push(key(x, y));
              witnesses.push(cells.sort());
            }
          }
        }
      }
    }
  }
  const res = { m, total: T, compositions: comps.length, count, witnesses };
  fs.writeFileSync(path.join(OUT, 'enum_prod_' + m + '_' + T + '.json'), JSON.stringify(res));
  console.log(JSON.stringify({ m, total: T, compositions: comps.length, count, witnesses: witnesses.length }));
}

// ---------- aggregate ----------
function agg() {
  const small = JSON.parse(fs.readFileSync(path.join(OUT, 'enum_small.json')));
  const out = {};
  for (let m = 1; m <= 3; m++)
    out[m] = { m, mu: 4 * m, note: 'no 8-point circles; unique maximal = full board' };
  for (let m = 4; m <= 7; m++) {
    const r = small[m];
    out[m] = { m, unionSize: r.unionSize, maxE: r.maxE, mu: r.mu, hist: r.hist,
               witnessCountAtMax: r.witnessCountAtMax, witnessesAtMax: r.witnessesAtMax };
  }
  for (let m = 8; m <= 10; m++) {
    const lo = m - 7;
    const bound = 4 * m - 24;              // injection lemma: total <= 4m-24
    const deficientHist = {}, nodeTotals = {};
    let maxE = 4 * lo;                     // row-full baseline (28 stones)
    let wits = null;
    for (let T = 4 * lo + 1; T <= bound; T++) {
      const r = JSON.parse(fs.readFileSync(path.join(OUT, 'enum_prod_' + m + '_' + T + '.json')));
      if (r.count > 0) { deficientHist[T] = r.count; if (T > maxE) { maxE = T; wits = r.witnesses; } }
    }
    out[m] = { m, maxE, mu: 4 * m - maxE, deficientHist,
               totalsSearched: [4 * lo + 1, bound],
               injectionBoundMax: bound,
               witnessCountAtMax: deficientHist[maxE] || 0,
               witnessesAtMax: wits || [] };
  }
  fs.writeFileSync(path.join(OUT, 'mu4m_q8_results.json'), JSON.stringify(out, null, 1));
  for (let m = 1; m <= 10; m++) {
    const r = out[m];
    if (m <= 3) console.log('m=' + m + ': mu=' + r.mu);
    else if (m <= 7) console.log('m=' + m + ': mu=' + r.mu + ' maxE=' + r.maxE + ' hist=' + JSON.stringify(r.hist) + ' wit=' + r.witnessCountAtMax);
    else console.log('m=' + m + ': mu=' + r.mu + ' maxE=' + r.maxE + ' deficientHist=' + JSON.stringify(r.deficientHist) + ' wit=' + r.witnessCountAtMax);
  }
}

const mode = process.argv[2];
if (mode === 'small') smallAll();
else if (mode === 'prod') productEnum(parseInt(process.argv[3]), parseInt(process.argv[4]));
else if (mode === 'agg') agg();
else throw new Error('mode?');
