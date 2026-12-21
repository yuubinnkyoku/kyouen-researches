#!/usr/bin/env node
// factor_e1_e2_24m.js  (v2)
//
// B(2,4,m) の (e1)/(e2) 成分の完全なシンボリック分類。
//  [e1] 13 V4軌道ごと:
//     - P4 (BigInt, det^2倍) の斉次4次部 L4 の ℚ 因数分解 (分数係数の有理根探索)
//     - すべての(2,2)/(1,3)分割に対する次数リフト (分数ガウス・厳密)
//     - 因数分解の直接積検証: pmul(q,r) === scale * P4
//     - 各因子の整数点の完全列挙:
//         1次式 → 直線のパラメタ化
//         disc<0 → 楕円: 許容半径の厳密評価 → 境界箱全列挙
//         disc>0 かつ平方 → 分解型: (κ'X+q')(κ'Y+p')=N' の約数対列挙 (N'=0 は2直線)
//         disc=0 → 放物線 / disc>0 非平方 → ペル型: 要個別解析 (flag)
//     - h4 積分性フィルタ (det | ln*b+mn*c) 込みの軌道解集合
//     - 軌道別計数 Σ(m-span)^+ を分類器モデル (m=1..60) と照合
//  [e2] 並進不変3次 D(d1,d2,d3):
//     - 修正列挙 (A=0: d3 = -C/B), 共線線 (t,2t,3t) 除外
//     - ランプ公式 e2(m) = Σ_{D=0, 非共線} (m - span)^+ の全列挙照合 (m=1..26)
//     - 台形線 (d,d,0) 以外の点の span 別センサスと面上直線(無限族)の検出
'use strict';
const B = BigInt;

// ---------- 分数 ----------
function gcdB(a, b) { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) { [a, b] = [b, a % b]; } return a || 1n; }
function fr(n, d = 1n) { if (d < 0n) { n = -n; d = -d; } const g = gcdB(n, d); return [n / g, d / g]; }
function frAdd(x, y) { return fr(x[0] * y[1] + y[0] * x[1], x[1] * y[1]); }
function frSub(x, y) { return fr(x[0] * y[1] - y[0] * x[1], x[1] * y[1]); }
function frMul(x, y) { return fr(x[0] * y[0], x[1] * y[1]); }
function frDiv(x, y) { if (y[0] === 0n) return null; return fr(x[0] * y[1], x[1] * y[0]); }
function frIsZero(x) { return x[0] === 0n; }
function frInt(x) { return x[1] === 1n; }
function frStr(x) { return x[1] === 1n ? x[0].toString() : `${x[0]}/${x[1]}`; }
function intSqrt(n) { if (n < 0n) return null; if (n < 2n) return n; let x = n; let y = (x + 1n) / 2n; while (y < x) { x = y; y = (x + n / x) / 2n; } return x * x === n ? x : null; }
function divisors(n) { if (n === 0n) return [1n]; const out = []; for (let i = 1n; i <= n; i++) if (n % i === 0n) out.push(i); return out; }

// 厳密分数ガウス: A x = t → 解配列 / null(矛盾) / 'UNDER'(劣決定)
function fracSolve(Ain, tin) {
  const n = Ain.length, m = Ain[0].length;
  const A = Ain.map(r => r.slice()), t = tin.slice();
  const piv = []; let rr = 0;
  for (let col = 0; col < m && rr < n; col++) {
    let sel = -1;
    for (let i = rr; i < n; i++) if (!frIsZero(A[i][col])) { sel = i; break; }
    if (sel === -1) continue;
    [A[rr], A[sel]] = [A[sel], A[rr]]; [t[rr], t[sel]] = [t[sel], t[rr]];
    for (let i = 0; i < n; i++) { if (i === rr || frIsZero(A[i][col])) continue;
      const f = frMul(A[i][col], [A[rr][col][1], A[rr][col][0]]);
      for (let j = 0; j < m; j++) A[i][j] = frSub(A[i][j], frMul(f, A[rr][j]));
      t[i] = frSub(t[i], frMul(f, t[rr])); }
    piv.push(col); rr++;
  }
  for (let i = 0; i < n; i++) if (A[i].every(frIsZero) && !frIsZero(t[i])) return null;
  if (piv.length < m) return 'UNDER';
  const x = new Array(m).fill(null);
  for (let r = piv.length - 1; r >= 0; r--) x[piv[r]] = frDiv(t[r], A[r][piv[r]]);
  return x;
}

// ---------- 多項式 (b^i c^j, i+j<=4) ----------
function pnew() { const p = []; for (let i = 0; i <= 4; i++) { p[i] = []; for (let j = 0; j <= 4; j++) p[i][j] = 0n; } return p; }
function padd(p, q) { const r = pnew(); for (let i = 0; i <= 4; i++) for (let j = 0; j <= 4; j++) r[i][j] = p[i][j] + q[i][j]; return r; }
function pmul(p, q) { const r = pnew(); for (let i = 0; i <= 4; i++) for (let j = 0; j <= 4; j++) { if (p[i][j] === 0n) continue;
  for (let k = 0; k + i <= 4; k++) for (let l = 0; l + j <= 4; l++) { if (q[k][l] === 0n) continue; r[i + k][j + l] += p[i][j] * q[k][l]; } } return r; }
function peq(p, q) { for (let i = 0; i <= 4; i++) for (let j = 0; j <= 4; j++) if (p[i][j] !== q[i][j]) return false; return true; }
function peval(p, b, c) { let s = 0n; for (let i = 0; i <= 4; i++) for (let j = 0; j <= 4; j++) { if (p[i][j] === 0n) continue; let t = p[i][j]; for (let x = 0; x < i; x++) t *= B(b); for (let y = 0; y < j; y++) t *= B(c); s += t; } return s; }
function pstr(p) { const parts = []; for (let i = 4; i >= 0; i--) for (let j = 4; j >= 0; j--) { const v = p[i][j]; if (v === 0n) continue; let t = ''; if (i === 0 && j === 0) t = v.toString(); else { t = (v === 1n ? '' : v === -1n ? '-' : v.toString() + '*'); if (i) t += 'b' + (i > 1 ? '^' + i : ''); if (i && j) t += '*'; if (j) t += 'c' + (j > 1 ? '^' + j : ''); } parts.push(t); } return parts.join(' + ') || '0'; }

// ---------- e1 集合・P4 ----------
function allColumns() { const c = []; for (let x = 0; x < 2; x++) for (let y = 0; y < 4; y++) c.push([x, y]); return c; }
function genPosSets() {
  const cols = allColumns(), sets = [];
  for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++)
    for (let k = j + 1; k < 8; k++) for (let l = k + 1; l < 8; l++) {
      const s = [cols[i], cols[j], cols[k], cols[l]];
      const perX = [0, 0]; for (const p of s) perX[p[0]]++;
      if (perX[0] === 2 && perX[1] === 2) sets.push(s);
    }
  return sets;
}
const setKey = (s) => s.map(p => `${p[0]}${p[1]}`).join('-');
function lamMu(s) {
  const c1 = s[0], c2 = s[1], c3 = s[2], c4 = s[3];
  const ux = B(c2[0] - c1[0]), uy = B(c2[1] - c1[1]);
  const vx = B(c3[0] - c1[0]), vy = B(c3[1] - c1[1]);
  const wx = B(c4[0] - c1[0]), wy = B(c4[1] - c1[1]);
  const det = ux * vy - vx * uy;
  const ln = wx * vy - vx * wy, mn = ux * wy - wx * uy;
  return { ln, mn, det };
}
function p4poly(s) {
  const { ln, mn, det } = lamMu(s);
  const c1 = s[0], c2 = s[1], c3 = s[2];
  const ux = c2[0] - c1[0], uy = c2[1] - c1[1];
  const vx = c3[0] - c1[0], vy = c3[1] - c1[1];
  const ux2 = B(ux * ux + uy * uy), vx2 = B(vx * vx + vy * vy), uvxy = B(ux * vx + uy * vy);
  const uu = pnew(); uu[2][0] = 1n; uu[0][0] = ux2;
  const vv = pnew(); vv[0][2] = 1n; vv[0][0] = vx2;
  const uv = pnew(); uv[1][1] = 1n; uv[0][0] = uvxy;
  let TT = padd(padd(pscale(uu, ln * ln), pscale(uv, 2n * ln * mn)), pscale(vv, mn * mn));
  const TU = padd(pscale(uu, ln), pscale(uv, mn));
  const TV = padd(pscale(uv, ln), pscale(vv, mn));
  const delta = psub2(pmul(uu, vv), pmul(uv, uv));
  let P = pmul(TT, delta);
  P = psub2(P, pscale(pmul(pmul(vv, psub2(uu, uv)), TU), det));
  P = psub2(P, pscale(pmul(pmul(uu, psub2(vv, uv)), TV), det));
  return P;
}
function pscale(p, s) { const r = pnew(); for (let i = 0; i <= 4; i++) for (let j = 0; j <= 4; j++) r[i][j] = p[i][j] * s; return r; }
function psub2(p, q) { const r = pnew(); for (let i = 0; i <= 4; i++) for (let j = 0; j <= 4; j++) r[i][j] = p[i][j] - q[i][j]; return r; }
function v4OrbitKey(s) {
  const forms = [p => [p[0], p[1]], p => [1 - p[0], p[1]], p => [p[0], 3 - p[1]], p => [1 - p[0], 3 - p[1]]];
  const keys = forms.map(f => setKey(s.map(f).sort((a, b) => a[0] - b[0] || a[1] - b[1])));
  keys.sort(); return keys[0];
}

// ---------- 斉次形式の積 (整数係数) ----------
// 1次: [u,v] = ub+vc; 2次: [A,B,C] = Ab^2+Bbc+Cc^2; 3次: [a0..a3] = a_k b^k c^{3-k}; 4次: [a0..a4]
function l2mul(A, Bq) { const [u, v] = A, [u1, v1] = Bq; return [u * u1, u * v1 + v * u1, v * v1]; }
function q2mul(A, Bq) { const [A0, B0, C0] = A, [A1, B1, C1] = Bq;
  return [C0 * C1, B0 * C1 + C0 * B1, A0 * C1 + B0 * B1 + C0 * A1, A0 * B1 + B0 * A1, A0 * A1]; }
function l3mul(A, Bq) { const [u, v] = A, [A1, B1, C1] = Bq; return [v * C1, u * C1 + v * B1, u * B1 + v * A1, u * A1]; }
function l4mul(A, Bq) { const [u, v] = A, q = Bq; return [v * q[0], u * q[0] + v * q[1], u * q[1] + v * q[2], u * q[2] + v * q[3], u * q[3]]; }
function mulForms(a, b) {
  if (a.deg === 1 && b.deg === 1) return { deg: 2, f: l2mul(a.f, b.f) };
  if (a.deg === 1 && b.deg === 2) return { deg: 3, f: l3mul(a.f, b.f) };
  if (a.deg === 2 && b.deg === 1) return { deg: 3, f: l3mul(b.f, a.f) };
  if (a.deg === 1 && b.deg === 3) return { deg: 4, f: l4mul(a.f, b.f) };
  if (a.deg === 3 && b.deg === 1) return { deg: 4, f: l4mul(b.f, a.f) };
  if (a.deg === 2 && b.deg === 2) return { deg: 4, f: q2mul(a.f, b.f) };
  if (a.deg === 2 && b.deg === 3) return { deg: 5, f: null };
  throw new Error('mulForms bad degs ' + a.deg + ',' + b.deg);
}
function prodForms(list) {
  let cur = list.map(x => ({ ...x }));
  while (cur.length > 1) { const a = cur.shift(), b = cur.shift(); cur.push(mulForms(a, b)); }
  return cur[0];
}
// prod = κ * L4 となる κ を返す (存在しない場合 null)
function scalarRatio(L4, prod) {
  for (let k = 0; k <= 4; k++) {
    if (prod[k] === 0n) continue;
    if (L4[k] % prod[k] !== 0n) return null;
    const kap = L4[k] / prod[k];
    if (prod.every((v, i) => kap * v === L4[i])) return kap;
    return null;
  }
  return null;
}

// ---------- L4 の ℚ 因数分解 ----------
function factorBinaryQuartic(a) { // a[k] = b^k c^{4-k} (BigInt), 次数4の斉次2形式
  const factors = [];
  let f = a.map(x => fr(x)); // f[k] = b^k c^{D-k} の係数 (D = 現在の次数)
  let D = 4;
  while (D > 0 && frIsZero(f[0])) { factors.push({ deg: 1, f: [1n, 0n] }); f = f.slice(1); D--; }
  while (D > 0 && frIsZero(f[D])) { factors.push({ deg: 1, f: [0n, 1n] }); f = f.slice(0, D); D--; }
  // l(t) = sum f[k] t^k (t = b/c), 定数項・最高次項とも非ゼロ
  const roots = [];
  while (D >= 3) {
    const a0 = f[0], ad = f[D];
    let found = null;
    const divs0 = divisors(a0[0] < 0n ? -a0[0] : a0[0]), divsd = divisors(ad[0] < 0n ? -ad[0] : ad[0]);
    outer: for (const p of divs0) for (const q of divsd) for (const sg of [1n, -1n]) {
      const r = fr(sg * p, q);
      let s = fr(0n), pw = fr(1n);
      for (let k = 0; k <= D; k++) { s = frAdd(s, frMul(f[k], pw)); pw = frMul(pw, r); }
      if (frIsZero(s)) { found = r; break outer; }
    }
    if (!found) break;
    roots.push(found);
    const newc = new Array(D).fill(null);
    newc[D - 1] = f[D];
    for (let k = D - 1; k >= 1; k--) newc[k - 1] = frAdd(f[k], frMul(found, newc[k]));
    f = newc.map(x => x || fr(0n));
    D--;
  }
  if (D === 2) {
    // 2次: 有理根があればさらに分解
    const a0 = f[0], ad = f[2];
    let found = null;
    const divs0 = divisors(a0[0] < 0n ? -a0[0] : a0[0]), divsd = divisors(ad[0] < 0n ? -ad[0] : ad[0]);
    outer2: for (const p of divs0) for (const q of divsd) for (const sg of [1n, -1n]) {
      const r = fr(sg * p, q);
      let s = fr(0n), pw = fr(1n);
      for (let k = 0; k <= 2; k++) { s = frAdd(s, frMul(f[k], pw)); pw = frMul(pw, r); }
      if (frIsZero(s)) { found = r; break outer2; }
    }
    if (found) {
      roots.push(found);
      const other = frSub(frDiv(f[1], f[2]), found); // 和 = -f[1]/f[2]
      roots.push(other);
      D = 0;
    }
  }
  if (D === 1) { roots.push(frMul(f[0], fr(-1n))); D = 0; } // f[0] + f[1] t = 0 → t = -f[0]/f[1]
  for (const r of roots) factors.push({ deg: 1, f: [r[1], -r[0]] }); // (t - p/q) → (q b - p c)
  if (D === 2) {
    const L = f[0][1] * f[1][1] * f[2][1] / gcdB(gcdB(f[0][1] * f[1][1], f[0][1] * f[2][1]), gcdB(f[1][1] * f[2][1], 1n));
    const g = [f[0][0] * (L / f[0][1]), f[1][0] * (L / f[1][1]), f[2][0] * (L / f[2][1])];
    factors.push({ deg: 2, f: [g[2], g[1], g[0]] }); // [A,B,C] = A b^2 + B bc + C c^2
  } else if (D === 3 || D === 4) {
    const L = f.map(c => c[1]).reduce((x, y) => (x * y) / gcdB(x, y), 1n);
    const g = []; for (let k = 0; k <= D; k++) g.push(f[k][0] * (L / f[k][1]));
    factors.push({ deg: D, f: g });
  } else if (D !== 0) throw new Error('unexpected deg ' + D);
  return factors;
}

// ---------- リフト ----------
// (2,2): g1,g2 は2次2形式 (整数), g1*g2 = L4. P4 = (g1+B)(g2+A), A g1 + B g2 = P2, AB = P0
function lift22(P, g1, g2) {
  const P2 = [P[2][0], P[1][1], P[0][2]], P0 = P[0][0];
  if (P[3][0] !== 0n || P[0][3] !== 0n || P[1][0] !== 0n || P[0][1] !== 0n) return null; // P3=P1=0 必須 (偶対称)
  const sol = fracSolve([[fr(g1[0]), fr(g2[0])], [fr(g1[1]), fr(g2[1])], [fr(g1[2]), fr(g2[2])]],
    [fr(P2[0]), fr(P2[1]), fr(P2[2])]);
  if (sol === null || sol === 'UNDER') return null;
  const [A, Bb] = sol;
  if (frMul(A, Bb)[0] !== P0 || !frInt(frMul(A, Bb))) return null;
  // q' = g1 + Bb, r' = g2 + A (分数) → 整数化して積検証
  const sB = Bb[1], sA = A[1];
  const q = pnew(); q[2][0] = g1[0] * sB; q[1][1] = g1[1] * sB; q[0][2] = g1[2] * sB; q[0][0] = Bb[0];
  const r = pnew(); r[2][0] = g2[0] * sA; r[1][1] = g2[1] * sA; r[0][2] = g2[2] * sA; r[0][0] = A[0];
  const scale = sA * sB;
  if (!peq(pmul(q, r), pscale(P, scale))) return null;
  return { q, r, scale };
}
// (1,3): g1 = [u,v] 1次, g3 = [a0..a3] 3次 (整数), g1*g3 = L4.
// P4 = g1 * (g3 + P2/g1), P0 = 0 必須
function lift13(P, g1, g3) {
  const P0 = P[0][0];
  if (P0 !== 0n) return null;
  if (P[3][0] !== 0n || P[0][3] !== 0n || P[1][0] !== 0n || P[0][1] !== 0n) return null;
  const [u, v] = g1;
  // (αb+βc)(ub+vc) = P2: αu = P2b, αv+βu = P2bc, βv = P2c
  const P2b = P[2][0], P2bc = P[1][1], P2c = P[0][2];
  const sol = fracSolve([[fr(u), fr(0n)], [fr(v), fr(u)], [fr(0n), fr(v)]], [fr(P2b), fr(P2bc), fr(P2c)]);
  if (sol === null || sol === 'UNDER') return null;
  const [al, be] = sol;
  const s = (al[1] * be[1]) / gcdB(al[1], be[1]);
  const q = pnew(); q[1][0] = u * s; q[0][1] = v * s;
  const r = pnew();
  r[3][0] = g3[3]; r[2][1] = g3[2]; r[1][2] = g3[1]; r[0][3] = g3[0];
  r[2][0] = al[0] * (s / al[1]); r[1][1] = be[0] * (s / be[1]);
  if (!peq(pmul(q, r), pscale(P, s))) return null;
  return { q, r, scale: s };
}

// ---------- 因子の整数点の完全列挙 ----------
function factorIntPoints(p, label) {
  // p: 次数<=2 の整数多項式。戻り値: { type, pts } (pts: [b,c] の完全リスト) or { type:'pell'/'parabola' }
  const a = p[2][0], bc = p[1][1], cc = p[0][2], db = p[1][0], ec = p[0][1], f0 = p[0][0];
  const deg2 = (a !== 0n || bc !== 0n || cc !== 0n);
  if (!deg2) {
    const u = p[1][0], v = p[0][1], w = p[0][0];
    if (u === 0n && v === 0n) return { type: 'const', pts: [] };
    const g = gcdB(u, v);
    if (w % g !== 0n) return { type: 'line-empty', pts: [] };
    const gu = gcdB(u, v);
    const U = u / gu, V = v / gu, W = w / gu;
    const pts = [];
    if (V === 0n) { const bb = -W / U; if (bb % 1n !== 0n) return { type: 'line-empty', pts: [] };
      for (let c = -3000; c <= 3000; c++) pts.push([Number(bb), c]);
      return { type: `line b=${bb}`, pts, unbounded: 'c-free' }; }
    if (U === 0n) { const cc2 = -W / V; if (cc2 % 1n !== 0n) return { type: 'line-empty', pts: [] };
      for (let b = -3000; b <= 3000; b++) pts.push([b, Number(cc2)]);
      return { type: `line c=${cc2}`, pts, unbounded: 'b-free' }; }
    // U b + V c + W = 0, gcd(U,V)=1: b = t, c = (-Ut - W)/V: V | Ut+W: t ≡ -W U^{-1} mod V
    const Vv = V < 0n ? -V : V;
    let t0 = 0n;
    for (let t = 0n; t < Vv; t++) if ((U * t + W) % V === 0n) { t0 = t; break; }
    const step = Vv;
    for (let k = -3000; k <= 3000; k++) { const t = t0 + B(k) * step; const c = (-U * t - W) / V; pts.push([Number(t), Number(c)]); }
    return { type: `line ${U}b+${V}c+${W}=0`, pts, unbounded: 'param' };
  }
  const disc = bc * bc - 4n * a * cc;
  if (disc < 0n) {
    // 楕円 (正定値 or 負定値): q → −q で正定値化してから半径評価
    let A2 = a, B2 = bc, C2 = cc, D2 = db, E2 = ec, F2 = f0;
    if (A2 < 0n) { A2 = -A2; B2 = -B2; C2 = -C2; D2 = -D2; E2 = -E2; F2 = -F2; }
    const Af = Number(A2), bf = Number(B2), cf = Number(C2), df = Number(D2), ef = Number(E2), ff = Number(F2);
    // 最小固有値 (正定値化済みなので lam > 0)
    const tr = Af + cf, detM = Af * cf - bf * bf / 4;
    const discE = Math.max(0, tr * tr / 4 - detM);
    const lam = (tr - Math.sqrt(discE)) / 2; // 最小固有値 (正)
    const lin = Math.hypot(df, ef);
    const R = lam > 1e-12 ? (lin + Math.sqrt(lin * lin + 4 * lam * Math.abs(ff))) / (2 * lam) + 2 : 1e9;
    let bound = Math.min(Math.ceil(R) + 5, 20000);
    if (bound > 3000) { console.log(`   [ellipse bound capped: R=${R.toFixed(1)} -> bound=${bound}]`); bound = 3000; }
    const pts = [];
    for (let b = -bound; b <= bound; b++) for (let c = -bound; c <= bound; c++) if (peval(p, b, c) === 0n) pts.push([b, c]);
    return { type: `ellipse (bound ${bound})`, pts, complete: pts.every(([b, c]) => Math.abs(b) < bound && Math.abs(c) < bound) };
  }
  if (disc === 0n) return { type: 'parabola', pts: null };
  // 分解型: 斉次2次部分を ℚ で線形2つに分解
  // h = a b^2 + bc bc + cc c^2 = kap * L1 * L2
  let kap, L1, L2;
  if (a === 0n && cc === 0n) { kap = fr(bc); L1 = [1n, 0n]; L2 = [0n, 1n]; }
  else if (a === 0n) { kap = fr(1n); L1 = [0n, 1n]; L2 = [bc, cc]; }
  else if (cc === 0n) { kap = fr(1n); L1 = [1n, 0n]; L2 = [a, bc]; }
  else {
    const s = intSqrt(disc);
    if (s === null) return { type: 'pell', pts: null };
    const n1 = -bc + s, n2 = -bc - s, dnm = 2n * a;
    const r1 = fr(n1, dnm), r2 = fr(n2, dnm);
    kap = fr(a, r1[1] * r2[1]);
    L1 = [r1[1], -r1[0]], L2 = [r2[1], -r2[0]];
  }
  // q(b,c) = kap L1 L2 + db b + ec c + f0 = 0
  // X = L1, Y = L2; [db,ec] = pX X + pY Y (分数)
  const [u1, v1] = L1, [u2, v2] = L2;
  const detM = u1 * v2 - u2 * v1; // ≠ 0
  const pXf = fr(db * v2 - ec * u2, detM), pYf = fr(-db * v1 + ec * u1, detM);
  // K XY + PX X + PY Y + F0 = 0 (整数化)
  const Ld = (kap[1] * pXf[1] * pYf[1]) / gcdB(gcdB(kap[1], pXf[1]), pYf[1]);
  const K = kap[0] * (Ld / kap[1]), PX = pXf[0] * (Ld / pXf[1]), PY = pYf[0] * (Ld / pYf[1]), F0 = f0 * Ld;
  // (K X + PY)(K Y + PX) = PX*PY - K*F0 = N
  const N = PX * PY - K * F0;
  const pts = [];
  const collect = (X, Y) => {
    const bn = v2 * X - v1 * Y, cn = -u2 * X + u1 * Y;
    if (bn % detM !== 0n || cn % detM !== 0n) return;
    pts.push([Number(bn / detM), Number(cn / detM)]);
  };
  if (N === 0n) {
    // (K X + PY)(K Y + PX) = 0 → 2直線
    for (const [AA, BB, isX] of [[K, PY, true], [K, PX, false]]) {
      if (AA === 0n) continue;
      const Z = -BB / AA;
      if (Z % 1n !== 0n) continue;
      const Zv = Number(Z);
      for (let t = -3000; t <= 3000; t++) { if (isX) collect(B(Zv), B(t)); else collect(B(t), B(Zv)); }
    }
    return { type: 'split-degenerate (2 lines)', pts, unbounded: 'param' };
  }
  const Nabs = N < 0n ? -N : N;
  for (const d of divisors(Nabs)) for (const sg of [1n, -1n]) {
    const e1v = sg * d, e2v = N / e1v;
    if ((e1v - PY) % K !== 0n || (e2v - PX) % K !== 0n) continue;
    collect((e1v - PY) / K, (e2v - PX) / K);
  }
  return { type: `split-hyperbola N=${N}`, pts, complete: true };
}

// ---------- e1 モデル (分類器と同一ロジック) ----------
function e1ModelCount(m, s) {
  const { ln, mn, det } = lamMu(s);
  const c1 = s[0], c2 = s[1], c3 = s[2];
  const ux = c2[0] - c1[0], uy = c2[1] - c1[1];
  const vx = c3[0] - c1[0], vy = c3[1] - c1[1];
  const ux2 = B(ux * ux + uy * uy), vx2 = B(vx * vx + vy * vy), uvxy = B(ux * vx + uy * vy);
  let cnt = 0;
  for (let b = -(m - 1); b <= m - 1; b++) for (let c = -(m - 1); c <= m - 1; c++) {
    const bb = B(b), cc = B(c);
    const h4n = ln * bb + mn * cc;
    if (h4n % det !== 0n) continue;
    const h4 = h4n / det;
    const uu = ux2 + bb * bb, vv = vx2 + cc * cc, uv = uvxy + bb * cc;
    const TT = ln * ln * uu + 2n * ln * mn * uv + mn * mn * vv;
    const TU = ln * uu + mn * uv, TV = ln * uv + mn * vv;
    const P = TT * (uu * vv - uv * uv) - vv * (uu - uv) * TU * det - uu * (vv - uv) * TV * det;
    if (P !== 0n) continue;
    const hs = [0n, bb, cc, h4];
    let mx = 0n, mnv = 0n;
    for (const h of hs) { if (h > mx) mx = h; if (h < mnv) mnv = h; }
    const span = Number(mx - mnv);
    const nA = m - span;
    if (nA > 0) cnt += nA;
  }
  return cnt;
}

// ---------- main: e1 ----------
console.log('# ===========================================================');
console.log('# e1: 13 V4 orbits — P4 factorization via leading-form split lift');
console.log('# ===========================================================');
const sets = genPosSets();
const orbits = new Map();
for (const s of sets) { const k = v4OrbitKey(s); if (!orbits.has(k)) orbits.set(k, []); orbits.get(k).push(s); }
const orbitList = [...orbits.entries()].sort((a, b) => a[0] < b[0] ? -1 : 1);
const orbitResults = [];
for (const [ok, ss] of orbitList) {
  const rep = ss[0];
  const P = p4poly(rep);
  const { ln, mn, det } = lamMu(rep);
  console.log(`\n## orbit ${ok}  size=${ss.length}  det=${det} lam=${ln}/${det} mu=${mn}/${det}`);
  console.log(`   P4 = ${pstr(P)}`);
  const L4 = [P[0][4], P[1][3], P[2][2], P[3][1], P[4][0]]; // a[k] = b^k c^{4-k}
  let facs = null;
  try { facs = factorBinaryQuartic(L4); } catch (e) { console.log('   FACTOR-ERROR ' + e.message); }
  if (!facs) { orbitResults.push({ ok, size: ss.length, irreducible: true, sols: [] }); continue; }
  // 積検証: Π因子 = κ L4
  let prodOK = false, kap0 = 1n;
  try {
    const pr = prodForms(facs);
    if (pr.deg === 4) { const kk = scalarRatio(L4, pr.f); if (kk !== null) { prodOK = true; kap0 = kk; } }
  } catch (e) { }
  console.log(`   L4 factors: ${facs.map(f => f.deg === 1 ? `(${f.f[0]}b${f.f[1] >= 0n ? '+' : ''}${f.f[1]}c)` : `deg${f.deg}[${f.f.join(',')}]`).join(' ')}  productCheck=${prodOK ? 'OK' : 'FAIL'}`);
  if (!prodOK) { orbitResults.push({ ok, size: ss.length, irreducible: true, sols: [] }); continue; }
  // 分割列挙
  const n = facs.length;
  const found = [];
  for (let mask = 0; mask < (1 << n); mask++) {
    let d1 = 0; for (let i = 0; i < n; i++) if (mask & (1 << i)) d1 += facs[i].deg;
    if (d1 !== 1 && d1 !== 2) continue;
    const g1f = [], g2f = [];
    for (let i = 0; i < n; i++) (mask & (1 << i) ? g1f : g2f).push(facs[i]);
    if (g2f.length === 0) continue;
    try {
      let res = null;
      if (d1 === 2) {
        const q1 = g1f.length === 1 ? g1f[0].f : l2mul(g1f[0].f, g1f[1].f);
        const pr2 = prodForms(g2f);
        if (pr2.deg !== 2) continue;
        const prod22 = q2mul(q1, pr2.f);
        const kap = scalarRatio(L4, prod22);
        if (kap === null) continue;
        res = lift22(P, q1, [kap * pr2.f[0], kap * pr2.f[1], kap * pr2.f[2]]);
      } else {
        const l1 = g1f[0].f;
        const pr3 = prodForms(g2f);
        if (pr3.deg !== 3) continue;
        const [uu, vv] = l1;
        const prod13 = [vv * pr3.f[0], uu * pr3.f[0] + vv * pr3.f[1], uu * pr3.f[1] + vv * pr3.f[2], uu * pr3.f[2] + vv * pr3.f[3], uu * pr3.f[3]];
        const kap = scalarRatio(L4, prod13);
        if (kap === null) continue;
        res = lift13(P, l1, pr3.f.map(x => kap * x));
      }
      if (res) {
        const key = pstr(res.q).length <= pstr(res.r).length ? pstr(res.q) + '||' + pstr(res.r) : pstr(res.r) + '||' + pstr(res.q);
        if (!found.some(f => f.key === key)) found.push({ ...res, key, split: d1 === 2 ? '2x2' : '1x3' });
      }
    } catch (e) { }
  }
  if (found.length === 0) {
    console.log('   *** NO RATIONAL 2-FACTORIZATION (irreducible or special) ***');
    const sols = [];
    for (let b = -200; b <= 200; b++) for (let c = -200; c <= 200; c++) if (peval(P, b, c) === 0n) sols.push([b, c]);
    console.log(`   empirical solutions |b|,|c|<=200: ${sols.length} ${JSON.stringify(sols.slice(0, 24))}`);
    orbitResults.push({ ok, size: ss.length, irreducible: true, sols, empSols: sols });
    continue;
  }
  for (const f of found) console.log(`   FACTORED [${f.split}]: P4 * ${f.scale} = (${pstr(f.q)}) * (${pstr(f.r)})`);
  // 解集合
  const solSet = new Map();
  let flagged = false;
  for (const f of found) {
    for (const factor of [f.q, f.r]) {
      const r = factorIntPoints(factor);
      if (r.type === 'pell' || r.type === 'parabola') { console.log(`   !!! factor (${pstr(factor)}) is ${r.type} — MANUAL ANALYSIS NEEDED`); flagged = true; continue; }
      if (r.type === 'const') continue;
      console.log(`   factor (${pstr(factor)}) -> ${r.type}: ${r.pts.length} pts${r.pts.length <= 16 ? ' ' + JSON.stringify(r.pts) : ''}${r.complete === false ? ' [BOUND HIT!]' : ''}`);
      for (const [b, c] of r.pts) {
        const h4n = ln * B(b) + mn * B(c);
        if (h4n % det !== 0n) continue;
        const h4 = h4n / det;
        const hs = [0n, B(b), B(c), h4];
        let mx = 0n, mnv = 0n; for (const h of hs) { if (h > mx) mx = h; if (h < mnv) mnv = h; }
        const kk = `${b},${c}`;
        if (!solSet.has(kk)) solSet.set(kk, { b, c, h4: Number(h4), span: Number(mx - mnv) });
      }
    }
  }
  const solArr = [...solSet.values()].sort((a, b) => a.span - b.span || a.b - b.b || a.c - b.c);
  console.log(`   orbit solution set (h4-integral): ${solArr.length} points`);
  for (const s of solArr.slice(0, 40)) console.log(`     (b,c,h4,span) = (${s.b}, ${s.c}, ${s.h4}, ${s.span})`);
  orbitResults.push({ ok, size: ss.length, irreducible: false, flagged, sols: solArr, factors: found.map(f => ({ q: pstr(f.q), r: pstr(f.r), scale: f.scale, split: f.split })) });
}

// ---------- e1 閉形式照合 ----------
console.log('\n# e1 closed-form check: orbit solution sets vs classifier model (m=1..60)');
let allOK = true;
const e1Closed = (m) => { let s = 0; for (const o of orbitResults) { if (o.irreducible || o.flagged) return null; for (const p of o.sols) { const w = m - p.span; if (w > 0) s += w * o.size; } } return s; };
const MODE = process.argv[2] || 'both';
for (let m = 1; m <= 40 && allOK; m++) {
  const cf = e1Closed(m);
  let mo = 0;
  for (const s of sets) mo += e1ModelCount(m, s);
  if (cf === null) { console.log(`m=${m}: closed-form unavailable (irreducible/flagged orbit)`); allOK = false; break; }
  if (cf !== mo) { console.log(`m=${m}: MISMATCH closed=${cf} model=${mo}`); allOK = false; }
}
console.log(`# e1 closed-form vs model m=1..40: ${allOK ? 'ALL_MATCH' : 'MISMATCH/INCOMPLETE'}`);
if (allOK) {
  console.log('# E1 closed-form values m=1..40:');
  let line = '';
  for (let m = 1; m <= 40; m++) line += e1Closed(m) + ',';
  console.log(line);
}

// ---------- e2 ----------
console.log('\n# ===========================================================');
console.log('# e2: translation-invariant cubic D — fixed enumeration + collinear exclusion');
console.log('# ===========================================================');
function Dcubic(d1, d2, d3) {
  return (d1 * d1 + 1) * (2 * d3 - 3 * d2) + (d2 * d2 + 4) * (3 * d1 - d3) + (d3 * d3 + 9) * (d2 - 2 * d1);
}
function concyclic2d(z0, z1, z2, z3) {
  const m = [[z0 * z0, 0, z0, 1], [z1 * z1 + 1, 1, z1, 1], [z2 * z2 + 4, 2, z2, 1], [z3 * z3 + 9, 3, z3, 1]];
  let s = 0;
  const PERMS = [];
  for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) { if (b === a) continue;
    for (let c = 0; c < 4; c++) { if (c === a || c === b) continue;
      for (let d = 0; d < 4; d++) { if (d === a || d === b || d === c) continue; PERMS.push([a, b, c, d]); } } }
  for (const p of PERMS) { let inv = 0; for (let x = 0; x < 4; x++) for (let y = x + 1; y < 4; y++) if (p[x] > p[y]) inv++;
    const t = m[0][p[0]] * m[1][p[1]] * m[2][p[2]] * m[3][p[3]]; s += (inv % 2 === 0) ? t : -t; }
  return s === 0;
}
function e2Brute(m) {
  let cnt = 0;
  for (let z0 = 0; z0 < m; z0++) for (let z1 = 0; z1 < m; z1++) for (let z2 = 0; z2 < m; z2++) for (let z3 = 0; z3 < m; z3++) {
    if (2 * (z1 - z0) === z2 - z0 && 3 * (z1 - z0) === z3 - z0) continue;
    if (concyclic2d(z0, z1, z2, z3)) cnt++;
  }
  return cnt;
}
const SPAN = parseInt(process.argv[3] || '250');
if (MODE !== 'e1') {
const pts = [];
for (let d1 = -SPAN; d1 <= SPAN; d1++) for (let d2 = -SPAN; d2 <= SPAN; d2++) {
  const A = d2 - 2 * d1, Bc = 2 * (d1 * d1 + 1) - (d2 * d2 + 4);
  const Cc = 3 * d1 * (d2 * d2 + 4) - 3 * d2 * (d1 * d1 + 1) + 9 * (d2 - 2 * d1);
  const roots = [];
  if (A === 0) { if (Bc !== 0 && Cc % Bc === 0) roots.push(-Cc / Bc); }
  else {
    const disc = Bc * Bc - 4 * A * Cc;
    if (disc >= 0) { const sq = Math.sqrt(disc); if (sq * sq === disc) {
      const n1 = -Bc + sq, n2 = -Bc - sq;
      if (n1 % (2 * A) === 0) roots.push(n1 / (2 * A));
      if (n2 % (2 * A) === 0) roots.push(n2 / (2 * A));
    } }
  }
  for (const d3 of roots) {
    if (Math.abs(d3) > SPAN) continue;
    const span = Math.max(0, d1, d2, d3) - Math.min(0, d1, d2, d3);
    if (span > SPAN) continue;
    pts.push([d1, d2, d3, span, d1 === d2 && d3 === 0, d2 === 2 * d1 && d3 === 3 * d1]);
  }
}
const off = pts.filter(p => !p[4] && !p[5]);
console.log(`# D=0 points span<=${SPAN}: total=${pts.length} trap=${pts.filter(p => p[4]).length} collinear=${pts.filter(p => p[5]).length} off=${off.length}`);
let rampOK = true;
for (let m = 1; m <= 26; m++) {
  let ramp = 0;
  for (const [, , , sp, , oc] of pts) if (!oc && m - sp > 0) ramp += m - sp;
  const brute = e2Brute(m);
  if (ramp !== brute) { rampOK = false; console.log(`  RAMP-MISMATCH m=${m} ramp=${ramp} brute=${brute}`); }
}
console.log(`# e2 ramp (excl collinear) vs brute m=1..26: ${rampOK ? 'ALL_MATCH' : 'MISMATCH'}`);
const bySpan = new Map();
for (const [, , , sp] of off) bySpan.set(sp, (bySpan.get(sp) || 0) + 1);
const spans = [...bySpan.keys()].sort((a, b) => a - b);
console.log(`# off-line points by span (span<=${SPAN}):`);
console.log(spans.map(s => `${s}:${bySpan.get(s)}`).join(' '));
// 面上の直線検出
function lineOnSurface(P, Q) {
  const d = [Q[0] - P[0], Q[1] - P[1], Q[2] - P[2]];
  for (let t = 0; t < 4; t++) if (Dcubic(P[0] + t * d[0], P[1] + t * d[1], P[2] + t * d[2]) !== 0) return false;
  return true;
}
const seen = new Set();
const families = [];
for (let i = 0; i < off.length; i++) for (let j = i + 1; j < off.length; j++) {
  const Pi = off[i], Pj = off[j];
  if (!lineOnSurface([Pi[0], Pi[1], Pi[2]], [Pj[0], Pj[1], Pj[2]])) continue;
  const d = [Pj[0] - Pi[0], Pj[1] - Pi[1], Pj[2] - Pi[2]];
  const gg = (a, b) => { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a || 1; };
  const g0 = gg(gg(d[0], d[1]), d[2]);
  const dir = d.map(x => x / g0);
  const key = dir.join(',');
  if (seen.has(key)) continue;
  const mem = off.filter(p => {
    const u = [p[0] - Pi[0], p[1] - Pi[1], p[2] - Pi[2]];
    const cr = [u[1] * dir[2] - u[2] * dir[1], u[2] * dir[0] - u[0] * dir[2], u[0] * dir[1] - u[1] * dir[0]];
    return cr.every(x => x === 0);
  });
  if (mem.length >= 3) { seen.add(key); families.push({ dir, base: [Pi[0], Pi[1], Pi[2]], mem }); }
}
console.log(`# lines on surface through >=3 off-line integer points: ${families.length}`);
for (const f of families) {
  console.log(`#   line dir=(${f.dir.join(',')}) base=(${f.base.join(',')}) members=${f.mem.length} spans=${f.mem.map(m => m[3]).sort((a, b) => a - b).join(',')}`);
}
const inFam = new Set();
for (const f of families) for (const m of f.mem) inFam.add(`${m[0]},${m[1]},${m[2]}`);
const iso = off.filter(p => !inFam.has(`${p[0]},${p[1]},${p[2]}`));
console.log(`# isolated off-line points: ${iso.length}`);
for (const p of iso) console.log(`#   (${p[0]},${p[1]},${p[2]}) span=${p[3]}`);
console.log('# E2 closed-form values (2 planes, m=1..40):');
let e2line = '';
for (let m = 1; m <= 40; m++) {
  let ramp = 0;
  for (const [, , , sp, , oc] of pts) if (!oc && m - sp > 0) ramp += m - sp;
  e2line += `${2 * ramp},`;
}
console.log(e2line);
}
