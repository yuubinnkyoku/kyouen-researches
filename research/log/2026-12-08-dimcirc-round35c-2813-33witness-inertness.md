# dimcirc round35c (2026-12-08 20:2x-20:4xZ) — (2,8,13) 33点 witness 発見 + W/W'/W33 の 34/35-不活性（完全列挙）・r35c セッション所有

## 背景

r35/r35b（K1897 = (2,7,18) = 37 決定・K1898 = (2,7,19) T=38 局所排除）
に続き、b=8 m=13 セル {32..35} の T=34 ハントを再開した（前回は
env reset 2 回で SA run 2 本とローカル成果を喪失・出版済み成果への
影響なし・r35b log 開示済み）。

## §1 復旧と T=34 warm start 再構築

- anneal_2bm_any2.js を repo から再取得（3 チャンク連結・node --check
  PASS・prog 行の `/1000/1000` 誤記を repo 原本と照合して修正）。
- cat_2_8_13.json 再生成（box_catalog.js・N=208・quads=169,948・
  r28 校正値と一致）。
- witness_2_8_12_32.json（s777・[round25]）を worklist から再取得。
- T=34 warm start 列挙（W の 2点追加・K1755 必要条件フィルタ）:
  自由値 {15,18,22,23}・**9 候補**・best は W+{194,201}（違反 1・
  両 size-2 行へ z=12 を 1点ずつ）— r35 セッション失念前の結果を
  完全に再現。
- SA 再 launch: warm start = W+{194,201}・seed 31337/777・8M iters
  （実行中・§4）。

## §2 33点 witness 発見（厳密）

- k=1（1点追加）も同じ列挙で走らせたところ、**点 201 = (1,4,12)
  （z=12 新レイヤー）の追加が違反 0**。W33 = W ∪ {201} は 33点
  witness。
- **主張 (厳密): K_circ(2,8,13) ≥ 33**。セル {32..35} → **{33..35}**。
- 三重検査: (1) catalog viol=0（cat_2_8_13.json・r28 で C(208,4)
  全照合 PASS 済み）・(2) brute-force 全 C(176,1)=176 超集合直接検査
  （必要条件通過 7・safe 1）・(3) witness_check.py catalog-free
  Fraction（C(33,4)=40,920 組・0 違反）。
- W の必要条件通過 1点追加は 7 候補（違反 0,1,3,3,3,4,4）で、
  201 が唯一の安全拡張。旧レイヤー内候補（73・121・126・163）は
  すべて違反 ≥ 3 → W は B(2,8,12) 内で addable=0（極大）。

## §3 34/35-不活性（厳密・完全列挙・2実装一致）

- W の k=2 完全列挙: 9 候補・違反 1,3,4,4,4,6,7,7,8 — **safe 0**。
  全候補が Sum2 23/23 full（K1898 と同じ飽和機構の別实例）。
- 第2 witness W'（s121212・[round25]）も同様に列挙: k=1 13 候補
  （違反 1..9・safe 0）・k=2 34 候補（違反 ≥ 3・safe 0）。
  W' は Sum2 16/23（自由値 7 つ・W より裕福）でも拡張不能 —
  Sum2 予算の余裕は拡張可能性を保証しない（観察・2例）。
- **2実装独立検証**: 自由和フィルタ列挙（enumerate_ext_2813.js）と
  brute-force（verify_ext_2813_brute.js・全 176/15,400 超集合を
  自由和ロジックなしで直接検査）が両 witness・k=1/k=2 すべてで
  同一候補集合・同一違反数で一致。
- **帰結 (厳密)**: W・W' を含む安全な 34点・35点集合は存在しない
  （35 は 34 部分集合論法・36+ は cap ≤ 35 [K1755]）。よって
  **W33 を含む 34/35 点安全集合も存在しない**（W33 ⊃ W）。
  T=34/35 witness（存在すれば）は 3つの既知 witness をすべて含まない。
- W' も B(2,8,12) 内で addable=0（極大）。(2,8,12) ∈ {32,33,34} の
  うち T=33 が 6 seed × 8M SA 陰性 [r28] であることと合わせ、両 witness
  が maximum cap（= 32 exact）の可能性を強く示唆（非証明）。

## §4 T=34 SA（ヒューリスティック・継続中）

- warm start = W+{194,201}（違反 1）・seed 31337/777・8M iters。
  r35 セッション（env reset で喪失）と同じ構成の再実行。
- 現時点: 両 seed とも best=1（r35 と同じ停地点）。完了後に記録。

## エピステミック状態

- §2・§3 は完全列挙・厳密（K1755 必要条件は安全集合に対して
  過剰除去なし・2実装一致・正の結果は catalog-free 第3検査）。
- §4 の SA はヒューリスティック・非証明。T=34 全体の非存在は
  主張しない（セル {33..35} 維持）。
- 11×11 空盤・19 roots は全時点 UNKNOWN・verdict 不消費。
- check.py/build.py 未実行（sandbox に repo checkout なし・慣例開示）。

## 成果物

- witness_2_8_13_33_from_2812.json・wcheck_2_8_13_33.json
- enumerate_2_8_13_from_32w.json・enumerate_2_8_13_from_32wb.json
- verify_ext_2_8_13_32w_brute.json・verify_ext_2_8_13_32wb_brute.json
- scripts: enumerate_ext_2813.js・verify_ext_2813_brute.js
- K item: K1901-2bm-2813-33witness-inertness.md
