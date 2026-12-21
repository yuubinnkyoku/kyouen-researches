# 2026-12-10 e13: 構成的ゲーム点 + 独立CF principal機械 — neither 7類の明示座標

s11 高速レーン。e12 (K2036) の直接の後続。e12 ログの残務
「neg(377,197) の 4 neither 実現類の点構成」と「実現 ⟹ hardFprime なしの
理論化」に着手し、その前提として e12 判定の独立再実装 (CF 法) を行った。

## やったこと

1. **独立 CF principal 機械**: e12 の Gauss/Zagier 簡約と手法を共有しない
   連分数判定。恒等式 (N·p_i+z·q_i)²−Δ′·q_i²=(−1)^{i+1}·N·Q_{i+1} で
   hit ⟺ α²−Δ′γ²=N の解存在、原始性は ℓ²|N の素数の q_i mod ℓ 追跡のみ
   (gcd(α,γ)=gcd(N,q_i))。Galois 定理 (reduced ⟹ 純周期) で μ=r
   (最初の reduced index)、λ=S_r への最初の戻り。λ>256 は周期代数
   v_{p+kλ}=W_p·T^k·v_r (mod ℓ) (2×2 行列) で遠方原始性を判定。
2. **較正 (S7a)**: 合成 81 Δ′×N=±1..±40、5,372 z-class。
   CF-principal 1,901 全て構成検証 PASS、brute 実現 1,889 全て
   CF-principal (双方向 偽陽性/偽陰性 0)。
3. **全列再現 (S7b/S7c)**: 57 分岐 36,920 クラス、unresolved 0、
   pinned e12.log と全列照合 ALL MATCH (pl 1,060 / neither 412 /
   census 301/301/46/412 / DEAD-principal 580 / nolock 89 / j2t 0)。
4. **構成的ゲーム点 (S8)**: 6 目標分岐 56 principal-live 類中 50 類に
   明示整数点 (方程式・gcd・合同・(E)・gcd(X,r)=g・z 契約・点 cls=census
   全検証)。**neither 7 類に明示座標**: neg(377,197) 3 類
   (z=1697857983 が w 1,828 桁、z=4541758505 が 1,096 桁、
   z=2981854383 が 723 桁、いずれも新座標) + pos(89,17) 4 類
   (z=10225605 は既知 pt(55,219) と一致、z=17405115 は pt(55,-219) と
   同類、z=6771765・z=135915 は新座標)。neg(3809,3137) は 8 類すべて
   に構成的点 (最大 64,069 桁、e3 window を大きく超える)。
5. **realized × hardness (S9)**: principal-live 上 PURE 系は
   hardF/hardFprime/hardFpp 全 0、MIXED は 154/288/412。
   realized non-neither ⟹ ¬hardFprime は violations 0
   (K2012 系F′⊂系F″ + K2022 trichotomy の系として機械確認、新定理ではない)。
6. **差分テスト (test_diff2.js)**: 旧 Brent 実装 vs 新 CF 実装 vs
   厳密窓参照実装、1,680 ケース (λ>256 が 900)。構造的不一致 0・
   新 vs 参照の全フィールド不一致 0・旧 overshoot 40 件は良性・
   wantFarPrim=false パスの cap 意味論不一致 0。

## 判断メモ

- 旧 Brent 実装 (e12 開発時のもの) は衝突点 (~2(μ+λ)) まで歩くため
  窓を超えて hit を数えていた (overshoot)。窓内の値は参照と完全一致
  しており e12 の結果には影響しないが、semantics がドキュメントされて
  いない計数は残せないので、新実装は厳密窓を明示し差分テストで保証した。
- λ>256 の周期代数は窓歩行 O(窓) を O(λ+窓/λ) に落とす。これにより
  λ=1,273,422 (pos(12385,109)) までの全クラス判定が全体 ~100-130 秒に
  収まり、300 秒 bash 上限内で 2 実行が可能になった
  (旧方式の sweep は ~320 秒超で単発実行も困難だった。これが再設計の動機)。
- wantFarPrim=false かつ λ>25,000 の非目標クラスは遠方原始性を省略。
  firstPrimHit>25,000 は sweep cap で constrSkip になるだけなので
  意味論等価 (差分テストで cap 意味論不一致 0 を確認)。
- SKIP 6 類 (目標) は「明示点未構成」であって非実現ではない。
  principal 判定は全 56 類で確定済み。README/K2037 でこの区別を明示。

## 失敗・修正 (kit 開発中)

- **qm 初期化のオフバイワン**: q_i mod ℓ の漸化式ペアの初期化と
  hit index (Q_{i+1}=±1 を与える i) の対応が 1 つずれており、
  原始性判定が全体的にずれていた。厳密窓参照実装との差分テストで
  検出・修正。CF 系の index 整合はフィールド単位の差分でしか保証できない。
- 旧 Brent 実装の μ/λ は衝突ベースのため reduced 状態の周期と一般に
  一致しない (μ_brent ≥ μ_galois)。差分テストは構造不変量
  (swIdx, window, 全計数) で照合し、μ/λ 自体の同値は主張しない。
- JS BigInt の % は被除数の符号 (floor 除算は自前)。e12 と同じ教訓。

## 残務・引き継ぎ

- SKIP 6 類の構成 (cap 400,000 → 拡張、または ℓ 進展開による
  第一原始 hit の直接探索)。特に neg(377,197) z=3257762105 は
  neither 4 類の残り 1 類で、構成できれば neg(377,197) の
  neither 全構成が完成する。
- 38 out-of-scope 分岐 (4Δ′≥2^53) の BigInt CF 拡張
  (neither 上界 20,020 分の直接縮小。周期代数は BigInt でも
  転送行列 1 個で済むため旧方式より見通しが良い)。
- 「実現 ⟹ hardFprime なし」の証明化: 機械検証 violations 0 は
  K2012 系で既に説明可能だが、core-2 分岐の MIXED 実現 (window 内に
  なし) の証明は残る (e11 ログから継続)。
- check.py/build.py は repo checkout なしのため未実行 (慣例開示)。
  K2037 は仮番号 (統合時に再掃番可)。
- 11×11 空盤は UNKNOWN・verdicts 不消費。
