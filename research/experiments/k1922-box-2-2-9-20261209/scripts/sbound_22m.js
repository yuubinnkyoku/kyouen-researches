// sbound_22m.js — B(2,2,m) の極大安全集合に対する列構成予算補題（Theorem B）の
// 機械検証と、s(2,2,m) 下界表 f(m) の構成。
//
// 補題（K1931・紙証明）: 極大安全集合 S の列ごとの石数 k_i (≤3) に対し、
// k_i ≤ 2 の各列 i で  m ≤ k_i + k_i·Σ_{j≠i} C(k_j,2) + k_{p1} + k_{p2}
// （p1,p2 は列iと同じxスライス/同じyスライスの相手列）。k_i=3 の列は
// 4共線で自己完結（制約なし）。k_i=0 なら m ≤ k_{p1}+k_{p2}。
//
// 検証1: m=2..6 の全極大安全集合を完全列挙し、それぞれが補題の必要条件を
//   満たすか（違反0を期待）。ついでに safe/maximal 総数・サイズヒストグラム・
//   構成ヒストグラムを出力（s・容量は公表値と較正）。
// 検証2: 列構成 (k1..k4) 全列挙（Σ≤12）で必要条件の m 上限を計算し、
//   Σごとの最大値 → f表（s下界）を出力。
//
// 使用法: node sbound_22m.js [m_max]   （検証1のm上限。既定6）
'use strict';
const sub = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const dot = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const cross3 = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const zero3 = (u) => u[0]===0 && u[1]===0 && u[2]===0;
function collinear4(p1, p2, p3, p4) {
  const u = sub(p2, p1);
  return zero3(cross3(u, sub(p3, p1))) && zero3(cross3(u, sub(p4, p1)));
}
function coplanar4(p1, p2, p3, p4) {
  return dot(cross3(sub(p2,p1), sub(p3,p1)), sub(p4,p1)) === 0;
}
function concyclic4Exact(p1, p2, p3, p4) {
  if (!coplanar4(p1,p2,p3,p4)) return false;
  const pts = [p1,p2,p3,p4];
  for (let i = 0; i < 4; i++)
    if (zero3(cross3(sub(pts[(i+1)%4], pts[i]), sub(pts[(i+2)%4], pts[i])))) return false;
  const u = sub(p2,p1), v = sub(p3,p1), t = sub(p4,p1);
  const uu = BigInt(dot(u,u)), vv = BigInt(dot(v,v)), uv = BigInt(dot(u,v));
  const tt = BigInt(dot(t,t)), tu = BigInt(dot(t,u)), tv = BigInt(dot(t,v));
  const det = 4n * (uu * vv - uv * uv);
  const alphaN = 2n * vv * (uu - uv), betaN = 2n * uu * (vv - uv);
  return tt * det - 2n * (alphaN * tu + betaN * tv) === 0n;
}
function forbidden(p1, p2, p3, p4) {
  return collinear4(p1,p2,p3,p4) || concyclic4Exact(p1,p2,p3,p4);
}
const C = (x, y) => { let r = 1; for (let t = 0; t < y; t++) r = r * (x - t) / (t + 1); return r; };
const COLS = ['0,0','0,1','1,0','1,1'];
const partners = { '0,0': ['0,1','1,0'], '0,1': ['0,0','1,1'], '1,0': ['1,1','0,0'], '1,1': ['1,0','0,1'] };

// 補題の必要条件: 構成 cc（列→石数）が m で極大たり得るか
function configMaxM(cc) {
  let bound = Infinity;
  for (const col of COLS) {
    const k = cc[col];
    if (k === 3) continue;
    const [p1, p2] = partners[col];
    let pairSum = 0;
    for (const other of COLS) if (other !== col) pairSum += C(cc[other], 2);
    const Bi = k === 0 ? (cc[p1] + cc[p2]) : k * pairSum + cc[p1] + cc[p2];
    bound = Math.min(bound, k + Bi);
  }
  return bound; // 全列3石なら Infinity
}

// 検証1: m=2..mMax の全極大安全集合で補題違反を検査
const mMax = parseInt(process.argv[2] || '6');
let allOk = true;
for (let m = 2; m <= mMax; m++) {
  const pts = [];
  for (let x=0;x<2;x++) for (let y=0;y<2;y++) for (let z=0;z<m;z++) pts.push([x,y,z]);
  const n = pts.length;
  const quads = [];
  for (let i=0;i<n;i++) for (let j=i+1;j<n;j++) for (let k=j+1;k<n;k++) for (let l=k+1;l<n;l++)
    if (forbidden(pts[i],pts[j],pts[k],pts[l])) quads.push([i,j,k,l]);
  const perPoint = Array.from({length: n}, () => []);
  for (const Q of quads) for (const p of Q) for (const q of Q) if (q !== p) {
    const others = Q.filter(x => x !== p && x !== q);
    perPoint[p].push([q, others[0], others[1]]);
  }
  const inS = new Uint8Array(n);
  const blockCount = new Int32Array(n);
  let safeCount = 0, maximalCount = 0, violations = 0;
  const configHist = {}, sizeHist = {};
  const colOf = pts.map(p => p[0]+','+p[1]);
  const addP = (p) => { inS[p] = 1; for (const e of perPoint[p]) if (inS[e[1]] && inS[e[2]]) blockCount[e[0]]++; };
  const removeP = (p) => { for (const e of perPoint[p]) if (inS[e[1]] && inS[e[2]]) blockCount[e[0]]--; inS[p] = 0; };
  const S = [];
  const dfs = (start) => {
    let maximal = true;
    for (let q = 0; q < n; q++) if (!inS[q] && blockCount[q] === 0) { maximal = false; break; }
    if (maximal) {
      maximalCount++;
      sizeHist[S.length] = (sizeHist[S.length] || 0) + 1;
      const cc = {'0,0':0,'0,1':0,'1,0':0,'1,1':0};
      for (const p of S) cc[colOf[p]]++;
      const key = [cc['0,0'],cc['0,1'],cc['1,0'],cc['1,1']].sort((a,b)=>a-b).join(',');
      configHist[key] = (configHist[key] || 0) + 1;
      if (m > configMaxM(cc)) violations++;
    }
    for (let p = start; p < n; p++) {
      if (blockCount[p] > 0) continue;
      addP(p); S.push(p);
      safeCount++;
      dfs(p + 1);
      S.pop(); removeP(p);
    }
  };
  dfs(0);
  if (violations > 0) allOk = false;
  console.log('m=' + m + ': quads=' + quads.length + ' safe=' + safeCount + ' maximal=' + maximalCount +
    ' lemma_violations=' + violations +
    ' size_hist={' + Object.entries(sizeHist).map(([k,v])=>k+':'+v).join(' ') + '}' +
    ' s=' + Math.min(...Object.keys(sizeHist).map(Number)) + ' capacity=' + Math.max(...Object.keys(sizeHist).map(Number)));
  console.log('  configs={' + Object.entries(configHist).map(([k,v])=>k+':'+v).join(' ') + '}');
}

// 検証2: 構成全列挙 → Σ別のm上限・f表
const bestByTot = {};
const cfgList = [];
for (let a=0;a<=3;a++) for (let b=0;b<=3;b++) for (let c=0;c<=3;c++) for (let d=0;d<=3;d++) {
  const k = [a,b,c,d]; const tot = a+b+c+d;
  if (tot === 0) continue;
  const cc = {'0,0':a,'0,1':b,'1,0':c,'1,1':d};
  const bnd = configMaxM(cc);
  cfgList.push({k, tot, bnd});
  if (!bestByTot[tot] || bnd > bestByTot[tot].bnd) bestByTot[tot] = {bnd, cfgs: [k.join(',')]};
  else if (bnd === bestByTot[tot].bnd) bestByTot[tot].cfgs.push(k.join(','));
}
for (const tot of Object.keys(bestByTot).map(Number).sort((x,y)=>x-y)) {
  console.log('Sigma=' + tot + ': max_m_bound=' + bestByTot[tot].bnd + '  cfgs: ' + bestByTot[tot].cfgs.join(' | '));
}
// f表: f(m) = min{Sigma : max_m_bound(Sigma) >= m}
let f = '';
for (let m = 2; m <= 30; m++) {
  let fv = 12;
  for (const cl of cfgList) if (cl.bnd >= m && cl.tot < fv) fv = cl.tot;
  f += 'f(' + m + ')=' + fv + ' ';
}
console.log('f-table: ' + f.trim());
console.log('LEMMA_' + (allOk ? 'ALL_PASS' : 'FAIL') + ' m=2..' + mMax);
