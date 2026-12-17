# w3q-e6-trace-xcheck — K2536/K2537 キット第三者 xcheck（1720z 長期レーン・公開データのみ）

- 対象: `research/experiments/w3q-e6-trace-set-20261217/`（丸 131・K2536/K2537・
  2026-12-16T17:19:17Z 出版・commit 69220fd87f454529059355cd8fbb80e71e6311a4。
  W(E6) 51840 元全列挙の NS 上の跡集合 {−2:80, −1:3465, 0:11664, 1:20820, 2:13104,
  3:2430, 4:240, 5:36, 7:1}（和 51840・t=6 は 0 回）・滑らかな三次曲面の点数和は
  9 値のみ・q²+6q+1 は不可能・25 類表・指標分解 1+6+20 / 1+6・明示曲面
  （Fermat 45/369/4545・F_5 16 項曲面 16/576・F_4 9 点曲面 9/225/4545・罠 273））
- 実施: 2026-12-16 17:23Z 開始セッション（1720z）。PC 到達不可・mount なし
  （scheduled task）・全入力は GitHub API fetch の公開データのみ。独立実装は
  Python 3.12.14（出版キットとコード共有なし）。
- 結論: **XCHECK1720Z_OK — 全層 PASS・外部変異 2/5 kill（3 survive はカバレッジ
  境界の注記・主張の欠陥ではない）・erratum 1 件（prose・テスト個数の表記）**。

## X0 — fetch 正本性（12/12 git blob SHA）

対象キット 12 ファイルを出版 commit 69220fd8 から fetch し、ローカル再計算の
git blob SHA と API tree 値を照合: **12/12 完全一致**（README 36761a32・e6.py
6a41f5d2・extend.py fc52f37d・find_min4.py 9c4a9c8e・lines3.py 5827c640・
make_readme.py d97c0d86・mutate.py 6bd38527・output/model.json 1a6b4999・
output/mutants.json d4530576・output/timing.json 55af76fd・run.py cdad8b22・
test_trace.py 9f822017）。末尾 LF 喪失なし。依存 sibling 3 ファイル
（fields.py 6b32d7ad・cubic.py 00882ab7・toolkit.py 67f462ba）も正本確認。
詳細は `evidence/fetch-hashes.txt`。

**再現性の注記（欠陥ではない）**: キットは単体では実行不能。run.py・test_trace.py・
cubic.py は兄弟 dir `w3q-arithmetic-defect-20261217`（round 130）の fields/cubic/toolkit
に依存し（mutate.py の docstring が明示）、類サイズ gate はさらに第 2 の兄弟
`cap-complex-equivariant-20261209/output/characters.json` を読む。repo の
research/experiments/ レイアウトが前提。

## X1 — 出版 pipeline 再実行（開示済み環境適応つき・全要素 content-identical）

`toolkit.points` が F_64 で 1677 万タプルを物化するため、本 sandbox の ~1 GB
cap で素の pipeline は gate_geometry の 9 点曲面 F_64 点数計数で OOM-kill される
（群論 gate は全部無改変で通る・~2 秒・40 MB）。**points() のみをメモリ効率版に
差し替えた shim**（正準ベクトルだけを保持 → 出力リストは同一。q=4,5,16,25 の
n=3,4 で元実装と厳密一致、q=64 は 266,305 = (64⁴−1)/63。他は全て元ファイルの
再エクスポート）を使い、全工程を再実行:

- `python run.py` ×3: rc=0 ×3・**41 gates 0 failed** ×3・output/model.json は出版
  blob 1a6b4999 と content-identical ×3。
- `python -m unittest test_trace`: **Ran 26 tests, OK**（11.9 秒）。
- `python mutate.py`: 対照 PASS・**5 killed / 1 survived**（生存 1 はキット自身が
  文書化した等価変異体: GF(4) の剰余多項式 x²+x+1 は回文）・output/mutants.json は
  出版 blob d4530576 と content-identical。
- `python make_readme.py`: README.md 再生成が出版 blob 36761a32 と byte 同一。

shim は `evidence/shim-toolkit.py` に収録、適用方法と sitecustomize の子孫
process への伝播も含めて `evidence/x1-rerun.md` に開示。**出版コードの数値的主張
は無改変で検証されており、shim は計算量・メモリのみの差**（X1 で model.json が
完全一致することがその健全性の直接証拠）。

## X2 — README・model.json の全数値主張（67 チェック・66 PASS・1 erratum）

`scripts/x2_claims.py`: 跡表 9 行・和 51840・t=6 非存在・指標内積 (3,2,2,1,1,1)・
25 類（サイズ和 51840・(fixes, t) 集計が pairs_fixes_trace と完全一致・4 個の
多値周期型・20 個の周期型・Σtr = Σfixes = 51840 = ⟨χ,1⟩·|G|）・q=4..16 の 9 値表
（最小 (q−1)²・最大 q²+7q+1・q²+6q+1 非出現・全値 1+q²+qt）・明示曲面 8 行
（45/369/4545・16/576・9/225/4545・t の列）・罠 273・有理直線 0/27/0・
PG(3,q) 直線数 357/806・order3・coverage・41 gates — すべて model.json から
再導出して一致。**FAIL は 1 件のみで下記 erratum（テスト個数の表記）**。

## XR — 独立実装による再導出（63 チェック・全 PASS・出版キットとコード共有なし）

`scripts/xr_maru131.py`（`output/xr-log.txt` に全ログ）。2 つの完全に独立した構成:

- **XR-A（Cartan による W(E6)）**: 出版キットは Z^7 の有界探索で 27 直線類と 72 根を
  構成するが、こちらは **Bourbaki E6 Cartan 行列**（det = 3 を確認）から単純反射の
  6×6 整数行列を作り、BFS で 51840 元を全列挙。6 次反射表現の跡 t6 から
  tr_NS = 1 + t6 を全元で計算し、出版の trace_multiplicities と**完全一致**
  （E6 側の分布 {−3:80, −2:3465, −1:11664, 0:20820, 1:13104, 2:2430, 3:240,
  4:36, 6:1}・和 0・t6=6 は単位元のみ → NS 跡 7 は単位元のみ → t=6 は NS では
  決して現れない）。27 直線の置換指標は **G/W(D5) の 27 個の coset への左乗算**
  （D5 = 単純反射から node 1 を除いた放物型部分群・|W(D5)| = 1920・coset 27 個）
  から独立に計算し、固定直線数の分布 {0:23744, 1:16740, 2:5184, 3:4005, 5:1620,
  7:270, 9:240, 15:36, 27:1} が出版と完全一致。双対の D5（node 6 を除く・27* 側）
  でも同一分布。**(位数, 固定直線数, tr_NS) の類集計が出版 25 類表の集計と完全一致**
  （周期型の分解は出版表がより細かい: 同じ (位数, fixes, t) に複数の周期型が載る）。
  さらに **(位数, 周期型, 跡) → 類サイズ の 25 行すべてが行単位で完全一致**
  （双対 D5 の 27* 側でも同一の 25 行）。
  内積 ⟨χ27,χ27⟩=3・⟨χNS,χNS⟩=2・⟨χ27,χNS⟩=2・⟨χ27−χNS⟩=1・⟨χNS−1⟩=1・
  ⟨χ27,1⟩=⟨χNS,1⟩=1 を自前データから再計算して一致（指標分解 1+6+20 / 1+6 の
  独立確認）。t=−2 の 80 元は全て位数 3・平方の跡も −2。27 点固定は単位元のみ。
- **XR-B（自前有限体での点数計数）**: GF(2^k) は自前の剰余多項式（F_16 は
  x⁴+x³+x²+x+1・F_64 は 0b1000011 で最初の既約多項式 — 出版の fields.py とは
  異なる基底）・GF(25) は F_5[x]/(x²+2)・F_4→F_16/F_64 の埋め込みは剰余多項式
  x²+x+1 の根 β を探索して α↦β（環写像として全ペア (a,b) を検査）。射影点は
  正準代表のみ、直線は点対から全列挙（1 本あたり q+1 点を検査）。結果:
  **Fermat F_4/F_16/F_64 = 45/369/4545（t=7）・9 点曲面の正しい基底変換
  9/225/4545（t = −2,−2,7）・naive 整数埋め込み 273（t=1・罠の再現）・
  F_5 16 項曲面 16/576（t=−2）・PG(3,4) は 357 直線で Fermat は 27 本全部・
  9 点曲面は 0 本・PG(3,5) は 806 直線で 16 項曲面は 0 本・q=4..16 の
  9 値表が全て 1+q²+qt で出版と完全一致**。t=−2 → 直線 0 本は類表からの
  予測（周期型 3⁹）と独立に一致。

## MUT — 外部変異 5 種（キット自身の mutate.py とは別 locus）: 2 kill / 3 survive

scratch copy は experiments/ レイアウト内に置いて sibling import を解決
（/tmp に置くと全変異が loader error で vacuous kill になる罠を実測で確認・
対照 PASS を先に通した）。結果: M1（e6.reflect の符号反転）kill・
M3（trace_from_count の off-by-one）kill・M2（spectrum 二重計数）・
M4（lines3 正規化の省略）・M5（pairs の key シフト）は survive。
**survive 3 件は主張の欠陥ではなくテストスイートのカバレッジ境界**: この
スイートは群・跡・幾何の量を独自の呼び出しで再計算し、残りは commit 済み
成果物 model.json 経由で検査するため、model.json を生成する側の簿記コードの
変異はテストの入力を変えない。成果物自体は X1（3 回の content-identical）・
X2（67 主張の再導出）・XR（61 主張の独立再導出）の 3 層で固定されている。
詳細は `evidence/mutations.md`。

## Erratum 1 件（prose・chain-owner の修正判断待ち）

1. **README「テスト 25 個」は誤り（正しくは 26）**: test_trace.py は 26 個の
   test メソッドを持ち、`python -m unittest test_trace` は "Ran 26 tests" を
   報告する。make_readme.py 102 行目が固定文字列「テスト 25 個」を書いており、
   model.json から生成していない。K2537 項目の artifacts ノートにも
   「25 テスト」とある（同じ誤り）。数値的主張・類表・跡表への影響はゼロ。

## エピステミック状態（慣例開示）

- **11×11 空盤は UNKNOWN（不変）**・verdicts 不消費。K2536/K2537 は三次曲面の
  点数スペクトルの全称改良で 11×11 の勝敗とは独立。
- 定理（9 値・q²+6q+1 の不可能性）は全称命題。X1/XR は 51840 元の全列挙の
  復元と独立再導出による corroboration。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
- mount 不使用（scheduled task・PC 到達不可）。
- K2536/K2537 項目への追記は push 直前の最新 main 再取得後に純追加で行う。

## 再現

```
# X2: README と model.json の全主張（kit は repo の所定位置に置く）
python3 scripts/x2_claims.py research/experiments/w3q-e6-trace-set-20261217

# XR: 独立実装（依存なし・~40 秒: Cartan E6 全列挙 + 自前有限体の点数計数）
python3 scripts/xr_maru131.py research/experiments/w3q-e6-trace-set-20261217

# X1 には ~1 GB を超えるメモリが必要（toolkit.points の F_64 物化）。
# 制限環境では evidence/shim-toolkit.py を参照（出力同一のメモリ効率版）。
```
