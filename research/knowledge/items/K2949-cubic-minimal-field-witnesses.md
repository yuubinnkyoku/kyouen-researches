---
id: K2949
title: "最小体での明示的実現: 25 類すべてを定義体の最小体上で明示 (F2 18・F3 4・F4 3)。C2/F4 は F2 の C18 witness の底変換 (C18^2=C2)、C3/F4 は探索で発見 (12,409 形式・1.2 s; F4 13 点, F16 369, F64 4033, F256 67329; t=(-1,7,-1,7))。全 25 行で点数から類が一意に再同定できる"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "explicit cubic surfaces over the minimal field of definition of every Frobenius class"
- "F_4 witness for the class C3 (2^12 1^3, trace -1)"
- "C2 over F_4 is the base change of the F_2 C18 witness"
- "最小体での 25 類の明示的実現"
relations:
- type: extends
  target: K2943
  note: "witness 表 (K2943) は 25 類明示の最初の統合表 (F2 18・F3 4・F4 1・F5 1・F9 1)。本項は最小体 witness を追加: C2 を F5→F4、C3 を F9→F4 に下げ、全 25 類が最小体上で明示的になった。witness_table.json は有効なまま残す"
- type: depends_on
  target: K2948
  note: "最小体 q_min は P_C(q)>0 から決まる: 18 類 q=2・C4,C5,C9,C10 は q=3・C1,C2,C3 は q=4"
- type: supports
  target: K2948
  note: "最小体の主張の存在側を 25 個の明示的三次式で裏付ける (F2 18・F3 4・F4 3)"
- type: depends_on
  target: K2591
  note: "(t1,t2,t3,t4) が類を決めること、および (t1,t2)=(3,7) が C2、(t1,t2)=(-1,7) が C3 を一意に選ぶことに使う"
- type: depends_on
  target: K2922
  note: "25 類すべての明示式 (K2920-K2922)。本項はそのうち C2, C3 の最小体 witness を更新"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/minimal_field_witnesses.py
  role: solver
  note: "25 行の最小体 witness 表を組み立て、各 witness の #X(F_{q^k}) を数えて類を再同定 → minimal_field_witnesses.json"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/minimal_field_witnesses.json
  role: data
  note: "25 行: label, order, cycle_type, trace, size, abcd, q_min, field, coefficients, source, counts, t_values, smooth_over_F4。field_counts={2:18,3:4,4:3}"
- path: research/experiments/w3q-sixer-stabilizer-20261218/search_c3_f4.py
  role: solver
  note: "C3 の F_4 探索 (seed 20261222, block_size 2048, 8 workers) と検証。RNG は block ごとに sha256 で決まり workers に依らない"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/c3_f4_witness.json
  role: data
  note: "C3 の F_4 witness: coefficients (20), counts {4:13,16:369,64:4033,256:67329}, trace_sequence [-1,7,-1,7], sha256 375615ea..., 検証 (slow cubic.count_points・unit-ideal 証明書・埋め込み) を含む"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/c3_f4_search.log
  role: log
  note: "探索ログ: 12,409 形式, t1=-1 が 546, (t1,t2)=(-1,7) が 1 (これが smooth), 1.68 s"
- path: research/experiments/w3q-sixer-stabilizer-20261218/verify_minimal_witnesses.py
  role: verifier
  note: "独立検証: 同じ係数を F_2, F_4, F_8, F_16, F_64 で別実装により数え、C2 の底変換・零点・最小体を確認 (135/135 checks)"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/verify_minimal_witnesses.json
  role: data
  note: "Part A: C18/F2 witness の係数を F_4 で読むと #X(F4)=29, F16=369, F64=4289 → C2。Part B: 零点・最小体・P_C1 の因数分解"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "MINWIT/* 7 ゲート"
---

## 主張

K2948 の最小体 `q_min(C)` 上で、**25 類すべてに明示的な滑らかな三次曲面**が得られた:

| 最小体 | 類の数 | 類 |
|---|---|---|
| q=2 | 18 | C6,C7,C8,C11,C12,C13,C14,C15,C16,C17,C18,C19,C20,C21,C22,C23,C24,C25 |
| q=3 | 4 | C4, C5, C9, C10 |
| q=4 | 3 | C1 (Fermat), C2 (底変換), C3 (探索) |

- 各 witness は `output/minimal_field_witnesses.json` に `coefficients` (20 個, `census.MONO` の順)、
  `counts` (`#X(F_{q^k})`, k=1..4 or 1..3)、`t_values`、`source` を保存。
- **すべての行で点数だけから類が一意に再同定できる**: q=2,3 は `(t1,t2,t3,t4)`、
  q=4 は `(t1,t2,t3)` (census.class_table() で一意; 3-接頭辞 (1,3,1) の 1 組だけが非一意だが
  F4 witness の接頭辞は (7,7,7), (3,7,3), (-1,7,-1) で該当しない)。
- K2943 の witness_table.json (F5 の C2, F9 の C3) も有効なまま残す。本項は別ファイルで
  最小体版を与える。

### F_4 の 3 類 (新規部分)

| 類 | 定義多項式/係数 (20 ints) | #X(F4), #X(F16), #X(F64) | t=(t1,t2,t3) | 出所 |
|---|---|---|---|---|
| C1 | Fermat `x^3+y^3+z^3+w^3`: `[1,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1]` | 45, 369, 4545 | (7,7,7) | F4 Fermat (K2537/K2922) |
| C2 | `[1,1,0,0,0,0,1,1,0,0,1,0,1,1,1,1,0,0,1,0]` | 29, 369, 4289 | (3,7,3) | F_2 の C18 witness を F_4 で読む (底変換) |
| C3 | `[3,2,3,3,0,0,3,3,0,1,2,0,1,0,0,2,0,0,3,3]` | 13, 369, 4033 | (-1,7,-1) | F_4 探索 (新規) |

- **C2**: F_2 の C18 witness (order 4, trace 3, 27 直線型 `4^5 2 1^5`) と同じ整数係数を
  F_4 上で読む。C18 は #X(F2)=11, #X(F4)=29, #X(F8)=89, #X(F16)=369, #X(F64)=4289 で、
  F_4 では `(t1,t2)=(3,7)` → `C18^2 = C2` (order 2, trace 3, size 270, 型 `2^10 1^7`)。
  `(3,7)` は 25 類中 C2 のみ (t1=3 の類は C2 [t2=7], C18 [t2=3], C4 [t2=-1])。
- **C3**: F_4 探索で発見。`Pr[C3](4)=45·2/(51840·4^4)=6.78e-6` (1/147456)。
  方法: 一様無作為な F_4 三次形式 (20 係数) について
  `fast_count` で F_4 点を数え `t1=-1` を選別 → F_16 へ正しく埋め込んで (F_4 の w=2 は
  F_16 の 6 へ; 0,1,2,3→0,1,6,7) 点を数え `t2=7` → `gf4_smooth` で滑らかさ確認。
  `(t1,t2)=(-1,7)` は 25 類中 C3 のみ (t1=-1 の類は C3 [t2=7], C19 [t2=3], C10/C22 [t2=1])。
  - 結果: **12,409 形式** (`block 6 offset 120`, global index 12408) で発見。8 workers で 1.17 s
    (期待 213,900 形式なので幸運)。t1=-1 は 546 件、うち (t1,t2)=(-1,7) は 1 件で、
    それが滑らかだった。t1 ヒストグラムは exact 予測と整合的。
  - 係数: `[3,2,3,3,0,0,3,3,0,1,2,0,1,0,0,2,0,0,3,3]` (12 項)、
    sha256(係数 JSON) = `375615eafa6497ea545f53952b965fa6a358f3536221b386b6a7357ad2c2275f`。
  - 点数: `#X(F4)=13`, `#X(F16)=369`, `#X(F64)=4033`, `#X(F256)=67329` (= 16+1+16·259 etc.;
    t=(-1,7,-1,7))。F4/F16/F64 は独立の遅い実装 `cubic.count_points` でも一致
    (F64 は約 50 s)、F256 は fast_count 4.9 s。
  - 滑らかさ: `gf4_smooth.is_smooth` が True、4 チャートすべてで degree-2 の unit-ideal
    証明書 (4 行) を検証。F_4→F_16, F_64, F_256 の埋め込みが体準同型であることも確認。
  - 独立検証: `verify_minimal_witnesses.py` が同じ係数を別実装で数え直し 135/135 チェック一致。
    F_2 で読むと #X(F2)=11 → t=(3,3,3,7) の C18 であり、底変換で F_4 の C2 になることも確認。
  - 直線を直接数えると F4 上有理な直線は **3 本**、F16 上では **27 本** (Frob^2=1 で全直線が
    有理) → 27 直線上の型 `2^12 1^3` が点数とは独立に確認された (`lines_on_surface.count_lines`)。

### その他の 22 類

F_2 の 18 類と F_3 の 4 類は既存の census/構成 witness (`witness_table.json` の
`census_f2 witness` / `K2901 constructed cubic` / `f3_witness*.json`) をそのまま使い、
`minimal_field_witnesses.py` が全 25 行で点数を数え直して類を再同定した
(q=2 は t1..t4, q=3 は t1..t4 を F_4, F_8, F_16 / F_9, F_27, F_81 で数える)。
F_3 の 4 類の点数: C4: 19,73,811,7129; C5: 13,109,757,7129; C9: 13,91,919,6643;
C10: 7,91,703,6643。

## 検証

- ゲート `MINWIT/*` (7 個): 25 行・field split {2:18,3:4,4:3}・q_min==field・点数一致・
  接頭辞が類を一意に決める・F4 3 行の滑らかさ・C2 の底変換・C3 の探索 witness と
  c3_f4_witness.json の一致 (係数, sha, counts, F256)・verify_minimal_witnesses.json の
  all_checks_passed。
- テスト `MinimalFieldWitnessTests` (3 個)。
- 独立スクリプト `verify_minimal_witnesses.py` (135/135 checks, discrepancies=[])。
- 全 25 行は `minimal_field_witnesses.py` 実行のたびに点数から類を再同定し直す。

## 限界

- F_2 の 18 類と F_3 の 4 類の witness は既存の census/構成に由来し、本項では
  点数再計算と類再同定のみ行った (滑らかさは既存の検査済み事実に依拠)。
- C_3 の F_4 witness は**探索で見つけた 1 個**であって、構成理論ではない。
  非 S_6 類の一般的構成法は依然として未解決 (K2940 の残る問い)。
- C_4/C_5/C_9/C_10 が q=3 で初出、C1/C2/C3 が q=4 で初出であることは K2948 の
  formula の零点に基づく (census による直接検証は q=3 は零点バケットの不在まで)。
- minimal_field_witnesses.json の `counts` は k 番目 (`"1"`, `"2"`, ...) が F_{q^k} の点数。
  q=4 は F_256 を数えていない (予測 67329 は C3 のみ別途 fast_count で確認)。
