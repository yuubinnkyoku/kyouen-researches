---
id: K2680
title: "定理 SHARP-core: family spot (s = round(π/(2φ)) 偶数 ≥ 18 ⟺ φ ≤ π/35, k = s/2+1) で大域 D = D(T) = M·Δ (Δ = 2 sin2φ(cos e+sin e), e = |sφ−π/2| ≤ φ/2) であり、box = D(T) を達成する 5 点集合は T± とその σ, ν 像の 4 個のみ (T± = {pair@p1, pair@p2, single@p3})。系 SHARP: inf minV/D = 1 (K2679 予想を閉じる)。証明は u/v 値多重集合の点分類 (Pa/Pb/Pc/Pd + q0)・f̃/g̃ テント関数の差恒等式 Q(x,y) = 2sin((x+y)/2)·g̃(|x−y|/2)・4 つの機械支援三角不等式 (T2: 2sin(2.5φ)g̃(min) > Δ、Tj2: f̃-spread > Δ、T5a: sin2φ+sin8φ > Δ、Δ<1) の場合分け C0/C1/C2/C5a/C5b で全競合を排除"
kind: theorem
status: proved
topics:
- k-ladder
- v-excl
- sharpness
- psi-spectrum
- beta-coordinate
- d-side-window
- equality-classification
relations:
- type: extends
  target: K2679
  note: K2679 が残した未解決「レジーム内 (family spot k = s/2+1) で D ≥ D(T) の証明」を解決し、予想 SHARP (inf minV/D = 1) を定理に格上げ。K2679 補題 FAM・法則 LAW (minV = 2M sin(2φ+e)、D(T) = 2M sin2φ(cos e+sin e)) を前提に、D 側の全称下界 D ≥ D(T) と等号集合の完全分類 (4 個のみ) を初めて証明。nearmiss 観察 (box ≤ 1.02Δ が 12 個 = 4 等号 + 8 minV 鏡像) も再現・厳密化
- type: related
  target: K2678
  note: K2678 補題 TOP3 (minV = 2h_{p3}、TOP3 構成 T が D(T) = max(g₃−f₂, g₂−f₃) を達成) と ψ スペクトル閉形式 (SPEC) を前提。V-EXCL (minV > D) と合わせて minV > D = D(T) の全順序が family spot で確定
- type: related
  target: K2649
  note: φ/π 無理性 (Conway–Jones) は等号強制ケース (3,2)/(2,3) で Q(σ₂,σ₃) = Δ となる β = π/4 境界の排除に使用 (f̃/g̃/β の distinct 性補題)
- type: related
  target: K2681
  note: 本項目の前提「s 偶数 >= 18 (φ <= π/35)」は K2681 (2040z) で「s 偶数 >= 6 (φ <= π/11)」に緩和された。定理・系の内容は不変で有効域が拡大 (差し替えは機械不等式 4 本と C0/C1/C2/C5a/C5b のみ)
- type: related
  target: K2682
  note: 本項目 §7 観察 3 の F4 族・第 2 値観察は K2682 (2130z) で厳密化された (581 spot 全数検証で second = min{minV, F4box}、F4 族 box の両 eps 分岐閉形式 [PROVED]、ep > 0 の閾値則 e/φ > τ_s [COMPUTED])。F4 族記述 {Pa@(s/2−2), Pa@p1, Pa@p2, Pa@p3, Pb@p1} は (u,v) 値表記として正しいことが確定 (idxOf 表記の達成 4 集合と σν 像で同族)

artifacts:
- path: research/experiments/sharp-core-1930z-20261219/proof.md
  role: proof
  note: 定理 SHARP-core・系 SHARP の手証明全文 (§0 結果一覧、§2 点分類 Pa/Pb/Pc/Pd、§3 無理性補題、§4 スペクトラム順序+L1、§5 差恒等式 [F][G][X]、§6 機械不等式の Taylor 帰着と φ_max = 22/245 endpoint check、§7 ケース木 C0/C1/C2/C5a/C5b と等号 4 集合、§8 系、§9 機械検証、§10 観察、§11 制約開示)。[PROVED]/[COMPUTED]/[OBSERVED]/[CONJECTURE] ラベル分離
- path: research/experiments/sharp-core-1930z-20261219/scripts/sharp_core.js
  role: verifier
  note: 8 モード (trig/lemmas/top/family/rational/enum/nearmin/sweep-repro)。K2678/K2679 kit の model.js を verbatim 読み込み、WD_core (extreme-pair 分解) と独立実装 WD_full_subsets (全 C(n,5)) で相互検証。決定性 2 回バイト一致
- path: research/experiments/sharp-core-1930z-20261219/scripts/sharp_core_lemmas.js
  role: verifier
  note: 補題検証器 (スペクトラム配置・L1 窓 ≥ 5φ・family 構造・D = D(T)・等号分類・nextBox 第 2 値)。整数 t ∈ [4,130] の 60 スポット (s 偶数 ≥ 18) と域外 s ∈ {6,8,10,14,16} を全区別
- path: research/experiments/sharp-core-1930z-20261219/outputs/trig.json
  role: certificate
  note: 4 三角不等式 (T2 = 56069/72030 > 0、Tj2 = 297494/60025 > 0、T5a = 184454/36015 > 0、Δ<1 = 37497/60025 > 0) の厳密有理数チェック allOK (φ_max = 22/245 endpoint)
- path: research/experiments/sharp-core-1930z-20261219/outputs/lemmas-t130.json
  role: certificate
  note: 整数 t ∈ [4,130] family spot 60 個 (s 偶数 ≥ 18): specOK/gapOK (min 5.009φ)/eOK/family/D_eq_DT/eqSets = 4 すべて PASS、60 行に nextBox フィールド付き
- path: research/experiments/sharp-core-1930z-20261219/outputs/top-t18.json
  role: certificate
  note: t = 18 の等号 4 集合 (rung, type) 構造ダンプ: {pair@p1, pair@p2, single@p3} (T−) と σ, ν 像、nAtDT = 4、nAtNext = 8
- path: research/experiments/sharp-core-1930z-20261219/outputs/family-t120.json
  role: certificate
  note: t ≤ 120 family spot 120 個 (s ≥ 18 が 55 + 域外 s ∈ {6,8,10,14,16} の 5): allFamily/allD_eq_DT = true (域外は D = D(T) の非主張・構造記録)
- path: research/experiments/sharp-core-1930z-20261219/outputs/rational-B6-A60.json
  role: certificate
  note: 有理 t (B ≤ 6, A ≤ 60) 94 スポット (非整数有理 t を含む) 全部で D = D(T) (WD_core 全数厳密)
- path: research/experiments/sharp-core-1930z-20261219/outputs/enum-t13.json
  role: certificate
  note: t = 13: WD_core vs 独立実装 WD_full_subsets (全 C(n,5) 列挙) 一致、D = D(T)
- path: research/experiments/sharp-core-1930z-20261219/outputs/enum-t18.json
  role: certificate
  note: t = 18: 同上の独立照合一致
- path: research/experiments/sharp-core-1930z-20261219/outputs/nearmin-t18.json
  role: certificate
  note: t = 18 @1.0: box < minV の 5 点集合は 4 個のみ (すべて D(T) 達成の T 符号変形)。@1.02 (nearmin-t18-102.json): 12 個 = 4 DT + 8 minV 鏡像、K2679 nearmiss 再現
- path: research/experiments/sharp-core-1930z-20261219/outputs/nearmin-t28.json
  role: certificate
  note: t = 28 @1.0/@1.02 (nearmin-t28-102.json): 同一構造 (K2679 nearmiss 12 個の厳密再現)
- path: research/experiments/sharp-core-1930z-20261219/outputs/sweep-repro.json
  role: certificate
  note: K2679 sweep 再現: 偶数 t = 4..80、k = floor(s/2)+1 の 39 スポット全部で D = D(T)
- path: research/experiments/sharp-core-1930z-20261219/MANIFEST-sha256.txt
  role: certificate
  note: kit 19 ファイルの SHA-256 (決定性 2 回バイト一致の run1 を固定)
---

# K2680: 定理 SHARP-core (family spot で D = D(T)・等号 4 集合・系 SHARP)

K2679 が残した未解決「レジーム内 (family spot k = s/2+1) で
D ≥ D(T) の証明」を閉じ、予想 SHARP を定理に格上げした。

**定理 SHARP-core [PROVED]**: t = A/B > 1 有理、φ = atan(B/A)、
s = round(π/(2φ)) が偶数かつ s ≥ 18 (⟺ φ ≤ π/35)、k = s/2+1 の
family spot で **D = D(T) = M·Δ**、Δ = 2 sin2φ(cos e + sin e)、
e = |sφ − π/2| ≤ φ/2。さらに box = D(T) を達成する 5 点部分集合は
**T−, T+ = σT−, νT−, νT+ の 4 個のみ** (T± = {pair@p1, pair@p2,
single@p3}、pair@r = {Pa@r, Pb@r}、p1 = s/2、{p2, p3} = {s/2±1})。

**系 SHARP [PROVED]**: inf minV/D = 1 (有理 t > 1, P ≥ 3)。
K2679 系 DENSITY (inf minV/D(T) = 1) + K2678 定理 V-EXCL
(minV > D) + 本定理 (family spot で D = D(T)) の合わせ技。

証明の骨子:

1. **点分類**: 正規化座標 u = (x−y)/M, v = (x+y)/M で、
   rung r の 4 点は (±f_r, ±g_r) の 4 符号形 (Pa/Pb/Pc/Pd)、
   rung 0 は q0 = (−1,1), q0' = (1,−1)。u 値多重集合 = v 値多重集合
   ((u,v) → (v,u) 対称)。
2. **差恒等式**: f(b₁)−f(b₂) = 2 sin((b₂−b₁)/2) g((b₁+b₂)/2)、
   g(b₂)−g(b₁) = 2 sin((b₂−b₁)/2) f((b₁+b₂)/2)、および
   Q(x,y) = g̃(min)−f̃(max) = 2 sin((x+y)/2)·g̃(|x−y|/2)。
3. **機械不等式** (全区間 (0, π/35] で成立、φ_max = 22/245 の
   1 点厳密有理数チェックに帰着): T2 (f̃-spread ≥ 2sin(2.5φ)g̃(min) > Δ)、
   Tj2 (g̃-spread > Δ)、T5a (sin2φ+sin8φ > Δ)、Δ < 1。
4. **ケース木**: C0 (rung 0 を含む → pool = {q0, Pa@1, Pd@1} で
   3 < 5、それ以外は v-span ≥ 2 で box ≥ 1 > Δ)、C1/C2 (単一 rung 族
   → f̃-spread ≥ 2sin(2.5φ) > Δ)、C5a ({Pb,Pc} 混在 →
   box ≥ (u+v)/2 ≥ cos α + cos γ ≥ sin2mφ+sin2nφ ≥ sin2φ+sin8φ > Δ)、
   C5b ({Pa,Pb} 混在 → Q(x,y) 解析: max ≥ π/4 なら Q ≥ 1 > Δ、
   (4,1)/(1,4) は厳密 > Δ、(3,2)/(2,3) は Q(σ₂,σ₃) = Δ の等号強制
   → 無理性補題 (K2649) で β = π/4 境界を排除し S = T∓ のみ)。
5. **等号集合**: C5b の等号強制から T− のみが box = Δ を達成し、
   σ (u↔v), ν (鏡映) でちょうど 4 個。box(T−) = Δ の直接計算と
   窓付き厳密列挙 (box < 2·minV) で 4 個のみを機械確認。

**機械検証 [COMPUTED]**: 4 三角不等式 allOK (厳密有理数)、
整数 t ∈ [4,130] の 60 スポット全 PASS (スペクトラム配置・
L1 ギャップ窓 ≥ 5φ・family 構造・D = D(T)・等号 4 集合)、
有理 t 94 スポット全 D = D(T)、WD_core vs 独立全列挙
(WD_full_subsets) 一致、K2679 sweep 39/39 再現、
nearmiss 12 個 (= 4 DT + 8 minV) 再現、全モード決定性 2 回バイト一致。

**観察 [OBSERVED] (定理外)**: D の第 2 値は
min{minV, g[p1] − f[s/2−2]}。ep = sφ − π/2 > 0 で e/φ が大きい
スポット (27/60) では F4 族 {Pa@(s/2−2), Pa@p1, Pa@p2, Pa@p3,
Pb@p1} の box = M·2sin2φ·g(2φ−e) < minV が第 2 値 (t = 15/24/33 で
厳密一致)。ep < 0 では第 2 値 = minV (8 集合の特定済み)。
11×11 接続: family spot の等号 4 集合は D 側の最終的な
「勝ち形」の完全リストであり、11×11 の D 側探索がこの 4 集合を
含む spot に到達するかは長期レーンの検証対象。

詳細は kit `research/experiments/sharp-core-1930z-20261219/`
(proof.md に手証明全文・ラベル分離、README.md にモード表と再現コマンド、
MANIFEST-sha256.txt に全ファイルハッシュ)。
