id: K2104
title: "大ユニオン (2,2,3) 族の計数構造: 構造カウンター counter223.js（3 分岐完備ドライバー・**comp3 ≡ 0 の構造証明**（220 は 2 行しか覆わないことと行内ペア和の単射性から全 row 多重集合ケースが背反）・出版重い検証器 perProfile と m=4..12 全点・**comp 配列 4 成分まで厳密一致**・fast64 m=33 完走値（2,2,3)/(2,3,2)/(3,2,2) の t・comp すべて EXACT・K2076 アメンド 13 の二重 walk と合わせ三重検証）・鏡映対 (2,2,3)=(3,2,2) 全 m 厳密・**階段分解 T_key(m) = Σ_s (m−s)·B_key(s)（B(s) = span-s 平行移動類の per-visit comp 和・m 非依存）を発見・恒等式が m=33 で 3 キー × comp 4 成分すべて EXACT・B(s) の m 非依存性は m=6/9/33 の 3 点で類別（1,207 + 3,821 キー）に厳密検証・n = m − span は 75,895 クラス全数で違反 0・類集合は span s ≤ m−1 でちょうど固定（包含関係が新 span のみで厳密成立）**・稠密スパン支持 → T = Θ(m³) が (1,3,3) と同型（疎な (1,2,3) との 3 点対比完成）・m=33 で 70,867 クラス"
kind: proposition
date: 2026-12-11
experiment: research/experiments/three-row-q4-template-equation-20261210/
topics: [rectangles, generalization, q4, counting-structure, asymptotics, verification, integer-theory]
aliases: [big-union 223 counting structure, counter223, comp3 identically zero (2,2,3), 3-branch complete driver, staircase B(s) for (2,2,3), B(s) m-independence, translation class n = m - span, dense span support second 7-point class, T(2,2,3) = Theta(m^3), mirror pair (2,2,3)=(3,2,2), K2081 next-task 3 first target, m=33 triple cross-check, counter223_B33, classes223_33 70867 classes]
relations:
- type: extends
  target: K2081
  note: "次課題 3 の前半（(2,2,3) への同一スキーマ適用）を完了: counter133.js の 2 分岐ドライバーを 3 分岐に拡張し、(1,3,3) で確立した階段分解・平行移動類・稠密スパン支持が (2,2,3) でも厳密に成立することを m=33 直接全列挙まで確定。B(s) の m 非依存性という新構造も追加。(2,3,3)/(3,3,3) が残務"
- type: extends
  target: K2076
  note: "次課題 2（大ユニオン 4 クラスの計数構造の特徴付け）の (2,2,3) 分。アメンド 13 の m=33 fast64 完走値（二重 walk バイト一致）との交叉検証で (2,2,3) 族の m=33 値が三重に機械検証された"
- type: related
  target: K2066
  note: "重い検証器 perProfile（m=4..12 出版値・m=33 fast64 完走値）が検証基準として使用する出版データチェーン"
artifacts:
- {path: research/experiments/three-row-q4-template-equation-20261210/scripts/counter223.js, role: exact-structural-counter-with-validation-and-class-dump}
- {path: research/experiments/three-row-q4-template-equation-20261210/output/counter223_val_4_12.log, role: validation-log-m4-m12-comp-arrays}
- {path: research/experiments/three-row-q4-template-equation-20261210/output/counter223_33.log, role: m33-run-log-cross-check-and-A-by-span}
- {path: research/experiments/three-row-q4-template-equation-20261210/output/counter223_B33.json, role: per-key-per-comp-B-table-s2-s32-with-class-counts}
---

## 主結果

3×m・q=4 行フルモデル（K1671/K2070 と同一規約）。2 番目の 7 点大ユニオン
クラス (2,2,3)（行サイズ {2,2,3}・行配置 3 種 (2,2,3)/(2,3,2)/(3,2,2)）
の計数構造を、K2081 の counter133.js スキーマを拡張した構造カウンター
counter223.js で確定した。

1. **comp3 ≡ 0 の構造証明（全称・紙証明）**: (2,2,3) ユニオン内の
   220 原子はどの 2 行のペア和一致対でしか存在せず（行内ペア和は
   単射）、3 個の 220 で 7 点を覆うには行ペア多重集合が
   {(rA,rB),(rA,rC),(rB,rC)}・{(rA,rC)²,(rB,rC)}・{(rB,rC)²,(rA,rC)}
   のいずれかだが、(rA,rB) を含むケースは 2 つの rC ペアの和が
   s(rA) = s(rB) で等しくなければならず行内ペア和の単射性と背反
   （同じ rC ペアなら第 3 点が未覆）、(rA,rC)² は両者が同じ rC
   ペア（和 s(rA) は一意）に落ちて同一 4 点 = 原子重複で不成立。
   よって comp3 トリプルは存在しない。**実行時検証: m=4..33 全 m
   で comp3_nonzero_unions = 0（m=33 は 207M union 訪問規模）**。
   測定値 comp[3] = 0（重い検証器 m=4..12・m=33）と整合。
2. **3 分岐完備ドライバー**: ユニオン内の妥当 211 原子 a のペア行
   R はユニオン内で 2 点行（ペア = 行全体）か 3 点行（ペア ⊂ 行）。
   case B（R = 3 点行 {p,q,r}・他 2 行 = 2 点行 {x,s}/{y,t}）・
   case A1（R = 2 点行・a.S = もう一方の 2 点行・a.T = 3 点行）・
   case A2（R = 2 点行・a.S = 3 点行・a.T = 2 点行）の 3 ケース
   で a を含む (2,2,3) ユニオンを過不足なく全列挙。ユニオンは
   内包妥当 211 の最小キー訪問でのみ計上（正準化）。211 候補は
   24 個（2 点行ペア 2 × 6 + 3 点行ペア 3 × 4）・220 候補は 7 個
   （(rA,rB) 1 + (rA,rC)/(rB,rC) 各 3）。
3. **検証（全点 EXACT）**: (a) m=4..12: 出版重い検証器 perProfile
   （verify_q4_delta3_fast.js = fast64 回帰でバイト同一）の
   (2,2,3)/(2,3,2)/(3,2,2) の triples・comp 配列 4 成分が全 27 点
   （3 キー × 9 m）で厳密一致（counter223_val_4_12.log・
   VALIDATION ALL PASS）。(b) **m=33: K2076 アメンド 13 の fast64
   完走値（2 独立 walk バイト一致・q4_delta3_fast64_33.log）と
   t・comp すべて EXACT**: (2,2,3) = 1068798 [127362, 491944,
   449492, 0]・(2,3,2) = 1116701 [132866, 514947, 468888, 0]・
   (3,2,2) = 1068798（鏡映）。**重い検証器 2 walk + 構造カウンター
   の独立手法で m=33 の (2,2,3) 族が三重に機械検証**された
   （counter223_33.log・val.ok = true・elapsed 430.8 秒）。
4. **階段分解 T_key(m) = Σ_s (m−s)·B_key(s) と B(s) の m 非依存性
   （本項目の主要な新構造）**: 各 (2,2,3) ユニオンを平行移動で
   正準化した類（キー = 行別正準列、span = 列幅）に分解すると、
   (i) 類の盤面 m での出現回数 n はちょうど m − span（翻訳は
   等長変換で妥当 211 集合・トリプル構造を保つ）、(ii) 1 回訪問
   あたりの comp ベクトル perU は類ごとに定数、(iii) したがって
   **T_key(m) = Σ_cls (m − span_c)·perU_c = Σ_{s=2}^{m−1} (m−s)·B_key(s)**
   （B_key(s) = span-s 類の perU 和・キー別 comp 別）。B(s) は
   類形状のみで決まり **m に依存しない**。機械検証:
   - **n = m − span: m=6（1,207 類）・m=9（3,821 類）・m=33
     （70,867 類）の合計 75,895 類すべてで違反 0**。
   - **類集合の固定性: m=6 の全キー ⊆ m=9（差分は span 6,7,8 の
     み = 新 span・理論予測どおり）・m=9 の全キー ⊆ m=33
     （欠落 0）**。span s の類集合は m ≥ s+1 でちょうど固定。
   - **perU の類不変性: 共通キー 1,207（m=6 vs 9）+ 3,821
     （m=9 vs 33）すべてで per-visit comp・キーラベルが厳密一致
     （不一致 0）**。
   - B(s) の 3 点一致（集計値）: B(2) = [0,42,60,0]・
     B(3) = [376,848,450,0]・B(4) = [356,817,476,0] が m=6/9
     で同一、さらに m=33 の A_by_span から B(s) = A(s)/(33−s)
     を取ると 31·102 = 3162・30·1674 = 50220・29·1649 = 47821
     と EXACT。
   - **恒等式の再現: m=33 で T_key(33) = Σ_s (33−s)·B_key(s) が
     3 キー × comp 4 成分すべて EXACT**（counter223_B33.json・
     s=2..32 の完全 per-key per-comp B 表 + span 別類数）。
   なお counter223.js の出力 A_by_span[s] は (m−s)·B(s)
   （翻訳多重度込み）であり、T(m) = Σ_s A(s) はこの再編成に
   過ぎない。恒等式の非自明な内容は B(s) の m 非依存性と
   n = m − span の全数成立である。**B_key(s) = Δ²T_key(s+1)
   （出版 T 表 m=4..12 から s=4..8 の両キーで EXACT 照合・
   s=4 は T(3) = B(2) 埋め）**: K2081 が (1,3,3) で確立した
   A(s) = Δ²T(s+1) と同一の対象であり、階段分解
   T_key(m) = Σ_s (m−s)·B_key(s) は K2081 の恒等式の
   (2,2,3) 版として統一される（B(2) = 37/28/37・
   B(3) = 576/522/576・B(4) = 491/667/491・B(5) = 708/788/708・…）。
5. **稠密スパン支持と漸近**: m=33 でスパン 2..32 の全 31 値に
   クラス（隙間なし・span 別類数 26..4,830）。B(s) は平均的に
   概ね s とともに増加 → (1,3,3) と同型の稠密支持。
   T(2,2,3)(m)/m³ は 24.3 (m=12) → 29.74 (m=33) と緩やかに
   上昇 → **T = Θ(m³) 構造が (1,3,3) と同じ機構**。
   (1,2,3)（疎・8 幾何級数族・T = Θ(m²)）との対比で、7 点クラス
   2 種 ((1,3,3)・(2,2,3)) がともに稠密 Θ(m³) となり、
   疎/稠密の 3 点対比が完成。
6. **鏡映恒等**: T('2,2,3') = T('3,2,2')・comp 配列も一致が
   検証全点（m=4..12・33）で厳密。(2,3,2) は自己鏡映で値が独立。
7. **m=34 への反証可能な射影（旧類分のみ・厳密値）**: B 表から
   旧類（span ≤ 32）寄与は T(2,2,3)(34) = 1,068,798 + 94,050
   = **1,162,848**・T(2,3,2)(34) = 1,117,701 + 97,495
   = **1,215,196**（差分 = Σ_{s≤32} B_key(s) = m 非依存の
   スロープ）。ただし m=34 には新 span 33 の流入 B(33) ≥ 0 が
   加算されるため、全値は 1,162,848 + B(33)（キー別）。
   次回の counter223 m=34 run で恒等式ごと検証可能
   （span-33 類の A(33) = 1·B(33) が直接測定される）。

## エピステミック状態

- comp3 ≡ 0・ドライバー 3 分岐完備性は紙証明レベルの全称議論
  （counter133.js と同一の役割分担）。検証は有限（m=4..12・33）だが
  構造論証は全称。
- 階段分解・n = m − span・perU 類不変・類集合の固定性は
  「妥当 211 の翻訳不変性（等長変換）」に基づく構造論証 + 機械検証
  （m=6/9/33・75,895 類・共通キー 5,028 の per-visit 厳密一致）。
  ただしカウンターの類別けの完全性（内包妥当 211 を持つ全
  ユニオンが正確に 1 回計上）は m=4..12 の重い検証器との全点
  一致に依存し、全称機械証明ではない。
- B(s) の m 非依存性: s ≤ 8 は 3 点（m=6/9/33）で類別検証済み。
  9 ≤ s ≤ 32 は m=33 単点（構造論証が全称を支持）。T = Θ(m³) は
  経験則（m ≤ 33 の有限データ・全称主張しない。κ₃ の確定値は
  未確定）。
- m=33 の (2,2,3) 族値は三重検証（重い検証器 2 独立 walk バイト
  一致 + 構造カウンター EXACT）。m=4..12 は出版値と comp まで一致。
- 生クラスダンプ（m=33・70,867 類・約 8.2MB）は再生成可能のため
  省略: env MMIN=33 MMAX=33 DUMPCLASSES=<path> node counter223.js
  （約 7.2 分）。
- 11×11 空盤は UNKNOWN・verdicts 不消費・WIN/LOSS 裁定は chain
  owner 専限・check.py/build.py 未実行（repo checkout なし・慣例
  開示）・パソコン到達不可（scheduled task 実行）。

## 次の課題

1. counter223 m=34 run: 本項目 7 の射影（旧類分 1,162,848 /
   1,215,196 + span-33 流入 B(33)）の恒等式ごとの検証。
   A_by_span(34)[33] = B(33) の直接測定。
2. (2,3,3)（|u| = 8・8 点クラス）への同一スキーマ適用
   （K2081 次課題 3 の継続・211 候補・220 候補の構造導出が必要）。
   その後 (3,3,3)（9 点・comp3 が今度は構造的に可能かの判定含め）。
3. B(s) の偶奇構造・平均線形係数の解析的評価（K2073-K2075 密度
   定数手法の適用可能性）。A(s) = Θ(s) → κ₃ 定数の有限 m 外挿。
4. (2,2,3) の m⁻³/m⁻⁴ 階層帰属（K2076 の大クラス問題への
   寄与・contrib·m⁴ 軌跡の計算）。
