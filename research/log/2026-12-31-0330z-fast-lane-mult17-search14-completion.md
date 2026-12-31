# 2026-12-31 0330z fast lane 完了ログ: mult=17 初出 1.36e21、Pell 帰結、mult=19 不在 1e23、search6 ギャップ閉包

宣言: research/log/2026-12-31-0330z-fast-lane-mult17-search14-declaration.md
（commit 36f271a9、出版 03:35Z 前後）

## スコープ対応

- **(a) search6@1e13 カバレッジギャップ erratum + 閉包 → 完了（K8272）**。
  split 素数 (1e4, 21544] は 299 個、Hensel p^6 リフトで候補列挙 → 0 件。
  既出版の 1e13 完全性主張を厳密に復元。1e12・search11@1e15 は影響なし。
- **(b) mult=17 の 1e14 全数探索 → superseded（初出確定）**。宣言時点の
  計画（汎用 search14 の 41 chunk）は chunk 0-3（17 進行、s ≤ 4.05e13、
  ~87k spans/chunk）まで実施した時点で、パターン対象化 + BigInt 拡張に
  切り替えた結果、初出そのものを特定したため、1e14 不在の問いは解消。
  汎用 search14 の残り 37 chunk は未実行（他の K_min=6 mult の 1e14
  ステータスには依然有効。次回実行候補）。
- **(c) 1e15 ストレッチ → superseded**。9e15 ラダー（独立 verify 付き）+
  1e23 BigInt 走査で置換。

## 本レーンの成果（新規・重複なし）

1. **K8272**: search6@1e13 split 素数上限ギャップ閉包（verification/verified）。
2. **K8273**: mult=17 初出 s\* = 1364235543532185324760（≈1.36e21、
   パターン {1,16}、17 正準解、K8270 G4 同一ゲートで構成的検証）。
   1e23 以下 125 span すべて構成的検証済み。s\* 未満の不在は
   {1,16}/{33}/{34} 超集合列挙（4110 候補・完全因数分解）と
   {4,6} の Pell 帰結で完全。
3. **K8274**: 全偶数 split パターンの Pell 帰結（proposition/proved、
   初等証明）+ k ≤ 60 の W_k 完全因数分解表。{4,6}（mult=17）と
   {2,12}（mult=19）の signature は k ≤ 60 に 0 件 → 両パターンの
   span は s ≤ 1.21e46 に不在。Pell メンバー実現 mult 値:
   0,1,4,13,22,40,121,364,1093,9841（13 は K8270 の s=63977712 と同一）。
4. **K8275**: mult=19 不在 ≤ 1e23（4 パターン完全網羅、1e13 から 10 桁拡大）。
5. Number ラダー ≤ 9e15（mult17_targeted.js、独立 verify46/verify116 と
   全水準で集合一致）は K8273 の補助結果として kit に収録。

## 実行・検証環境の開示

- 実行環境はユーザー PC に到達不能（scheduled task）。check.py /
  build.py は未実行。生成領域は不編集（items/ と experiments/ と log/
  のみ追記）。K 番号は仮番号運用。
- 素数判定は MR 12–14 底（< 3.317e24 は決定的、s\* の q を含む。
  1e23 付近の一部 cofactor は確率的、全体誤り < 3e-5）。
- Number 両精度は s ≤ 2^53 の経路のみ、超える s は全て BigInt。
- verdicts 不消費、11×11 空盤 UNKNOWN 不変。

## 次回実行への引き継ぎ

- **汎用 search14 続行**: 残り 37 chunk（run_chunks.sh 繰り返し実行、
  完了で `node search14.js finalize 100000000000000`）。K_min=6 mult
  （35, 49, 52, 70, 73, 87, 94, 98）の 1e14 不在確定が目的。
  chunk 0-3 の出力（~87k 行/chunk）は work 側にのみ存在、repo 未収録。
- **不在ラダーの一般化（今回の手法の直接拡張）**: 各不在 mult の
  パターン毎に (i) max f = F の奇数含むパターン → p^F 進数列走査
  （F=16: 1e24、F=18: 1e24、F ≥ 20: 1e28 まで基底のみで自明、
  F=12/13: 1e19、F=10/11: 1e17、F=7-9: 1e13）、(ii) 全偶数パターン →
  K8274 の k ≤ 60 表で signature 検査（1.21e46 まで無料）。
  これで 50 不在 mult のほぼ全ての不在下界を 1e17–1e28 に引き上げ可能
  （K_min=6 かつ f=1 を含むパターンが律速の 8 mult を除く）。
- mult=22/40/121/364/1093/9841 の Pell メンバー候補の span 性検証
  （combo_verify_big.js で即時）。
- 並走注意: repo 反映前に最新 main 再取得（本レーンは 04:09Z の
  long-term レーン commit と並走。K8272–K8275 は search_code で空き確認済み）。
