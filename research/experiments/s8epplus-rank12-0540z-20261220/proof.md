# 定理 R12-UNIV: s=8, ep>0 の全有理 spot で q0 rank = 12 exactly [PROVED]

- session: 2026-12-20 ~05:40Z fast lane s11 (claim 2026-12-20-0540z-s8-epplus-rank-claim, K2694)
- 前例: K2692 (R89-UNIV, s=6 ep−), 0225z (K2691, s=6 ep+), K2693 (R16-18-UNIV, s=8 ep−, 0500z)
- 検証器: r12cert.js (enum / sweep / polyid / certify), xcheck8.js (独立 float), tstar8p.js (t* 多項式)
- 依存: K2685 (QG 整数形 boxq0 = 2Im(z^{s+2})), K2686 (F4 形), K2687 (X 形), K2689 (named 値),
  K2690 (FOURTH-univ 下界), K2691/K2692 (s=6 両側の前例), K2693 (s=8 ep− 相補側)

## §0 主張

s=8 かつ ep>0 (Re(z⁸) < 0, φ ∈ (π/16, π/15]) の全有理 spot (A,B) (gcd=1) に対し:

1. **rank(box_q0) = 12 exactly** (全窓一様、相位遷移なし)。
2. box_q0 未満の達成 box 値は exactly 11 値 (spot 不変):
   D = g6−g10, minV = f10−g10, F4 = f8−f4, far = g6−f4, near = f10−f4,
   mv2 = g4−f4, apex2 = f4+g4, cross = g8−f2, crossF = f8−f2, cf2 = f6+1, X = g2+g10
   (f_a = sin(aφ)−cos(aφ), g_a = sin(aφ)+cos(aφ), a ∈ {2,4,6,8,10}; M = N⁵ 正規化)。
3. 値鎖: D < minV < F4 < far < near < mv2 < min(apex2,cross) < max(apex2,cross)
   < crossF < cf2 < X < boxq0。**apex2×cross のみが窓内交差** (残り 65 pair は全窓不変)。
   交差は rank に影響しない (11 値すべて全窓で boxq0 未満)。
4. h := cross−apex2 は窓上厳密単調減少 (h' < 0)、h(π/16) > 0、h(π/15) < 0
   ⟹ 交差 φ* は窓内にちょうど 1 つ。t* = cot φ* ∈ (24/5, 29/6) は無理数
   (P_h(t) = 2t(t−1)q8(t), q8 有理根なし) ⟹ 有理 spot で cross = apex2 は不成立。
5. 達成 box 値の総数 (boxq0 上下を含む distinct) は全 φ で 45 不変 [COMPUTED]。
6. D は達成値の大域最小 (A0: box ≥ D 全集合)。

## §1 盤面

model_points(5, A, B) の 22 点 (apex± 2 + rung r=1..5 × 4 型 abcd)。5 点集合は
C(22,5) = 26,334。box(S) = max(u 幅, v 幅)、u = x−y, v = x+y 座標系。
pair-cv 表現: box = max over pairs (u_i−u_j, v_i−v_j 方向差) — 40 pair (20 u + 20 v)、
集合内一意化で平均 ~24 cv。全 26,334 集合の cv-シグネチャは 6,526 型
(K2693 の ep− 盤面と同一 — 盤面が同じため当然一致、相互検証になっている)。

## §2 原子と境界閉形式

原子 11: f2,g2,f4,g4,f6,g6,f8,g8,f10,g10,const1。境界 12 named 値 (係数ベクトルは
r12cert.js BOUNDS_C、整数形は forms8):

| 名 | 式 | trig 閉形式 | 整数形 (M = N⁵ 倍) |
|---|---|---|---|
| D | g6−g10 | 2 sin2φ·f8 | N²·RP6 − RP10 |
| minV | f10−g10 | −2 cos10φ | IMRE10 − RP10 |
| F4 | f8−f4 | 2 sin2φ·g6 | N·IMRE8 − N³·IMRE4 = 4AB·N·RP6 |
| far | g6−f4 | 2 cos5φ·g1 | N²·RP6 − N³·IMRE4 |
| near | f10−f4 | 2 sin3φ·g7 | IMRE10 − N³·IMRE4 |
| mv2 | g4−f4 | 2 cos4φ | N³·(RP4 − IMRE4) = 2N³·Re(z⁴) |
| apex2 | f4+g4 | 2 sin4φ | N³·(IMRE4 + RP4) = 2N³·Im(z⁴) |
| cross | g8−f2 | 2 sin3φ·f5 | N·RP8 − N⁴·IMRE2 |
| crossF | f8−f2 | 2 sin3φ·g5 | N·IMRE8 − N⁴·IMRE2 |
| cf2 | f6+1 | — | N²·IMRE6 + N⁵ |
| X | g2+g10 | 2 cos4φ·g6 | N⁴·RP2 + RP10 = 2Re(z⁴)·RP6 |
| boxq0 | f10+g10 | 2 sin10φ | IMRE10 + RP10 = 2Im(z¹⁰) |

IMRE_k = Im(z^k)−Re(z^k), RP_k = Re(z^k)+Im(z^k), N = A²+B², z = A+Bi。
D-collapse = 2Im(z²)·IMRE8 (SHARP-core analog)、X-collapse = 2Re(z⁴)·RP6 (K2687 形)、
F4 = 4AB·N·RP6 (K2686 ep+ 形)、boxq0 = 2Im(z¹⁰) (K2685 QG s=8) — すべて polyid で認証。

**構造恒等式** (polyid 'minVminusD-eq-nearminusfar' + 'EMIRROR'):
minV − D = near − far = −2Re(z⁸)·(A²−B²−2AB)。
左辺の φ 依存性が Re(z⁸) (ep の符号そのもの) に比例するため、ep+ 窓では
この差は全窓で負 = minV < D が導関数レベルで保証される (EMIRROR と整合)。

## §3 窓と左端退化

s=8 ⟺ φ ∈ (π/17, π/15] (round(π/2φ) = 8)、ep+ ⟺ Re(z⁸) < 0 ⟺ 8φ > π/2 ⟺ φ > π/16。
窓: **(π/16, π/15]**、幅 π/240 ≈ 0.013090。左端 φ0 = π/16 は 8φ0 = π/2 の退化点:

- f8 = g8 = 1, f4 = 0, g4 = √2, f10 = g6, g10 = f6, f6 = −f2, g6 = g2
- 縮退群: {D, minV} = β (= 2sin(π/8) = √(2−√2)), {far, near} = g6,
  {mv2, apex2} = √2, {cross, crossF, cf2} = 1−f2(φ0), {X, boxq0} = g2+f6

φ0 の原子値は 4 次体 **Q(√2, β)** (β = √(2−√2)) に落ちる。r12cert.js は基底
{1, √2, β, β√2} の厳密演算 (掛け算表 MT、厳密ゼロ = 係数ゼロ、符号 = 適応精度
区間評価 256→2048 bit、isqrt 実装) を実装する。6 個の縮退 pair の区別不等式は
C0 = 0, C1 > 0 のテイラー展開で処理 (C1 は float margin slope と一致確認):
minV−D: C1 = 8β√2 ≈ 8.659 / near−far: 同一式 / apex2−mv2: C1 = 8√2 ≈ 11.31 /
crossF−cross: C1 = 16 / cf2−crossF: C1 = 8(g2−1) ≈ 2.45 / boxq0−X: C1 = 4β√2 ≈ 4.33。

## §4 交差 apex2×cross

h := cross − apex2 = (g8−f2) − (f4+g4)。h' = −8f8 − 2g2 + 4f4 − 4g4 < 0 全窓
(認証: exprNegOn 全窓)。h(φ0) = 1−f2(φ0) − √2 = 0.1272... > 0 (Q(√2,β) 符号)、
h(π/15) < 0 (認証) ⟹ 交差 φ* は窓内にちょうど 1 つ。

- 挟み込み: spot (24,5) (t = 4.8) で h < 0、spot (29,6) (t = 29/6 ≈ 4.8333) で h > 0
  (BigInt ゲーム整数差) ⟹ t* = cot φ* ∈ (24/5, 29/6)。float 二分参考値 t* ≈ 4.831888995。
- **T*-IRR [PROVED]** (tstar8p.js): P_h(t) := (1+t²)^5·h = 2t(t−1)·q8(t)、
  q8(t) = t⁸ − 12t⁶ − 48t⁵ − 26t⁴ − 32t³ − 12t² + 16t + 1。
  P_h(A/B)·B^10 === ゲーム整数差 cross_int − apex2_int を 15 spot で exact 一致。
  q8 は原始 (lead = 1) ⟹ 有理根は ±1 のみ、q8(1) = −112 ≠ 0, q8(−1) = 16 ≠ 0
  ⟹ 有理根なし。t* ∈ (24/5, 29/6) で t* ∉ {0,1} ⟹ q8(t*) = 0 ⟹ **t* 無理数**。
- **NO-TIE [PROVED]**: 有理 spot で cross = apex2 ⟺ P_h(A/B)·B^10 = 0
  ⟺ A/B ∈ {0, 1} (P_h の有理根は t ∈ {0, 1} — t=0 は c0 = 0、t=1 は係数和 0、
  残り q8 根なし)。窓 t ∈ [cot(π/15), cot(π/16)] ⊂ (4.70, 5.03) は 0, 1 を含まない
  ⟹ 有理 spot では常に cross ≠ apex2、11 値は常に distinct。
- t = 1 (φ = π/4) は 8φ = 2π で原子が再縮退する自明な交差 (窓外)、t = 0 (φ = π/2) も窓外。

## §5 gap カスケード (13 条件)

各条件は node 単位の選言: (∃ pair ≥ R) ∨ (∀ pair ≤ L)。交差ペア apex2×cross は
順序が窓内で反転するため、r89cert 型の 2 項条件では書けない。**順序非依存 3 項選言**
S1..S4 を導入 (0500z K2693 の LEOR 分岐の代替で、本窓では 1 交差のみなので
部分窓分割なしで全窓一括認証が可能):

| 条件 | 選言 |
|---|---|
| A0 | box ≥ D |
| A1 | box ≤ D ∨ box ≥ minV |
| A2 | box ≤ minV ∨ box ≥ F4 |
| A3 | box ≤ F4 ∨ box ≥ far |
| A4 | box ≤ far ∨ box ≥ near |
| A5 | box ≤ near ∨ box ≥ mv2 |
| S1 | box ≤ mv2 ∨ box ≥ apex2 ∨ box ≥ cross |
| S2 | box ≤ apex2 ∨ box ≥ cross ∨ box ≥ crossF |
| S3 | box ≤ cross ∨ box ≥ apex2 ∨ box ≥ crossF |
| S4 | box ≤ apex2 ∨ box ≤ cross ∨ box ≥ crossF |
| A9 | box ≤ crossF ∨ box ≥ cf2 |
| A10 | box ≤ cf2 ∨ box ≥ X |
| A11 | box ≤ X ∨ box ≥ boxq0 |

**カスケード導出** (box < boxq0 ∧ box ∉ V を仮定して矛盾):
A11 → box < X (box = X は V 内で矛盾)、A10 → box < cf2、A9 → box < crossF、
S4 → box ≤ max(apex2,cross) =: M2。S2/S3 で場合分け:
apex2 < cross 側では S2 の box ≥ cross 枝が box = cross (V 内) を強制して矛盾、
cross < apex2 側では S3 の box ≥ apex2 枝が同様に矛盾 ⟹ いずれの側でも
box ≤ min(apex2,cross) =: m2、V 外より box < m2。S1 → box < mv2、
A5 → box < near、A4 → box < far、A3 → box < F4、A2 → box < minV、
A1 → box ≤ D、A0 (box ≥ D) → box = D ∈ V で矛盾。∎

すなわち box < boxq0 なら box ∈ {11 値} ∪ {boxq0 達成分} — 11 値以外の boxq0 未満値は存在しない。

## §6 達成族 (FAM) と区別不等式

達成族 144 集合 (12 spot で不変性確認 + enum 150 spot で全検証、r12cert.js FAM):
D:4, minV:8, F4:4, far:16, near:40, mv2:40, apex2:2, cross:4, crossF:16, cf2:4, X:4, boxq0:2。
各族集合は恒等 pair (pair 値 = 境界値そのもの) を含み (achIdentityAllPresent)、
ACH 認証 (∀pair ≤ 境界) で達成を全窓保証。

区別不等式 12 本 (§0 値鎖): minV>D, F4>minV, far>F4, near>far, mv2>near,
apex2>mv2, cross>mv2, crossF>apex2, crossF>cross, cf2>crossF, X>cf2, boxq0>X。
左端縮退の 6 本 (§3) は strip C1>0、残り 6 本は C0>0。すべて全窓で認証
(strip + interior、distIneqs ok 12/12)。

## §7 2 段階認証

**strip** (φ0 = π/16 の右近傍): 差 T = pairval − bound の φ0 での Q(√2,β) 正確
テイラー C_m = exprQ4(c, m) (m = 0..4、導関数表は f_a → a·g_a, g_a → −a·f_a 再帰)。
GE (T > 0) は C0>0 / C0=0∧C1>0 / C0=C1=0∧C2>0 / C0=C1=C2=0∧C3>0 の 4 ケース
(LE は符号反転; 本窓で使用したのは C0≠0 と C0=0∧C1≠0 の 2 ケース)。
ε0 = C0lo/(2|C1|hi + B) 等、B_m = 1.42·Σ|c_k|·a_k^m (|f_a|,|g_a| ≤ √2 < 1.42)。
全 84,838 gap タスク + 144 ACH タスクで ε0 > 0 (noStrip 0)。
epsbar = min coverage ≈ 2.769e-4。

**interior** [φ0+epsbar, π/15]: 2^256 scaled BigInt 区間演算 (sdivLo/sdivHi 丸め方向別)、
Maclaurin 13 項 + 剰余、π = 4(atan(1/2)+atan(1/3)) 140/100 項厳密区間、
共有適応分割木 (nodeAtoms キャッシュ 113 node、nodeCert キャッシュ 14,642)、
depth ≤ 40、NODE_BUDGET 300,000/タスク。実測 maxDepth 12、総ノード 98,194、fail 0。
決定性: 2 回実行で出力 byte 一致 (md5 72051cda1a2cae1617e7e89399df5b0a)。

シグネチャ dedupe: 同一 pair-cv 集合の set は box 挙動が同一 ⟹ 6,526 型 × 13 条件
= 84,838 タスクに圧縮 (26,334 集合 × 13 = 342,342 相当)。

## §8 rank の導出

boxq0 は FAM (2 集合) で達成。boxq0 未満の達成値は §5 カスケードで 11 値のみ、
11 値すべてが §6 区別不等式で全窓 boxq0 未満 (値鎖の末端 boxq0 > X > ... > D)。
apex2×cross 交差は両値とも boxq0 未満なので rank に影響しない。
⟹ rank(boxq0) = 11 + 1 = **12 exactly、全窓一様** (ep− 側の 3 相位と対照的)。

## §9 機械検証表

| 検証 | 結果 |
|---|---|
| polyid (49 恒等式) | allOK (点座標 40 + 値 collapse 9: D/minV/F4/mv2/apex2/X/boxq0/EMIRROR/minV−D=near−far) |
| enum (B≤40, A≤400, 150 spot) | spots 150, valsOK 150 (below = 11 値の BigInt 整数形と全一致), achOK 150 (FAM 12 族完全一致), rank12 150, orderOK 150 (値鎖), dMinOK 150, total45 150, fail 0 |
| sweep (B≤60, A≤1200, 350 spot) | FAM pin 350/350 (族 box5 === 整数形 BigInt), 値鎖 350/350, crossAbove 208 / crossBelow 142 (交差の内部性) |
| certify (13 条件 × 6,526 型 + ACH 144 + 区別 12 + h 認証) | allOK: gapTaskOK 84,838/84,838, achTaskOK 144/144, achIdentityAllPresent, distIneqs 12/12, hMonoNeg, hLeftPos, hRightNeg, hLeftSign>0, noStrip 0, 決定性 2 回 byte 一致 |
| xcheck8 (独立 float) | grid 2^17 点 + 150 spot、13 条件 + 12 区別 + h' < 0 + 主張 (box < boxq0 ⟹ box ∈ 11 値 ± 1e-9) 全数 viol = 0 |
| tstar8p (t* 多項式) | allOK: P_h 因数分解 exact、15 spot ゲーム整数一致、q8 有理根なし、括り込み (24/5, 29/6)、T*-IRR + NO-TIE |

## §10 s=6 / s=8 ep− との差分 (構造的知見)

1. **交差 1 本なら部分窓分割は不要**: K2693 (ep−, 交差 7 本) は 6 pin + 6 領域分割
   と LEOR 分岐が必要だった。ep+ 側は交差が apex2×cross の 1 本のみで、
   順序非依存 3 項選言 S1..S4 だけで全窓一括認証できる (部品数: 58 条件 → 13 条件)。
   s ≥ 10 の両側全称化では、交差本数を explore で数えてから設計するのが正道。
2. **縮退群の C1 テイラーは Q(√2,β) 4 次体で完結**: ep− 側 (左端 π/17) は
   Q(α) (α = 2cos(π/8))、ep+ 側 (左端 π/16) は Q(√2,β) (β = √(2−√2))。
   いずれも 8φ0 が π/2 の倍数に落ちることで原子値が 4 次体に入る。
   s=10 (φ0 = π/20, 10φ0 = π/2) も同様に 4 次体 Q(√(2±√2)) 系で処理可能な見込み。
3. **minV−D = near−far 恒等式**: 両差が同一式 (−2Re(z⁸)(A²−B²−2AB)) になるのは
   f10 = g6, g10 = f6 の φ0 縮退の反映。ep 符号そのもの (Re(z⁸)) が差に比例する
   ため、ep+ 窓での値鎖 D < minV が「ep の定義から」従う構造。
4. **rank の相位は below-set の条件付き値の有無で決まる**: ep− は candA/crossF の
   2 条件付き値で 3 相位、ep+ は条件付き値ゼロで 1 相位。below-set の
   spot 不変性 (150 spot 全一致) は rank 一様性の直接的証拠。
5. **t* 多項式の因数分解 2t(t−1)q8**: t = 0, 1 (φ = π/2, π/4) は 8φ ≡ 0 (mod π/2)
   の自明交差で常に分離する。窓内交差の無理性は q8 (deg 8, lead 1) の
   有理根定理で 1 行。交差 1 本の窓ではこれが rank 記述の全てになる。

## §11 慣例開示

- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py / build.py は repo checkout なしのため未実施 (毎回の慣例開示)。
- 計算はすべて本セッションの sandbox (node v22.23.23.5) で実行。
- [PROVED] = 機械認証つき全称、[COMPUTED] = 有限実験、float 値は参考値。
