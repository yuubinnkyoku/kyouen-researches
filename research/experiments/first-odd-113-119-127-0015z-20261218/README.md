# first-odd-113-119-127-0015z-20261218 — 奇数帯 open 3 分母の first 直接確定（K2603 sqMin witness × 1回確定補題）

高速レーン s11 (0015z) セッション第 2 弾。**状態: 進行中（クレーム+キット part1・列挙実行中）**。

## 着手の判断（このクレーム時点）

- K2603（2355z 平方M類センサス）は奇数帯 q0∈[101,199] の 18 分母に
  **上界としては初めて**の first 値を与えたが（sqmin-table.json・
  firstKnown=false）、確定値はない。search_code で first(113)/first(119)/
  first(127) は K2603 のみにヒット（0115z 並走セッションのクレームなし）。
- sqMin の小さい 3 分母が最安で確定可能:
  - **first(113) ≤ 259**（witness span 258・m=14705=5·17·173・M=216,237,025・軸 d 類）
  - **first(119) ≤ 247**（span 246・m=14645=5·29·101・M=214,476,025・軸 d 類）
  - **first(127) ≤ 259**（span 258・m=16385=5·29·113・M=268,468,225・軸 d 類）
- 1回確定補題（K2554・D4 対称化）により witness span s での構成列挙 1 回が
  span ≤ s の全 config を網羅（M 上界なし・半径上界 M ≤ q0²s²/2 で有限）。
  first = minSpan5 + 1。括弧 s−1 で境界を独立確認。
- 実行コストは q113-s258 ≈ 7e9 pairs 見積りで各数分（168/176 主列挙の
  1/4 以下）。残る奇数帯 open（137/151/161/167/191/199 など）は
  span 374..418 で本レーンの後続候補。

## 手法（0015z part1・K2588/K2589/K2597/K2599/K2600/K2604 と同一ツールチェーン）

- config_enum_chunk.js + merge_chunks.js（出版 blob と sha256 完全一致:
  f230c4a9…/8ec56628…）。8 チャンク exact partition b(i)=floor(i·s/8)。
- witness は K2603 census.json の認証済み winner 点列を
  verify_witness_odd.js で独立機械検証（円中心 w0/q0・半径 m/q0・
  |q0·p−w0|=m・denomExact・span・m 素因数すべて 1 mod 4・10/10 PASS×3）。

## この part1 までに完了した検証

1. **witness 独立機械検証**（`scripts/verify_witness_odd.js`・列挙コード非共有）:
   3 witness すべて 10/10 PASS（`outputs/witness-verify-odd.txt`）。
2. 主列挙（s=258/246/258・8 分割）と適応括弧（minSpan5−1）を
   バックグラウンドドライバで実行中（`scripts/driver_odd.sh`）。

## エピステミック状態（この時点）

first(113)/first(119)/first(127) は未確定（列挙実行中）。上界 259/247/259 は
K2603 で認証済み。11×11 空盤は UNKNOWN 不変・verdicts 不消費・
check.py/build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可
（scheduled task）。
