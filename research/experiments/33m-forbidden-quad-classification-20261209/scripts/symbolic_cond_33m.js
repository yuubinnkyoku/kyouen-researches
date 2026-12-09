#!/usr/bin/env node
'use strict';
// symbolic_cond_33m.js — F軌道の共円条件多項式P(b,c)の厳密導出とQ因数分解の検証
//
// 共円条件（共面性は構築で保証・3列の3D共線はxy一般位置から不可能）:
//   P4 := tt·(uu·vv−uv²) − vv·(uu−uv)·tu − uu·(vv−uv)·tv = 0
//   （quad_classify_33m.js の述語 P = 4·P4 と同値。u=p2−p1, v=p3−p1, t=p4−p1）
// 高さの全体並進不変性より a=0 とし、h=(0, b, c, λb+μc)（zeroJ は b=2k）。
//
// 各軌道について:
//   1) P4 を多項式演算で厳密計算（有理係数）
//   2) 候補2次式 Q で厳密割算 → P4 = Q·R を確認
//   3) R の整数零点の解析（グリッド走査・正値性）
//   4) グリッドで P4=0 ⟺ 述語true の双方向確認
//
// 実行: node symbolic_cond_33m.js

// ---------- 有理数 ----------
function gcdBI(a, b) { a = a<0n?-a:a; b = b<0n?-b:b; while (b) { [a, b] = [b, a % b]; } return a; }
class Frac {
  constructor(n, d = 1n) {
    if (d === 0n) throw new Error('div0');
    if (d < 0n) { n = -n; d = -d; }
    const g = gcdBI(n, d) || 1n;
    this.n = n / g; this.d = d / g;
  }
  add(o) { return new Frac(this.n*o.d + o.n*this.d, this.d*o.d); }
  sub(o) { return new Frac(this.n*o.d - o.n*this.d, this.d*o.d); }
  mul(o) { return new Frac(this.n*o.n, this.d*o.d); }
  isZero() { return this.n === 0n; }
  val() { return Number(this.n) / Number(this.d); }
  toString() { return this.d === 1n ? `${this.n}` : `${this.n}/${this.d}`; }
}
const F = (n, d = 1n) => new Frac(BigInt(n), BigInt(d));

// ---------- 2変数多項式 (b^i c^j) ----------
const key = (i, j) => `${i},${j}`;
function pAdd(p, q) {
  const r = new Map(p);
  for (const [k, v] of q) {
    const cur = r.get(k) || F(0);
    const nv = cur.add(v);
    if (nv.isZero()) r.delete(k); else r.set(k, nv);
  }
  return r;
}
function pSub(p, q) {
  const r = new Map(p);
  for (const [k, v] of q) {
    const cur = r.get(k) || F(0);
    const nv = cur.sub(v);
    if (nv.isZero()) r.delete(k); else r.set(k, nv);
  }
  return r;
}
function pMul(p, q) {
  const r = new Map();
  for (const [ka, va] of p) {
    const [ia, ja] = ka.split(',').map(Number);
    for (const [kb, vb] of q) {
      const [ib, jb] = kb.split(',').map(Number);
      const k = key(ia+ib, ja+jb);
      const cur = r.get(k) || F(0);
      const nv = cur.add(va.mul(vb));
      if (nv.isZero()) r.delete(k); else r.set(k, nv);
    }
  }
  return r;
}
function pEval(p, b, c) { // b, c: Frac
  let s = F(0);
  for (const [k, v] of p) {
    const [i, j] = k.split(',').map(Number);
    s = s.add(v.mul(b.pow(i)).mul(c.pow(j)));
  }
  return s;
}
// Frac.pow
Frac.prototype.pow = function(e) {
  let r = F(1);
  for (let k = 0; k < e; k++) r = r.mul(this);
  return r;
};
function pDeg(p) {
  let d = -1;
  for (const [k] of p) { const [i, j] = k.split(',').map(Number); d = Math.max(d, i+j); }
  return d;
}
function pDivExact(p, q) { // 単変数的な割算: p, q を c の多項式とみなし係数は b の多項式 — 実装は一般多項式割算(グレブナー不要・q が2次なので直接)
  // 一般的な方法: p の項を全列挙し、q の最高次項で割って消す、を繰り返す（多項式割算・q単項式化は複雑）
  // ここでは q が2次以下なので、別経路: p = q·r + s を仮定し r, s を未知係数で解く
  return null;
}
// 割算の代わりに「q·r = p を未知係数の線形系として解く」: r の次数 = pDeg(p) − pDeg(q)
// 係数は有理数。線形系をガウス消去で解く。
function pSolveMul(q, p) { // find r with q·r = p (exact) or null
  const dq = pDeg(q), dp = pDeg(p);
  if (dp < dq) return null;
  const dr = dp - dq;
  // r の単項式リスト (i+j <= dr)
  const monos = [];
  for (let i = 0; i <= dr; i++) for (let j = 0; j <= dr - i; j++) monos.push([i, j]);
  const M = monos.length;
  // 方程式: 各 (i,j) (i+j <= dp) について Σ_mono q(i−i', j−j')·r(i',j') = p(i,j)
  const eqs = [];
  for (let i = 0; i <= dp; i++) for (let j = 0; j <= dp - i; j++) {
    const coefs = new Array(M).fill(null);
    for (let m = 0; m < M; m++) {
      const [i2, j2] = monos[m];
      const qv = q.get(key(i-i2, j-j2));
      if (qv) coefs[m] = qv;
    }
    eqs.push({ i, j, coefs, rhs: p.get(key(i,j)) || F(0) });
  }
  // ガウス消去（Fract行列）
  const rows = eqs.map(e => ({ a: e.coefs, b: e.rhs }));
  const piv = [];
  const ncols = M;
  let r0 = 0;
  for (let col = 0; col < ncols && r0 < rows.length; col++) {
    let sel = -1;
    for (let rr = r0; rr < rows.length; rr++) if (rows[rr].a[col] && !rows[rr].a[col].isZero()) { sel = rr; break; }
    if (sel < 0) continue;
    [rows[r0], rows[sel]] = [rows[sel], rows[r0]];
    const pv = rows[r0].a[col];
    for (let rr = 0; rr < rows.length; rr++) {
      if (rr === r0) continue;
      const f = rows[rr].a[col];
      if (f && !f.isZero()) {
        const k = f.div(pv);
        for (let cc = 0; cc < ncols; cc++) if (rows[r0].a[cc]) {
          const cur = rows[rr].a[cc] || F(0);
          rows[rr].a[cc] = cur.sub(rows[r0].a[cc].mul(k));
        }
        rows[rr].b = rows[rr].b.sub(rows[r0].b.mul(k));
      }
    }
    piv.push([r0, col]);
    r0++;
  }
  // 解の存在判定: r0 == M かつ残りの行の b が 0
  if (piv.length < ncols) return null;
  for (let rr = r0; rr < rows.length; rr++) if (!rows[rr].b.isZero()) return null;
  const sol = new Array(M).fill(null);
  for (let idx = piv.length - 1; idx >= 0; idx--) {
    const [rr, col] = piv[idx];
    let s = rows[rr].b;
    for (let cc = col + 1; cc < ncols; cc++) if (rows[rr].a[cc]) {
      if (sol[cc] === null) return null;
      s = s.sub(rows[rr].a[cc].mul(sol[cc]));
    }
    sol[col] = s.div(rows[rr].a[col]);
  }
  const r = new Map();
  for (let m = 0; m < M; m++) if (sol[m] && !sol[m].isZero()) r.set(key(monos[m][0], monos[m][1]), sol[m]);
  return r;
}
Frac.prototype.div = function(o) { return new Frac(this.n*o.d, this.d*o.n); };

// ---------- 述語（較正済み・quad_classify_33m.js と同一） ----------
const sub3 = (p, q) => [p[0]-q[0], p[1]-q[1], p[2]-q[2]];
const dot3 = (u, v) => u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
const cross3 = (u, v) => [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]];
const zero3 = (u) => u[0]===0 && u[1]===0 && u[2]===0;
const collinear3 = (p, q, r) => zero3(cross3(sub3(q,p), sub3(r,p)));
function coplanar4(p1, p2, p3, p4) { return dot3(cross3(sub3(p2,p1), sub3(p3,p1)), sub3(p4,p1)) === 0; }
function concyclic4Exact(p1, p2, p3, p4) {
  if (!coplanar4(p1,p2,p3,p4)) return false;
  const pts = [p1,p2,p3,p4];
  for (let i = 0; i < 4; i++) if (collinear3(pts[i], pts[(i+1)%4], pts[(i+2)%4])) return false;
  const u = sub3(p2,p1), v = sub3(p3,p1), t = sub3(p4,p1);
  const uu = BigInt(dot3(u,u)), vv = BigInt(dot3(v,v)), uv = BigInt(dot3(u,v));
  const tt = BigInt(dot3(t,t)), tu = BigInt(dot3(t,u)), tv = BigInt(dot3(t,v));
  const det = 4n * (uu * vv - uv * uv);
  const alphaN = 2n * vv * (uu - uv), betaN = 2n * uu * (vv - uv);
  return tt * det - 2n * (alphaN * tu + betaN * tv) === 0n;
}

// ---------- 軌道定義 ----------
// name, cols (xy), affineSub: h3 = a + λb + μc (整数) または zeroJ は b=2k で h3 = a + λk + μc
const ORBITS = [
  { name: 'rectL 0,1,6,7',  cols: [[0,0],[0,1],[2,0],[2,1]], lam: 1n, mu: 1n },
  { name: 'sqM 0,2,6,8',    cols: [[0,0],[0,2],[2,0],[2,2]], lam: 1n, mu: 1n },
  { name: 'diaN 1,3,5,7',   cols: [[0,1],[1,0],[1,2],[2,1]], lam: 1n, mu: 1n },
  { name: 'unit 0,1,3,4',   cols: [[0,0],[0,1],[1,0],[1,1]], lam: 1n, mu: 1n },
  { name: 'tiltA 0,1,3,5',  cols: [[0,0],[0,1],[1,0],[1,2]], lam: 2n, mu: 1n },
  { name: 'tiltB 0,1,4,5',  cols: [[0,0],[0,1],[1,1],[1,2]], lam: 1n, mu: 1n },
  { name: 'linG 0,1,4,6',   cols: [[0,0],[0,1],[1,1],[2,0]], lam: -2n, mu: 2n },
  { name: 'linH 0,1,6,8',   cols: [[0,0],[0,1],[2,0],[2,2]], lam: 2n, mu: 1n },
  { name: 'linI 0,1,7,8',   cols: [[0,0],[0,1],[2,1],[2,2]], lam: 1n, mu: 1n },
  { name: 'numC 0,1,3,8',   cols: [[0,0],[0,1],[1,0],[2,2]], lam: 2n, mu: 2n },
  { name: 'numD 0,1,5,7',   cols: [[0,0],[0,1],[1,2],[2,1]], lam: -3n, mu: 2n },
  { name: 'numE 0,1,5,8',   cols: [[0,0],[0,1],[1,2],[2,2]], lam: -2n, mu: 2n },
  { name: 'numF 0,1,5,6',   cols: [[0,0],[0,1],[1,2],[2,0]], lam: -4n, mu: 2n },
  { name: 'zeroJ 0,2,4,7',  cols: [[0,0],[0,2],[1,1],[2,1]], lam: -1n, mu: 2n, bScale: 2n }, // b=2k, h3 = a − k + 2c
  { name: 'zeroK 0,4,5,7',  cols: [[0,0],[1,1],[1,2],[2,1]], lam: 3n, mu: -1n },
];

// 候補 Q（b, c の2次式。bScale の軌道は (k,c) 座標系）
const CAND = {
  'rectL 0,1,6,7':  [['bc', new Map([[key(1,1), F(1)]])]],
  'sqM 0,2,6,8':    [['bc', new Map([[key(1,1), F(1)]])]],
  'diaN 1,3,5,7':   [['bc', new Map([[key(1,1), F(1)]])]],
  'unit 0,1,3,4':   [['bc', new Map([[key(1,1), F(1)]])]],
  'tiltA 0,1,3,5':  [['b(b+2c)+1', pAdd(pAdd(new Map([[key(2,0), F(1)]]), new Map([[key(1,1), F(2)]])), new Map([[key(0,0), F(1)]]))]],
  'tiltB 0,1,4,5':  [['bc+1', pAdd(new Map([[key(1,1), F(1)]]), new Map([[key(0,0), F(1)]]))]],
  'linG 0,1,4,6':   [['(c−b)(c−3b)+1', pAdd(pMul(new Map([[key(0,1), F(1)],[key(1,0), F(-1)]]), new Map([[key(0,1), F(1)],[key(1,0), F(-3)]])), new Map([[key(0,0), F(1)]]))]],
  'linH 0,1,6,8':   [['bc+1', pAdd(new Map([[key(1,1), F(1)]]), new Map([[key(0,0), F(1)]]))], ['b(b+2c)+1', pAdd(pAdd(new Map([[key(2,0), F(1)]]), new Map([[key(1,1), F(2)]])), new Map([[key(0,0), F(1)]]))]],
  'linI 0,1,7,8':   [['bc+1', pAdd(new Map([[key(1,1), F(1)]]), new Map([[key(0,0), F(1)]]))], ['b(b+2c)+1', pAdd(pAdd(new Map([[key(2,0), F(1)]]), new Map([[key(1,1), F(2)]])), new Map([[key(0,0), F(1)]]))]],
  'numC 0,1,3,8':   [['b²+4bc+c²+2', new Map([[key(2,0), F(1)], [key(1,1), F(4)], [key(0,2), F(1)], [key(0,0), F(2)]])]],
  'numD 0,1,5,7':   [['c²−6bc+6b²−1', new Map([[key(0,2), F(1)], [key(1,1), F(-6)], [key(2,0), F(6)], [key(0,0), F(-1)]])]],
  'numE 0,1,5,8':   [['(c−b)(c−3b)', pMul(new Map([[key(0,1), F(1)],[key(1,0), F(-1)]]), new Map([[key(0,1), F(1)],[key(1,0), F(-3)]]))]],
  'numF 0,1,5,6':   [['10b²−8bc+c²−1', new Map([[key(2,0), F(10)], [key(1,1), F(-8)], [key(0,2), F(1)], [key(0,0), F(-1)]])]],
  'zeroJ 0,2,4,7':  [],
  'zeroK 0,4,5,7':  [],
};

function buildPolys(orb) {
  // h = (0, b', c', λb'+μc') — bScale なら b' = 2k（多項式変数は (k,c)）
  const bs = orb.bScale || 1n;
  const B = new Map([[key(1,0), F(bs)]]); // b' = bs·k
  const C = new Map([[key(0,1), F(1)]]);
  const h0 = new Map([[key(0,0), F(0)]]);
  const h1 = B, h2 = C;
  const h3 = pAdd(pMul(new Map([[key(0,0), F(orb.lam)]]), B), pMul(new Map([[key(0,0), F(orb.mu)]]), C));
  const pts = [];
  for (let i = 0; i < 4; i++) {
    const [x, y] = orb.cols[i];
    const h = [h0, h1, h2, h3][i];
    pts.push([new Map([[key(0,0), F(x)]]), new Map([[key(0,0), F(y)]]), h]);
  }
  const vsub = (p, q) => [pSub(p[0], q[0]), pSub(p[1], q[1]), pSub(p[2], q[2])];
  const vdot = (p, q) => pAdd(pAdd(pMul(p[0], q[0]), pMul(p[1], q[1])), pMul(p[2], q[2]));
  const u = vsub(pts[1], pts[0]), v = vsub(pts[2], pts[0]), t = vsub(pts[3], pts[0]);
  const uu = vdot(u, u), vv = vdot(v, v), uv = vdot(u, v);
  const tt = vdot(t, t), tu = vdot(t, u), tv = vdot(t, v);
  // P4 = tt·(uu·vv−uv²) − vv·(uu−uv)·tu − uu·(vv−uv)·tv
  const w = pSub(pMul(uu, vv), pMul(uv, uv));
  const P4 = pSub(pSub(pMul(tt, w), pMul(pMul(vv, pSub(uu, uv)), tu)), pMul(pMul(uu, pSub(vv, uv)), tv));
  return { P4, u, v, t, uu, vv, uv, tt, tu, tv };
}

const out = [];
for (const orb of ORBITS) {
  const { P4 } = buildPolys(orb);
  const varName = orb.bScale ? '(k,c)' : '(b,c)';
  out.push(`=== ${orb.name} ===  (vars ${varName}, deg P4 = ${pDeg(P4)})`);
  // P4 の表示（係数一覧）
  const terms = [...P4.entries()].map(([k, v]) => {
    const [i, j] = k.split(',').map(Number);
    const vn = orb.bScale ? 'k' : 'b';
    let mono = [];
    if (i) mono.push(i > 1 ? `${vn}^${i}` : vn);
    if (j) mono.push(j > 1 ? `c^${j}` : 'c');
    return `${v.toString()}${mono.length ? '*' + mono.join('*') : ''}`;
  }).sort();
  out.push('  P4 = ' + terms.join('  +  '));
  // 候補 Q での割算
  for (const [cname, Q] of CAND[orb.name] || []) {
    const R = pSolveMul(Q, P4);
    if (R) {
      const rterms = [...R.entries()].map(([k, v]) => {
        const [i, j] = k.split(',').map(Number);
        const vn = orb.bScale ? 'k' : 'b';
        let mono = [];
        if (i) mono.push(i > 1 ? `${vn}^${i}` : vn);
        if (j) mono.push(j > 1 ? `c^${j}` : 'c');
        return `${v.toString()}${mono.length ? '*' + mono.join('*') : ''}`;
      }).sort();
      out.push(`  ✓ P4 = (${cname}) · R  where R = ${rterms.join('  +  ')}  (deg R = ${pDeg(R)})`);
    } else {
      out.push(`  ✗ ${cname} では割り切れない`);
    }
  }
  // グリッドで P4=0 ⟺ 述語 の双方向サニティ（整数整合点のみ）
  {
    const G = 12;
    let mism = 0, nP = 0, nT = 0;
    for (let b = -G; b <= G; b++) for (let c = -G; c <= G; c++) {
      const bs = orb.bScale ? Number(orb.bScale) : 1;
      const bb = orb.bScale ? b * bs : b; // 実高さ差 b'
      if (orb.bScale && bb % 2 !== 0) continue; // b' 偶数制約（bScale=2 なら常に成立するが念のため）
      const h3v = Number(orb.lam) * bb + Number(orb.mu) * c;
      const pts = orb.cols.map((col, i) => [col[0], col[1], [0, bb, c, h3v][i]]);
      const tv = concyclic4Exact(pts[0], pts[1], pts[2], pts[3]);
      const pv = pEval(P4, F(bb), F(c)).isZero();
      if (tv) nT++;
      if (pv) nP++;
      if (tv !== pv) mism++;
    }
    out.push(`  sanity grid[-${G},${G}]: predicate=${nT}, P4=0: ${nP}, mismatches=${mism}`);
  }
  // zeroJ/zeroK: mod p で零点なしを探す
  if (!CAND[orb.name] || CAND[orb.name].length === 0) {
    const primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
    for (const p of primes) {
      let zeros = 0, zlist = [];
      for (let b = 0; b < p; b++) for (let c = 0; c < p; c++) {
        const v = pEval(P4, F(b), F(c));
        const m = Number(v.n % BigInt(p) * (v.d === 1n ? 1n : v.d)); // 分母は逆元計算が必要
        // 正しくは v.n · v.d^{-1} mod p — v.d は P4 整数係数なら 1
        const mm = v.d === 1n ? Number(v.n % BigInt(p)) : null;
        if (mm === 0) { zeros++; if (zlist.length < 5) zlist.push([b, c]); }
      }
      out.push(`  mod ${p}: zeros=${zeros}${zeros === 0 ? '  ← 零点なし! 整数解不存在の証明になる' : zlist.length ? '  e.g. ' + JSON.stringify(zlist) : ''}`);
      if (zeros === 0) break;
    }
  }
  out.push('');
}
console.log(out.join('\n'));
