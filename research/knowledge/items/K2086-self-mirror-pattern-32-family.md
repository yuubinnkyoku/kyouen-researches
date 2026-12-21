---
id: K2086
title: "(1,3,3) 第 2 位パターン (3,−2|3,−2)（自己鏡映）の完全パラメトライゼーション（全称強制定理 A′: A={q,q+3,a}・B={q,q+3,b}・c∈{q+1,q+2}・c行は外側・両行の指定ペアは同じ列・b=a±3）と全称計数公式 N(s)=0 (s=3,6)・12 (s=9,18)・16（その他）（追加 211 の Diophantus 解はちょうど 4 本・例外族員は perU (6,13,5,0) へ移動）+ K2083 パターン対のセンサス延長（N(38)=N(39)=64・新センサス点 A(38)=12340・A(39)=13894・T(39)=3814454・T(40)=4126930）"
kind: theorem
date: 2026-12-10
experiment: research/experiments/three-row-q4-template-equation-20261210/
topics: [rectangles, generalization, q4, counting-structure, verification, integer-theory, diophantine]
aliases: [self-mirror pattern 3 -2 3 -2, same-column coincident family, universal count N(s) 16 per span, exception spans 9 18, extra 211 4 Diophantine solutions, census extension spans 38 39, A 38 12340, pattern constant per span proof second]
relations:
- type: extends
  target: K2083
  note: "K2083 のスキーマ（強制→族→追加 211 の Diophantus 完備求解→N(s) 公式）を第 2 位パターンに適用して 2 例目の完全証明を獲得。K2083 パターン対の N(s)=64 公式をスパン 38・39 までセンサス側で独立確認（m=39/40 単一 m 完備ダンプ・2 実行クロス整合）"
- type: extends
  target: K2082
  note: "56 パターンのうち計数質量上位 2 つ（1068+1068 と 520 クラス）が完全解決。両者の A(s) 寄与はスパン定数（640・160）で奇偶振動に非寄与 → 振動の本体は f ≥ 21 のスパイクパターン集合という帰属が強化"
artifacts:
- {path: research/experiments/three-row-q4-template-equation-20261210/scripts/verify3014.js, role: family-verifier-v1-equality-v2-exceptions-v4-diophantine-completeness-v5-count-formula}
- {path: research/experiments/three-row-q4-template-equation-20261210/output/verify3014.log, role: verification-log-all-checks-pass}
- {path: research/experiments/three-row-q4-template-equation-20261210/scripts/verify3013.js, role: census-extension-v0-crossdump-v1-equality-v3-n64-v4-staircase}
- {path: research/experiments/three-row-q4-template-equation-20261210/output/verify3013.log, role: verification-log-all-checks-pass}
---

## 主結果

3×m・q=4 行フルモデル（K1671/K2070/K2081/K2082/K2083 と同一規約）。
(0,6,4,0) の 56 パターン（K2082）のうち計数質量第 2 位の
自己鏡映パターン (3,−2|3,−2)（520 クラス・スパン 4..37）を
完全パラメトライゼーションした。あわせて K2083 パターン対の
センサスをスパン 38・39 に延長した。

1. **定理 A′（同列一致強制・全称・紙証明）**: パターン
   (3,−2|3,−2) を持つ (1,3,3) ユニオンは **同列一致構造**
   A = {q,q+3,a}・B = {q,q+3,b}・c ∈ {q+1,q+2}・c 行は
   外側の行（y ∈ {0,2}）・b = a±3 に強制される。証明:
   prod = −2 のペア (q,q+3) は (c−q)(c−q−3) = −2 で
   c ∈ {q+1,q+2} を強制。G1 幾何（c 行中央）では他行ヒット
   方程式 (x−q)(x−q−3) = −6 の判別式 −15 < 0 で実ヒットが
   存在せず配置自体が不可能 → c 行は外側。G2 幾何では
   ヒット方程式は (x−q)(x−q−3) = 0 と 2(x−q)(x−q−3) = 0
   のいずれも根がちょうど {q,q+3} → 両 3 点行は列
   {q,q+3} を含み B = {q,q+3,b}。B 側指定ペア
   (p′,p′+3) ⊆ {q,q+3,b} のシフト案例（p′ = q+3・p′ = q−3
   経由）はすべて c ∈ {p+1,p+2} ∩ {p′+1,p′+2} = ∅ で矛盾
   → p′ = q（**両行の指定ペアは同じ列**・交叉一致 (K2083)
   に対する同列一致）。k = 2（perU[2] = C(k,2)·v = 4・
   v = 4）は共通ペア和をちょうど 1 個余分に強制 →
   b = a±3（a = b は k = 3・それ以外は k = 1）。
   perU = (0,6,4,0) は紙計算（comp1 = 6: W2 補集合
   {qA,(q+3)B,c} を 2 つの指定原子が単独で覆うため全 6 対・
   comp2 = 4・comp0 = comp3 = 0）。

2. **定理 B′（全称計数公式・紙証明 + 機械検証）**: 族サイズ
   は毎スパン 16（c 行 2 × 中央行割当 2 × c 2 × σx 配置 2）。
   非指定ペアの追加 211 は 8 ペア × 3 候補列 × 2 c の hit
   方程式（すべて t = a−q について線形）に支配され、全整数
   解はちょうど 4 本: (c=2, t=6)・(c=1, t=15)（B 行中央・
   ペア (q+3,b) の円が列 a でヒット）と行交換鏡映
   (c=1, t=−6)・(c=2, t=−15)（A 行中央・ペア (q,a) の円が
   列 b でヒット）。よって **N(s) = 0 (s=3,6)・12 (s=9,18)・
   16 (s=4,5,7,8 と s≥10, s≠18)**（スパン 3 と 6 は
   t = 0, 3 の退化で族が空）。追加 211 を持つ族員（スパン
   9/18 に各 4 個）の perU は (6,13,5,0)・n211 = 5 で
   クラスは消えず (6,13,5,0) バケットへ移動する。

3. **機械検証（verify3014.js・ALL CHECKS PASS）**: V1: スパン
   3..39 全 37 スパンで族∩ターゲット = センサス（双方向集合
   等式・m=39/40 ダンプでスパン 38・39 を含む）。V2: 例外
   8 族員が 4 Diophantus 解 × 配置と厳密一致（スパン・t・c・
   幾何・perU）。V4: 8 方程式系の t ∈ [−120,120] 全列挙で
   解集合 = 4 本。V5: N(s) 公式が全スパンで一致・総計 552
   （スパン 3..39）・520（3..37）= K2082 センサスと厳密一致。

4. **センサス延長（verify3013.js・ALL CHECKS PASS）**:
   K2083 パターン対の N(38) = N(39) = 64（32/32 分割）が
   独立センサスで確認（単一 m 完備列挙の m=39/40 ダンプ・
   2 実行間でスパン ≤ 38 全クラスの cls・span・perU クロス
   整合 V0）。新センサス点: **A(38) = 12340**（4200 クラス）・
   **A(39) = 13894**（5958 クラス）・**T(39) = 3814454**・
   **T(40) = 4126930**。

5. **帰結**:
   - 計数質量上位 2 パターン（対で 1068+1068・単独 520）の
     A(s) 寄与はどちらもスパン定数（640・160/スパン）で
     奇偶振動に非寄与。振動の本体は f ≥ 21 のスパイク
     パターン集合という K2082 帰属が強化された。
   - 例外スパン {9, 18} の欠落 4 ずつの正体: t ∈ {6, 15} の
     追加 211（Diophantus 解 (c=2,t=6)/(c=1,t=15) と鏡映）。
   - K2083 と本項目で「パターンあたりスパン定数個」が
     2 例全称証明済み。残る 52 パターンは同じスキーマの
     候補。

## エピステミック状態

- 定理 A′・B′ は全称（紙証明: prod=−2 の根解析・G1 幾何の
  判別式 −15・シフト案例の c 交差空集合・k=2 の共通和解析・
  Diophantus 求解は全方程式が t 線形で完備）。手計算の A 行
  中央解 (t=6,15) は符号エラーで・機械検証が正しく訂正
  （A 行中央の正解は t=3 のみでこれは a = q+3 の退化）。
- 機械検証のセンサス等式（V1/V2/V5）はスパン ≤ 39
  （m=39/40 の単一 m 完備 DUMPCLASSES ダンプ・
  counter133.js が全クラスでクラス数恒等式 n = m − span を
  検証・m=26 階段復元 PASS・2 実行間クロス整合 PASS）。
- V4 のブルートフォースは |t| ≤ 120（紙の線形求解と一致・
  範囲外の解は線形性で排除）。
- A(38)/A(39)/T(39)/T(40) は新センサス点（単一ソース・
  内部恒等式検証込み・出版重い検証器との照合は次課題）。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は
  chain owner 専限・check.py/build.py 未実行（repo checkout
  なし・慣例開示）・パソコン到達不可（scheduled task 実行）。

## 次課題

1. 第 3 位以下のパターン（(3,18|7,8) 対・tot=482 など）へ
   の同一スキーマ適用（残る 52 パターン）。
2. 活性化スパン f の予測公式化（Pell 型判別式
   d²+4K = □ のサイズ制約・f ≥ 21 のスパイクの特異解構造）。
3. m ≥ 41 ダンプ延長で N(40), N(41) のセンサス確認
   （両パターンとも 64・16 と予測）。
4. 剛性類（k=2,v=1・質量 25%）の族パラメータ化
   （K2082 次課題 3・A_rigid(s) ~ Θ(s) の係数）。
