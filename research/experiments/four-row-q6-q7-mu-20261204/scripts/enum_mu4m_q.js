#!/usr/bin/env node
'use strict';
// Exhaustive enumeration of maximal safe configurations on 4 x m board,
// general q in {5,6,7} (kyouen: forbidden = q stones on one circle or one line).
//
// Key reduction (proved for 4 x m, any q >= 5):
//  - a non-horizontal line meets <= 4 board points < q => only horizontal rows
//    can carry q collinear points; rows are capped at cap = min(m, q-1) stones
//    ("full" row blocks all of its empty cells).
//  - a blocking circle for an empty cell c must pass through c and >= q-1
//    stones, hence through >= q board points; a safety-violating circle
//    carries q stones, hence >= q board points. So ONLY circles through
//    >= q board points ("catalog circles") matter for safety and maximality.
//  - a circle meets each horizontal row in <= 2 points, so the extra row (the
//    row whose stones are chosen last, of size a_e) contributes <= 2 stones
//    to any circle. Blocking therefore needs catalog-circle count
//    cnt + d >= q-1 with d <= 2, i.e. only cnt in {q-3, q-2, q-1} can block:
//      cnt == q-1 : blocks all of its empty points (E must avoid it entirely)
//      cnt == q-2 : blocks its empty points iff E occupies >= 1 of its
//                   extra-row points (pair of extra points must not both be E)
//      cnt == q-3 : blocks its empty points iff E occupies both extra points
//    Safety w.r.t. E: cnt == q-1 => d = 0; cnt == q-2 => d <= 1; else free.
//
// Framework per profile (a0,a1,a2,a3), each ai in 0..cap, sum <= S:
//  - extra row e = row with minimum ai; bulk rows = other 3 rows, fixed by
//    DFS in descending ai order; a_e <= 4 supported (leaf loops up to 4-tuples).
//  - incremental per-catalog-circle stone counts (bulk only), active lists for
//    cnt == q-3, q-2, q-1; cnt >= q => unsafe, prune.
//  - feasibility prune after each completed bulk row (potential-based).
//  - leaf: cov1 (cnt==q-1) / cov2[t] (cnt==q-2 through extra position t) /
//    cov3[t1,t2] (cnt==q-3 through extra pair); E-loop over extra-row subsets;
//    safety via forbid masks (singles for cnt==q-1, pairs for cnt==q-2).
//
// Usage: node enum_mu4m_q.js <q> <m> <S> <outPrefix> [resume] [timeLimitSec] [profileFilter] [noprune] [stopAtFirst]
//   profileFilter: ';'-joined sorted profiles to run (e.g. "0,3,5,5"); empty = all
//   stopAtFirst: stop the whole run at the first recorded witness

const fs = require('fs');

const q = parseInt(process.argv[2], 10);
const m = parseInt(process.argv[3], 10);
const S = parseInt(process.argv[4], 10);
const outPrefix = process.argv[5] || 'out';
const resume = process.argv[6] === 'resume';
const timeLimitSec = parseFloat(process.argv[7] || '0');
const profileFilter = process.argv[8] || '';
const noPrune = process.argv[9] === 'noprune';
const stopAtFirst = process.argv[10] === 'stopAtFirst';

const ROWS = 4;
const NC = ROWS * m;
const CAP = Math.min(m, q - 1);
const FULL = (1 << m) - 1;
const t0 = Date.now();

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
const X = (c) => c % m;
const Y = (c) => (c / m) | 0;

// ---------- catalog of circles through >= q board points ----------
const cirKey = (x1, y1, x2, y2, x3, y3) => {
  const a11 = x2 - x1, a12 = y2 - y1, a21 = x3 - x1, a22 = y3 - y1;
  const det = a11 * a22 - a12 * a21;
  if (det === 0) return null;
  const r1 = x1 * x1 + y1 * y1, r2 = x2 * x2 + y2 * y2, r3 = x3 * x3 + y3 * y3;
  const b1 = -(r2 - r1), b2 = -(r3 - r1);
  const nB = b1 * a22 - b2 * a12;
  const nC = a11 * b2 - a21 * b1;
  const nD = -(r1 * det + nB * x1 + nC * y1);
  let g = gcd(gcd(Math.abs(det), Math.abs(nB)), gcd(Math.abs(nC), Math.abs(nD)));
  if (g === 0) g = 1;
  let D = det / g, B = nB / g, C = nC / g, E = nD / g;
  if (D < 0) { D = -D; B = -B; C = -C; E = -E; }
  return D + '|' + B + '|' + C + '|' + E;
};

const cmap = new Map();
for (let i = 0; i < NC; i++) {
  for (let j = i + 1; j < NC; j++) {
    for (let k = j + 1; k < NC; k++) {
      const key = cirKey(X(i), Y(i), X(j), Y(j), X(k), Y(k));
      if (key === null || cmap.has(key)) continue;
      const parts = key.split('|').map(Number);
      const D = parts[0], B = parts[1], C = parts[2], E = parts[3];
      const pts = [];
      for (let c = 0; c < NC; c++) {
        const x = X(c), y = Y(c);
        if (D * (x * x + y * y) + B * x + C * y + E === 0) pts.push(c);
      }
      cmap.set(key, pts.length >= q ? pts : null);
    }
  }
}
const circles = [];
for (const v of cmap.values()) if (v) circles.push(v);
const numCir = circles.length;
const rm = new Int32Array(numCir * 4);
const pCnt = new Int32Array(numCir * 4);
{
  let cid = 0;
  for (const pts of circles) {
    for (const p of pts) { const y = Y(p); rm[cid * 4 + y] |= 1 << X(p); pCnt[cid * 4 + y]++; }
    cid++;
  }
}
const perCell = new Array(NC);
for (let c = 0; c < NC; c++) perCell[c] = [];
{
  let cid = 0;
  for (const pts of circles) { for (const p of pts) perCell[p].push(cid); cid++; }
}
const ccStart = new Int32Array(NC + 1);
const ccArr = new Int32Array(perCell.reduce((s, l) => s + l.length, 0));
{
  let idx = 0;
  for (let c = 0; c < NC; c++) { ccStart[c] = idx; for (const cid of perCell[c]) ccArr[idx++] = cid; }
  ccStart[NC] = idx;
}

// ---------- DFS state: active lists for cnt == q-3, q-2, q-1 ----------
const cnt = new Int32Array(numCir);
// generic active-list machinery for the three classes
const CLS = [q - 3, q - 2, q - 1]; // cnt classes tracked (may include 0/1/2 for small q; guard)
const clsIdx = new Int32Array(numCir + 3); // cnt -> class index or -1
for (let c = 0; c < numCir + 3; c++) clsIdx[c] = -1;
for (let ci = 0; ci < 3; ci++) if (CLS[ci] >= 1 && CLS[ci] < q) clsIdx[CLS[ci]] = ci;
const act = [new Int32Array(numCir), new Int32Array(numCir), new Int32Array(numCir)];
const posInAct = [new Int32Array(numCir).fill(-1), new Int32Array(numCir).fill(-1), new Int32Array(numCir).fill(-1)];
let nAct = [0, 0, 0];
let unsafe = 0;

function pushC(ci, cid) { posInAct[ci][cid] = nAct[ci]; act[ci][nAct[ci]++] = cid; }
function popC(ci, cid) { const p = posInAct[ci][cid]; nAct[ci]--; const last = act[ci][nAct[ci]]; act[ci][p] = last; posInAct[ci][last] = p; posInAct[ci][cid] = -1; }

function place(cell) {
  for (let i = ccStart[cell], e = ccStart[cell + 1]; i < e; i++) {
    const cid = ccArr[i];
    const o = cnt[cid]; cnt[cid] = o + 1;
    const ci = clsIdx[o + 1];
    if (ci >= 0) {
      pushC(ci, cid);
      const po = clsIdx[o];
      if (po >= 0) popC(po, cid);
    } else if (o + 1 === q) { unsafe++; const po = clsIdx[q - 1]; if (po >= 0) popC(po, cid); }
  }
}
function unplace(cell) {
  for (let i = ccStart[cell], e = ccStart[cell + 1]; i < e; i++) {
    const cid = ccArr[i];
    const o = cnt[cid]; cnt[cid] = o - 1;
    if (o === q) { unsafe--; const ci = clsIdx[q - 1]; if (ci >= 0) pushC(ci, cid); }
    else {
      const ci = clsIdx[o];
      if (ci >= 0) popC(ci, cid);
      const pn = clsIdx[o - 1];
      if (pn >= 0) pushC(pn, cid);
    }
  }
}

// ---------- per-profile run ----------
const chosenMask = new Int32Array(4);
const chosenList = [[], [], [], []];
let a = null, eRow = 0, bulk = null, pot1 = null, pot2 = null, profCount = 0;
let hist = {};
let witnesses = [];
let witnessCap = 200000;
let witnessesDropped = 0;
let stoppedAtFirst = false;
// cov2[t] (cnt==q-2 through extra position t) and cov3[pair] (cnt==q-3)
const cov2 = new Int32Array(m * 4); const cov2Touched = [];
const cov3 = new Int32Array(m * m * 4); const cov3Touched = [];
const pairForbid = new Uint8Array(m * m); const pfTouched = [];

function cellFeas(c, pot, ecap) {
  const need = q - 1;
  for (let i = ccStart[c], e = ccStart[c + 1]; i < e; i++) {
    const cid = ccArr[i];
    if (cnt[cid] + pot[cid] + ecap >= need) return true;
  }
  return false;
}

function feasible(ri) {
  if (noPrune) return true;
  const pot = ri === 0 ? pot1 : pot2;
  const ecapOther = Math.min(2, a[eRow]);
  for (let bi = 0; bi <= ri; bi++) {
    const y = bulk[bi];
    if (a[y] === CAP) continue;
    const empty = FULL & ~chosenMask[y];
    if (empty === 0) continue;
    for (let x = 0; x < m; x++) {
      if ((empty >> x) & 1) { if (!cellFeas(y * m + x, pot, ecapOther)) return false; }
    }
  }
  const ecapE = Math.min(1, a[eRow]);
  let infeas = 0;
  for (let x = 0; x < m; x++) {
    if (!cellFeas(eRow * m + x, pot, ecapE)) { infeas++; if (infeas > a[eRow]) return false; }
  }
  return true;
}

function resetLeafStructs() {
  for (const t of cov2Touched) { cov2[t * 4] = 0; cov2[t * 4 + 1] = 0; cov2[t * 4 + 2] = 0; cov2[t * 4 + 3] = 0; }
  cov2Touched.length = 0;
  for (const p of cov3Touched) { cov3[p * 4] = 0; cov3[p * 4 + 1] = 0; cov3[p * 4 + 2] = 0; cov3[p * 4 + 3] = 0; }
  cov3Touched.length = 0;
  for (const p of pfTouched) pairForbid[p] = 0;
  pfTouched.length = 0;
}

function record(E) {
  const size = a[0] + a[1] + a[2] + a[3];
  hist[size] = (hist[size] || 0) + 1;
  profCount++;
  if (witnesses.length < witnessCap) {
    const rows = [];
    for (let y = 0; y < 4; y++) rows.push(y === eRow ? E.slice() : chosenList[y].slice());
    witnesses.push({ m, q, size, rows });
    if (stopAtFirst) stoppedAtFirst = true;
  } else witnessesDropped++;
}

function coveredAll(cvs, needE) {
  for (let y = 0; y < 4; y++) {
    if (y === eRow) { if (needE & ~cvs[y]) return false; }
    else {
      let need = 0;
      if (a[y] < CAP) need = FULL & ~chosenMask[y];
      if (need & ~cvs[y]) return false;
    }
  }
  return true;
}

// class indices: c1 = class of cnt==q-1 (cov1/forbid singles), c2 = cnt==q-2, c3 = cnt==q-3
let c1 = -1, c2c = -1, c3 = -1;

function leaf() {
  if (unsafe > 0) return;
  const ae = a[eRow];
  let cv0 = 0, cv1 = 0, cv2 = 0, cv3r = 0, forbid1 = 0;
  for (let i = 0; i < nAct[c1]; i++) {
    const cid = act[c1][i], b = cid * 4;
    cv0 |= rm[b]; cv1 |= rm[b + 1]; cv2 |= rm[b + 2]; cv3r |= rm[b + 3];
    forbid1 |= rm[b + eRow];
  }
  const cvs = [cv0, cv1, cv2, cv3r];
  if (ae === 0) {
    if (coveredAll(cvs, FULL)) record([]);
    return;
  }
  resetLeafStructs();
  // cnt == q-2 circles: cov2[t] per extra position t; forbid pairs of extra points
  for (let i = 0; i < nAct[c2c]; i++) {
    const cid = act[c2c][i], b = cid * 4;
    const em = rm[b + eRow];
    if (em === 0) continue;
    for (let t = 0; t < m; t++) {
      if ((em >> t) & 1) {
        const o = t * 4;
        if (cov2[o] === 0 && cov2[o + 1] === 0 && cov2[o + 2] === 0 && cov2[o + 3] === 0) cov2Touched.push(t);
        cov2[o] |= rm[b]; cov2[o + 1] |= rm[b + 1]; cov2[o + 2] |= rm[b + 2]; cov2[o + 3] |= rm[b + 3];
      }
    }
    let t1 = -1, t2 = -1;
    for (let t = 0; t < m; t++) if ((em >> t) & 1) { if (t1 < 0) t1 = t; else { t2 = t; break; } }
    if (t2 >= 0) { const p = t1 * m + t2; if (!pairForbid[p]) { pairForbid[p] = 1; pfTouched.push(p); } }
  }
  // cnt == q-3 circles: cov3[t1,t2] per extra pair (only needed when ae >= 2)
  if (ae >= 2 && c3 >= 0) {
    for (let i = 0; i < nAct[c3]; i++) {
      const cid = act[c3][i], b = cid * 4;
      const em = rm[b + eRow];
      let t1 = -1, t2 = -1;
      for (let t = 0; t < m; t++) if ((em >> t) & 1) { if (t1 < 0) t1 = t; else { t2 = t; break; } }
      if (t2 < 0) continue;
      const p = t1 * m + t2, o = p * 4;
      if (cov3[o] === 0 && cov3[o + 1] === 0 && cov3[o + 2] === 0 && cov3[o + 3] === 0) cov3Touched.push(p);
      cov3[o] |= rm[b]; cov3[o + 1] |= rm[b + 1]; cov3[o + 2] |= rm[b + 2]; cov3[o + 3] |= rm[b + 3];
    }
  }
  const addCov = (cc, ts) => {
    // cc = [cv0..cv3] copy target; ts = array of chosen extra positions
    for (let y = 0; y < 4; y++) cc[y] = cvs[y];
    for (const t of ts) { const o = t * 4; cc[0] |= cov2[o]; cc[1] |= cov2[o + 1]; cc[2] |= cov2[o + 2]; cc[3] |= cov2[o + 3]; }
    for (let i = 0; i < ts.length; i++) for (let j = i + 1; j < ts.length; j++) {
      const p = ts[i] * m + ts[j], o = p * 4;
      cc[0] |= cov3[o]; cc[1] |= cov3[o + 1]; cc[2] |= cov3[o + 2]; cc[3] |= cov3[o + 3];
    }
  };
  if (ae === 1) {
    for (let t = 0; t < m; t++) {
      if ((forbid1 >> t) & 1) continue;
      const cc = [0, 0, 0, 0];
      addCov(cc, [t]);
      if (coveredAll(cc, FULL & ~(1 << t))) record([t]);
      if (stoppedAtFirst) return;
    }
  } else if (ae === 2) {
    for (let t1 = 0; t1 < m; t1++) {
      if ((forbid1 >> t1) & 1) continue;
      for (let t2 = t1 + 1; t2 < m; t2++) {
        if ((forbid1 >> t2) & 1) continue;
        if (pairForbid[t1 * m + t2]) continue;
        const cc = [0, 0, 0, 0];
        addCov(cc, [t1, t2]);
        if (coveredAll(cc, FULL & ~((1 << t1) | (1 << t2)))) record([t1, t2]);
        if (stoppedAtFirst) return;
      }
    }
  } else if (ae === 3) {
    for (let t1 = 0; t1 < m; t1++) {
      if ((forbid1 >> t1) & 1) continue;
      for (let t2 = t1 + 1; t2 < m; t2++) {
        if ((forbid1 >> t2) & 1) continue;
        if (pairForbid[t1 * m + t2]) continue;
        for (let t3 = t2 + 1; t3 < m; t3++) {
          if ((forbid1 >> t3) & 1) continue;
          if (pairForbid[t1 * m + t3] || pairForbid[t2 * m + t3]) continue;
          const cc = [0, 0, 0, 0];
          addCov(cc, [t1, t2, t3]);
          if (coveredAll(cc, FULL & ~((1 << t1) | (1 << t2) | (1 << t3)))) record([t1, t2, t3]);
          if (stoppedAtFirst) return;
        }
      }
    }
  } else if (ae === 4) {
    for (let t1 = 0; t1 < m; t1++) {
      if ((forbid1 >> t1) & 1) continue;
      for (let t2 = t1 + 1; t2 < m; t2++) {
        if ((forbid1 >> t2) & 1) continue;
        if (pairForbid[t1 * m + t2]) continue;
        for (let t3 = t2 + 1; t3 < m; t3++) {
          if ((forbid1 >> t3) & 1) continue;
          if (pairForbid[t1 * m + t3] || pairForbid[t2 * m + t3]) continue;
          for (let t4 = t3 + 1; t4 < m; t4++) {
            if ((forbid1 >> t4) & 1) continue;
            if (pairForbid[t1 * m + t4] || pairForbid[t2 * m + t4] || pairForbid[t3 * m + t4]) continue;
            const cc = [0, 0, 0, 0];
            addCov(cc, [t1, t2, t3, t4]);
            if (coveredAll(cc, FULL & ~((1 << t1) | (1 << t2) | (1 << t3) | (1 << t4)))) record([t1, t2, t3, t4]);
            if (stoppedAtFirst) return;
          }
        }
      }
    }
  } else {
    throw new Error('extra row has ' + ae + ' stones; unsupported (max 4)');
  }
}

function dfs(ri, minX, need) {
  if (stoppedAtFirst) return;
  if (need === 0) {
    if (ri === 2) { leaf(); return; }
    if (!feasible(ri)) return;
    dfs(ri + 1, 0, a[bulk[ri + 1]]);
    return;
  }
  const row = bulk[ri];
  for (let x = minX; x <= m - need; x++) {
    const cell = row * m + x;
    place(cell);
    chosenMask[row] |= 1 << x;
    chosenList[row].push(x);
    dfs(ri, x + 1, need - 1);
    chosenList[row].pop();
    chosenMask[row] &= ~(1 << x);
    unplace(cell);
    if (stoppedAtFirst) return;
  }
}

function processProfile(prof) {
  a = prof;
  profCount = 0;
  eRow = 0;
  for (let y = 1; y < 4; y++) if (a[y] < a[eRow]) eRow = y;
  if (a[eRow] > 4) throw new Error('extra row has ' + a[eRow] + ' stones; unsupported');
  bulk = [0, 1, 2, 3].filter(y => y !== eRow).sort((u, v) => (a[v] - a[u]) || (u - v));
  pot1 = new Int32Array(numCir);
  pot2 = new Int32Array(numCir);
  for (let cid = 0; cid < numCir; cid++) {
    const b = cid * 4;
    pot1[cid] = Math.min(a[bulk[1]], pCnt[b + bulk[1]]) + Math.min(a[bulk[2]], pCnt[b + bulk[2]]);
    pot2[cid] = Math.min(a[bulk[2]], pCnt[b + bulk[2]]);
  }
  for (let y = 0; y < 4; y++) { chosenMask[y] = 0; chosenList[y].length = 0; }
  dfs(0, 0, a[bulk[0]]);
  return profCount;
}

// ---------- main ----------
// class index resolution (after q known)
c1 = clsIdx[q - 1]; c2c = clsIdx[q - 2]; c3 = clsIdx[q - 3];
if (c1 < 0 || c2c < 0) throw new Error('q too small: classes undefined');

const profFilterSet = new Set(profileFilter ? profileFilter.split(';').map(s => s.trim()) : []);
const profiles = [];
for (let a0 = 0; a0 <= CAP; a0++) for (let a1 = 0; a1 <= CAP; a1++) for (let a2 = 0; a2 <= CAP; a2++) for (let a3 = 0; a3 <= CAP; a3++) {
  const p = [a0, a1, a2, a3];
  const s = a0 + a1 + a2 + a3;
  if (s === 0 || s > S) continue;
  const sorted = p.slice().sort((u, v) => u - v).join(',');
  if (profileFilter && !profFilterSet.has(sorted)) continue;
  profiles.push({ p, s, sorted });
}
profiles.sort((u, v) => (u.s - v.s) || (u.p[0] - v.p[0]) || (u.p[1] - v.p[1]) || (u.p[2] - v.p[2]) || (u.p[3] - v.p[3]));

const progressFile = outPrefix + '.progress.jsonl';
const doneSet = new Set();
if (resume && fs.existsSync(progressFile)) {
  for (const line of fs.readFileSync(progressFile, 'utf8').split('\n')) {
    if (!line.trim()) continue;
    try { doneSet.add(JSON.parse(line).p.join(',')); } catch (e) { }
  }
}

let incomplete = false;
let processed = 0;
for (const prof of profiles) {
  const pk = prof.p.join(',');
  if (doneSet.has(pk)) continue;
  if (stoppedAtFirst) { incomplete = true; break; }
  if (timeLimitSec > 0 && (Date.now() - t0) / 1000 > timeLimitSec) { incomplete = true; break; }
  const n = processProfile(prof.p);
  processed++;
  fs.appendFileSync(progressFile, JSON.stringify({ p: prof.p, n }) + '\n');
}
if (!stoppedAtFirst && processed + doneSet.size >= profiles.length) incomplete = false;
else incomplete = true;

const result = {
  q, m, S, complete: !incomplete, noPrune, stopAtFirst, cap: CAP, numCircles: numCir,
  profilesTotal: profiles.length, profilesDone: doneSet.size + processed,
  hist: Object.fromEntries(Object.entries(hist).map(([k, v]) => [k, v]).sort((x, y) => x[0] - y[0])),
  witnessesRecorded: witnesses.length, witnessesDropped,
  elapsedMs: Date.now() - t0,
};
fs.writeFileSync(outPrefix + '.result.json', JSON.stringify(result, null, 1));
fs.writeFileSync(outPrefix + '.witnesses.jsonl', witnesses.map(w => JSON.stringify(w)).join('\n') + (witnesses.length ? '\n' : ''));
console.log('RESULT ' + JSON.stringify(result));
