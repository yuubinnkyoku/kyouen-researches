---
id: K2105
title: "大ユニオン (2,2,3) 族の comp 計算構造（per-class calculus）: **定理 A comp2 = C(k,2)·v**（k = 220 原子数・v = 211 原子数・m=33 全 70,867 活動類で 0 失敗・k ≤ 2 は紙証明）・**定理 K**（k = [s(r2a)=s(r2b)] + hit・eq2 なら hit ∈ {0,2}・k=3 ⟺ eq2∧hit=2・k=2 ⟺ ¬eq2∧hit=2・k ≤ 3 全称・紙証明）・**補題 R**（活動 k=3 ユニオンの全 211 は c″ を含む剛性・13,945/13,945 機械検証・紙証明は次課題）・幾何直接再計算が c = n·(再計算 per-instance comps) として全 70,867 類一致（第 3 検証）+ B 表 per-(span,key,comp) 交叉 EXACT・(k,v) センサス 14 バケット（多重シグネチャは (1,3)/(3,2) のみ）・k=1 は eq2 型/hit 型の 2 幾何・(0,3,6,0) シグネチャ = 3 項 AP 行 + 偶数スパン（機械検証 109/109・証明概略）・perU 16 シグネチャの質量分解（m=33 質量上位 6 で 93.6%・主成分 (0,6,4,0) 41.0% = (1,3,3) と同一・per-instance 質量総計 286,595）・comp0 質量 387,590 は 6,178 類 (8.72%) が全保有・B(s)/s 奇偶振動（奇数 589.7 vs 偶数 489.2）・非活動形状の実在（定理 A の活動性規定）"
kind: proposition
status: computed
date: 2026-12-11
topics: [rectangles, verification, statistics]
aliases: ["big-union 223 comp calculus", "theorem A comp2 = C(k,2) v", "theorem K k-taxonomy", "lemma R rigidity c-double-prime", "(k,v) census 14 buckets", "k=1 two geometries eq2 hit", "signature 0,3,6,0 three-term AP even span", "perU 16 signature vectors", "comp0 concentration 6178 classes", "B(s)/s parity oscillation", "activity restriction non-active shape", "analyze_223_calculus", "b33_trajectory"]
relations:
- type: extends
  target: K2104
  note: "K2104 が確定した m=33 クラスダンプ（70,867 類）と B 表を対象に、per-class の comp 計算構造（comp2 の閉形式・k 分類・剛性・シグネチャ質量）を追加。counter223.js の計数と独立の幾何直接再計算でダンプ perU 全類一致を検証"
- type: related
  target: K2082
  note: "(1,3,3) 族で確立した T1（perU[2] = C(k,2)·v）・T2（剛性）スキーマの (2,2,3) 版。主シグネチャ (0,6,4,0) が両族で同一質量構造を持つ"
- type: related
  target: K2076
  note: "B(s)/s 奇偶振動は contrib·m⁴ 軌跡・κ₃ 推定（アメンド 15/T6n）の下層データ。comp0 のスパン集中は大クラス計数の構造的起源の一部"
artifacts:
{path: research/experiments/three-row-q4-template-equation-20261210/scripts/analyze_223_calculus.js, role: verifier, note: "幾何直接再計算・定理 A/K・補題 R の全 70,867 類検証器（c = n × 再計算 per-instance comps の 3 重検証込み）"}
{path: research/experiments/three-row-q4-template-equation-20261210/output/analyze_223_calculus.log, role: log, note: "全類検証ログ・(k,v) センサス 14 バケット・16 シグネチャ質量分解・per-instance 質量総計 286,595"}
{path: research/experiments/three-row-q4-template-equation-20261210/scripts/b33_trajectory.js, role: verifier, note: "B 表軌跡とスパン別奇偶統計の生成・検証スクリプト"}
{path: research/experiments/three-row-q4-template-equation-20261210/output/b33_trajectory.log, role: log, note: "B(s) 軌跡検証と奇偶統計ログ（奇数 589.7 vs 偶数 489.2）"}
---

## 主結果

3×m・q=4 行フルモデル（K1671/K2070 と同一規約）。K2104 の m=33
クラスダンプ（70,867 活動類・スパン 2..32）を対象に、(2,2,3) ユニオン
U の被覆 3 原子組（comp トリプル）の per-class 計算構造を確定した。
記号: U の 2 点行を r2a, r2b、3 点行を rC、行内ペア和を s(·) とする。

**定義**。k = U 内の 220 原子数、v = U 内の 211 原子数（211 候補 24
個のうち det4zero を満たすもの）、eq2 = [s(r2a) = s(r2b)]、hit =
rC のペアで和が s(r2a) または s(r2b) に等しいものから生じる 220
原子数（eq2 なら同じ rC ペアが r2a 側・r2b 側の両方に 220 を生む）、
c″ = k=3 のときの共通和 rC ペア外の rC の 1 点。「活動」= U が
被覆 3 原子組を 1 つ以上持つこと（counter223.js processU は
`if (!any) return` で非活動ユニオンを記録しない。ダンプは活動類のみ）。

1. **定理 A（comp2 の閉形式）**: 活動ユニオンで
   **comp2 = C(k,2)·v**（220 を 2 個含む被覆トリプル数 = 220 ペア
   数 × 211 原子数）。m=33 全 70,867 類で 0 失敗。k ≤ 2 は紙証明:
   (i) k=0,1 は C(k,2) = 0 で自明。(ii) k=2（¬eq2∧hit=2）の 2 つの
   220 は rC の異なるペア {a,b}, {a,c} を含み、共有点は rC の 1 点
   のみ（r2a ∩ r2b = ∅・異なる rC ペアは 3 点集合内でちょうど 1
   点共有）→ 4+4−1 = 7 点で全点被覆 → 第 3 原子は任意の v 個の
   211（どれも被覆を壊さない）→ comp2 = 1·v。k=3 は補題 R 経由
   （下記）。**注意: 定理 A は活動ユニオンの全称**（非活動の
   k=3 では v 個の 211 が c″ を含まず comp2 = 0 < C(3,2)·v となり
   不成立・実例は §9）。
2. **定理 K（k 分類・紙証明）**: **k = eq2 + hit ≤ 3**。rC の 3 ペア
   の和は単射（3 点集合のペア和は相異なる）なので hit ≤ 2。eq2
   のとき s(r2a) = s(r2b) で hit は同一 rC ペアから 2 個ずつ来る
   ので **eq2 ∧ hit ≥ 1 → hit = 2**。よって **k=3 ⟺ eq2 ∧
   hit=2**（k=3 は必ず eq2 型）・**k=2 ⟺ ¬eq2 ∧ hit=2**（k=2 は
   必ず hit 型）・k=1 は eq2 型（eq2∧hit=0）と hit 型（¬eq2∧
   hit=1）の 2 幾何。m=33 全類で違反 0。
3. **補題 R（剛性・機械検証）**: 活動の k=3 ユニオンでは **全 211
   原子が c″ を含む**（13,945/13,945 類・0 失敗）。k=3 の 3 つの
   220 はどの 2 つも和集合が 6 点で c″ を含まず、comp2 = 3v は
   補題 R から従う。**紙証明は次課題**（非活動の k=3 では c″ が
   どの原子にも含まれない実在例あり → 活動性が本質）。
4. **(k,v) センサス（14 バケット）**: (k,v) → per-instance comp
   シグネチャは 14 バケットで、多重シグネチャは (1,3) と (3,2) のみ
   （(1,3) → (1,3,0,0)×76 / (1,2,0,0)×50、(3,2) → (0,2,6,0)×158 /
   (0,3,6,0)×109）。全バケットが定理 A を再現（例: (2,4) →
   (0,6,4,0)×12596 で comp2 = C(2,2)·4 = 4・(3,4) → (0,12,12,0)
   ×1292 で comp2 = C(3,2)·4 = 12）。k ヒストグラム（類数）は
   k=0: 1,564・k=1: 21,438・k=2: 33,920・k=3: 13,945。k=1 の 2 幾何の
   内訳は (1,2) バケット 17,140 類 = eq2 型 1,340 + hit 型 15,800、
   全体では eq2 型 1,870（v=2/3/5 = 1,340/14/516）+ hit 型 19,568
   （v=2/3/5/6 = 15,800/112/3,648/8）。
5. **(0,3,6,0) シグネチャの特徴付け**: 全 109 類（偶数スパン
   2..32 のみ）で rC が 3 項 AP {a, a+d, a+2d} で両 2 行和が
   a+(a+2d) = 2(a+d)（共通和は AP の両端和・機械検証 109/109）。
   対照的に (0,2,6,0)（158 類）は AP 型が 4 類のみで、かつその
   4 類はいずれも共通和ペア ≠ 両端ペア（偶数スパンも 94/158 に
   とどまる）。**偶数スパン（機械検証 109/109・証明概略）**: S =
   2(a+d) を共通和にもつ (0,3,6,0) 類のスパンは偶数（端点の場合
   分けによる概略あり・完全な紙証明は次課題。span = 2d は
   57/109 で成り立たない）。補題はこのシグネチャに条件付きで、
   (2,2,3) 全類のスパン偶奇には言及しない。
6. **幾何直接再計算（第 3 検証）**: 類形状から 211 を det4zero・
   220 を等和で再構成し被覆トリプルを全列挙 → m=33 全 70,867 類で
   **ダンプ c = n ×（再計算 per-instance comps）が成分ごとに一致**
   （70,867/70,867・comp の平行移動不変性の直接検証を兼ねる）。
   構造チェックも全数: n = m − span 違反 0・per-(span,key) 類数が
   出版 B33 表と全行一致・per-(span,key,comp) で Σc = (m−s)·B(s)
   が全成分 EXACT・Σ c（3 キー×4 成分）が fast64 m=33 出版 comp
   配列と EXACT（comp0 は 127,362+132,866+127,362 = 387,590）。
   （重い検証器 2 walk + counter223.js + 本再計算で m=33 類構造は
   三重・計数は四重検証。）
7. **質量構造**: per-instance comp シグネチャは 16 ベクトル。
   m=33 質量（Σ n·comp）は (0,6,4,0) 41.04%・(6,4,0,0) 16.77%・
   (0,0,3,0) 11.94%・(0,12,12,0) 10.61% が上位 4（上位 6 で
   93.6%）。主成分 (0,6,4,0) は (1,3,3) 族の主シグネチャと同一
   （7 点 2 クラスの質量構造の相似）。**per-instance 質量総計は
   286,595 = Σ_s B_fam(s)**（スパン階段の一段増分そのもの。
   増分恒等式 T(34) = T(33) + 286,595 + B_fam(33) = T(33) +
   286,595 + 26,132 は fast64 m=34 完走との交叉で 3 キーとも
   EXACT・per-key では 94,050/98,495/94,050 + 8,784/8,564/8,784）。comp0 質量 387,590
   （= fast64 m=33 の 3 キー comp0 総和 127362+132866+127362）は
   **6,178 類 (8.72%) のみが全保有**（per-instance comp0 総計は
   28,702・スパン別質量は B 表の B(s)[0] と EXACT）。
8. **B(s)/s 奇偶振動（b33_trajectory.log）**: 族計 B(s)/s の
   スパン平均は奇数 589.7 vs 偶数 489.2（s=2 の外れ値 51 を除く
   偶数平均。全スパン平均は 461.8）。奇数/偶数比 1.28。奇数
   スパンの類が per-visit 質量で系統的に重い。軌跡 m=4..33 は
   出版値と全点 EXACT（m=4..12 重い検証器 perProfile・m=27..32
   独立第 2 実装族計数・m=33 fast64 完走値）。
9. **活動性規定（非活動形状の実在）**: counter223.js は被覆
   トリプルを持たない類を記録しない。非活動の k=3 形状の実例:
   {1,2}(y0) | {0,1,3}(y1) | {0,3}(y2) — 6 点が円中心 (1.5,1.5)
   r² = 2.5 上、c″ = (1,1) はどの原子にも含まれず comps ≡ 0
   （k=3, v=12・定理 A の右辺 36 ≠ 0）。定理 A・補題 R の全称
   範囲は活動ユニオン。

## エピステミック状態

- 定理 A（k ≤ 2）・定理 K は紙証明（本項本文に証明概略）。
  (0,3,6,0) の偶数スパンは機械検証 109/109 で紙証明は概略のみ。
  補題 R は機械検証のみで紙証明は次課題。
- 機械検証の対象範囲は m=33 ダンプの 70,867 活動類（スパン
  2..32）。m の値によらない形状命題だが、非活動形状の全体像は
  未測定（活動性の特徴付けは次課題）。
- comp2 = C(k,2)·v は全称（活動ユニオン）だが、comp0/comp1 の
  閉形式は未確立（センサスの多重重みは (1,3)/(3,2) のみという
  事実がその出発点）。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は
  chain owner 専限・check.py/build.py 未実行（repo checkout なし・
  慣例開示）・パソコン到達不可（scheduled task 実行）。

## 次の課題

1. 補題 R の紙証明（k=3 活動ユニオンで全 211 が c″ を含む剛性
   の代数的導出。det4zero の 4 点共円条件と共通和条件下の
   連立で c″ を含まない 211 が det ≠ 0 を示す）。
2. comp0・comp1 の閉形式の探索（センサス 14 バケットのうち
   comp0/comp1 の値は (k,v) から決まらないバケットが (1,3)/
   (3,2) のみ → 追加不変量の探索。幾何直接再計算器を対話的に
   使えるよう analyze_223_calculus.js は CLASSES 環境変数で
   ダンプ切替可）。
3. 非活動形状の全数測定（counter223.js の `if (!any) return`
   を外したダンプで非活動類を数え、活動性の特徴付け）。
4. (2,3,3) への同一スキーマ適用（K2104 次課題 2 と共通）。

## アメンド 1（2026-12-11 ~02:1xZ: front matter の SCHEMA v1 準拠化・本文無変更）

- K2104 アメンド 5 と同一の front matter 修復: 開幕 `---` 追加（check.py の missing front matter 解消）・`status: computed` 追加・`experiment` フィールド削除・topics を語彙内 [rectangles, verification, statistics] に変更・aliases 引用符化・artifacts role（verifier/log）と note の正規化。本文の数学的内容に変更はない。relation target の K2082/K2076 が front matter 欠落でロード不能な間、check.py は本項に unknown relation target エラーを出す（ターゲット側の修復待ち・詳細はセッションログ追記 45）。
