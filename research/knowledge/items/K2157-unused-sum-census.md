---
id: K2157
title: "列満杯証人の未使用ペア和の構造: (2,2)@8 完全特徴付け（証人ちょうど128個・未使用和 u ≡ 1 mod 4 の剛性・K2151 定理2はこの箱で鋭くない）+ 一般 slack パリティ Σuᵢ ≡ W(W+1)/2 (mod 2)（全称・紙証明・K2151 定理2の一般化）+ (2,2)@9/@10 の slack 構造完全列挙（パリティは必要だが十分でない・40/659 個のパリティ妥当集合が不達成）+ slack-1 箱の FORCE-U センサス（(2,3)@11・(2,4)@14・(2,5)@17 は全妥当 u 達成で完全決定・(3,4)@20 で u=1 を発見し K2152 の「u=17 一致は偶然か」に偶然と判定）"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 3d-box, column-full, pair-sum-budget, unused-sum, slack, parity, complete-enumeration, force-u-search, explicit-witness, cross-verification, ab-box]
aliases: [unused pair sum census, force-u search, (2,2)@8 mod 4 rigidity, general slack parity, reduced enumeration, slack structure census, unused sum rigidity]
relations:
- type: depends_on
  target: K2150
  note: 未使用和の定義域 W=2m−3 と slack s=W−3ab は K2150 定理A（ペア和予算補題）の枠組みに依拠。R4 の予算天井は K2150 定理Aの kᵢ≤3・ΣC(kᵢ,2)≤2m−3 の最大化として導出
- type: depends_on
  target: K2151
  note: 還元補題の中核は K2151 組分類補題（2+2 ⟺ ペア和一致・機械検証済み）。定理A（slack パリティ）は K2151 定理2（slack-1 パリティ u ≡ (3ab+1)(3ab+2)/2 mod 2）の一般 slack への拡張で、 slack-1 に特殊化すると一致
- type: related
  target: K2152
  note: K2152 未解決「(3,4) m=20 の2独立証人が同じ u=17 を持つことの説明」に回答: (3,4)@20 で u=1 の証人を発見（自然順 60,554 nodes）し、u=17 一致は偶然と判定。(2,3)@11・(2,4)@14・(2,5)@17 では全妥当 u が達成可能で u は (a,b,m) から決まらない
- type: related
  target: K1936
  note: 証人検証は K1936 系譜の独立2述語構成（Number Ptolemy + BigInt 有理数外心）で全文検査。還元列挙の例証人も同様
artifacts:
- path: research/experiments/ab-unused-sum-census-20261212/scripts/reduced_enum.js
  role: code
  note: (2,2) 還元空間の完全列挙器（m=8/9/10・128/9,968/190,720 証人・u 集合別計数・例証人付き）
- path: research/experiments/ab-unused-sum-census-20261212/scripts/absearch_u.js
  role: code
  note: FORCE-U 探索エンジン（absearch3.js に未使用和強制制約を追加した派生・生成手順は make_u_engine.js が再現・sha256 pin 済みの健全エンジン系譜）
- path: research/experiments/ab-unused-sum-census-20261212/scripts/absearch2_u.js
  role: code
  note: 別実装（absearch2.js 派生・葉の実装が異なる）。(2,2)@8 の u 判定で三方交差検査に使用
- path: research/experiments/ab-unused-sum-census-20261212/scripts/census_verify.js
  role: code
  note: 全 found 証人の全文両述語検証器（全 C(N,4) 組・ペア和単射・未使用和がちょうど {u}・slack パリティ検査）
- path: research/experiments/ab-unused-sum-census-20261212/scripts/census_summary.js
  role: code
  note: センサス状態の機械可読サマリ（found/complete-unsat/timeout-nonproven/not-attempted を区別）
- path: research/experiments/ab-unused-sum-census-20261212/output/reduced_enum_m8.json
  role: data
  note: (2,2)@8 完全列挙: 128 証人・u∈{1,5,9,13}・u 別計数 24/40/40/24・例証人・Σz 奇数の全称確認
- path: research/experiments/ab-unused-sum-census-20261212/output/reduced_enum_m9.json
  role: data
  note: (2,2)@9: 9,968 証人・191 達成集合（パリティ妥当 231 中 40 不達成）
- path: research/experiments/ab-unused-sum-census-20261212/output/reduced_enum_m10.json
  role: data
  note: (2,2)@10: 190,720 証人・2,449 達成集合（パリティ妥当 3,108 中 659 不達成）
- path: research/experiments/ab-unused-sum-census-20261212/output/census/
  role: data
  note: FORCE-U found 証人（出版時点スナップショット・(2,2)@8 4個・(2,3)@11 9個・(2,4)@14 13個・(2,5)@17 15個・(3,4)@20 1個）。全て両述語全文検査で違反 0・未使用和 == {u}
- path: research/experiments/ab-unused-sum-census-20261212/output/census_verify.jsonl
  role: data
  note: 全 found 証人 + 出版済み10証人 + 還元例証人の検査結果（ok=true・unused=={u}・slack パリティ違反 0）
- path: research/experiments/ab-unused-sum-census-20261212/output/census_summary.jsonl
  role: data
  note: センサス状態（timeout は timeout-nonproven として非証拠と明示）
---

## 主結果

B(a,b,m) 箱（x<a, y<b, z<m・3ab 点・各列3石）の列満杯飽和証人における
「未使用ペア和」（使用されなかったペア和の値・定義域 [1, W], W=2m−3）の
構造を決定する。slack s = W − 3ab。

### R1. (2,2)@8 の完全特徴付け（機械完全列挙による定理）

**B(2,2,8) の列満杯証人は（ラベル付き列順序で）ちょうど 128 個で、
未使用ペア和は u ∈ {1, 5, 9, 13}（u ≡ 1 mod 4）に限る。**
K2151 定理2（slack-1 パリティ: u 奇）はこの箱では鋭くなく、真の制約は
mod 4。u 別計数: u=1: 24, u=5: 40, u=9: 40, u=13: 24（高さ反転 z→7−z が
u→14−u を誘導し計数の対称を説明）。u ≡ 1 mod 4 ⟺ 全証人で高さ総和 Σz が
奇数（u = 91 − 2Σz・91 ≡ 3 mod 4）。

### 定理A（一般 slack パリティ・全称・紙証明）

slack s の列満杯証人の未使用和 u₁..u_s について
**Σuᵢ ≡ W(W+1)/2 (mod 2)**。
証明: 使用和の総和は各列で 2(z₁+z₂+z₃) の和ゆえ偶数。
Σ_{v=1..W} v − Σuᵢ = 偶数。∎
K2151 定理2（slack-1）の一般化。全 128+9,968+190,720 列挙証人と出版済み
10 証人（slack-3 の (2,7)@24 [8,33,42]・slack-2 の (3,5)@25 [14,46] を
含む）で機械確認・違反 0。

### R2. (2,2)@9, @10 の slack 構造完全列挙（初の完全 slack データ）

| m | W | slack | 証人総数 | 達成集合 | パリティ妥当 | 不達成 |
|---|---|---|---|---|---|---|
| 8 | 13 | 1 | 128 | 4 | 7 | 3（u=3,7,11・R1） |
| 9 | 15 | 3 | 9,968 | 191 | 231 | 40 |
| 10 | 17 | 5 | 190,720 | 2,449 | 3,108 | 659 |

**パリティは必要だが十分でない**——定理Aを超える構造制約が未使用和集合に
存在する（完全列挙による証明・最小箱での初の実証）。

### R3. slack-1 箱の FORCE-U センサス（未使用和 u を事前指定した証人探索）

FORCE-U モード（u を使う全オプションを事前除去）で飽和閾値レベルを直接
攻撃。各 u: 自然順 40〜65s → 未発見なら seed 1..5 × 40s。タイムアウトは
非証拠として明示記録。

| 箱 | 妥当 u | found | 完走 UNSAT | 結論 |
|---|---|---|---|---|
| (2,2)@8 | 7 | 4 | 3 | **完全決定 U={1,5,9,13}**（R1 と一致） |
| (2,3)@11 | 9 | 9 | 0 | **完全決定・全達成** |
| (2,4)@14 | 13 | 13 | 0 | **完全決定・全達成** |
| (2,5)@17 | 15 | 15 | 0 | **完全決定・全達成**（u=2,4,...,30） |
| (2,6)@20 | 19 | 0 | 0 | u=1,3,5 は natural+5 seeds 未発見（timeout・非証拠）・継続 |
| (3,4)@20 | 19 | 1（u=1） | — | u=19,35 は timeout（非証拠）・継続 |
| (4,4)@26 | 25 | 継続 | — | バックグラウンドセンサス継続中 |

- **帰結（K2152 未解決への回答）**: (3,4)@20 で u=1 の証人を発見（自然順
  60,554 nodes）。(2,3)@11・(2,4)@14・(2,5)@17 では妥当 u がすべて達成可能
  ⟹ u は (a,b,m) から決まらず、K2152 の m=20 での u=17 の2証人一致は
  **偶然**。一方 (2,2)@8 では u が剛的——「剛性か柔軟性か」は箱依存の
  新現象（ab=4 で剛・ab≥6 で完全柔軟という観察は実験的予想として区別）。
- 注意: 表の found は FORCE-U センサスの発見数。(2,6)@20 の u=21 は
  出版済み K2151 証人（pub_w_ab2x6_m20・pub_verify.jsonl で全文検査・
  unused=[21]）が既に達成している——センサスの「found 0」は
  「どの u も達成不能」を意味しない。
- 全 found 証人（出版時点 42 個）は census_verify.js で全 C(N,4) 組を両述語で
  全文検査し違反 0・未使用和がちょうど {u} を機械確認。

## 還元補題（(2,2) 箱・全称・紙証明）

(2,2) 箱では幾何制約が厳密に次の組合せ問題に還元される（K2151 組分類補題
に基づく）:

- 4 列は単位正方形の頂点。3+1・4+0 組は禁止になり得ない。
- 2+2 組: ペア和一致 ⟺ 共円 → ペア和単射で完全排除。
- 2+1+1 組: 足元共線必須だが正方形の 3 頂点は共線でない → 存在しない。
- 1+1+1+1 組: 共面 ⟺ 対角頂点で z_A+z_D = z_B+z_C。共面かつ共円 ⟺ 長方形
  ⟺ (h_A=h_B ∧ h_C=h_D) ∨ (h_A=h_C ∧ h_B=h_D)（辺平行列ペアの高さ共有）。

よって列満杯証人 ⟺「12 ペア和がすべて相異なる」+ C1: (A∩B=∅ ∨ C∩D=∅)
+ C2: (A∩C=∅ ∨ B∩D=∅)。この空間を完全列挙（reduced_enum.js）。
例証人 4 個（u=1,5,9,13）を両述語で全文検査し還元の健全性を機械確認
（census_verify.jsonl の reduced_ex エントリ）。

3 独立方法が同一判定: (i) 還元列挙（完全）、(ii) absearch3 派生
absearch_u.js（u∈{1,5,9,13} は SAT・u∈{3,7,11} は完走 UNSAT）、
(iii) absearch2 派生 absearch2_u.js（別実装・同一判定）。

## 証明と有限計算の区別

- 定理A（slack パリティ）・還元補題: **紙証明（全称）**。
- R1・R2 の証人数・u 集合: **有限完全列挙**（還元空間の全走査・健全・
  3 方法交差検査付き）。
- R3 の found: 明示証人の有限全検査（両述語・違反 0）。
- R3 の完走 UNSAT（(2,2)@8 の u=3,7,11）: 固定エンジンの探索空間の完全
  掃引（timeout なし）——ただし R1 の還元列挙が権威。
- R3 の timeout（(3,4)@20 の u=19,35 等）: **非証拠**（主張に使用しない・
  census_summary.jsonl で明示）。
- (2,6)@20・(4,4)@26 と (3,4)@20 残りのセンサスは継続中（次回アメンドで
  出版）。探索の失敗・未完は主張に使わない。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。WIN/LOSS 裁定は chain owner
  専限。check.py/build.py 未実行（repo checkout なし・scheduled task 実行で
  パソコン到達不可）。

## 未解決・次課題

1. (2,2)@8 の u ≡ 1 mod 4 剛性の「なぜ」: 剛性は補題 **L2**（Σz 偶数 ⟹
   ¬(C1∧C2)・完全空間 2,256 で機械検証済み・追記節参照）に局所化された。
   残るは **L2 の手証明**（4列×3高さの純組合せ論）。L1（恰好1列が
   パリティ単色）は紙証明済み。mod 4 剛性が他の箱・slack で現れるかは
   引き続き未解決（m=9/10 では剛性なし・(2,3)@11 等も剛性なし）。
2. (2,6)@20・(3,4)@20 残り・(4,4)@26 のセンサス完了（バックグラウンド
   継続中）。(2,6)@20 が全達成なら「ab≥6 で完全柔軟」の予想が強化。
3. m=9,10 の不達成 40/659 パリティ妥当集合の障害の構造説明。
4. slack ≥ 2 の箱の未使用和「集合」の FORCE-U 版（u 組の事前指定）への拡張
   （(2,7)@24 [8,33,42]・(3,5)@25 [14,46] が最初のターゲット）。
5. 剛性/柔軟性の境界: ab=4 で剛・ab≥6 で観測上柔軟（(2,2) と (2,3) の間に
   境界）。次点は (3,3)@15（ab=9・W=27・妥当 u 14 個）の slack-1 センサス
   と、slack ≥ 2 での剛性の有無。

## 追記（2026-12-12 04:0xZ・rigidity_lemma）: mod 4 剛性の3段階分解と L2 への局所化

R1 の u ≡ 1 mod 4 剛性を次の3段階に分解した（scripts/rigidity_lemma.js・
output/rigidity_lemma.json）:

1. **補題 L1（紙証明）**: (2,2)@8 の列満杯証人で u は奇（K2151 定理2の
   再導出: 列の奇ペア和の個数はパリティ単色列で 0・混合列（2+1）で 2 なので
   使用奇数和の総数は偶数。[1,13] に奇数値は7個・u が偶なら使用奇数は
   7 個で矛盾）。さらに使用偶数和は 6 個すべてで、列の偶ペア和個数は
   単色列で 3・混合列で 1 なので 3t + (4−t) = 6 ⟹ **t = 1: 4列のうち
   恰好1列がパリティ単色（高さすべて偶数またはすべて奇数）**。
   全 128 証人で機械確認（witnessesByU の other=0）。
2. **補題 L2（完全有限検証・剛性の本体）**: ペア和単射（P1）のみを満たす
   4列×3高さ構成の完全空間（2,256 個）を Σz 奇偶 × (C1, C2) で交叉分類
   すると **Σz 偶数 ⟹ ¬(C1 ∧ C2)**——z0 × (C1=1 ∧ C2=1) は 0 個。
   交叉表: z0: (0,0)=208, (0,1)=112, (1,0)=112, (1,1)=0・
   z1: (0,0)=576, (0,1)=560, (1,0)=560, (1,1)=128。
3. **帰結: P1 + C1 + C2 ⟹ Σz 奇数 ⟹ u = 91 − 2Σz ≡ 1 (mod 4)**。
   R1 の剛性の本体は L2——「和単射を満たす4列で Σz が偶なら幾何禁止条件
   C1・C2 の両方は必ず崩れる」という純組合せ命題に局所化された
   （手証明は未解決・完全空間 2,256 の機械検証で確定。元の 56⁴ 全走査
   より大幅に小さい明快な空間）。
4. 単色列タイプと u の断面（全128証人）: u=1 は OOO 16/EEE 8・u=5 は
   EEE 24/OOO 16・u=9 は OOO 24/EEE 16・u=13 は EEE 16/OOO 8
   （高さ反転 z→7−z が u→14−u・EEE↔OOO を誘導し完全対称。
   単色列タイプは u を決めない）。
5. m=9/10 では達成集合の Σu mod 4 が 0 と 2 の両方を取る（Σz 両パリティ）
   ——mod 4 剛性は slack=1 かつ (2,2) 幾何（C1/C2 の正方形構造）に特有。
   (2,3)@11 等の他の slack-1 箱は全 u 達成で剛性なし（R3）——L2 の対応
   物は非自明な幾何（正方形の対角構造）に依存する。

## 追記2（2026-12-12 04:1xZ・prefix-isolation）: 出版 (2,6)@20 証人は半径4で u 孤立

出版済み K2151 証人 pub_w_ab2x6_m20（u=21）の最初の k 列を ABSEARCH_PREFIX で
固定し、残り列を FORCE-U 探索で完走させた（scripts/prefix_isolation.sh・
output/prefix_isolation.json・output/prefix_isolation/）:

- **k=8（残り4列自由）: 妥当な全 u ≠ 21 で完走 UNSAT**（非自明ターゲット
  u=13,25,29,33 は 10〜12 nodes の完全掃引・他の u は prefix 自身のペア和
  との自明衝突）。すなわち**最初の8列をこの証人と共有する列満杯証人は
  すべて u=21**（完全有限検証・timeout なし）。
- k=5（残り7列）: u=33 も完走 UNSAT（139,108 nodes）・u=21 は同一証人を
  82,846 nodes で再発見。u=13,25,29 は 55s timeout（非証拠・公開済み結果の
  区分に従い主張しない）。
- full replay（k=12）は 12 nodes で u=21 を再現（prefix 機構の健全性確認）。
- 含意: (2,6)@20 の証人空間は (2,5)@17（15値全部が自然順で数分以内に発見）
  と比べて**著しく疎**——census の u=1,3,5,7 の timeout（非証拠）と整合的。
  (2,6)@20 の u スペクトラムの全域判定は未解決のまま（u=21 達成のみ確定）。
