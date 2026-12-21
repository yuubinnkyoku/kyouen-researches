// maximality_scan.js — scan all published capacity witnesses for maximality.
// A witness W in B(a,b,m) is MAXIMAL iff no empty board position p can be added,
// i.e. for every empty p there is a forbidden quad {p, w_i, w_j, w_k} (q=4:
// 4 points on a common circle or line). Blocking quads are required to be
// flagged by BOTH independent predicates (Ptolemy BigInt equality and
// rational circumcenter) — a disagreement is recorded as BAD.
// Safety of each witness is re-verified with both predicates (all C(N,4)).
'use strict';
const fs = require('fs');
const path = require('path');
const { forbidden4, forbidden4_rat } = require('./ablib.js');

function sub3(a, b) { return [a[0]-b[0], a[1]-b[1], a[2]-b[2]]; }
function cross3(a, b) {
  return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
}

function parseWitness(file) {
  const j = JSON.parse(fs.readFileSync(file, 'utf8'));
  const a = j.a, b = j.b, m = j.m;
  const wit = j.witness || j;
  const cols = wit.cols, k = wit.k;
  const N = (j.N !== undefined) ? j.N : k.reduce((s, x) => s + x, 0);
  const pts = [];
  for (let c = 0; c < cols.length; c++) {
    const mask = cols[c];
    for (let z = 0; z < m; z++) if (mask & (1 << z)) pts.push([(c / b) | 0, c % b, z]);
  }
  return { a, b, m, N, pts, k, file };
}

function verifySafe(W) {
  const n = W.pts.length;
  let bad = 0, badFirst = null;
  for (let i = 0; i < n; i++) for (let j = i+1; j < n; j++) for (let kk = j+1; kk < n; kk++) for (let l = kk+1; l < n; l++) {
    const q = [W.pts[i], W.pts[j], W.pts[kk], W.pts[l]];
    const f1 = forbidden4(...q), f2 = forbidden4_rat(...q);
    if (f1 || f2) { bad++; if (!badFirst) badFirst = { quad: q, ptolemy: f1, rational: f2 }; }
  }
  return { bad, badFirst };
}

// Is empty point p blocked by W? Returns first blocking quad (dual-predicate) or null.
function blockingQuad(W, p) {
  const P = W.pts, n = P.length;
  for (let i = 0; i < n; i++) {
    const u = sub3(P[i], p);
    for (let j = i+1; j < n; j++) {
      const v = sub3(P[j], p);
      const nx = cross3(u, v);
      const degenerate = (nx[0] === 0 && nx[1] === 0 && nx[2] === 0);
      for (let kk = 0; kk < n; kk++) {
        if (kk === i || kk === j) continue;
        const w = sub3(P[kk], p);
        let cand;
        if (degenerate) {
          const c2 = cross3(u, w);
          cand = (c2[0] === 0 && c2[1] === 0 && c2[2] === 0);
        } else {
          cand = (nx[0]*w[0] + nx[1]*w[1] + nx[2]*w[2] === 0);
        }
        if (!cand) continue;
        const q = [p, P[i], P[j], P[kk]];
        const f1 = forbidden4(...q);
        const f2 = forbidden4_rat(...q);
        if (f1 && f2) return { quad: q, agree: true };
        if (f1 !== f2) return { quad: q, agree: false, ptolemy: f1, rational: f2 };
        // neither: keep scanning
      }
    }
  }
  return null;
}

function scanFile(file) {
  const W = parseWitness(file);
  const safety = verifySafe(W);
  const board = [];
  for (let x = 0; x < W.a; x++) for (let y = 0; y < W.b; y++) for (let z = 0; z < W.m; z++) board.push([x, y, z]);
  const inW = new Set(W.pts.map(p => p.join(',')));
  const empties = board.filter(p => !inW.has(p.join(',')));
  let blocked = 0;
  const addable = [];
  let disagreements = 0;
  for (const p of empties) {
    const bq = blockingQuad(W, p);
    if (bq === null) { addable.push(p); }
    else { blocked++; if (!bq.agree) disagreements++; }
  }
  return {
    file: path.basename(file),
    a: W.a, b: W.b, m: W.m, N: W.N,
    safeBad: safety.bad,
    emptyCount: empties.length,
    blocked, addable: addable.map(p => p.join(',')),
    predicateDisagreements: disagreements,
    maximal: addable.length === 0 && safety.bad === 0 && disagreements === 0,
  };
}

function main() {
  const outDir = process.argv[3] || '.';
  const dir = '/home/user/work/wits';
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.json')).sort();
  const results = [];
  for (const f of files) results.push(scanFile(path.join(dir, f)));
  fs.writeFileSync(outDir + '/maximality_results.json', JSON.stringify(results, null, 1));
  const nonMax = results.filter(r => !r.maximal);
  const summary = {
    total: results.length,
    maximal: results.length - nonMax.length,
    nonMaximal: nonMax.map(r => ({ file: r.file, addable: r.addable, safeBad: r.safeBad, disagreements: r.predicateDisagreements })),
    safeBadTotal: results.reduce((s, r) => s + r.safeBad, 0),
    disagreeTotal: results.reduce((s, r) => s + r.predicateDisagreements, 0),
  };
  fs.writeFileSync(outDir + '/maximality_summary.json', JSON.stringify(summary, null, 1));
  console.log(JSON.stringify(summary, null, 1));
}
main();
