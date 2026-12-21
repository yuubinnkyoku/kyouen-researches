// K1429 kit: t=6 slot classification.
// q=4: hyperoval census of PG(2,4) (DFS over 6-arcs) + all 6-caps contained in a hyperoval (exhaustive).
// q=8: exhaustive 4-way classification of all 6-caps of AG(2,8):
//   conic-contained | hyperoval(10-arc)-contained | intermediate (extends to 7..9 but not 10)
//   | complete PG 6-arc; plus AG-maximality of the complete class.
'use strict';
const { GF } = require('./gf.js');
const { conics } = require('./conic_enum.js');
const { pairLines } = require('./census.js');

function pgSetup(h) {
  const F = GF(h), q = F.q, mul = F.mul, add = F.add;
  const inv = a => a===0 ? 0 : F.exp[(q-1-F.log[a]) % (q-1)];
  const P = [];
  for (let y = 0; y < q; y++) for (let x = 0; x < q; x++) P.push([x,y,1]);
  P.push([1,0,0]);
  for (let x = 0; x < q; x++) P.push([x,1,0]);
  const npts = P.length;
  const idOf = (x,y,z) => {
    if (z !== 0) { const zi = inv(z); return mul(y,zi)*q + mul(x,zi); }
    if (y !== 0) { const yi = inv(y); return q*q+1+mul(x,yi); }
    return q*q;
  };
  const lineMask = new Map();
  for (let a = 0; a < npts; a++) for (let b = a+1; b < npts; b++) {
    let m = 0n;
    for (let s = 0; s < q; s++) for (let t = 0; t < q; t++) {
      if (s===0 && t===0) continue;
      const x = add(mul(s,P[a][0]), mul(t,P[b][0]));
      const y = add(mul(s,P[a][1]), mul(t,P[b][1]));
      const z = add(mul(s,P[a][2]), mul(t,P[b][2]));
      m |= 1n << BigInt(idOf(x,y,z));
    }
    lineMask.set(a*npts+b, m);
  }
  return {F, q, P, npts, idOf, lineMask};
}

// complete DFS: can affIds (affine ids = PG ids) be extended to an arc of size target (>= |S|)?
function extendsTo(pg, affIds, target) {
  const {npts, lineMask} = pg;
  const S = affIds.slice();
  let forbidden = 0n;
  for (let i=0;i<S.length;i++) for (let j=i+1;j<S.length;j++)
    forbidden |= lineMask.get(Math.min(S[i],S[j])*npts+Math.max(S[i],S[j]));
  function dfs(size, fmask, last) {
    if (size === target) return true;
    for (let p = last+1; p < npts; p++) {
      if ((fmask >> BigInt(p)) & 1n) continue;
      let nf = fmask;
      for (const a of S) nf |= lineMask.get((a<p?a*npts+p:p*npts+a));
      S.push(p);
      const r = dfs(size+1, nf, p);
      S.pop();
      if (r) return true;
    }
    return false;
  }
  return dfs(S.length, forbidden, -1);
}

function q4Hyperovals() {
  const pg = pgSetup(2);
  const {q, npts, lineMask} = pg;
  const S = [];
  let count = 0;
  function dfs(size, forbidden, last) {
    if (size === q+2) { count++; return; }
    for (let p = last+1; p < npts; p++) {
      if ((forbidden >> BigInt(p)) & 1n) continue;
      let nf = forbidden;
      for (const a of S) nf |= lineMask.get((a<p?a*npts+p:p*npts+a));
      S.push(p); dfs(size+1, nf, p); S.pop();
    }
  }
  dfs(0, 0n, -1);
  return count;
}

function listCaps6(h) {
  const {lineThrough, N} = pairLines(h);
  const out = [];
  const S = [];
  function dfs(last, size, forbidden) {
    if (size === 6) { out.push(S.slice()); return; }
    for (let p = last+1; p < N; p++) {
      if ((forbidden >> BigInt(p)) & 1n) continue;
      let nf = forbidden;
      for (const a of S) nf |= lineThrough.get((a<p?a*N+p:p*N+a));
      S.push(p); dfs(p, size+1, nf); S.pop();
    }
  }
  dfs(-1, 0, 0n);
  return out;
}

function q4Classify() {
  const pg = pgSetup(2);
  const hyp = q4Hyperovals();
  const caps6 = listCaps6(2);
  let ext = 0;
  for (const cap of caps6) if (extendsTo(pg, cap, 6)) ext++;
  return {q:4, hyperovals_pg: hyp, caps6: caps6.length, hyperovalContained: ext};
}

function q8Classify() {
  const pg = pgSetup(3);
  const c = conics(3);
  const inConic = new Set();
  for (const con of c.list) {
    const A = con.aff, m = A.length;
    for (let i=0;i<m;i++) for (let j=i+1;j<m;j++) for (let k=j+1;k<m;k++)
      for (let l=k+1;l<m;l++) for (let x=l+1;x<m;x++) for (let y=x+1;y<m;y++) {
        const s=[A[i],A[j],A[k],A[l],A[x],A[y]].sort((p,r)=>p-r);
        inConic.add(s.join(','));
      }
  }
  const {lineThrough, N} = pairLines(3);
  const counts = {total:0, conic:0, hyperoval:0, inter7:0, inter8:0, inter9:0, complete6:0, complete6_agmax:0, complete6_notagmax:0};
  const witnesses = [];
  const S = [];
  function dfs(last, size, forbidden) {
    if (size === 6) {
      counts.total++;
      const arr = S.slice().sort((p,r)=>p-r);
      if (inConic.has(arr.join(','))) { counts.conic++; return; }
      if (extendsTo(pg, arr, 10)) { counts.hyperoval++; return; }
      if (extendsTo(pg, arr, 9)) { counts.inter9++; return; }
      if (extendsTo(pg, arr, 8)) { counts.inter8++; return; }
      if (extendsTo(pg, arr, 7)) { counts.inter7++; return; }
      counts.complete6++;
      let agmax = true;
      for (let p = 0; p < N; p++) {
        if (S.includes(p)) continue;
        let bad = false;
        for (let i=0;i<6 && !bad;i++) for (let j=i+1;j<6 && !bad;j++) {
          const m = lineThrough.get((arr[i]<arr[j]?arr[i]*N+arr[j]:arr[j]*N+arr[i]));
          if ((m >> BigInt(p)) & 1n) bad = true;
        }
        if (!bad) { agmax = false; break; }
      }
      if (agmax) counts.complete6_agmax++; else counts.complete6_notagmax++;
      if (witnesses.length < 5) witnesses.push(arr);
      return;
    }
    for (let p = last+1; p < N; p++) {
      if ((forbidden >> BigInt(p)) & 1n) continue;
      let nf = forbidden;
      for (const a of S) nf |= lineThrough.get((a<p?a*N+p:p*N+a));
      S.push(p); dfs(p, size+1, nf); S.pop();
    }
  }
  dfs(-1, 0, 0n);
  // independently re-check the 5 witnesses pinned in the declaration
  const declared = [[6,9,10,34,35,46],[11,32,48,53,59,62],[22,29,31,37,55,60],[16,29,33,43,58,61],[9,37,47,50,58,62]];
  const witnessChecks = declared.map(w => {
    const arr = w.slice().sort((p,r)=>p-r);
    let isCap = true;
    for (let i=0;i<6 && isCap;i++) for (let j=i+1;j<6 && isCap;j++) {
      const m = lineThrough.get((arr[i]<arr[j]?arr[i]*N+arr[j]:arr[j]*N+arr[i]));
      for (let k=0;k<6;k++) { if (k===i||k===j) continue; if ((m>>BigInt(arr[k]))&1n) { isCap=false; break; } }
    }
    return {w, isCap, nonConic: !inConic.has(arr.join(',')),
      notInHyperoval: !extendsTo(pg, arr, 10),
      completePgArc: !extendsTo(pg, arr, 7),
      agMaximal: null};
  });
  // AG-maximality of each declared witness
  for (const wc of witnessChecks) {
    let agmax = true;
    for (let p = 0; p < N; p++) {
      if (wc.w.includes(p)) continue;
      let bad = false;
      for (let i=0;i<6 && !bad;i++) for (let j=i+1;j<6 && !bad;j++) {
        const m = lineThrough.get((wc.w[i]<wc.w[j]?wc.w[i]*N+wc.w[j]:wc.w[j]*N+wc.w[i]));
        if ((m >> BigInt(p)) & 1n) bad = true;
      }
      if (!bad) { agmax = false; break; }
    }
    wc.agMaximal = agmax;
  }
  return {q:8, counts, witnesses: declared, witnessChecks,
    witnessesOk: witnessChecks.every(w => w.isCap && w.nonConic && w.notInHyperoval && w.completePgArc && w.agMaximal),
    intermediate: counts.inter7+counts.inter8+counts.inter9};
}

module.exports = { pgSetup, extendsTo, q4Classify, q8Classify };
if (require.main === module) {
  const mode = process.argv[2];
  if (mode === 'q4') process.stdout.write(JSON.stringify({classify6_q4: q4Classify()}) + '\n');
  else if (mode === 'q8') process.stdout.write(JSON.stringify({classify6_q8: q8Classify()}) + '\n');
  else process.stdout.write(JSON.stringify({classify6_q4: q4Classify(), classify6_q8: q8Classify()}) + '\n');
}
