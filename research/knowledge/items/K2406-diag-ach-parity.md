---
id: K2406
title: "diagonal族のfiber/phase構造 DIAG-ACH-PARITY: L_m = Z^4+Z(1/m)(1,1,1,1) は A3*=π(Z^4) 上にfiber分解され phase数は m mod 4 で 1/2/4（4|m→L_m=A3*⊕(2/m)Z·u 直交直和崩壊・m≡2(4)→Z³⊕(2/m)Z とその½平行移動のdouble-stack・奇数→4相1/(2m)刻み）・A3*≅BCC 同定（b-basis正規直交・window集合恒等式）・**K2405 Theorem B（4|m: ach={2,3,4,6,8}）の積構造による第2証明**（PRODUCT-ACH K2383 × ach(BCC)={2,3,4} K2386・f=(48,96,64,16)=切頭八面体×区間・胞48=BCC四面体24のprism・relevant 16=14+2 も積構造から導出）・系: rho²(A3*)=rho²(BCC)=5/16（直交積の被覆半径²の加法+K2405 Theorem B から証明）・系: L_2≅D4/√2≅D4*（明示等長・m=2例外のK2405「D4*型」signatureの同定）・ach(A3*)={2,3,4} の独立導出（census(L_4)+PRODUCT-ACHから一意・K2386との3方向一致）・K2405のrho2閉形式4本・Theorem A relevant個数16/24/30・分類signature を22共有点で独立再現"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [DIAG-ACH-PARITY, FIBER-PHASE-COLLAPSE, DIAG-PRODUCT-DECOMPOSITION, A3S-BCC-IDENTIFICATION, L2-D4ROOT]
relations:
  - {type: depends_on, target: K2383, note: "PRODUCT-ACH定理（ach(L1⊕L2)={r1r2: ri∈ach(Li)∪{1}}\\{1}・手証明済み）を4|m定理の最終段で使用"}
  - {type: depends_on, target: K2386, note: "ach(BCC)={2,3,4}（型E・per-lattice censusは無条件機械認証）をach(A3*)として使用。A3*≅BCCの同型は本itemのS-BCCで機械検証。K2386の5型分類前提(P1)はrank-3全体の主張にのみ必要で、BCC単格のcensusには不要"}
  - {type: depends_on, target: K2393, note: "census機械部品のL1-L4認証枠組（Voronoi成長・on-set窓・面列挙）をkitがverbatimコピーで使用"}
  - {type: proves, target: K2405, note: "K2405 Theorem B（4|m: ach={2,3,4,6,8}・f・rho2・胞型）の第2証明。K2405はrelevant set閉形式+厳密頂点列挙（幾何側）で証明、本itemはfiber/phase崩壊→直交直和→PRODUCT-ACH（構造側）で証明。f=(48,96,64,16)=切頭八面体(24,36,14)×区間の積・胞(8,16,14,6)×48=BCC四面体胞(4,4,0)×24のprism・relevant 16=BCCの14+±u の2・rho2=rho²(A3*)+1/m² が全て積構造から導出され、K2405のsignatureの『なぜ』を与える"}
  - {type: verifies, target: K2405, note: "22共有点（Z4d m∈{2..18,20,22,24,28,32}）でach・f_vector・rho2・relevant_count・胞型がK2405出版censusと完全一致。rho2閉形式4本（odd (5m⁴+6m²+5)/16m⁴・≡2(4) (5m⁴+8m²+16)/16m⁴・4|m 5/16+1/m²）を22点全てで分数厳密一致（第3独立計算・census系譜は同一だがdriver・基底が異なる）。Theorem A relevant個数 16/24/30 も全点一致。m=19,21,23のSKIPPEDはK2405のguard境界解析（onset R2dサイト・odd≤17）と整合"}
  - {type: verifies, target: K2386, note: "ach(A3*)={2,3,4}をK2386とは独立なルート（census(L_4)={2,3,4,6,8}+PRODUCT-ACH+解の一意性: A∪2A={2,3,4,6,8}なるA⊆{2..16}は{2,3,4}のみ・kit S-UNIQが32768部分集合の全列挙で機械検証）で確認。3方向整合: K2386直接・K2395/K2405 census(L_4)経由・本kit再census"}
  - {type: verifies, target: K2395, note: "出版CSVのdiagonal行（Z4-m2c-14={2,3,4,8}・Z4-m3c-26={2,3,4,5}・Z4-m4c-49={2,3,4,6,8}・Z4-m5c-62={2,3,4,5}）のach・f_vector・rho2・relevant_count・cell_typesが本kit censusで完全再現"}
  - {type: verifies, target: K2400, note: "K2400 diagonal族census（m∈{6,7,8,9,10,12,16}）のach・f_vector・rho2・relevant_count・胞型を本kit censusが完全再現（census機械部品はK2400 kitのverbatim・driverは新規）"}
  - {type: related, target: K2399, note: "K2399のpin \"Z4|2||1,1,1,1\": [2,3,4,8] はL_2≅D4/√2≅D4*（本item S-D4ROOT明示等長）で説明される。K2405が指摘したm=2の「D4*型」signatureの格子論的同定"}
artifacts:
  - {path: research/experiments/diag-ach-parity-1703z-20261215/scripts/diag_ach_parity.js, role: verifier, note: "純JS・依存なし・全積2^52ガード・決定論的LCG・sha256自己検査。census機械部品はK2400 kitからverbatim（由来はK2393）。新規ドライバ: S-CRAIG/S-ALIGN/S-TWIST/S-QUARTER/S-D4ROOT/S-BCC/S-UNIQ/S-PROD/S-RHO構造検証+census（D4+L_m・m∈{2..24}∪{28,32}）。3回byte-identical・checks=170212 failures=0"}
  - {path: research/experiments/diag-ach-parity-1703z-20261215/output/diag-parity-log.json, role: data, note: "run1正本（checks=170212・failures=0・JSON sha256 11541307・構造検証カウント・全格子census行・parity表・S-UNIQ解[[2,3,4]]・m=19,21,23は2^52ガードでSKIPPED開示）"}
  - {path: research/experiments/diag-ach-parity-1703z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 175c6709）"}
  - {path: research/experiments/diag-ach-parity-1703z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest"}
---

# diagonal族のfiber/phase構造と積分解 (DIAG-ACH-PARITY)

K2400次課題(b)「diagonal族m-parity 3分類の定理化」は並走レーンの
K2405 LAT4-DIAG-ALLM（26値census・Theorem A relevant閉形式・
Theorem B手証明）として17:02に決着済みだった。本itemは同課題に
対する**構造側の補完**として、K2405が用いなかったfiber/phase分解
による積構造を確立し、(1) Theorem Bの第2証明、(2) A3*≅BCC 同定
とrank-3 building block の切り出し、(3) rho²(BCC)=5/16、
(4) L_2≅D4/√2 の明示等長、(5) K2405出版値の22点独立再現、
を供給する。censusの拡張自体（新点）はK2405が上回るため本itemの
主張からは外し、再現検証としてのみ位置付ける。

対象: L_m = Z^4 + Z(1/m)Z(1,1,1,1)（d=(1,1,1,1), u=d/2, H=d⊥,
π=Hへの直交射影, A3* := π(Z^4)）。

## 補題1 (CRAIG型表示, S-CRAIG): mL_m = C'_{4,m}

mL_m = mZ^4 + Zd = {y ∈ Z^4 : y1≡y2≡y3≡y4 (mod m)}（Z^4内指数
m³・K2405のambient Λ_mと同一）。証明: x = a + (k/m)d に mを�ける
と y = ma + kd で y_i ≡ k ≡ y_j (mod m)。逆は y_i≡y_j から
t ≡ y_1 (mod m)、z = (y−td)/m、x = z + (t/m)d。∎

## 補題2 (fiber分解): L_m → A3*、fiber = o(λ)+(2/m)Z

各 x ∈ L_m は x = λ + τu（λ = π(x) ∈ A3*, τ = (Σx_i)/2）と
一意に分解され、λ上のfiberは o(λ) + (2/m)Z。ここで
o(λ) = s(a)/2 mod (2/m)、s(a) = Σa_i（liftの取り替え a → a+td は
s → s+4t だが 2t·(m/2) = tm ∈ Z なので well-defined）。
A3*の判定: λ ∈ A3* ⟺ Σλ_i = 0 かつ λ_i − λ_{i+1} ∈ Z
（A3の双対基底 ω_i = π(e_i) と同値・S-ALIGNが両方向を分数厳密で
機械検証）。

## 補題3 (phase崩壊, S-ALIGN/S-TWIST/S-QUARTER): phase数 = 1/2/4

τ = (s(a)m + 4k)/(2m) より phase(τ) := τ mod (2/m) = c/(2m)、
c = s(a)·m mod 4。よって:

- **4|m**: c ≡ 0。全phaseが0で **L_m = A3* ⊕ (2/m)Z·u（直交直和）**。
  （A3* ⊆ H, u ⊥ H, A3* ∩ Ru = {0}。covol整合 (1/2)(2/m) = 1/m。）
- **m ≡ 2 (4), m ≥ 6**: c ∈ {0, 2}。2相 {0, 1/m}。phase-0部分は
  {a: s(a)偶} = D4 より π(D4) ⊕ (2/m)Z·u。b-basis
  b1=π(e1+e2), b2=π(e1+e3), b3=π(e1+e4) は正規直交（S-BCC）で
  π(D4) = Z³_b（covol(D4)/|δ| = 2/2 = 1）。よって b-座標で
  **L_m = [Z³ ⊕ (2/m)Z] ∪ [(Z³+½(1,1,1)) ⊕ (1/m + (2/m)Z)]**
  （積格子のdouble-stack）。
- **m 奇数**: m は mod 4 で可逆なので c = s·m mod 4 は s mod 4 と
  全単対応し、4相 {0,1,2,3}/(2m)（刻み 1/(2m) = h/4）。

phase数 1/2/4 がK2405の3分類signature（4|m・≡2(4)・odd）と
正確に対応し、m-parity分類の構造的原因を与える。

## 補題4 (A3* ≅ BCC, S-BCC)

b-座標で π(e_1..e_4) = (½,½,½), (½,−½,−½), (−½,½,−½),
(−½,−½,½)（偶符号4点）。生成格子は
{y ∈ ½Z³ : 2y_1≡2y_2≡2y_3 (mod 2)} = Z³ ∪ (Z³ + ½(1,1,1)) =
**BCC**（kitはwindow集合恒等式で両方向を機械検証・covol 1/2 整合）。
よって **ach(A3*) = ach(BCC) = {2,3,4}**（K2386型E・per-lattice
censusは無条件）。

## 定理 (K2405 Theorem B の第2証明)

**4|m, m ≥ 4 ⟹ ach(L_m) = {2,3,4,6,8}、f = (48,96,64,16)、
relevant 16、Delaunay 48胞は四面体prism (8,16,14,6)、
rho2 = 5/16 + 1/m²。**

証明: 補題3より L_m = A3* ⊕ (2/m)Z·u。rank-1格子 (2/m)Z の
on-set は常に2点なので ach((2/m)Z) = {2}。K2383 PRODUCT-ACH より
ach(L_m) = {r·s : r ∈ ach(A3*)∪{1}, s ∈ {1,2}} \\ {1} = {2,3,4}·{1,2}
= **{2,3,4,6,8}**。直交直和のVoronoi胞は両因子のVoronoi胞の直積
なので、f-vector は切頭八面体 (24,36,14) × 区間の積
(24·2, 36·2+24, 14·2+36, 14) = **(48,96,64,16)**、Delaunay胞は
BCC四面体胞 (4,4,0)×24 の prism ×2 = **(8,16,14,6)×48**、
relevant set は BCCの14（7対）+ ±u の2 = **16**、被覆半径²は
加法 **rho²(L_m) = rho²(A3*) + rho²((2/m)Z) = rho²(A3*) + 1/m²**。∎

（ach部分はK2405 Theorem Bと独立な証明経路。rho2部分は
rho²(A3*) = 5/16（下記系2）と組み合わせるとK2405の閉形式と同じ値
を導く。censusが m ∈ {4,8,12,16,20,24,28,32} の8点で全signature
一致を機械確認。）

## 系1 (m=2例外の同定, S-D4ROOT)

β = {(1,0,1,0),(1,0,−1,0),(0,1,0,1),(1,1,0,0)} ⊂ D4（各成分和偶）
は Gram(β) = 2·Gram(e1,e2,e3,u)（明示行列一致・det 4 = det Gram(D4)
= covol(D4)²）を満たし、β は D4 の Z 基底。e_i ↦ β_i/√2 は
**L_2 → D4/√2 の等長変換**。D4/√2 ≅ D4*（双対・covol 1/2・
最小ベクトル24個は双方24-cell頂点）なので、K2405がsignature一致で
指摘した「D4* 型」は格子論的に L_2 ≅ D4* が正確な同定である。
ach(L_2) = ach(D4) = {2,3,4,8}・f = [24,96,96,24]・胞
(8,24,32,16)×24・rho2 = 1/2（census完全一致・rho²(D4)/2）。

## 系2 (rho²(BCC) = 5/16)

補題3・4と直交積の被覆半径²の加法より rho²(L_m) = rho²(BCC) +
1/m²（4|m）。K2405 Theorem B（手証明・彼らの経路は本分解に依存
しない）が rho²(L_m) = 5/16 + 1/m² を与えるため、両者から
**rho²(A3*) = rho²(BCC) = 5/16** が証明される。本kit censusも
m ∈ {4,8,12,16,20,24,28,32} の8点で 5/16 + 1/m² を分数厳密確認
（S-RHO・m→∞の極限としても5/16に収束）。rank-3 BCCの被覆半径²
の確定値としてK2386/K2393側へ還元可能な値である。

## 系3 (ach(A3*) の3方向一致, S-UNIQ)

m=4 で L_4 = A3* ⊕ ½Z。census(L_4) = {2,3,4,6,8}（K2395出版・
K2405再現・本kit再現）と PRODUCT-ACH より
ach(A3*) ∪ 2·ach(A3*) = {2,3,4,6,8}。{2..16} の部分集合でこの等式を
満たすものは {2,3,4} のみ（8∈A ⟹ 16∈2A 矛盾・6∈A ⟹ 12 矛盾・
2,3,4 ∈ A 必須・5,7 ∉ A）。kitが32768通りの全列挙で一意性を機械
検証（解 [[2,3,4]]）。K2386直接census・補題4の同型・本独立導出の
3方向が一致。

## K2405出版値の独立再現（22点）

本kitのcensus（driver・基底がK2405と異なる・機械部品は同一系譜
K2393→K2400のverbatim）は、Z4d m ∈ {2..18, 20, 22, 24, 28, 32}
の22点で:

- **ach・f_vector・relevant_count・胞型**: K2405分類signature
  （odd: [2,3,4,5]・f=[120,240,150,30]・rel 30・4-単体×120 /
  ≡2(4): [2,3,4,5,6]・f=[72,156,108,24]・rel 24 /
  4|m: [2,3,4,6,8]・f=[48,96,64,16]・rel 16 / m=2: D4*型）と
  全点一致。
- **rho2閉形式4本**: odd (5m⁴+6m²+5)/16m⁴・≡2(4)
  (5m⁴+8m²+16)/16m⁴・4|m 5/16+1/m² を22点全てで分数厳密一致
  （例: m=3 29/81・m=7 769/2401・m=13 8989/28561・m=6 53/162・
  m=10 397/1250・m=22 9181/29282・m=4 3/8・m=24 181/576・
  m=32 321/1024）。K2405の2独立計算に対する第3の計算経路。
- **Theorem A relevant個数 16/24/30**: 全点一致。
- m=19,21,23 は本kitでも2^52ガードでSKIPPED（奇数mの頂点分母
  m^8オーダー膨張）。K2405のguard境界解析（onset R2dサイトは
  基底非依存に odd ≤ 17）がこのskipの原因を特定しており、本kitの
  skipと整合する。

## スコープの区別（重要）

- 補題1-4と定理の積構造証明は**全称**（手証明 + K2383/K2386への
  依存のみ。K2386のBCC値はper-lattice censusとして無条件）。
  K2405 Theorem Bの第2証明として独立経路を与える。
- 系2の rho²(BCC)=5/16 は本item分解とK2405 Theorem B（独立証明）
  の組み合わせで証明済み。
- odd / m≡2(4) クラスのach値 {2,3,4,5} / {2,3,4,5,6} は**予想**
  （K2405が26点・本kitが13点でcensus観察・全称主張ではない）。
  各格子のach(L)はL1-L4認証によりその格子上で全称。
- 11×11空盤はUNKNOWN（不変）。rank-4 open {11,13,14,15} は本族・
  K2405族の全mで不変（13のwitnessなし・OPEN13 none）。
  verdicts不消費。check.py/build.py未実行（repo checkoutなし・
  fast-lane慣例・開示）。PC到達不可（scheduled task実行）。

## 次課題

- (a) **m≡2(4) クラスの定理化**: 補題3のdouble-stack表示
  L_m = [Z³ ⊕ (2/m)Z] ∪ [(Z³+½(1,1,1)) ⊕ (1/m+(2/m)Z)] に対する
  on-set解析（2つの積格子の干渉）。ach={2,3,4,5,6}・rel 24・
  胞 (6,13,13,6)×72・rho2 = 5/16+1/(2m²)+1/m⁴（K2405予想）の
  積構造からの導出。phase-0部分の積格子は ach = {2,3,4,6}·{1,2}
  を与え、5 の witness は stack 干渉から出る構造（censusの
  (6,13,13,6) 胞=三方両錐prism? の幾何と対応）。
- (b) **奇数mクラスの定理化**: 4相構造（刻み1/(2m)）での層別
  on-set解析。ach={2,3,4,5}・rel 30・胞4-単体×120。
- (c) **K2405次課題(b)への本構造の適用**: odd/≡2(4) の rho2
  頂点構造（彼らの予想公式の導出）にfiber/phase分解を用いる。
  4|mでのiso-vertexパターン（2x_i = c+(m/2)j_i）の積構造による
  説明: 頂点 = BCC Voronoi頂点（24個・norm² = 5/16）×u方向
  ±1/(2m) の組48個。
- (d) **D4d族への同型手法**: L'_m = D4 + Z(1/m)δ のfiber分解
  （K2405のD4d 2^k: ach={2,4,8,16}・rho2=3/4+1/m²）。D4+Z(1/m)δ
  は 4|m で同様の直交崩壊を持つか（D4∩Ru = Zδ が障害になる）。
