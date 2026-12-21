#!/usr/bin/env node
'use strict';
// zeroj_geometry.js — zeroJ曲線 C: F(K,C,Z)=0（斉次化）の代数幾何的性質の厳密確定
//   F(k,c) = 64k⁴ −120k³c +100k²c² −44kc³ +8c⁴ −56kc +56k² +20c² +12
//   斉次化: F(K,C,Z) = 64K⁴ −120K³C +100K²C² −44KC³ +8C⁴
//                      −56KCZ² +56K²Z² +20C²Z² +12Z⁴
// 断片:
//  (1) 無限遠: 二項四次形式 f(t)=64t⁴−120t³+100t²−44t+8 が平方自由
//      （gcd(f,f')=非零定数・機械計算）→ 無限遠に特異点なし
//  (2) ℚ既約性: 主形式 = 4(2K−C)(8K³−11K²C+7KC²−2C³)
//      （3次因子は有理根テストで既約）→ ℚ-分解は 1+3 のみ可能で、
//      線形因子は (2K−C+λZ) の形 → F(K,2K+λZ,Z) の4係数多項式の共通根なし
//  (3) アフィン非特異性: 特異点は Res_k(F,∂F/∂k)=0 と Res_k(F,∂F/∂c)=0 の
//      両方の根（c座標）。両 resultant を係数c-多項式のSylvester行列式として
//      厳密計算し gcd=定数 ⟺ 特異点なし。
//  (4) 両 resultant の数値検証: 9つの c 値で数値Sylvester（BigInt）と一致
//  (5) 結論: 既約・非特異 → 幾何種数 3 の平面4次曲線（Faltings で C(ℚ) 有限）
// 全て BigInt 有理数演算（外部依存なし）。

// --- 有理数 q=[num,den] ---
const gcdB = (a, b) => { a = a<0n?-a:a; b = b<0n?-b:b; while (b) { [a,b]=[b,a%b]; } return a; };
function q(n, d = 1n) { if (d < 0n) { n=-n; d=-d; } const g = gcdB(n,d)||1n; return [n/g, d/g]; }
const qadd = (x,y) => q(x[0]*y[1]+y[0]*x[1], x[1]*y[1]);
const qsub = (x,y) => q(x[0]*y[1]-y[0]*x[1], x[1]*y[1]);
const qmul = (x,y) => q(x[0]*y[0], x[1]*y[1]);
const qeq0 = x => x[0]===0n;
const qstr = x => x[1]===1n ? `${x[0]}` : `${x[0]}/${x[1]}`;

// --- 有理係数の c-多項式（低次から） ---
const piszero = p => p.length===0;
const pnorm = p => { while (p.length && qeq0(p[p.length-1])) p.pop(); return p; };
const padd = (a,b) => { const r=[]; for (let i=0;i<Math.max(a.length,b.length);i++) r.push(qadd(a[i]||[0n,1n], b[i]||[0n,1n])); return pnorm(r); };
const psub = (a,b) => { const r=[]; for (let i=0;i<Math.max(a.length,b.length);i++) r.push(qsub(a[i]||[0n,1n], b[i]||[0n,1n])); return pnorm(r); };
const pmul = (a,b) => { if (piszero(a)||piszero(b)) return []; const r=Array(a.length+b.length-1).fill([0n,1n]); for (let i=0;i<a.length;i++) for (let j=0;j<b.length;j++) r[i+j]=qadd(r[i+j], qmul(a[i],b[j])); return pnorm(r); };
const pdivmod = (a,b) => { a=[...a]; const db=b[b.length-1]; const qq=[]; while (a.length>=b.length && !piszero(a)) { const t=qmul(a[a.length-1], q(db[1],db[0])); const sh=a.length-b.length; qq[sh]=qadd(qq[sh]||[0n,1n],t); for (let i=0;i<b.length;i++) a[sh+i]=qsub(a[sh+i]||[0n,1n], qmul(b[i],t)); pnorm(a); } return [pnorm(qq), pnorm(a)]; };
const pgcd = (a,b) => { while (!piszero(b)) { [a,b]=[b, pdivmod(a,b)[1]]; } return a; };
const peval = (p,x) => { let r=[0n,1n]; for (let i=p.length-1;i>=0;i--) r=qadd(qmul(r,x), p[i]); return r; };
const pstr = p => p.length ? p.map((c,i)=> i===0?qstr(c):`(${qstr(c)})c^${i}`).join(' + ') : '0';

// F の k-係数（c-多項式・低次から）: F = A4 k⁴ + A3 k³ + A2 k² + A1 k + A0
const A4 = [[64n,1n]];
const A3 = [[0n,1n],[-120n,1n]];
const A2 = [[56n,1n],[0n,1n],[100n,1n]];
const A1 = [[0n,1n],[-56n,1n],[0n,1n],[-44n,1n]];
const A0 = [[12n,1n],[0n,1n],[20n,1n],[0n,1n],[8n,1n]];
// ∂F/∂k = B3 k³ + B2 k² + B1 k + B0
const B3 = [[256n,1n]];
const B2 = [[0n,1n],[-360n,1n]];
const B1 = [[112n,1n],[0n,1n],[200n,1n]];
const B0 = [[0n,1n],[-56n,1n],[0n,1n],[-44n,1n]];
// ∂F/∂c = C3 k³ + C2 k² + C1 k + C0
const C3 = [[-120n,1n]];
const C2 = [[0n,1n],[200n,1n]];
const C1 = [[-56n,1n],[0n,1n],[-132n,1n]];
const C0 = [[0n,1n],[40n,1n],[0n,1n],[32n,1n]];

// --- (1) 無限遠 ---
const f = [[8n,1n],[-44n,1n],[100n,1n],[-120n,1n],[64n,1n]];
const f1 = f.slice(1).map((c,i)=>qmul(c,[BigInt(i+1),1n]));
const gf = pgcd(f, f1);
const gfConst = gf.length === 1 && !qeq0(gf[0]); // 非零定数 → 平方自由
console.log('(1) 無限遠二項四次 f(t)=64t⁴−120t³+100t²−44t+8');
console.log(`    gcd(f,f') = ${gfConst ? `非零定数 ${qstr(gf[0])} → 平方自由・無限遠特異点なし` : `次数${gf.length-1}: ${pstr(gf)} → 重根あり!`}`);
const froots = [];
for (let den=1n; den<=8n; den++) for (let num=-8n; num<=8n; num++) { const t=q(num,den); if (qeq0(peval(f,t))) froots.push(t); }
console.log(`    f の有理根: ${[...new Set(froots.map(qstr))].join(', ')||'なし'}`);
const cub = [[-2n,1n],[7n,1n],[-11n,1n],[8n,1n]];
const croots = [];
for (let den=1n; den<=8n; den++) for (let num=-2n; num<=2n; num++) { const t=q(num,den); if (qeq0(peval(cub,t))) croots.push(t); }
console.log(`    主形式3次因子 8t³−11t²+7t−2 の有理根: ${croots.map(qstr).join(', ')||'なし → ℚ既約'}`);
// 主形式の因数分解 4(2K−C)(8K³−11K²C+7KC²−2C³) を数値検証
let leadOK = true;
for (const K of [1n,2n,3n,5n]) for (const C of [1n,2n,3n,7n]) {
  const lead = 64n*K**4n -120n*K**3n*C +100n*K*K*C*C -44n*K*C**3n +8n*C**4n;
  const prod = 4n*(2n*K-C)*(8n*K**3n -11n*K*K*C +7n*K*C*C -2n*C**3n);
  if (lead !== prod) leadOK = false;
}
console.log(`    主形式 = 4(2K−C)(8K³−11K²C+7KC²−2C³) の数値検証: ${leadOK?'一致':'不一致!'}`);

// --- (2) ℚ既約性 ---
// F(K, 2K+λZ, Z) = 8λK³Z + (28λ²+24)K²Z² + (20λ³+24λ)KZ³ + (8λ⁴+20λ²+12)Z⁴
// 導出メモ: C=2K+λZ を各項に展開（K⁴項は主形式の根 t=1/2 で消える）。
//   K²Z²: 100λ² −264λ² +192λ² (斉次4次) + (−112+56+80) (Z²k²項) = 28λ²+24
//   KZ³:  −44λ³+64λ³ + (−56λ+80λ) = 20λ³+24λ
//   Z⁴:   8λ⁴ + 20λ² + 12
let ok2 = true;
const pwq = (x,n)=>{ let r=[1n,1n]; for (let i=0;i<Number(n);i++) r=qmul(r,x); return r; };
for (const K of [1n,2n,3n,5n,7n]) for (const Z of [1n,2n,3n,7n]) for (const ln of [-3n,-1n,0n,1n,2n,5n,7n]) for (const ld of [1n,2n,3n,5n]) {
  const Kq=[K,1n], Zq=[Z,1n], l=q(ln,ld);
  const C = qadd(qmul([2n,1n],Kq), qmul(l,Zq));
  const Fv = [[
    qmul([64n,1n], pwq(Kq,4n)),
    qmul([-120n,1n], qmul(pwq(Kq,3n), C)),
    qmul([100n,1n], qmul(pwq(Kq,2n), pwq(C,2n))),
    qmul([-44n,1n], qmul(Kq, pwq(C,3n))),
    qmul([8n,1n], pwq(C,4n)),
    qmul([-56n,1n], qmul(qmul(Kq,C), pwq(Zq,2n))),
    qmul([56n,1n], qmul(pwq(Kq,2n), pwq(Zq,2n))),
    qmul([20n,1n], qmul(pwq(C,2n), pwq(Zq,2n))),
    qmul([12n,1n], pwq(Zq,4n))
  ].reduce(qadd)][0];
  const Gv = [[
    qmul(qmul([8n,1n],l), qmul(pwq(Kq,3n),Zq)),
    qmul(qadd(qmul([28n,1n],pwq(l,2n)),[24n,1n]), qmul(pwq(Kq,2n),pwq(Zq,2n))),
    qmul(qadd(qmul([20n,1n],pwq(l,3n)), qmul([24n,1n],l)), qmul(Kq,pwq(Zq,3n))),
    qmul(qadd(qadd(qmul([8n,1n],pwq(l,4n)), qmul([20n,1n],pwq(l,2n))),[12n,1n]), pwq(Zq,4n))
  ].reduce(qadd)][0];
  const cross = (a,b)=> a[0]*b[1]-b[0]*a[1];
  if (cross(Fv,Gv)!==0n) { ok2=false; console.log('    不一致', {K,Z,ln,ld}); }
}
console.log('(2) ℚ既約性');
console.log(`    F(K,2K+λZ,Z)=8λK³Z+(28λ²+24)K²Z²+(20λ³+24λ)KZ³+(8λ⁴+20λ²+12)Z⁴ の数値検証: ${ok2?'全点一致':'不一致!'}`);
const L1=[[0n,1n],[8n,1n]], L2=[[24n,1n],[0n,1n],[28n,1n]], L3=[[0n,1n],[24n,1n],[0n,1n],[20n,1n]], L4=[[12n,1n],[0n,1n],[20n,1n],[0n,1n],[8n,1n]];
const gAll = pgcd(pgcd(pgcd(L1,L2),L3),L4);
const gAllConst = gAll.length===1;
console.log(`    λ-係数4多項式の gcd: ${gAllConst?`非零定数 → 共通根なし`:pstr(gAll)}`);
console.log(`    → (2K−C+λZ)|F なる λ∈ℚ は存在せず、主形式の構造（(2K−C)×既約3次）より 2+2 分割も不可能 → F は ℚ 上既約`);

// --- (3) アフィン非特異性 ---
function sylvesterDet(Pdeg, Qdeg) { // 高次から並べた c-多項式係数 → resultant（c-多項式）
  const m = Pdeg.length-1, n = Qdeg.length-1, N = m+n;
  const M = [];
  for (let i = 0; i < n; i++) { const row = Array(N).fill(null); for (let j = 0; j <= m; j++) row[i+j] = Pdeg[m-j]; M.push(row); }
  for (let i = 0; i < m; i++) { const row = Array(N).fill(null); for (let j = 0; j <= n; j++) row[i+j] = Qdeg[n-j]; M.push(row); }
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) if (M[i][j] === null) M[i][j] = [];
  const det = (Mx) => {
    const n = Mx.length;
    if (n === 1) return Mx[0][0];
    let acc = [];
    for (let j = 0; j < n; j++) {
      if (piszero(Mx[0][j])) continue;
      const minor = Mx.slice(1).map(r => r.filter((_, jj) => jj !== j));
      const t = pmul(Mx[0][j], det(minor));
      acc = (j % 2 === 0) ? padd(acc, t) : psub(acc, t);
    }
    return acc;
  };
  return det(M);
}
const ResFk = sylvesterDet([A4,A3,A2,A1,A0], [B3,B2,B1,B0]); // Res_k(F, ∂F/∂k)
const ResFc = sylvesterDet([A4,A3,A2,A1,A0], [C3,C2,C1,C0]); // Res_k(F, ∂F/∂c)
console.log('(3) アフィン非特異性');
console.log(`    Res_k(F,∂F/∂k): 次数 ${ResFk.length-1}・先頭係数 ${qstr(ResFk[ResFk.length-1])}・定数項 ${qstr(ResFk[0])}`);
console.log(`    Res_k(F,∂F/∂c): 次数 ${ResFc.length-1}・先頭係数 ${qstr(ResFc[ResFc.length-1])}・定数項 ${qstr(ResFc[0])}`);
const gDR = pgcd(ResFk, ResFc);
const gDRConst = gDR.length===1 && !qeq0(gDR[0]);
console.log(`    gcd(ResFk, ResFc) = ${gDRConst ? `非零定数 → アフィン特異点なし（ℂ 上でも）` : `次数${gDR.length-1}: ${pstr(gDR)}`}`);

// --- (4) 数値検証 ---
function numRes(Pnum, Qnum) { // BigInt 係数（高次から）の Sylvester resultant
  const m = Pnum.length-1, n = Qnum.length-1, N = m+n;
  const M = [];
  for (let i = 0; i < n; i++) { const row = Array(N).fill(0n); for (let j = 0; j <= m; j++) row[i+j] = Pnum[m-j]; M.push(row); }
  for (let i = 0; i < m; i++) { const row = Array(N).fill(0n); for (let j = 0; j <= n; j++) row[i+j] = Qnum[n-j]; M.push(row); }
  const det = (Mx) => {
    const n = Mx.length;
    if (n === 1) return Mx[0][0];
    let acc = 0n;
    for (let j = 0; j < n; j++) {
      if (Mx[0][j] === 0n) continue;
      const minor = Mx.slice(1).map(r => r.filter((_, jj) => jj !== j));
      const t = Mx[0][j] * det(minor);
      acc += (j % 2 === 0) ? t : -t;
    }
    return acc;
  };
  return det(M);
}
// 既知値検証: disc(x⁴+x³+x²+x+1)=125, disc(x⁴−1)=−256（Res=±a·disc）
const t1 = numRes([1n,1n,1n,1n,1n],[4n,3n,2n,1n]);
const t2 = numRes([1n,0n,0n,0n,-1n],[4n,0n,0n,0n]);
console.log(`(4) Sylvester検証: Res(Φ5,Φ5')=${t1} (期待125)・Res(x⁴−1,4x³)=${t2} (期待−256) → ${(t1===125n&&t2===-256n)?'OK':'NG!'}`);
let okD = true, okR = true;
for (const c0 of [0n, 1n, 2n, 3n, 5n, 7n, 11n, -2n, -5n]) {
  const evInt = (p) => { let r=0n; for (let i=p.length-1;i>=0;i--) { if (p[i][1]!==1n) throw new Error('非整数係数'); r = r*c0 + p[i][0]; } return r; };
  const Fnum = [evInt(A4), evInt(A3), evInt(A2), evInt(A1), evInt(A0)];
  const Fk = [4n*Fnum[0], 3n*Fnum[1], 2n*Fnum[2], Fnum[3]];
  const Fcnum = [evInt(C3), evInt(C2), evInt(C1), evInt(C0)];
  const resD = numRes(Fnum, Fk);
  const resR = numRes(Fnum, Fcnum);
  const dEval = peval(ResFk, [c0,1n]);
  const rEval = peval(ResFc, [c0,1n]);
  if (dEval[1]!==1n || dEval[0]!==resD) { okD = false; console.log(`    ResFk 検証不一致 c=${c0}`); }
  if (rEval[1]!==1n || rEval[0]!==resR) { okR = false; console.log(`    ResFc 検証不一致 c=${c0}`); }
}
console.log(`    c=0,1,2,3,5,7,11,−2,−5 での数値Sylvester照合: ResFk ${okD?'一致':'不一致!'}・ResFc ${okR?'一致':'不一致!'}`);

// --- (5) 結論 ---
const irreducible = gAllConst && croots.length===0 && leadOK && ok2;
const nonsingular = gfConst && gDRConst && okD && okR;
console.log('(5) 結論');
console.log(`    ℚ既約性: ${irreducible?'OK':'NG'}`);
console.log(`    非特異性（無限遠+アフィン・ℂ上）: ${nonsingular?'OK':'NG'}`);
if (irreducible && nonsingular) {
  console.log('    → F=0 は ℚ 上既約・非特異な平面4次曲線 → 幾何種数 g = (4−1)(4−2)/2 = 3');
  console.log('    → Faltings（Mordell予想）: C(ℚ) は有限集合。整数解 (k,c) ∈ ℤ² は有限個。');
  console.log('    → zeroJ 軌道の寄与は有限個の例外 m を除いて 0 であることが保証される（例外が存在しても');
  console.log('       |k|,|c|≤1000 の走査で m≤1001 は除外済み・一般の除外は C(ℚ) の完全決定が必要）。');
  console.log('    → 無限遠点 [1:2:0] ∈ C(ℚ)（f(1/2)=0・非特異）。C(ℚ) ≠ ∅ なので楕円曲線降下などの');
  console.log('       一般手法は直接適用不可（種数3）。Chabauty型手法やMordell-Weil sieveが次の道。');
} else {
  console.log('    → 検証NG: 結論を保留');
}
