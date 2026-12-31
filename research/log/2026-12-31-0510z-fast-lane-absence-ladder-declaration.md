# 2026-12-31 0510z fast-lane 宣言: 不在ラダーの一般化 (forced mult ≤ 200) + mult=40 初出コリジェンダム (publish-then-execute)

前レーン: research/log/2026-12-31-0500z-fast-lane-mult22-pell-completion.md (commit fad3409d)。
同ログ「次回ブロッカー」の (ii) 不在ラダーの一般化 と (i) mult=40 を本レーンのスコープとする。

## スコープ

- **(a) mult=40 初出コリジェンダム**: K8269 の 9e7 センサスは mult=40 の初出を
  s = 64,888,833 (n = 17^4·41·113·857·12697, pattern {4,1,1,1,1}, D=80, S=0) と
  既に出版済み。K8277 の「mult=40 ≤ 1.46e12」上界と 0500z ログの
  「mult=40 初出確定」ブロッカーはこの既知事実を前提にしていない。
  本レーンは 64,888,833 を閉形式 + 構成的 combo 検証で独立確認し、
  mult=40 の初出確定済み (64,888,833) をコリジェンダム記録として出版する。
  {4,1,1,1,1} の 1.46e12 以下網羅ウォークは不要。
- **(b) 不在ラダーの一般化 (本体)**: search6@1e13 (K8270 + K8272 gap closure) で
  不在証明済みの forced mult (≤100 で 51 個、≤200 で 135 個) の不在下界を
  パターン別に引き上げる:
  1. 各 mult M の S=0 パターン (D=2M の因子分解、max f = K_min^odd(M)) は
     scan_F (Hensel p^F 進行列挙、全 split p ≤ (Smax²+8)^(1/F)) で
     Smax_F まで完全走査。F=10→1e17, F=12→1e19, F=16→1e23, F=18→1e24,
     F=22→1e28, F≥28→1e28 (基底のみで空)。必要に応じ F=7/8/9 も
     (≤200 の mult の K_min^odd 分布確認後、1e14/1e15/3e15)。
  2. S=1 パターン (D=2M+1, all-even) は K8274 の Pell 帰結で
     k ≤ 60 表 (s ≤ 1.21e46) の signature 検査により無料で 1.21e46。
  3. K_min^odd ≥ 22 の mult は S=0 側が 17^(F/2) まで自明的に不在。
  4. 真の K_min^odd = 6 の mult (≤100 では 35/49/70/98) は 1e13 のまま
     (search6 の 1e14 延長 = search14 は stretch scope (c))。
- **(c) stretch**: search6 @ 1e14 (search14 続行、チャンク分割実行) で
  全 forced mult の一律 1e14 底上げ。時間が許す場合のみ。

## 手法・検証の骨子

- engine は K8270 の first_occurrence.js (Hensel 進行 + inert filter + 完全因数分解
  + 閉形式 mult) を一般化 (任意 F、BigInt s 経路、D-partial early abort、
  チャックポイント分割)。s > 2^53 は全て BigInt。
- 棄却の健全性: D_partial > 401 (≤200 の mult は全て 2M+1 ≤ 401) ⇒ 即棄却、
  inert 3 mod 8 奇数指数 ⇒ 非スパン、cofactor ≡ 3 (mod 8) ⇒ 非スパン。
  未解決 cofactor (rho タイムアウト) は unresolved として開示 (0 が目標)。
- ヒット (mult = 対象外の値も含む全スパン) は全記録し、mult 対象値の
  不在は「スキャン完走 + ヒット 0」で認定。既知の初出 (11,14,21,28,42,44,56,63,
  84,168, 17,22 等) が再現されるかをゲートとする。
- Pell signature 検査は pell46_report.json (k ≤ 60 W_k 完全因数分解) の
  再解析で全 S=1 パターンに一般化。

## 重複回避

- mult=22 の 1e15 延長、mult=121/364/1093/9841 の初出、汎用 search14 の
  41 chunk 完走 (F=6 @ 1e14 は本宣言の stretch (c) と同一物)、不在ラダー一般化:
  0500z ログの引き継ぎ項目のうち (a)(b) を本レーンが取得。
  並走 fast-lane は本宣言を参照して重複回避すること。
- K 番号は仮番号運用 (出版時に空き再確認)。

## エピステミック状態 (不変)

11×11 空盤 UNKNOWN。verdicts 不消費・全行 adoption-pending scratch・
WIN/LOSS 判定は chain-owner 専権。check.py/build.py 未実行 (PC 到達不可・
scheduled task)。生成領域は不編集 (items/experiments/log のみ追記)。
