#!/usr/bin/env node
'use strict';
// Exhaustive enumeration of maximal safe configurations on 4 x m board, q = 5.
// (kyouen game: forbidden = 5 stones on one circle or one line)
//
// Key reduction (proved for 4 x m, q = 5):
//  - a non-horizontal line meets <= 4 board points => only horizontal rows can
//    carry 5 collinear points; rows are capped at 4 stones ("full").
//  - a blocking circle for an empty cell c must pass through c and >= 4 stones,
//    hence through >= 5 board points; a safety-violating circle carries 5
//    stones, hence >= 5 board points. So ONLY circles through >= 5 board
//    points ("catalog circles") matter for both safety and maximality.
//
// Framework per profile (a0,a1,a2,a3), each ai in 0..4, sum <= S:
//  - extra row e = row with minimum ai (first index); a_e <= 3 for S <= 15.
//  - bulk rows = other 3 rows, fixed by DFS in descending ai order.
//  - incremental per-catalog-circle stone counts (bulk only), active lists for
//    cnt == 2, 3, 4; cnt >= 5 => unsafe, prune.
//  - feasibility prune after each completed bulk row (potential-based).
//  - leaf: cov4 (cnt==4 circles) / cov3[t] (cnt==3 circles through extra-row
//    position t) / cov2[t1,t2] (cnt==2 circles through two extra positions);
//    E-loop over extra-row positions of size a_e; safety via forbid masks.
//
// Usage: node enum_mu4m.js <m> <S> <outPrefix> [resume] [timeLimitSec] [profileFilter] [noprune]

const fs = require('fs');

const m = parseInt(process.argv[2], 10);
const S = parseInt(process.argv[3], 10);
const outPrefix = process.argv[4] || 'out';
const resume = process.argv[5] === 'resume';
const timeLimitSec = parseFloat(process.argv[6] || '0');
const profileFilter = process.argv[7] || '';
const noPrune = process.argv[8] === 'noprune';

const ROWS = 4;
const NC = ROWS * m;
const FULL = (1 << m) - 1;
const t0 = Date.now();

function gcd(a, b) { while (b) { const t = a % b; a = b; b = t; } return a; }
const X = (c) => c % m;
const Y = (c) => (c / m) | 0;

// ---------- catalog of circles through >= 5 board points ----------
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
      cmap.set(key, pts.length >= 5 ? pts : null);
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

// ---------- DFS state ----------
const cnt = new Int32Array(numCir);
const act2 = new Int32Array(numCir), pos2 = new Int32Array(numCir).fill(-1); let n2 = 0;
const act3 = new Int32Array(numCir), pos3 = new Int32Array(numCir).fill(-1); let n3 = 0;
const act4 = new Int32Array(numCir), pos4 = new Int32Array(numCir).fill(-1); let n4 = 0;
let unsafe = 0;

function push2(cid) { pos2[cid] = n2; act2[n2++] = cid; }
function pop2(cid) { const p = pos2[cid]; n2--; const last = act2[n2]; act2[p] = last; pos2[last] = p; pos2[cid] = -1; }
function push3(cid) { pos3[cid] = n3; act3[n3++] = cid; }
function pop3(cid) { const p = pos3[cid]; n3--; const last = act3[n3]; act3[p] = last; pos3[last] = p; pos3[cid] = -1; }
function push4(cid) { pos4[cid] = n4; act4[n4++] = cid; }
function pop4(cid) { const p = pos4[cid]; n4--; const last = act4[n4]; act4[p] = last; pos4[last] = p; pos4[cid] = -1; }

function place(cell) {
  for (let i = ccStart[cell], e = ccStart[cell + 1]; i < e; i++) {
    const cid = ccArr[i];
    const o = cnt[cid]; cnt[cid] = o + 1;
    if (o === 1) push2(cid);
    else if (o === 2) { pop2(cid); push3(cid); }
    else if (o === 3) { pop3(cid); push4(cid); }
    else if (o === 4) { pop4(cid); unsafe++; }
  }
}
function unplace(cell) {
  for (let i = ccStart[cell], e = ccStart[cell + 1]; i < e; i++) {
    const cid = ccArr[i];
    const o = cnt[cid]; cnt[cid] = o - 1;
    if (o === 2) pop2(cid);
    else if (o === 3) { pop3(cid); push2(cid); }
    else if (o === 4) { pop4(cid); push3(cid); }
    else if (o === 5) { unsafe--; push4(cid); }
  }
}

// ---------- per-profile run ----------
const chosenMask = new Int32Array(4);
const chosenList = [[], [], [], []];
let a = null, eRow = 0, bulk = null, pot1 = null, pot2 = null, profCount = 0;
let hist = {};
let witnesses = [];
let witnessCap = 50000;
let witnessesDropped = 0;
const cov3 = new Int32Array(m * 4); const cov3Touched = [];
const cov2 = new Int32Array(m * m * 4); const cov2Touched = [];
const pairForbid = new Uint8Array(m * m); const pfTouched = [];

function cellFeas(c, pot, ecap) {
  for (let i = ccStart[c], e = ccStart[c + 1]; i < e; i++) {
    const cid = ccArr[i];
    if (cnt[cid] + pot[cid] + ecap >= 4) return true;
  }
  return false;
}

function feasible(ri) {
  if (noPrune) return true;
  const pot = ri === 0 ? pot1 : pot2;
  const ecapOther = Math.min(2, a[eRow]);
  for (let bi = 0; bi <= ri; bi++) {
    const y = bulk[bi];
    if (a[y] === 4) continue;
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
  for (const t of cov3Touched) { cov3[t * 4] = 0; cov3[t * 4 + 1] = 0; cov3[t * 4 + 2] = 0; cov3[t * 4 + 3] = 0; }
  cov3Touched.length = 0;
  for (const p of cov2Touched) { cov2[p * 4] = 0; cov2[p * 4 + 1] = 0; cov2[p * 4 + 2] = 0; cov2[p * 4 + 3] = 0; }
  cov2Touched.length = 0;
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
    witnesses.push({ m, size, rows });
  } else witnessesDropped++;
}

function coveredAll(cvs, needE) {
  for (let y = 0; y < 4; y++) {
    if (y === eRow) { if (needE & ~cvs[y]) return false; }
    else {
      let need = 0;
      if (a[y] < 4) need = FULL & ~chosenMask[y];
      if (need & ~cvs[y]) return false;
    }
  }
  return true;
}

function leaf() {
  if (unsafe > 0) return;
  const ae = a[eRow];
  let cv0 = 0, cv1 = 0, cv2 = 0, cv3r = 0, forbid1 = 0;
  for (let i = 0; i < n4; i++) {
    const cid = act4[i], b = cid * 4;
    cv0 |= rm[b]; cv1 |= rm[b + 1]; cv2 |= rm[b + 2]; cv3r |= rm[b + 3];
    forbid1 |= rm[b + eRow];
  }
  const cvs = [cv0, cv1, cv2, cv3r];
  if (ae === 0) {
    if (coveredAll(cvs, FULL)) record([]);
    return;
  }
  resetLeafStructs();
  for (let i = 0; i < n3; i++) {
    const cid = act3[i], b = cid * 4;
    const em = rm[b + eRow];
    if (em === 0) continue;
    for (let t = 0; t < m; t++) {
      if ((em >> t) & 1) {
        const o = t * 4;
        if (cov3[o] === 0 && cov3[o + 1] === 0 && cov3[o + 2] === 0 && cov3[o + 3] === 0) cov3Touched.push(t);
        cov3[o] |= rm[b]; cov3[o + 1] |= rm[b + 1]; cov3[o + 2] |= rm[b + 2]; cov3[o + 3] |= rm[b + 3];
      }
    }
    let t1 = -1, t2 = -1;
    for (let t = 0; t < m; t++) if ((em >> t) & 1) { if (t1 < 0) t1 = t; else { t2 = t; break; } }
    if (t2 >= 0) { const p = t1 * m + t2; if (!pairForbid[p]) { pairForbid[p] = 1; pfTouched.push(p); } }
  }
  if (ae >= 2) {
    for (let i = 0; i < n2; i++) {
      const cid = act2[i], b = cid * 4;
      const em = rm[b + eRow];
      let t1 = -1, t2 = -1;
      for (let t = 0; t < m; t++) if ((em >> t) & 1) { if (t1 < 0) t1 = t; else { t2 = t; break; } }
      if (t2 < 0) continue;
      const p = t1 * m + t2, o = p * 4;
      if (cov2[o] === 0 && cov2[o + 1] === 0 && cov2[o + 2] === 0 && cov2[o + 3] === 0) cov2Touched.push(p);
      cov2[o] |= rm[b]; cov2[o + 1] |= rm[b + 1]; cov2[o + 2] |= rm[b + 2]; cov2[o + 3] |= rm[b + 3];
    }
  }
  if (ae === 1) {
    for (let t = 0; t < m; t++) {
      if ((forbid1 >> t) & 1) continue;
      const o = t * 4;
      const cc = [cv0 | cov3[o], cv1 | cov3[o + 1], cv2 | cov3[o + 2], cv3r | cov3[o + 3]];
      if (coveredAll(cc, FULL & ~(1 << t))) record([t]);
    }
  } else if (ae === 2) {
    for (let t1 = 0; t1 < m; t1++) {
      if ((forbid1 >> t1) & 1) continue;
      const o1 = t1 * 4;
      for (let t2 = t1 + 1; t2 < m; t2++) {
        if ((forbid1 >> t2) & 1) continue;
        const p = t1 * m + t2;
        if (pairForbid[p]) continue;
        const o2 = t2 * 4, q = p * 4;
        const cc = [
          cv0 | cov3[o1] | cov3[o2] | cov2[q],
          cv1 | cov3[o1 + 1] | cov3[o2 + 1] | cov2[q + 1],
          cv2 | cov3[o1 + 2] | cov3[o2 + 2] | cov2[q + 2],
          cv3r | cov3[o1 + 3] | cov3[o2 + 3] | cov2[q + 3],
        ];
        if (coveredAll(cc, FULL & ~((1 << t1) | (1 << t2)))) record([t1, t2]);
      }
    }
  } else {
    for (let t1 = 0; t1 < m; t1++) {
      if ((forbid1 >> t1) & 1) continue;
      const o1 = t1 * 4;
      for (let t2 = t1 + 1; t2 < m; t2++) {
        if ((forbid1 >> t2) & 1) continue;
        const p12 = t1 * m + t2;
        if (pairForbid[p12]) continue;
        const o2 = t2 * 4, q12 = p12 * 4;
        for (let t3 = t2 + 1; t3 < m; t3++) {
          if ((forbid1 >> t3) & 1) continue;
          const p13 = t1 * m + t3, p23 = t2 * m + t3;
          if (pairForbid[p13] || pairForbid[p23]) continue;
          const o3 = t3 * 4, q13 = p13 * 4, q23 = p23 * 4;
          const cc = [
            cv0 | cov3[o1] | cov3[o2] | cov3[o3] | cov2[q12] | cov2[q13] | cov2[q23],
            cv1 | cov3[o1 + 1] | cov3[o2 + 1] | cov3[o3 + 1] | cov2[q12 + 1] | cov2[q13 + 1] | cov2[q23 + 1],
            cv2 | cov3[o1 + 2] | cov3[o2 + 2] | cov3[o3 + 2] | cov2[q12 + 2] | cov2[q13 + 2] | cov2[q23 + 2],
            cv3r | cov3[o1 + 3] | cov3[o2 + 3] | cov3[o3 + 3] | cov2[q12 + 3] | cov2[q13 + 3] | cov2[q23 + 3],
          ];
          if (coveredAll(cc, FULL & ~((1 << t1) | (1 << t2) | (1 << t3)))) record([t1, t2, t3]);
        }
      }
    }
  }
}

function dfs(ri, minX, need) {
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
  }
}

function processProfile(prof) {
  a = prof;
  profCount = 0;
  eRow = 0;
  for (let y = 1; y < 4; y++) if (a[y] < a[eRow]) eRow = y;
  if (a[eRow] > 3) throw new Error('extra row has ' + a[eRow] + ' stones; unsupported');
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
const profFilterSet = new Set(profileFilter ? profileFilter.split(';').map(s => s.trim()) : []);
const profiles = [];
for (let a0 = 0; a0 <= 4; a0++) for (let a1 = 0; a1 <= 4; a1++) for (let a2 = 0; a2 <= 4; a2++) for (let a3 = 0; a3 <= 4; a3++) {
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
  if (timeLimitSec > 0 && (Date.now() - t0) / 1000 > timeLimitSec) { incomplete = true; break; }
  const n = processProfile(prof.p);
  processed++;
  fs.appendFileSync(progressFile, JSON.stringify({ p: prof.p, n }) + '\n');
}
if (processed + doneSet.size >= profiles.length) incomplete = false;
else incomplete = true;

const result = {
  m, S, complete: !incomplete, noPrune, numCircles: numCir,
  profilesTotal: profiles.length, profilesDone: doneSet.size + processed,
  hist: Object.fromEntries(Object.entries(hist).map(([k, v]) => [k, v]).sort((x, y) => x[0] - y[0])),
  witnessesRecorded: witnesses.length, witnessesDropped,
  elapsedMs: Date.now() - t0,
};
fs.writeFileSync(outPrefix + '.result.json', JSON.stringify(result, null, 1));
fs.writeFileSync(outPrefix + '.witnesses.jsonl', witnesses.map(w => JSON.stringify(w)).join('\n') + (witnesses.length ? '\n' : ''));
console.log('RESULT ' + JSON.stringify(result));
