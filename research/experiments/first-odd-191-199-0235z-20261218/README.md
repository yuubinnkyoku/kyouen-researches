# first-odd-191-199-0235z-20261218 — 奇数帯 open 残り 2 分母の first 直接確定（K2603 sqMin witness × 1回確定補題）

高速レーン s11 (0235z) セッション。**状態: 進行中（クレーム+キット part1・列挙実行中）**。

## 着手の判断（このクレーム時点）

- 第 3 弾（K2607・first(137)=258・first(151)=280）と並走 0015z 第 4 弾
  （first(161)/first(167)・commit 227b372d クレーム済み）の続き。
  奇数帯 open（witness 既知）は {161,167,191,199} のうち 161/167 が
  0015z レーンに着手済みのため、**残る 191/199 を当レーンが取得**。
- sqMin witness（K2603 sqmin-table・firstKnown=false）:
  - **first(199) ≤ 403**（witness span 402・m=40001=13·17·181・M=1600080001=40001²・w0=(0,2) 軸 c 類・ncut5=403）
  - **first(191) ≤ 419**（witness span 418・m=40081=149·269・M=1606486561=40081²・w0=(29,0) 軸 d 類・ncut5=419）
- 1回確定補題（K2554・D4 対称化）により witness span s での構成列挙 1 回が
  span ≤ s の全 config を網羅（M 上界なし）。first = minSpan5 + 1。
  括弧 minSpan5−1 で境界を独立確認。実行コストは各 ~5.3e10/~6.2e10 pairs
  （第 3 弾 s=374 の 1.33/1.56 倍・s⁴ 則）。
- search_code で first(191) は 0 件・first(199) は K2603 item のみにヒット
  （並走のクレームなし・push 直前に最新 main 再確認: HEAD 6e45f6da）。

## 手法（第 2〜4 弾・K2605/K2607 と同一ツールチェーン）

- config_enum_chunk.js + merge_chunks.js（137/151 出版 MANIFEST と sha256 完全一致）。
  8 チャンク exact partition b(i)=floor(i·s/8)・2 プロセス並列。
- witness は K2603 census.json の認証済み winner 点列を
  verify_witness_odd4.js で独立機械検証（円中心 w0/q0・半径 m/q0・
  |q0·p−w0|=m・denomExact・span・m 素因数すべて 1 mod 4・10/10 PASS×4
  （各ターゲット 2 類: 199 は w0=(0,2)/(197,0)・191 は w0=(29,0)/(0,29)））。
- 変異電池は奇数 q0 用 m3odd（gcd≤q0・K2605 の発見に基づく）+ m2。

## この part1 までに完了した検証

1. **witness 独立機械検証**（scripts/verify_witness_odd4.js）:
   4 witness とも 10/10 PASS（outputs/witness-verify-odd4.txt・
   q199 m=13·17·181・q191 m=149·269）。
2. 主列挙（s=402/418・8 分割）と適応括弧（minSpan5−1）を
   バックグラウンドドライバで実行中（scripts/driver_odd4.sh）。

## エピステミック状態（この時点）

first(191)/first(199) は未確定（列挙実行中）。上界 419/403 は K2603 で
認証済み。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。
