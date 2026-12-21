---
id: K2037
title: "e13 機械検証: 独立CF principal機械が e12 判定を全列再現 + 構成的ゲーム点 50/56・neither 7類の明示座標 (最大1,828桁)"
kind: computation
status: computed
topics: [geometry, verification]
aliases: [e13-constructive-points]
relations:
  - {type: verifies, target: K2036, note: 独立CF (連分数) 実装で 57分岐 36,920 クラスの principal-live/census 全列を pinned e12.log と照合 (ALL MATCH, unresolved 0, j2t-principal 0)}
  - {type: supports, target: K2035, note: Theorem B (⟸) を構成的ゲーム点に実装 — 6目標分岐 56 principal-live 類中 50 類に明示整数点 (方程式・gcd・合同・(E)・gcd(X,r)=g・z契約・点cls=census 全検証)、neither 7類に明示座標}
  - {type: related, target: K2012, note: realized non-neither ⟹ ¬hardFprime を principal-live 全類で機械検証 (violations 0; K2012 系F′⊂系F″ + K2022 trichotomy の系として、新定理ではない)}
artifacts:
  - {path: research/experiments/e13-constructive-points-20261210/scripts/e13_constructive_points.js, role: verifier, note: 2 実行 byte-identical, E11_TOTAL_BAD=0, E13_TOTAL_BAD=0}
  - {path: research/experiments/e13-constructive-points-20261210/output/run1/e13.log, role: data, note: 完全ログ (neither 座標全文を含む)}
  - {path: research/experiments/e13-constructive-points-20261210/output/run2/e13.log, role: data, note: 再実行 (byte-identical)}
  - {path: research/experiments/e13-constructive-points-20261210/scripts/test_diff2.js, role: verifier, note: 旧Brent vs 新CF vs 厳密窓参照実装の差分テスト 1,680 ケース (構造不一致 0)}
  - {path: research/experiments/e13-constructive-points-20261210/MANIFEST-sha256.txt, role: manifest, note: 成果物・入力の sha256}
date: 2026-12-10
---

# e13 機械検証 (2026-12-10)

K2036 (e12) の直接の後続。入力 9 ファイル (e11 と同一 8 ファイル + e12.log) は
sha256 ピン照合。決定論的・2 実行 byte-identical。

## 独立 CF principal 機械 (S7a/S7b/S7c)

e12 の Gauss/Zagier 簡約と手法を共有しない連分数 (CF) 判定を再実装した。
x₀=(√Δ′−z)/N の収束分数の恒等式
(N·p_i+z·q_i)²−Δ′·q_i²=(−1)^{i+1}·N·Q_{i+1} により
hit (Q_{i+1}=(−1)^{i+1}) ⟺ α²−Δ′γ²=N の整数解存在。
原始性は gcd(α,γ)=gcd(N,q_i) より ℓ²|N の素数の q_i mod ℓ 追跡のみ。
周期構造は Galois 定理 (reduced ⟹ 純周期): μ=最初の reduced index r、
λ=S_r への最初の戻り。λ>256 は周期代数
v_{p+kλ}=W_p·T^k·v_r (mod ℓ) で遠方原始性を判定
(λ=1,273,422 まで全クラス完了)。

較正 (合成 81 Δ′×N=±1..±40、5,372 z-class):
CF-principal 1,901 は全て構成検証 PASS (偽陽性 0)、
brute 実現 1,889 は全て CF-principal (偽陰性 0)。

57 分岐 36,920 クラス全判定 (unresolved 0)、pinned e12.log との
全列照合 ALL MATCH (principal-live 1,060、census 301/301/46/412、
unrealized-live 11,912、DEAD-principal 580、nolock-principal 89、
j2t-principal 0)。**e12 の結果は独立手法で再現された。**

## 構成的ゲーム点 (S8)

6 目標分岐の全 56 principal-live 類のうち **50 類に明示整数点**
(方程式・gcd・合同・(E)・gcd(X,r)=g・z 契約・点 cls=census 全機械検証 PASS)。
SKIP 6 類は firstPrimHit が窓内になしか cap 400,000 超過で、
明示点未構成を意味するのみ (principal 判定自体は 56 類とも確定済み)。

**neither 7 類の明示座標** (e3 window 外の到達点または既知点と一致):

- neg(377,197): z=1697857983 (w 1,828 桁/r 1,827 桁)、z=4541758505
  (1,096/1,096 桁)、z=2981854383 (723/722 桁) — 新座標。
  z=3257762105 は skip。
- pos(89,17): z=10225605 = 既知点 pt(55,219) (e10 realizedHardFpp 列と一致)、
  z=17405115 = pt(55,-219) と同類 (明示点 118/119 桁)、
  z=6771765 (14/15 桁)、z=135915 (106/107 桁) — 後二者は新座標。

neg(3809,3137) の 8 類すべてに構成的点 (最大 64,069 桁)。
neither 4 類確定の neg(377,197) は 4 類中 3 類が window 外でも
構成可能であることを実点で示した (残 1 類は cap 内で原始 hit なし)。

## realized × hardness (S9)

principal-live 1,060 類: PURE 系 (PURE0/PURE+1/PURE−1) は
hardF/hardFprime/hardFpp すべて 0、MIXED は
hardF=154 / hardFprime=288 / hardFpp=412。
**realized non-neither で hardFprime は 0 件** (K2012 系F′⊂系F″ +
K2022 trichotomy の系として機械確認、violations 0)。

## 実装ノート

- 旧 Brent 実装は衝突点 (~2(μ+λ)) まで歩くため窓超過の hit 計数が
  あった (overshoot)。新実装は厳密窓 semantics。差分テスト
  (test_diff2.js) 1,680 ケース: 新旧の μ/λ/swIdx/window 構造的不一致 0、
  新 vs 厳密窓参照の全フィールド不一致 0、旧 overshoot 40 件は良性。
- qm (q_i mod ℓ ペア) の初期化と hit index の対応にオフバイワンが
  入りやすく、開発中に実際に入った (厳密窓参照との差分で検出・修正)。
- wantFarPrim=false かつ λ>25,000 の非目標クラスの遠方原始性省略は
  sweep cap 意味論と等価。

## 限界

- check.py/build.py は repo checkout なしのため未実行 (慣例開示)。
- K2037 は仮番号 (統合時に再掃番可)。
- 類レベルの実現は K1975 系T5 (軌道↔類対応) の引用により軌道レベルと
  読める。それ以上の全称主張はしない。
- 11×11 空盤は UNKNOWN・verdicts 不消費。
