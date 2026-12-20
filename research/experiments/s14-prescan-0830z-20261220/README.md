# s=14 (k=8) q0 rank prescan — S14-PRESCAN (fast lane s11, 0830z)

有限計算 [COMPUTED]。s=14 両窓の q0 rank prescan。
K2702 (s=12 prescan) と同一手法の k=8 適用。

## 設定

- 盤面: model_points(8,A,B) の 34 点。C(34,5) = 278,256 部分集合を各 spot で
  BigInt 完全列挙 (増分 min/max 5 重ループ)。
- 原子 (K2701): f_{2r} = N^{8−r}(Im−Re)(z^{2r})、g_{2r} = N^{8−r}(Im+Re)(z^{2r})
  (r=1..8)、1 = N^8 の 17 原子 (符号付き 34)。
- 形式宇宙 (K2701 系): support≤2・係数 {±1,±2}・612 形式
  (単原子 17×4 = 68 + 2 原子 C(17,2)×4 = 544)。
- 窓 (K2685 QG / K2693 / K2698 と同じ規約、ep = 14φ−π/2 の符号):
  - ep−: φ ∈ (π/29, π/28)、t ∈ (cot(π/28), cot(π/29)) =
    (8.8752454749…, 9.1948481557…)
  - ep+: φ ∈ (π/28, π/27)、t ∈ (cot(π/27), cot(π/28)) =
    (8.5555467810…, 8.8752454749…)
- box_q0 (K2685 定理 QG の pin、全偶数 s で [PROVED]):
  ep− = **+g2+g16**、ep+ = **+f16+g16** = 2·Im((A+Bi)^16)。
- spot: B≤20 の全既約有理 spot (ep− 39 / ep+ 43、計 82 spot・22,816,992 評価)。

## 結果 (要約)

1. **box_q0 達成**: 両窓全 spot で達成され、**q0count = 142 (ep−) / 2 (ep+) は
   窓内定数** (s=10 の 42/2、s=12 の 82/2 と同系統)。
2. **達成値集合の不変性**: 各 spot の達成 distinct 値は **123**、形式同定も
   123 形式、全 82 spot で不変。値重複 0 (belowFormCount === belowDistinct)、
   値→形式全単射 (achievedFormCount === distinctValues = 123)。
   **K2701 系の k=8 実証**: universeMiss = 0。単原子形式は ±2 系 8 種
   (+2g2,+2g4,+2g6,+2g8,+2g10,+2g12,+2f16,+2g14 (ep−) / +2f14 (ep+))
   のみで ±1 単原子形式の達成はなし。
3. **ep− below 構造**: always-below 57 + conditional 1 + never 64 + box = 123。
   条件付き: **+f14+1** (below ⟺ t > cross、cross ∈ (9, 9.05)、高 t 側)。
   rank(t) = 58 (15 spot) / 59 (24 spot) が t 単調。
   観測予想: rank(t) = 58 + [t > cross(+f14+1)]。
4. **ep+ below 構造**: always-below 52 + conditional 2 + never 68 + box = 123。
   条件付き (ともに高 t 側):
   - **+g8+f10**: below ⟺ t > cross₁、cross₁ ∈ (8.571428…, 8.578947…) = (60/7, 163/19)
   - **+g6+f10**: below ⟺ t > cross₂、cross₂ ∈ (8.6, 8.611111…) = (43/5, 155/18)
   rank(t) = 53 (3 spot) / 54 (4 spot) / 55 (36 spot) が t 単調。
   **s=12 ep+ (rank 38 一定) と異なり s=14 ep+ は条件付きを持つ**。
5. **k-ladder 則の検証 (事前登録予測との突合)**:
   - 達成値総数 **2k²−5 = (s²+4s−6)/2**: k=5..8 の 4 点
     (45/67/93/123) で**完全成立** [OBSERVED→強い一般則候補]。
   - ep− always-below: claim で事前登録した k²+k−16 (k=5 anchor 14 は誤想定)
     は不正解 (予測 56 vs 観測 57)。**K2693 の正しい k=5 anchor 15 で再 fit すると
     (3k²−11k+10)/2 = (3s²−10s+8)/8 が k=5..8 の 4 点 (15/26/40/57) で完全成立**。
   - ep+ always-below: 事前登録した 2k²−11k+16 (k=5..7 anchor は正しい) は
     **k=8 で崩壊** (予測 56 vs 観測 52)。ep+ always 列 11/22/37/52 (差分 11/15/15)
     は二次式則を持たない。
   - **+f_s+1 条件付きパターン** (高 t 側): s=8 (crossF=f8+1, K2693) /
     s=10 (+f10+1, K2698) / s=12 (+f12+1, K2702) / s=14 (+f14+1) で **4/4 成立**。
   - q0count(ep−): 42/82/142 (s=10/12/14、2 次差 20)。

## 交叉検証・決定性

- xcheck14.js: 独立実装 (再帰的组合列挙 + model.js box5()・増分 min/max なし)
  で 4 spot (各窓 2) の完全列挙を再計算、distinct/q0count/below/rank が
  prescan14.js と exact 一致 (outputs/xcheck14.json allOK=true)。
- 決定性: NSPOTS=999 (全 spot) で 2 回実行、elapsedMs 除き byte 一致
  (outputs/determinism.txt)。
- 出版 JSON は pretty-print (JSON.stringify(·, null, 1))。内容は compact 出力と
  parse 同一 (決定性比較は compact 同士で実施)。

## s=16 (k=9) への反証可能予測 (次 rung)

- 達成値総数: 2·81−5 = **157**。
- ep− always-below: (3·81−99+10)/2 = **77**。
- q0count(ep−): 10k²−90k+222 = **222** (3 点 fit・要検証)。
- +f16+1 が ep− 条件付き (高 t 側) に出るか。

## ファイル

- prescan14.js: 本体 (spot 列挙・分類・形式同定・集計)
- xcheck14.js: 独立実装交叉検証
- model.js: model_points/box5/cipow (s12-prescan kit と verbatim)
- outputs/prescan14.json: 全結果 (82 spot・always/conditional/never リスト込み)
- outputs/xcheck14.json: 交叉検証結果
- outputs/determinism.txt: 決定性記録

## 限界

- [COMPUTED]: B≤20 全数とはいえ有限 spot による観測。always/conditional/never
  の全称性・rank 公式・cross の精密値は formscan (612 形式 vs box_q0 の Sturm
  符号構造・0730z claim OPEN 中) と certify で確定する。
- 11×11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。
