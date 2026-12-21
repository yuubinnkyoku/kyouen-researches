# c5-proof-0415z-20261219 — 定理 C5（k=5 failure 判定）の全称機械証明

共円ゲーム研究・高速レーン 0415z セッションの成果。K2651（高速レーン
0312z・定理 T5a + 予想 C5）が「次セッション第一優先」とした C5 の
全称機械証明（k4verify 方式の k=5 版・完全ウォーク）を実施し、
**予想 C5 を定理に昇格**させた。

記号・枠組みは K2649 / K2650 / K2651 に準拠:
B(m) = {(x,y) ∈ Z² : x²+y² = m², x ≡ 0 mod 4}、
span = max(x-range, y-range)、W = min 5点部分集合 span、
D = 回転座標 (x−y, x+y) での同値、gap = D−W ≥ 0 (R0・K2643)、
failure ⟺ gap = 0。m = p⁵u（p = A²+B² 型素数・u は 3 mod 4 素数の積）、
t = A/B > 1。モデルは T5a の 22 点・6 rung（|B| = 22・rung 0 は 2 点
(0,±H₀)・rung r は 4 点 (±x_r, ±H_r)・スケール uB¹⁰）。

---

## 定理 C5（全称機械証明・K2652・予想から昇格）

**主張（ℝ 版）.** すべての実数 t > 1 に対して、

  failure (D = W) ⟺ **t ∈ [a₁, b₁] ∪ [a₂, b₂]**

（両区間とも閉区間。境界点 4 つは tie・内部交代点 σ₁, σ₂ も tie だが
区間の内部点）。ただし

- a₁ = f_a1 の (1,30) 内の walk-zone 根（f_a1 = t⁹ 係数
  [−2,12,72,−16,−252,−56,168,−16,−18,12]・低次→高次）≈ 1.464136777666
- b₁ = f_b1 の根（[2,20,−40,−240,28,504,56,−240,−14,20]）≈ 1.518197553632
- a₂ = f_a2 の根（[2,−20,−30,240,28,−504,28,240,−30,−20,2]）≈ 2.690453407248
- b₂ = f_b2 の根（[0,−16,42,96,−224,0,196,−96,−48,16,2]）≈ 2.792852486766

交差多項式の (1,30) 内の実根は f_a1: 1 本・f_b1: 2 本・f_a2: 3 本・
f_b2: 1 本（K5ROOTS と一致・残り 3 本は非拘束）。t > 30（Cauchy 境界
まで）に根なし。有理根は 0（K5BOUNDS・再認証）。

**主張（ℚ 版）.** 有理数 t = A/B > 1（すべての実在ユニット）では
境界値がすべて無理数のため

  failure ⟺ t ∈ (a₁, b₁) ∪ (a₂, b₂)（開区間・厳密）

k=4（(1, β₄] ∪ [γ₄, δ₄]・K2650）との対照:

1. **領域個数は 2 のまま**（k=2 非有界 → k=3 1 区間 → k=4 2 区間の
   単調増加は k=4 で停止・k=5 も 2 区間）— 全称確定。
2. **区間 1 が t = 1 に接しない**（k=3 型への回帰・k=4 のみ
   c → 0 退化端が failure 端）— 全称確定。
3. **両区間とも閉区間**。k=4 では区間 1 の左端が t = 1（開・退化）
   だったが、k=5 では a₁ 自体が tie（閉）。

**failure 上の値と勝者構造（全称）.**

- (a₁, σ₁): W = D = 2x₃（x₃ > x₅ > 0）
- (σ₁, b₁): W = D = 2x₅（x₅ > x₃ > 0）
- (a₂, σ₂): W = D = 2x₅（x₅ > −x₄ > 0・x₄ < 0）
- (σ₂, b₂): W = D = −2x₄（−x₄ > x₅ > 0）

σ₁ = O8 = t⁸−28t⁶+70t⁴−28t²+1 の (1.4966…) 根
（x₅−x₃ = −4t·O8・多項式恒等式認証・O8 は k=4 の H₄ と同じ八次式=
因子継承）、σ₂ = 9t⁸−84t⁶+126t⁴−36t²+1 の根
（x₅+x₄ = −2t(9t⁸−84t⁶+126t⁴−36t²+1)・恒等式認証）。
勝者部分集合の列は {0, ±(x₃,−H₃), ±(x₅,+H₅)}（区間 1）・
{0, ±(x₄,−H₄), ±(x₅,−H₅)}（区間 2）で y 座標は同符号
（brute_winners で機械確認・K2651 の S1/S2 予測と一致）。

---

## 完全 W/D 地図（新規・52 ピース・境界 51・有理ブレークポイント 0）

W(t), D(t) の区分多項式地図を完全決定した（k=4 の 31 ピースに対し
52 ピース）。機械可読は outputs/k5walk-state.json（w/d 多項式・
Fraction 端点・zone）、名称つき一覧は outputs/k5table.json
（k5table.py 生成）。主な特徴:

- 境界 51 個はすべて無理数（有理原子根 0・rats=[]）。
- tie はちょうど 6 境界 {12, 13, 14, 30, 31, 32} = {a₁, σ₁, b₁, a₂, σ₂, b₂}
  （両側 claim の gcd(wA−dA, zpoly) 認証・非 failure ピースの gap 根は
  piece proper と隣接 zone の主張側半開区間で Sturm 排除）。
- **構造境界のセンサス**（因子継承の実証・新規）:
  b17 = √3・b27 = 1+√2・b40 = 2+√3 は k=3/k=4 地図と共通
  （K2646/K2650 の ρ₅/ρ₈/ρ₁₂・√3 と同じ値）。
  b24 = σ₄(k=4) = 7t⁶−35t⁴+21t²−1 の根（k=4 の交代点が
  k=5 の地図にも境界として出現）。
  b42 = 2+√7（t²−4t−3）は新顔の構造境界。
  b13 = σ₁・b43 = O8 の第 2 根（≈ 5.0273）— O8 は (1,∞) に 2 根を持ち
  両方が k=5 地図の境界になる。
- W 勝者は H 差分（H₅−H₃ 等）と x 差分（x₅+x₃ 等）が交代し、
  D 勝者（u/v 対差分）も 51 境界で交代する（表は k5table.json）。

## 方法（k4verify 方式の k=5 移植・変更点）

1. **単一符号つきモデル**: 22 点集合は各 rung の符号反転で不変なので、
   1 つの符号つき多項式モデル（z_j = (t−i)^{10−j}(t+i)^j）が
   すべての t > 1 をカバー（calibration 8/8 で整数 T5a と一致）。
2. **ウォーク（k5run.py）**: t = 1⁺ から主張を発見し、
   k5core2.verify_interval（全 26,334 個の 5 点部分集合を
   符号定数セル上で完全列挙・原子は 1,167 本の対差−主張多項式）で
   右方検証。最初の失敗点で zone 根を Sturm 認証し、次主張を発見・
   境界を認証して継続。ピースごとに checkpoint。
   完走: 52 ピース・51 zone・rats 0（走行 ~11 分・決定性確認済み）。
3. **認証（k5verify.py）**: V1 state・V2 拡張フルパス（各ピースの主張を
   前 zone 左端から次 zone 右端まで完全列挙・領域別期待値で sidedness
   分類）・V3 gap 根排除と境界 tie の gcd 認証・V4 tail（Cauchy 境界
   + cell_check）・V5 同定（f_a1..f_b2・σ 恒等式・K5ROOTS/K5BOUNDS
   zone JSON との交差検証・構造境界センサス）・V6 構造（failure
   ピース・w 恒等式・符号条件・勝者 rung・tie 集合・連続性）・
   V7 Farey 掃引（三重検査）・V8 報告。
4. c4verify からの追加: 境界の K5ROOTS 目録との照合
   （BINDING 4 根の zone 重なり確認・根数 1/2/3/1 の再認証）。

## 検証プロトコル（すべて 0 違反）

- **calibration 8/8**（k5core2.calibrate・outputs/k5calibrate-log.txt）:
  モデル 22 点（×uB¹⁰）= 整数 22 点（Z[i] 類生成・x ≡ 0 mod 4）・
  u=1 の 6 ケースで W/D brute（C(22,5) 全列挙）も完全一致。
  p=13 u=1（t=3/2 ∈ (a₁,b₁)）は W=D を再現（failure 実例）。
- **K5VERIFY OK**: 全 assertion PASS・OVERLAPS 監査空・
  rats 0・rat ties 0。
- **Farey 掃引 1074 厳密点**（B ≤ 24・B < A ≤ 7B・gcd=1）:
  27 failure・0 不一致（三重一致: 完全 brute vs ピース地図主張 vs
  K5BOUNDS zone 区間判定）。K2651 の K5FAREY（2272 点・27 failure）
  と failure 数一致。
- **決定性**: ウォーク state は fresh 実行 2 回で byte 一致
  （sha256 一致・ログは elapsed/budget 行を除き一致）。
  verify-report.json は fresh 実行 2 回で byte 一致
  （md5 16a8deacffacbd8cfa9d4d69bb2ca808）。
- **K5BOUNDS/K5ROOTS との交差検証**: walk zone は f_a1..f_b2 の
  BINDING 根 zone と重なり・f_b1/f_a2 の extra 根 3 本の所在は
  walk 地図で確定: 3.3728 は p40 = (3.2966, 3.7321) 内（非 failure）・
  10.3374 は p50 = (7.5958, ∞) 内（非 failure）・1.4827 は
  p13 = (a₁, σ₁) 内（failure 区間 1 の内部 = K5ROOTS の
  「C2R 非勝者・2max 型構造と整合」観察の全称確認）。

## エピステミック状態と開示

- **C5 は全称機械証明により定理**（K2652）。ただし T5a（22 点モデルの
  正しさ）は前提として引用（K2651 で手証明+3 重機械検証済み）。
  R0（gap ≥ 0）も K2643 から引用。
- **mod 8 の無条件化**: K2651 付録 2 の条件つき導出
  （k=5 failure ⟹ W ≡ 0 mod 8・m = p⁵u 族）は C5 の定理化により
  **無条件定理**となった（failure 構造 2max(x₃,x₅)/2max(x₅,−x₄) の
  各引数が閉形式で ≡ 0 mod 4 または ≡ 0 mod 8・詳細は K2651 付録 2）。
- 整数判定式（k=4 の (P>0∧Q<0)∨(Q>0∧R<0) 型）は未導出のまま
  （f_a1..f_b2 が t で因数分解されない・squarefree）。有理 t の判定は
  K5BOUNDS zone（Fraction 端点）との比較で厳密。
- 11×11 空盤 UNKNOWN 不変。verdicts 不消費。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- Lean 形式化未実施（機械証明は Python・整数/Fraction・決定的）。

## ファイル

- scripts/k5core2.py — 証明コア（符号つき 22 点モデル・26,334 部分集合・
  原子 1,167 本・セル検査・拡張パス・calibration）
- scripts/k5run.py — ウォークドライバー（52 ピース・51 境界・resume 可・
  予算停止つき）
- scripts/k5verify.py — 認証パス（V1-V8・checkpoint・resume 可）
- scripts/k5table.py — 名称つきピース表生成（proof.md の表の源）
- scripts/k5prelim_core.py — K2651 キットの k5core.py（無変更転載・
  calibration の整数側で使用）
- scripts/poly.py — 分数係数多項式機器（Sturm・無変更）
- outputs/k5walk-state.json — 52 ピース・51 zone の機械可読主張
- outputs/k5walk-log.txt — ウォークログ
- outputs/k5verify-report.json / .txt — 検証報告
- outputs/k5verify-ck.json — 認証チェックポイント（全記録）
- outputs/k5table.json — 名称つき 52 ピース表
- outputs/k5calibrate-log.txt — calibration 8/8
- outputs/k5bounds-zones.json / k5roots-zones.json — K2651 キットから
  の無変更転載（V5/V7 の交差検証で使用）

## 再現手順

```sh
python3 scripts/k5core2.py            # calibration 8/8
python3 scripts/k5run.py              # walk (~11 min, checkpointed)
python3 scripts/k5verify.py           # K5VERIFY OK (~3 min)
python3 scripts/k5table.py            # named table
```

（scripts 同士の import のためカレントディレクトリで実行、または
sys.path に scripts を追加。zone JSON は outputs/ からカレントへ
コピーするかパスを合わせる。）

## 次の課題

1. (★)(P3) の k=4/k=5 全称化（K2647/K2648 の k=3 枠組み・52 ピース
   地図確定で道が開いた）。
2. C5 整数判定式の導出（f_a1..f_b2 の大域根構造は K5ROOTS で確定済み・
   因数分解形の有無）。
3. **領域個数の一般則**: k ≥ 5 で 2 区間のままか（k=6・m = p⁶u・
   系 Tka で |B| = 26・rung 7 本）。k=4 →k=5 で「t=1 端の failure が
   消えた」理由の一般化（c → 0 退化端の解析）。
4. PQ 族（m = pq）の 2 変数パラメータ化。

---

## 付録 3（0415z 同セッション追補）: C5 整数符号判定式 — K5INTCRIT OK

**定理（C5 整数判定式・K2652 の系）**: 有理 t = A/B（A > B ≥ 1・
gcd(A,B) = 1）に対し、k=5 クラスが failure (D = W) ⟺ 次の
4 つの整数形式の符号ベクトル

  (sgn F_a1, sgn F_b1, sgn F_a2, sgn F_b2)

が次の 3 値のいずれかに一致する:

  Vfail1 = (+,+,−,−)   … (a₁, e₁) 上
  Vfail2 = (+,+,+,−)   … (e₁, b₁) 上
  Vfail3 = (+,−,−,−)   … (a₂, b₂) 上

ここで F_nm(A,B) = Σᵢ cᵢ Aⁱ B^(deg−i) は交差多項式
f_a1..f_b2（低次→高次係数は K2651/K2652 の表・deg 9/9/10/10）の
斉次化整数形式、e₁ ≈ 1.4827 は f_a2 の非拘束 extra 根（failure
区間 1 の内部）。

**証明**: f_a1..f_b2 の (1, ∞) の実根は計 7 本（K5ROOTS: (1,30) の
根数 1/2/3/1・t > 30 に根なし・有理根 0・本キットで Sturm 再認証）。
7 根は (1, ∞) を 8 区間に分割し、各多項式の符号は各根（単純根・
squarefree・6 ペアの pgcd = 1 で根共有なし）でのみ反転するので、
符号ベクトルは各区間上定数。**8 個の符号ベクトルが pairwise distinct**
であることを厳密分数演算で認証（各区間のサンプル点 = zone 端点の
中点・最終区間は t = 31）。よって符号ベクトルの一致は区間の一致を
特徴づけ、failure 区間 (a₁,b₁) ∪ (a₂,b₂)（定理 C5）上の 3 ベクトル
（e₁ の両側で f_a2 符号のみ反転）が判定式になる。有理 t では
sgn f(A/B) = sgn F(A,B)（B^deg > 0）で整数評価になる。∎

**検証（k5intcrit.py・全演算 Fraction・決定的）**:

- 斉次化恒等式: sgn F(A,B) = sgn f(A/B) を全サンプル点 + 8 組の
  明示 (A,B) で厳密検証。
- **掃引**: B ≤ 2000（7,299,528 点・190,336 failure）で判定式 vs
  zone 区間判定（k5verify V7 で三重検証済みの ground truth）が
  **0 不一致**。B ≤ 24 部分掃引は 1074 点・27 failure で V7 を再現。
- **直接 brute 交差検査**: B ≤ 10 全 186 点で判定式 vs 22 点モデル
  brute（k5core2）が 0 不一致・B ≤ 24 の判定式陽性 27 点すべてが
  brute で W = D を再現（zone を経由しない独立経路）。
- 境界近傍: 各 zone の外側 ±10⁻⁶ の有理点が正しい側で非 failure・
  区間中点が failure（厳密）。t = 10001/10000・31・100・1000 は
  非 failure。
- 決定性: fresh 2 回実行でログ・criterion JSON とも byte 一致。
- **最小部分集合**: 4 多項式すべてが必要（どの 1 つを除いても
  failure ベクトルが非 failure 区間と衝突）。k=4 の (P>0 ∧ Q<0) ∨
  (Q>0 ∧ R<0)（3 形式・因数分解形）に対し、k=5 は 4 形式・
  因数分解なし（f_a1..f_b2 は t で因数分解不可・squarefree）で
  これが最簡の符号判定形。

**出力**: outputs/k5intcrit-criterion.json（斉次化形式の係数表・
3 failure ベクトル・8 区間全ベクトル・根 zone・掃引統計）・
outputs/k5intcrit-log.txt。

**開示（付録 3 分）**: 判定式の正しさは定理 C5（本キット本体の
機械証明）と K5ROOTS の根目録に依存する系。掃引は有限（B ≤ 2000）
だが判定式の全称性は上の証明（8 ベクトルの pairwise distinctness）
による。11×11 空盤 UNKNOWN 不変・verdicts 不消費。

---

## 付録 4（0415z 同セッション追補 2）: O8 の因数分解・σ₁ と b43 の閉形式・構造センサスの gcd 認証 — K5FACTOR OK

**O8 の既約分解（新規）**: O8 = t⁸−28t⁶+70t⁴−28t²+1（k=4 の H₄・
k=5 の交代八次式）は ℚ 上可約で

  O8 = q₊·q₋・q₊ = t⁴+4t³−6t²−4t+1・q₋ = t⁴−4t³−6t²+4t+1（q₋(t) = q₊(−t)）

w = t − 1/t とおくと q±/t² = w² ± 4w − 4（多項式恒等式認証）。
q± は ℤ 上既約（モニック・定数 ±1 の二次分解不存在）で (1, ∞) に
ちょうど 1 根を持つ（Sturm）。

**閉形式（新規・厳密）**: q₊ の (1, ∞) 根と q₋ の (1, ∞) 根は

  σ₁ = (√2−1) + √(4−2√2) ≈ 1.496605762665489
  τ   = (1+√2) + √(4+2√2) ≈ 5.027339492125848

（二次拡大の合成 Q(√2, √(4∓2√2)) の基底 1, a, b, ab・a²=2・
b²=4∓2a 上で q±(σ₁/τ) = 0 を厳密検証・逆に q∓(·) ≠ 0・Sturm 細化
根との float 一致 < 1e-12）。**σ₁ の最小多項式は八次式 O8 ではなく
四次式 q₊**（K2651/K2652 の「σ₁ = O8 の根」は正しいが次数が
粗かった。b43 = τ の最小多項式は q₋）。

**継承機構の実証**: k=5 境界 43 の交差多項式は z43 = q₋·(4t⁵−8t⁴−
8t²−4t) と**ちょうど**割り切れる（剰余 0・余因子の (1, ∞) 根は
1 本で非拘束）。k=5 境界 13 の交差多項式は O8 を（したがって q₊ を）
因数に持つ。k=4 側では**境界 7 の交差多項式は −2·O8 そのもの**で
あり、境界 27 は q₋ 根を gcd 共有する。

**双子境界（新規・認証済み）**: O8 の (1, ∞) の 2 根 {σ₁, τ} は
**k=4 と k=5 の両方の W/D 地図の境界**である:

| 根 | 値 | k=4 地図 | k=5 地図 |
|---|---|---|---|
| σ₁ (q₊) | 1.496605762665… | 境界 7（zpoly = −2·O8・W 側交差） | 境界 13（failure 値の内部交代点・z13 ∝ O8） |
| τ (q₋) | 5.027339492126… | 境界 27（z27 = q₋×三次） | 境界 43（z43 = q₋×五次） |

k=4 では σ₁ は通常の W 側境界・k=5 では failure 値の交代点という
役割の違いを除き、両地図は同じ 2 つの O8 根を境界として共有する
（zone が byte 一致: k=4 b7/b27 と k=5 b13/b43 の zone は同値）。

**センサスの gcd 認証（k5verify V5 の観察を昇格）**: 51 境界 ×
8 構造多項式（√3・1+√2・2+√3・2+√7・σ₄(k=4)・q₊・q₋・O8）の
全ペアについて (a) gcd(zpoly_j, struct) が zone 内に根を持つ
（CERTIFIED hit）か (b) struct が zone 内に根を持たない（非 hit）
ことを認証。結果: CERTIFIED センサス = {13: q₊+O8, 17: √3,
24: σ₄(k=4), 27: 1+√2, 40: 2+√3, 42: 2+√7, 43: q₋+O8} で
観察センサスと一致し、**その他の全ペアは zone 接近も無し**
（完全性）。k=4 地図（31 境界）でも q₊/q₋/O8 の根は境界 7・27
のみに現れる（残り 29 境界は zone 接近も無し）。

**出力**: outputs/k5factor-report.json・outputs/k5factor-log.txt・
scripts/k5factor.py（入力 c4walk-state.json は c4 キットからの
無変更転載・sha256 5e64eb7b… は c4 キット MANIFEST と一致）。

**開示（付録 4 分）**: すべて整数/Fraction 演算・決定的（ログ・
report とも fresh 2 回 byte 一致）。k=4 側の檢査は c4 キットの
walk-state（GitHub 出版済み）に依存。11×11 空盤 UNKNOWN 不変・
verdicts 不消費。
