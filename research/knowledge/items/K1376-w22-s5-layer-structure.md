---
id: K1376
title: "W_22 s=5 の全 G 層は六進コード重み10/12語・終端cap・heptad補集合で完全分解 — K1341 三重再現と W_24 s=7 アナロジーの成立/相違"
kind: computation
status: computed
topics: [grundy, geometry]
aliases:
- layer structure of the W_22 s=5 kyouen game
- hexad-code decads as the W_22 analogue of the W_24 dodecads
- W_22 s=5 size-by-size Grundy decomposition (reproduced and decomposed)
relations:
- type: verifies
  target: K1341
  note: 公表 artifact stats_w22_s5.txt と公表ツール grundy_s_stats.c の再実行と新規 2^22 マスク走査 DP の 3 重一致（共通 46 行 SAFE/ROOT/SIZE/GRUNDY/GSIZE が完全一致）。極大 cap サイズ別個数 {11:1344, 12:22176, 15:352} も再確認
- type: related
  target: K1293
  note: board_w22.txt（S(3,6,22)、77 hexad）とゲーム規約の出典。K_4=10・K_5=15 を本実験の全数走査でも再確認（s=4 極大 cap はサイズ 8 にも 61,050 個あり K_4 ゲームは非 graded）
- type: related
  target: K1343
  note: W_24 s≤6 の一様パリティとの対比。W_22 s=5 はサイズ 8-12 で非パリティ、13-15 でパリティ回帰（G = (k+1) mod 2）
- type: related
  target: K1346
  note: W_24 s=7 の dodecad 9-/11-部分集合層（G2/G0）のアナロジー源。W_22 版では G3@8 = W10 8-部分集合・G1@9 = W10 9-部分集合・G0@10 = W10 語 ⊔ 終端12-cap 補集合
- type: related
  target: K1347
  note: 「各極大 13-cap は dodecad をちょうど 1 個含む」「13-cap の 11-部分集合 66/12 分割」の W_22 版 — 各終端12-cap は W10 をちょうど 1 個含む（22,176 = 616·36）、11-部分集合 12 個 = 2 個が W10 を含む (G1) + 10 個が含まない (G2)
- type: related
  target: K1350
  note: W_24 s=7 サイズラダーの全層対応表の W_22 s=5 版。方法（census + 全数 Grundy DP + クラス別単一プロファイル検証）を踏襲。相違点は値パターン 3,1,0（W_24 は 2,1,0）、第二族 W12 による G2@9 層、k=10 の (h,g5) 記述
artifacts:
- path: research/experiments/w22-s5-layer-structure-20261128/output/correspondence.json
  role: certificate
  note: 再現突合・39 検査（層対応・恒等式・補集合双射・集合一致）が all_checks_pass true
- path: research/experiments/w22-s5-layer-structure-20261128/output/stats_dp.txt
  role: data
  note: 新規 2^22 マスク走査 DP の SIZE/GRUNDY/GSIZE 行（公表 artifact と完全一致）
- path: research/experiments/w22-s5-layer-structure-20261128/output/maxcaps.txt
  role: data
  note: 終端 cap 23,872 個（サイズ 11 が 1,344・12 が 22,176・15 が 352）のマスク一覧
- path: research/experiments/w22-s5-layer-structure-20261128/output/families_raw.json
  role: data
  note: 六進コード [22,11]（重み分布 {0:1,6:77,8:330,10:616,12:616,14:330,16:77,22:1}）、s=4 ゲーム safe/極大、ブロッキング集合 7-11
- path: research/experiments/w22-s5-layer-structure-20261128/output/layers_raw.json
  role: data
  note: (k,G,族フラグ) 組み合わせ・子/親 G ヒストグラム・拡大プロファイル・族×G 単一値・包含インシデンスの全数 census
- path: research/experiments/w22-s5-layer-structure-20261128/output/layers2_raw.json
  role: data
  note: k=10 の (h,g5,手数,G) 全数クロス表と構造クラス別 order-insensitive 子プロファイル（単一性）
- path: research/experiments/w22-s5-layer-structure-20261128/README.md
  role: log
  note: 方法・対応表・再現手順・限界
- path: research/log/2026-11-28-w22-s5-layer-structure.md
  role: log
  note: 発見順・判断（不採用含む）・次の一手
scope: W_22（S(3,6,22)、22 点 77 hexad）の s=5 共演ゲーム（局面 = hexad を含まない点集合、全 2,168,521 局面）のサイズ別 Grundy 層の構造分解。六進コード（77 hexad の F2 張、[22,11]、2,048 語）の重み 8/10/12/16 語、終端 cap（11/12/15）、heptad（ブロッキング 7 点集合 352 個）の k-部分集合との全数対応。
evidence: 2^22 マスク全走査の厳密 bottom-up DP（grundy_dp.c、再帰なし）が公表 K1341 artifact・公表ツール再実行と 46 行完全一致。77 hexad の F2 張を全数計算し [22,11] 2,048 語の重み分布を確定。safe4 10-集合 616 個が重み 10 語と集合一致（max4caps と code_words_w10 の全数 diff）。層対応は (k,G,族フラグ) 全数クロス表で、G3@8=W10 8-部分集合（616·45=27,720、不一致 0）、G1@9=W10 9-部分集合（6,160、不一致 0）、G1@11=W10∪{p}（7,392、不一致 0）、G0@12=終端12-cap（不一致 0）、G0@10=W10⊔T12補集合（other 0）、G2@9=W12 9-部分集合（族所属数 110,880 = 層サイズ）、G1@12=W8 を含む 12-cap（154,000）を集合レベルで確認。包含は両方向全数で、各 W10 は T12 36 個に所属、各 T12 は W10 を 1 個含む（22,176 = 616·36）。W10 同士の交差は 189,420 対すべて ≤ 6 なので「T12 は高々 1 個」は符号論的にも従う。T12 の 11-部分集合分割は 7,392·6 + 221,760·1 = 266,112 = 22,176·12 のインシデンス恒等式で閉じる。終端15-cap 352 = ブロッキング 7 点集合 352 の補集合（集合双射）、T12/T11 も exposed 10-/11-ブロッキングの補集合と集合一致。構造クラス別の子プロファイルは order-insensitive ハッシュで全数単一（G3@8 {G0:8,G1:2,G2:4}、G1@9 {G0:1,G3:12}、G2@9 {G0:2,G1:8,G3:2}、G1@11 {終端12:6}、G2@11 {終端12:1,G1@12:4} 等）。39/39 検査 PASS（correspondence.json）。

---

# W_22 s=5 の層構造 — W_24 s=7 パターンのアナロジー

## 再現（K1341 の三重一致）

- 公表 artifact `research/experiments/s-parameter-kyouen-20261125/output/stats_w22_s5.txt`
- 公表ツール `grundy_s_stats.c`（s=5、board_w22.txt）の再実行
- 新規 2^22 マスク走査厳密 DP（Gosper 列挙・配列参照・再帰なし）

の 3 つが共通 46 行（SAFE/ROOT/SIZE×16/GRUNDY×4/GSIZE×25）で完全一致。
G 分布 {0: 784,412, 1: 949,829, 2: 332,640, 3: 101,640}、空局面 G=1。

## 特殊族

77 hexad の F2 張 = **[22,11] コード**（2,048 語）:
{0:1, 6:77, 8:330, 10:616, 12:616, 14:330, 16:77, 22:1}（補対称）。

- **W10（重み 10 語 616 個）= s=4 ゲームのサイズ 10 極大 cap 全体**
  （safe4 10-集合と集合一致）。W_24 の dodecad（s=6 極大 cap）のアナロジー。
  ただし s=4 ゲームは非 graded（サイズ 8 にも極大 61,050 個、すべて G1@8 のパリティ層内）。
- W12（616 個）= W10 の補集合。W8（330 個）。W16（77 個）= hexad の補集合。
- heptad（ブロッキング 7 点集合）352 個、その補集合が終端 15-cap。

## 対応表（全数検証）

| k | G | 個数 | 構造的記述 |
|---:|---:|---:|---|
| 0-7 | (k+1) mod 2 | 280,291 | パリティ。族所属は G を分裂させない |
| 8 | 3 | 27,720 | W10 の 8-部分集合（616·C(10,8)） |
| 8 | 1 | 282,810 | 残余 |
| 9 | 1 | 6,160 | W10 の 9-部分集合（616·C(10,9)） |
| 9 | 2 | 110,880 | W12 の 9-部分集合（相異なる）— 第二族による W_22 固有層 |
| 9 | 0 | 337,260 | 残余 |
| 10 | 0 | 22,792 | W10 語 (616) ⊔ 終端12-cap の補集合 (22,176) |
| 10 | 3 | 73,920 | (h,g5)=(1,3) の 10-cap（補集合は hexad をちょうど 1 個含む） |
| 10 | 1 | 412,104 | 残余 = (h,g5) = (0,3)/(1,4)/(1,6)/(2,4) の 4 クラス |
| 11 | 1 | 7,392 | W10∪{p}（616·12）。全 6 子が終端12-cap |
| 11 | 2 | 221,760 | 終端12-cap の 11-部分集合のうち W10 を含まないもの（各 T12 から 10 個） |
| 11 | 0 | 167,664 | どの終端12-cap の 11-部分集合でもない（+ 終端11-cap 1,344） |
| 12 | 0 | 22,176 | 終端12-cap（各々 W10 をちょうど 1 個含む） |
| 12 | 1 | 154,000 | W8 語を含む 12-cap = 非終端 12-cap 全体 |
| 13 | 0 | 36,960 | 全 13-cap（すべて W8 を含む） |
| 14 | 1 | 5,280 | 全 14-cap（子は終端15-cap ちょうど 1 個） |
| 15 | 0 | 352 | 終端15-cap = heptad 補集合 |

- k=11 は「その 11-cap を含む終端12-cap の個数」6/1/0 が G=1/2/0 に対応
  （7,392·6 + 221,760 = 266,112 = 22,176·12 で閉じる）。
- W10 の子（G1@11）の全 6 子が終端 = W_24 での「dodecad の 12 終端子 → G=1」の対応物。

## W_24 s=7（K1346/K1347/K1350）との比較

**成立したアナロジー**: 特殊族 = 1 段下のゲームの極大 cap = 符号語族
（dodecad↔W10）／特殊族の (K−2)-・(K−1)-部分集合が単一 G 値の層
（dodecad 9-/10-部分集合 ↔ W10 8-/9-部分集合）／特殊族の子が全て終端で G=1
（dodecad@12 ↔ W10 の子@11）／各終端 cap は特殊族をちょうど 1 個含む
（13-cap↔T12、2,576·12 = 30,912 ↔ 616·36 = 22,176）／終端 cap の 11-部分集合の
G2/G1 分割（66/12 ↔ 10/2）。

**相違・W_22 固有**:
- G 値パターン: dodecad 層は (11−k) mod 3 = 2,1,0 だったが、W10 層は 3,1,0
  （k=8 の層が G=3。G=3 は W_24 s=7 に出ない値）。
- 第二族 W12 の 9-部分集合が G2@9 層をちょうど与える（W_24 では不要）。
- G0@10 の第 2 成分が「終端12-cap の補集合」という補集合双対（W_24 にない形）。
- k=10 の G3 層は符号語部分集合でなく (h,g5) = (1,3)（hexad との交わり方の計数）。
- 1 段下の s=4 ゲームが非 graded（W_24 の s=6 は graded）。
- 終端が 3 サイズ（11/12/15）に混在（W_24 s=7 は 12/13 の 2 サイズ）。
- 非パリティ区間は k=8-12 で、13 からパリティ回帰（W_24 は 9-12）。

## 機構（拡大プロファイル、全数単一）

G1@11 {終端12: 6} → mex{0}=1、G2@11 {終端12: 1, G1@12: 4} → mex{0,1}=2、
G0@11 {G1@12} → mex{1}=0、G0@10 {G1:12}/{G2:10} → mex=0、
G1@10 ⊆{G0,G2} → mex=1、G3@10 被覆{0,1,2} → mex=3、G3@8 {G0:8,G1:2,G2:4} → 3、
G1@9 {G0:1,G3:12} → 1、G2@9 {G0:2,G1:8,G3:2} → 2、
k≥12 は 12-cap→13-cap→14-cap→T15 のパリティ連鎖。
終端11-cap の親 14,784 = 1,344·11 はすべて G1@10 で、各親は終端子をちょうど 1 個持つ。

## 限界

- k=10 の (h,g5) 記述を符号・設計の言葉でさらに言い換えていない。
- k=8 の G1 内 2 プロファイル分裂（subW12+subW16 203,280 個）と
  k=9 の G0 subW16 内 2 プロファイルの構造的意味は未同定（G は単一値で層分解に影響なし）。
- s=4 ゲーム自体の Grundy 分解は未計算（K1293 は s=3 のみ）。
- 「サイズ ≤ 11 の全 cap は極大 13-cap に含まれる」に対応する W_22 の包含事実
  （G0@11 = T12 非部分集合）は有限計算で、数学的証明は未取得。
