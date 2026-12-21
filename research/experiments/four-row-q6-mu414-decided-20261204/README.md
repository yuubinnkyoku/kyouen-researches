# μ(4,14) = 19 の決定（一般化2不足行探索・Σ=16/17/18 全排除）

作成: 2026-12-04。高速レーン。K1669（μ(4,15)=19・2不足行探索）の直接の派生。

## 主張

**μ(4,14) = 19**（q=6・4×14 盤・極大安全配置の最小サイズ）。

- 上界 μ ≤ 19: 既刊の 19 石 witness（rows [0,1,2,3],[1,3,8,10,12],
  [3,5,6,8,10],[4,5,6,7,9]・four-row-q6-bounds-m10-m15-20261204）。
  本実験の独立幾何検証器（Fraction 厳密・カタログ不使用）で再検証 PASS
  （安全: 6 点共円なし・行 ≤5、極大: 全 37 空セルブロック）。
- 下界 μ ≥ 19: 既刊の per-A 完全排除（four-row-q6-bounds-m10-m15-20261204・
  m=14 は全行 ≥4 石・全 unknown=0）により Σ ≤ 18 の行構造は
  Σ=16: (4,4,4,4) / Σ=17: {5,4,4,4} の4順序 / Σ=18: {5,5,4,4} の6順序
  （行 ≤5 は 6 点共線の水平行排除）に限る。本実験は**この全 11 構成を
  完全列挙で排除**した:
  - 全 11 構成 × C(14,4)² = 1,002,001 ペア = **11,022,011 ペア**を走査し
    quickfail 7,789,144 + 探索完了排除 3,232,867・**unknown 0・witness 0**。
  - Σ=18 の (4,5,5,4) 構成（fix [0,3]）は K1669 の m=14 実行と
    全統計値が完全一致（quickfail 874,351・searched 127,650・
    nodes max 25・sum 440,927・ヒストグラム全一致）= 相互再現。
- よって Σ ≤ 18 の極大安全配置は存在せず、**μ(4,14) = 19**。

## 手法（一般化2不足行探索）

K1669 の機構を一般化: プロファイルの2本の不足行（4 石）を固定し、
残る2行を目標石数（targets・満杯=5 または 4）へ需要ベース分枝探索で充填する。

- **安全性**: カタログ円 c（4×14 で 137 個の ≥6 点円）ごとに
  f[c] + a[c] ≤ 5（f = 固定行の石数、a = 自由行の石数）。
  円は2つの水平行と各 ≤2 点で交わるため f[c] ≤ 4 は常に成立し
  NEED[c] = 5−f[c] ≥ 1。
- **極大性**:
  - 固定不足行の空セル（各行 10）は**円ブロック必須**（行 4 石 < 5）:
    DFS の需要として分枝（ブロック円 c は a[c] = NEED[c] ちょうど）。
  - 満杯行（5 石）の空セルは自動ブロック（行に 6 石目は 6 共線）。
  - **自由不足行**（Σ=16/17 に登場）の空セルは充填完了時点で
    **completion check**: 各空セルを含むカタログ円 c で f[c]+a[c] = 5 の
    ものが存在するかを充填リーフごとに検査（全充填をバックトラックで
    列挙し、1 つでも PASS すれば witness）。
- **quick check**: 各需要セルが f[c]+cntFree[c] ≥ 5 を満たす円を持たない
  ペアを即排除。
- 11 構成の内訳: Σ=16 は fix [0,1]・targets (4,4)・completion 両行の 1 通り。
  Σ=17 は満杯行位置 4 通り（各 fix 2 本の不足行・targets (5,4) または (4,5)）。
  Σ=18 は不足行ペア C(4,2)=6 通り（targets (5,5)・completion なし）。
- 実測: 全構成で全ペアが DFS 内で排除され**充填フェーズ到達 0**
  （reachedFill=0・nodes max 26）。m=14 は 1 構成あたり 7〜14 秒。

## 検証スタック

1. **円カタログ較正**: 円生成（既刊 q48_q6_exclusion.js 系譜から verbatim）
   が m=6..16 の既知 census 17,24,35,46,61,76,95,114,137,162,191 と完全一致。
2. **独立カタログ**: 三点組→Fraction 外接円（同心円は中心+半径²で分離）の
   全然別手法で再構築し m=10/14/15 で Node カタログと**点集合として集合一致**
   （61/137/162・過不足 0）。m=14 の内訳は 6 点円 126 + 8 点円 11（=m−3）。
   開発中に同心円マージバグ（key が中心のみ）を発見・修正
   （m=14 で 101 円の取りこぼし→0）。
3. **正の対照**:
   - m=10 の (4,5,5,4) 18 石 witness（K1669）を fix (0,1)=(4,満杯)・
     free (2,3)=(5,4) で探索 → 公表 witness 自身を再発見
     （Node 7 ノード・fillLeafs 25 / Python 独立実装 16 ノード・fillLeafs 199）。
     この構成は DFS+充填+completion check の全経路を実際に通す。
   - 公表 m=15 19 石 witness を fix (0,3) で探索 → 公表 witness を再発見
     （19 ノード・K1669 の正の対照と同一の値）。
4. **負の対照**: m=15（既刊で内側行が常に満杯 ⇒ Σ ≤ 18 の極大は
   (4,5,5,4) に限る）で同じ 10 構成（Σ=16 a0・Σ=17 a0-a3・Σ=18 a1-a5）を
   全走査し **witness 0・unknown 0**（μ(4,15)=19 と整合・誤検出なし）。
5. **独立実装による全数検証（m=14・全 11 構成）**:
   - **Stage 2**: Python 独立実装（Fraction 外接円カタログ・frozenset 状態・
     itertools 選択肢・独自充填ルーチン・コード共有なし）が
     Node の searched ペア**全件**（合計 3,232,867）を再探索し
     全て eliminated・witness 0・unknown 0・quickfail 0。
   - **Stage 1**: quickfail 分類の独立再計算が s16a0 は**全ペア**
     （1,002,001）で、他 10 構成は step=7 系統サンプル
     （各 143,143 ペア・合計 1,431,430）で Node の searched 集合と
     **不一致 0**（両方向）。
6. **幾何検証器**（verify_geometry.py・公表 verify_mu415.py と同一 bytes・
   Fraction 厳密・カタログ不使用）: m=14 19 石 witness・m=10 18 石 witness
   とも PASS。
7. **決定性**: s16a0 の不改変再実行で全統計 byte-identical（ms を除く）・
   searched ペア CSV も再生成で一致。searched CSV（合計約 40MB）は本体に
   同梱せず sha256 を checksums.txt に記録し再生成コマンドで再現可能。
8. **内部整合**: 同一 fix ペアの構成（s16a0/s17a2/s17a3/s18a1 はいずれも
   fix [0,1]）は quickfail/searched 集合が完全一致（同一 CSV sha256）。
   fix [0,2] と fix [1,3]（水平反射で互いに移る）は searched 数が一致
   （113,676）・fix [0,1] と fix [2,3] も一致（325,391）= 反射対称性の
   機械的な裏付け。

## 範囲と限界

- μ(4,14)=19 の主張は「既刊 per-A 排除（m=14・全 unknown=0）により
  全行 ≥4 石」という帰着に依存する（本実験で再証明はしない・出版済み
  機械検証結果を引用）。行 ≤5 は 6 点共線の水平行排除（自明）。
- Stage 1 は s16a0 のみ全ペア・他は系統サンプル（step=7）。ただし
  Stage 2 が searched 全件（= quickfail を通過した全ペア）を独立再探索
  しており、s16a0 の全ペア検証と合わせて分類の両側をカバーする。
- m=10..13 の μ 境界は本実験では変わらない。μ(4,13) の決定には
  Σ=13..18（行 ≥3 の m=13 では 3 石行を含む全プロファイル）の
  排除が必要で、本実験の一般化機構の直接の次候補。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
- check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。

## 再現

```bash
node scripts/search_mu414.js calib                    # census m=6..16 全一致
node scripts/search_mu414.js control10                # m=10 witness 再発見 (completion 経路)
node scripts/search_mu414.js control15                # m=15 公表 witness 再発見
node scripts/search_mu414.js run 14 16 0               # Σ=16 (4,4,4,4)
for a in 0 1 2 3; do node scripts/search_mu414.js run 14 17 $a; done   # Σ=17
for a in 0 1 2 3 4 5; do node scripts/search_mu414.js run 14 18 $a; done  # Σ=18
# 負の対照 (m=15):
for spec in "16 0" "17 0" "17 1" "17 2" "17 3" "18 1" "18 2" "18 3" "18 4" "18 5"; do
  set -- $spec; node scripts/search_mu414.js run 15 $1 $2; done
# 独立検証:
python3 scripts/independent_catalog.py                 # カタログ集合一致 m=10/14/15
python3 scripts/verify_stage12.py control10           # Python 独立実装の正の対照
for spec in "16 0" "17 0" "17 1" "17 2" "17 3" "18 0" "18 1" "18 2" "18 3" "18 4" "18 5"; do
  set -- $spec; python3 scripts/verify_stage12.py stage2 14 $1 $2; done  # searched 全件
python3 scripts/verify_stage12.py stage1 14 16 0      # Stage 1 全ペア
python3 scripts/verify_stage12.py stage1 14 17 0 7    # Stage 1 サンプル (他構成も同様)
python3 scripts/verify_geometry.py output/w_m14_published19.json   # 上界 witness
# searched ペア CSV は DUMP_SEARCHED=<file> 付き run で決定的に再生成可能
# (sha256 は output/checksums.txt)。
```

## ファイル

- `scripts/search_mu414.js` — 一般化2不足行探索器（円生成は既刊 verbatim）
- `scripts/dump_catalog.js` — Node カタログの JSON ダンプ（独立比較用）
- `scripts/independent_catalog.py` — 独立カタログ（Fraction 外接円・集合一致検査）
- `scripts/verify_stage12.py` — Stage 1/2 独立検証器（独立実装・正の対照付き）
- `scripts/verify_geometry.py` — 幾何検証器（公表 verify_mu415.py と同一 bytes）
- `output/summary_m14.json` — 11 構成の全統計と合計
- `output/run_m14_s{16,17,18}_a*.json` — m=14 全走査結果（11 ファイル）
- `output/negctl_m15_s*_a*.json` — m=15 負の対照（10 ファイル）
- `output/catalog_node_m{10,14,15}.json` — Node カタログ
- `output/stage1_m14_*.log` / `output/stage2_m14_*.log` — 独立検証結果（22 ファイル）
- `output/w_m14_published19.json` + `verify_m14_published19.log` — 上界 witness と幾何検証
- `output/w_m10_4554.json` + `verify_m10_witness.log` — 正の対照 witness と幾何検証
- `output/rerun_m14_s16_a0.json` — 決定性再実行
- `output/checksums.txt` — searched ペア CSV（非同梱）の sha256
