# first-odd-161-167-0015z-20261218 — 奇数帯 open 2 分母の first 直接確定（K2603 sqMin witness × 1回確定補題）

高速レーン s11 (0015z) セッション第 4 弾。**状態: 進行中（クレーム+キット part1・列挙実行中）**。

## 着手の判断（このクレーム時点）

- 第 3 弾（K2607・first(137)=258・first(151)=280 確定）の続き。
  奇数帯 open（witness 既知）は {161,167,191,199}。
- sqMin の小さい 2 分母を確定:
  - **first(161) ≤ 327**（witness span 326・m=26245=5·29·181・M=688,800,025・w0=(0,159) 軸 c 類）
  - **first(167) ≤ 343**（witness span 342・m=28565=5·29·197・M=815,959,225・w0=(8,0) 軸 d 類）
- 1回確定補題（K2554・D4 対称化）により witness span s での構成列挙 1 回が
  span ≤ s の全 config を網羅（M 上界なし）。first = minSpan5 + 1。
  括弧 s−1 で境界を独立確認。実行コストは各 ~3.0-3.3e10 pairs
  （第 3 弾 s=374 の 0.76-0.84 倍）。
- search_code で first(161)/first(167) は K2603 item のみにヒット
  （並走のクレームなし・push 直前に再確認）。

## 手法（第 2〜3 弾・K2605/K2607 と同一ツールチェーン）

- config_enum_chunk.js + merge_chunks.js（出版 blob と sha256 完全一致）。
  8 チャンク exact partition b(i)=floor(i·s/8)。
- witness は K2603 census.json の認証済み winner 点列を
  verify_witness_odd3.js で独立機械検証（円中心 w0/q0・半径 m/q0・
  |q0·p−w0|=m・denomExact・span・m 素因数すべて 1 mod 4・10/10 PASS×2）。
- 変異電池は奇数 q0 用 m3odd（gcd≤q0・K2605 の発見に基づく）+ m2。

## この part1 までに完了した検証

1. **witness 独立機械検証**（`scripts/verify_witness_odd3.js`）:
   2 witness とも 10/10 PASS（`outputs/witness-verify-odd3.txt`・
   q161 m=5·29·181・q167 m=5·29·197）。
2. 主列挙（s=326/342・8 分割）と適応括弧（minSpan5−1）を
   バックグラウンドドライバで実行中（`scripts/driver_odd3.sh`）。

## エピステミック状態（この時点）

first(161)/first(167) は未確定（列挙実行中）。上界 327/343 は K2603 で
認証済み。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。
