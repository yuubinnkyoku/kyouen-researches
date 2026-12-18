# first-odd-137-151-0015z-20261218 — 奇数帯 open 2 分母の first 直接確定（K2603 sqMin witness × 1回確定補題）

高速レーン s11 (0015z) セッション第 3 弾。**状態: 進行中（クレーム+キット part1・列挙実行中）**。

## 着手の判断（このクレーム時点）

- 第 2 弾（K2605・first(113)/first(119)/first(127) 確定）の続き。
  奇数帯 open（witness 既知）は {137,151,161,167,191,199}。
- sqMin の小さい 2 分母を確定:
  - **first(137) ≤ 375**（witness span 374・m=26869=97·277・M=721,943,161・w0=(120,0) 軸 d 類）
  - **first(151) ≤ 375**（span 374・m=28885=5·53·109・M=834,343,225・w0=(44,0) 軸 d 類）
- 1回確定補題（K2554・D4 対称化）により witness span s での構成列挙 1 回が
  span ≤ s の全 config を網羅（M 上界なし）。first = minSpan5 + 1。
  括弧 s−1 で境界を独立確認。実行コストは各 ~2.8e10 pairs
  （第 2 弾の 3 倍強・各 7-10 分）。
- **インシデント開示**: ~01:47Z に本セッション 2 回目の環境リセットで
  work dir を喪失（第 3 弾の初回起動直前・証明値への影響ゼロ・
  第 1〜2 弾は出版済み）。出版済みキットからスクリプトを再取得
  （sha256 一致: f230c4a9…/8ec56628…）し witness 再検証（10/10 PASS×2）
  の上で列挙を再開始。

## 手法（第 2 弾・K2605 と同一ツールチェーン）

- config_enum_chunk.js + merge_chunks.js（出版 blob と sha256 完全一致）。
  8 チャンク exact partition b(i)=floor(i·s/8)。
- witness は K2603 census.json の認証済み winner 点列を
  verify_witness_odd2.js で独立機械検証（円中心 w0/q0・半径 m/q0・
  |q0·p−w0|=m・denomExact・span・m 素因数すべて 1 mod 4・10/10 PASS×2）。
- 変異電池は奇数 q0 用 m3odd（gcd≤q0・K2605 の発見に基づく）+ m2。

## この part1 までに完了した検証

1. **witness 独立機械検証**（`scripts/verify_witness_odd2.js`）:
   2 witness とも 10/10 PASS（`outputs/witness-verify-odd2.txt`）。
2. 主列挙（s=374/374・8 分割）と適応括弧（minSpan5−1）を
   バックグラウンドドライバで実行中（`scripts/driver_odd2.sh`）。

## エピステミック状態（この時点）

first(137)/first(151) は未確定（列挙実行中）。上界 375/375 は K2603 で
認証済み。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。
