#!/usr/bin/env node
// census_q8.js — geometry-direct census of maximal safe configurations on
// 4 x m boards, q = 8 (8 collinear or 8 concyclic => loss), by level Sigma
// (stone count), m = 1..10.
//
// Assumption-free in the sense that:
//   * the circle catalog is built from scratch by enumerating all point
//     triples and normalizing the integer circle equation D(x^2+y^2)+Ux+Vy+W=0
//     (no use of the C_t local-circle characterization theorem);
//   * safety and maximality are checked directly from the definitions:
//       safe      <=> every row has <= 7 stones and every catalog circle
//                     (>=8 board points) has <= 7 stones;
//       maximal   <=> for every empty cell x, adding x violates safety:
//                     either x's row has exactly 7 stones (row-block), or some
//                     catalog circle C contains x and has exactly 7 stones
//                     (equivalently |C cap E| = 1, x the unique empty on C).
//   * enumeration of empty-cell sets E is by row profiles with the elementary
//     row-safety requirement (each row >= m-7 empties).
//
// Levels covered:
//   m = 1..3 : full board only (catalog empty => any subset safe).
//   m = 4..7 : |E| = 0..m-2 (m-1 would be Sigma < mu; included as 0-control).
//   m = 8    : |E| = 0..8    (full elementary range; |E|>=9 excluded by the
//              elementary bound #deficient empties <= #circles).
//   m = 9    : |E| = 8,9,10  (mu..wall).
//   m = 10   : |E| = 12,13   (mu..wall); |E|=12 raw, |E|=13 kill-pruned DFS.
//
// Output: output/census_m1_m10.json plus witness dumps; stdout summary.

"use strict";
const fs = require("fs");
const crypto = require("crypto");

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }

// ---------------- from-scratch catalog ----------------
function buildCatalog(m) {
  const pts = [];
  for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++) pts.push([y, x]);
  const n = pts.length;
  const map = new Map();
  for (let i = 0; i < n; i++)
    for (let j = i + 1; j < n; j++)
      for (let k = j + 1; k < n; k++) {
        const [y1, x1] = pts[i], [y2, x2] = pts[j], [y3, x3] = pts[k];
        const a11 = x2 - x1, a12 = y2 - y1, a21 = x3 - x1, a22 = y3 - y1;
        const det = a11 * a22 - a12 * a21;
        if (det === 0) continue;
        const B1 = -(x2 * x2 - x1 * x1 + y2 * y2 - y1 * y1);
        const B2 = -(x3 * x3 - x1 * x1 + y3 * y3 - y1 * y1);
        const un = B1 * a22 - B2 * a12;
        const vn = a11 * B2 - a21 * B1;
        const dn = det;
        const wn = -dn * (x1 * x1 + y1 * y1) - un * x1 - vn * y1;
        let g = gcd(gcd(Math.abs(un), Math.abs(vn)), Math.abs(wn));
        g = gcd(g, Math.abs(dn));
        if (g === 0) g = 1;
        let U = un / g, V = vn / g, W = wn / g, D = dn / g;
        if (D < 0) { U = -U; V = -V; W = -W; D = -D; }
        map.set(D + "," + U + "," + V + "," + W, 0);
      }
  const circles = [];
  for (const key of map.keys()) {
    const [D, U, V, W] = key.split(",").map(Number);
    const set = [];
    for (let y = 0; y < 4; y++) for (let x = 0; x < m; x++)
      if (D * (x * x + y * y) + U * x + V * y + W === 0) set.push(y * m + x);
    if (set.length >= 8) circles.push(set);
  }
  circles.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  return circles;
}

// ---------------- popcount table (<= 20 bits) ----------------
const POP = new Uint8Array(1 << 20);
for (let i = 1; i < POP.length; i++) POP[i] = POP[i >> 1] + (i & 1);

function bitsToCols(cm) {
  const ids = [];
  let bits = cm;
  while (bits) { const c = 31 - Math.clz32(bits & -bits); ids.push(c); bits &= bits - 1; }
  return ids;
}

function rowCombos(m, k) {
  const out = [];
  const rec = (start, left, cur) => {
    if (left === 0) { out.push(cur); return; }
    for (let c = start; c <= m - left; c++) rec(c + 1, left - 1, cur | (1 << c));
  };
  rec(0, k, 0);
  return out;
}

// ---------------- raw profile census (m = 4..10) ----------------
function censusRaw(m, levels, witnessCap) {
  const cat = buildCatalog(m);
  const C = cat.length;
  const clo = new Array(C), chi = new Array(C);
  // rows 0,1 -> low word bit id; rows 2,3 -> high word bit id-2m
  for (let i = 0; i < C; i++) {
    let l = 0, h = 0;
    for (const id of cat[i]) { if (id < 2 * m) l |= 1 << id; else h |= 1 << (id - 2 * m); }
    clo[i] = l; chi[i] = h;
  }
  const cellCircles = Array.from({ length: 4 * m }, () => []);
  for (let i = 0; i < C; i++) for (const id of cat[i]) cellCircles[id].push(i);

  const comboCache = new Map();
  const combos = (k) => { if (!comboCache.has(k)) comboCache.set(k, rowCombos(m, k)); return comboCache.get(k); };

  const minRowE = Math.max(0, m - 7);
  const results = {};
  const witnesses = {};

  for (const total of levels) {
    const byProfile = {};
    let tot = 0;
    const wit = [];
    const rec = (row, left, prof) => {
      if (row === 3) {
        const e3 = left;
        if (e3 < minRowE) return;
        const profile = prof.concat(e3);
        const key = profile.join(",");
        const c0 = combos(profile[0]), c1 = combos(profile[1]),
              c2 = combos(profile[2]), c3 = combos(profile[3]);
        // per-combo low/high word contributions
        const w = (r, cm) => r < 2 ? cm << (r * m) : cm << ((r - 2) * m);
        // deficient rows of this profile (need circle service)
        const defRows = [];
        for (let r = 0; r < 4; r++) if (profile[r] > m - 7) defRows.push(r);
        let cnt = 0;
        for (let a = 0; a < c0.length; a++) {
          const lo0 = w(0, c0[a]), hi0 = 0;
          for (let b = 0; b < c1.length; b++) {
            const lo1 = lo0 | w(1, c1[b]), hi1 = hi0;
            for (let c = 0; c < c2.length; c++) {
              const lo2 = lo1, hi2 = hi1 | w(2, c2[c]);
              for (let d = 0; d < c3.length; d++) {
                const lo = lo2, hi = hi2 | w(3, c3[d]);
                let ok = true;
                for (let i = 0; i < C; i++) if (!((lo & clo[i]) | (hi & chi[i]))) { ok = false; break; }
                if (!ok) continue;
                // maximality on deficient rows
                for (let ri = 0; ri < defRows.length && ok; ri++) {
                  const r = defRows[ri];
                  const cm = r === 0 ? c0[a] : r === 1 ? c1[b] : r === 2 ? c2[c] : c3[d];
                  for (const col of bitsToCols(cm)) {
                    const x = r * m + col;
                    let served = false;
                    for (let q = 0; q < cellCircles[x].length; q++) {
                      const ci = cellCircles[x][q];
                      if (POP[(lo & clo[ci]) | (hi & chi[ci])] === 1) { served = true; break; }
                    }
                    if (!served) { ok = false; break; }
                  }
                }
                if (!ok) continue;
                cnt++;
                if (wit.length < witnessCap) {
                  const e = [];
                  for (const col of bitsToCols(c0[a])) e.push(col);
                  for (const col of bitsToCols(c1[b])) e.push(m + col);
                  for (const col of bitsToCols(c2[c])) e.push(2 * m + col);
                  for (const col of bitsToCols(c3[d])) e.push(3 * m + col);
                  wit.push(e);
                }
              }
            }
          }
        }
        byProfile[key] = cnt;
        tot += cnt;
      } else {
        for (let e = minRowE; e <= left - minRowE * (3 - row); e++) rec(row + 1, left - e, prof.concat(e));
      }
    };
    rec(0, total, []);
    results["|E|=" + total] = { total: tot, byProfile };
    witnesses["|E|=" + total] = wit;
  }
  return { cat, results, witnesses };
}

// ---------------- m = 10, |E| = 13 kill-prune census ----------------
function censusM10E13(m) {
  const cat = buildCatalog(m);
  const C = cat.length;
  const clo = new Array(C), chi = new Array(C);
  for (let i = 0; i < C; i++) {
    let l = 0, h = 0;
    for (const id of cat[i]) { if (id < 2 * m) l |= 1 << id; else h |= 1 << (id - 2 * m); }
    clo[i] = l; chi[i] = h;
  }
  const circRowMask = Array.from({ length: C }, () => [0, 0, 0, 0]);
  for (let i = 0; i < C; i++) for (const id of cat[i]) circRowMask[i][(id / m) | 0] |= 1 << (id % m);
  const cellCircles = Array.from({ length: 4 * m }, () => []);
  for (let i = 0; i < C; i++) for (const id of cat[i]) cellCircles[id].push(i);

  const combos4 = rowCombos(m, 4);
  const combos3 = rowCombos(m, 3);
  const combos3Cols = combos3.map(bitsToCols);

  const byD = [0, 0, 0, 0];
  let total = 0;
  const witnesses = [];

  for (let d = 0; d < 4; d++) {
    for (const Ed of combos4) {
      const cols = bitsToCols(Ed);
      let ok = true;
      const cand = cols.map(col => {
        const x = d * m + col;
        const list = [];
        for (const ci of cellCircles[x]) {
          if ((circRowMask[ci][d] & Ed) === (1 << col)) list.push(ci);
        }
        return list;
      });
      for (const list of cand) if (list.length === 0) { ok = false; break; }
      if (!ok) continue;
      for (const list of cand) if (list.length > 30) throw new Error("cand list too long");

      const others = [0, 1, 2, 3].filter(r => r !== d);
      let curLo = 0, curHi = 0;
      const curIds = [];
      if (d < 2) curLo = Ed << (d * m); else curHi = Ed << ((d - 2) * m);
      for (const col of cols) curIds.push(d * m + col);

      const dfs = (ri, live) => {
        if (ri === 3) {
          for (let i = 0; i < C; i++) if (!((curLo & clo[i]) | (curHi & chi[i]))) return;
          total++; byD[d]++;
          if (witnesses.length < 100000) {
            const e = curIds.slice().sort((a, b) => a - b);
            witnesses.push(e);
          }
          return;
        }
        const r = others[ri];
        const base = r * m;
        for (let t = 0; t < combos3.length; t++) {
          const cm = combos3[t];
          let allLive = true;
          const newLive = [0, 0, 0, 0];
          for (let c = 0; c < 4; c++) {
            let lv = live[c];
            const list = cand[c];
            for (let b = 0; b < list.length; b++) {
              if (!(lv & (1 << b))) continue;
              if (circRowMask[list[b]][r] & cm) lv &= ~(1 << b);
            }
            if (lv === 0) { allLive = false; break; }
            newLive[c] = lv;
          }
          if (!allLive) continue;
          const prevLo = curLo, prevHi = curHi, prevN = curIds.length;
          if (r < 2) curLo |= cm << (r * m); else curHi |= cm << ((r - 2) * m);
          for (const col of combos3Cols[t]) curIds.push(base + col);
          dfs(ri + 1, newLive);
          curLo = prevLo; curHi = prevHi; curIds.length = prevN;
        }
      };
      dfs(0, cand.map(list => (1 << list.length) - 1));
    }
  }
  return { total, byD, witnesses };
}

// ---------------- driver ----------------
const STAGE = process.argv[2] || "all"; // all | small (m=1..8) | m9 | m10

function main() {
  const t0 = Date.now();
  const out = { meta: { script: "census_q8.js", stage: STAGE, started: new Date().toISOString() }, boards: {} };

  const expected = {
    1: { "4": 1 }, 2: { "8": 1 }, 3: { "12": 1 },
    4: { "15": 8 },
    5: { "18": 36, "19": 2 },
    6: { "21": 144, "22": 28 },
    7: { "24": 256, "25": 192, "26": 8 },
    8: { "25": 400, "26": 2700, "27": 3740, "28": 388 },
    9: { "26": 1720, "27": 38476, "28": 745056 },
    10: { "27": 6400, "28": 144984310 },
  };

  for (let m = 1; m <= 3; m++) {
    const cat = buildCatalog(m);
    out.boards["m=" + m] = { catalogCircles: cat.length, levels: { [4 * m]: 1 }, note: "empty catalog: every subset safe, only full board is maximal" };
  }

  if (STAGE === "small" || STAGE === "all") {
  for (let m = 4; m <= 7; m++) {
    const t1 = Date.now();
    const levels = [];
    for (let e = 0; e <= m - 2; e++) levels.push(e);
    const { cat, results } = censusRaw(m, levels, 100000);
    const levelTable = {};
    for (const k of Object.keys(results)) {
      const e = Number(k.slice(4));
      levelTable[4 * m - e] = results[k].total;
    }
    const struct = cat.map(set => {
      const byRow = [[], [], [], []];
      for (const id of set) byRow[(id / m) | 0].push(id % m);
      return byRow;
    });
    out.boards["m=" + m] = { catalogCircles: cat.length, catalogStructure: struct, levels: levelTable, byProfile: results, ms: Date.now() - t1 };
  }

  // m = 8: |E| = 0..8, witnesses all levels
  {
    const t1 = Date.now();
    const levels = [];
    for (let e = 0; e <= 8; e++) levels.push(e);
    const { cat, results, witnesses } = censusRaw(8, levels, 100000);
    const levelTable = {};
    for (const k of Object.keys(results)) {
      const e = Number(k.slice(4));
      levelTable[32 - e] = results[k].total;
    }
    const struct = cat.map(set => {
      const byRow = [[], [], [], []];
      for (const id of set) byRow[(id / 8) | 0].push(id % 8);
      return byRow;
    });
    const witAll = []
      .concat(witnesses["|E|=4"], witnesses["|E|=5"], witnesses["|E|=6"], witnesses["|E|=7"]);
    out.boards["m=8"] = { catalogCircles: cat.length, catalogStructure: struct, levels: levelTable, byProfile: results, ms: Date.now() - t1 };
    fs.writeFileSync(__dirname + "/../output/witnesses_m8_all.jsonl",
      witAll.map(e => JSON.stringify(e)).join("\n") + "\n");
  }
  }

  // m = 9: |E| = 8,9,10 ; wall stream md5 over ALL witnesses
  if (STAGE === "m9" || STAGE === "all") {
  {
    const t1 = Date.now();
    const { cat, results, witnesses } = censusRaw(9, [8, 9, 10], 1000000);
    const levelTable = {};
    for (const k of Object.keys(results)) {
      const e = Number(k.slice(4));
      levelTable[36 - e] = results[k].total;
    }
    const struct = cat.map(set => {
      const byRow = [[], [], [], []];
      for (const id of set) byRow[(id / 9) | 0].push(id % 9);
      return byRow;
    });
    const h = crypto.createHash("md5");
    for (const e of witnesses["|E|=8"]) h.update(JSON.stringify(e) + "\n");
    const witSub = witnesses["|E|=10"].concat(witnesses["|E|=9"]);
    out.boards["m=9"] = {
      catalogCircles: cat.length, catalogStructure: struct, levels: levelTable,
      byProfile: results,
      wallWitnessStreamMd5: h.digest("hex"),
      ms: Date.now() - t1,
    };
    fs.writeFileSync(__dirname + "/../output/witnesses_m9_s26_s27.jsonl",
      witSub.map(e => JSON.stringify(e)).join("\n") + "\n");
  }
  }

  // m = 10: |E| = 12 raw (wall), |E| = 13 kill-prune
  if (STAGE === "m10" || STAGE === "all") {
  {
    const t1 = Date.now();
    const { cat, results, witnesses } = censusRaw(10, [12], 10000);
    const wall = results["|E|=12"].total;
    const t2 = Date.now();
    const kp = censusM10E13(10);
    const struct = cat.map(set => {
      const byRow = [[], [], [], []];
      for (const id of set) byRow[(id / 10) | 0].push(id % 10);
      return byRow;
    });
    out.boards["m=10"] = {
      catalogCircles: cat.length, catalogStructure: struct,
      levels: { 28: wall, 27: kp.total },
      wallWitnessSample: witnesses["|E|=12"].slice(0, 20),
      e13: { total: kp.total, byDeficientRow: kp.byD },
      msWall: t2 - t1, msE13: Date.now() - t2,
    };
    fs.writeFileSync(__dirname + "/../output/witnesses_m10_s27.jsonl",
      kp.witnesses.map(e => JSON.stringify(e)).join("\n") + "\n");
    fs.writeFileSync(__dirname + "/../output/witnesses_m10_wall_sample.jsonl",
      witnesses["|E|=12"].slice(0, 10000).map(e => JSON.stringify(e)).join("\n") + "\n");
  }
  }

  const checks = [];
  for (const mk of Object.keys(expected)) {
    const m = Number(mk.slice(2));
    const got = out.boards["m=" + m] ? out.boards["m=" + m].levels : null;
    if (!got) continue;
    for (const sk of Object.keys(expected[mk])) {
      const sigma = Number(sk);
      const exp = expected[mk][sk];
      const g = got[sigma] === undefined ? 0 : got[sigma];
      checks.push({ m, sigma, expected: exp, got: g, match: g === exp });
    }
  }
  out.expectedChecks = checks;
  out.meta.finished = new Date().toISOString();
  out.meta.totalMs = Date.now() - t0;
  fs.writeFileSync(__dirname + "/../output/census_" + (STAGE === "all" ? "m1_m10" : STAGE) + ".json", JSON.stringify(out, null, 1));
  for (const mk of Object.keys(out.boards)) {
    const b = out.boards[mk];
    console.log(mk, "levels:", JSON.stringify(b.levels), "ms:", b.ms || b.msWall || "-");
  }
  console.log("expectedChecks all match:", checks.every(c => c.match));
}
main();
