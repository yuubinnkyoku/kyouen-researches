# μ(4,13) = 18 の決定（プロファイル別2固定行探索・Σ=12..17 全 66 構成排除）

作成: 2026-12-04。高速レーン。K1672（μ(4,14)=19・一般化2不足行探索）の
直接の派生で、m=13 では行下限が 3 石になるため固定行の石数をプロファイル
に一般化したもの。

## 主張

**μ(4,13) = 18**（q=6・4×13 盤・極大安全配置の最小サイズ）。

- 上界 μ ≤ 18: 既刊の 18 石 witness（rows [0,1,4],[2,4,7,9,10],
  [1,3,4,7,10],[2,3,6,7,9]・profile (3,5,5,5)・
  four-row-q6-bounds-m10-m15-20261204）。本実験の独立幾何検証器
  （Fraction 厳密・カタログ不使用）で再検証 PASS（安全: 6 点共円なし・
  行 ≤5、極大: 全 34 空セルブロック）。
- 下界 μ ≥ 18: 既刊の per-A 完全排除（four-row-q6-bounds-m10-m15-20261204・
  m=13 は全行 ≥3 石・全 unknown=0）により Σ ≤ 17 の行構造は行サイズ
  {3,4,5}（行 ≤5 は 6 点共線の水平行排除）に限り、プロファイルは
  Σ=12: (3,3,3,3)×1 / Σ=13: {3,3,3,4}×4 / Σ=14: {3,3,4,4}×6+{3,3,3,5}×4 /
  Σ=15: {3,3,4,5}×12+{3,4,4,4}×4 / Σ=16: {3,3,5,5}×6+{3,4,4,5}×12+
  (4,4,4,4)×1 / Σ=17: {3,4,5,5}×12+{4,4,4,5}×4 の**全 66 構成**。
  本実験はこの全 66 構成を完全列挙で排除した:
  - 合計 **10,981,113 ペア**を走査し quickfail 8,747,391 +
    探索完了排除 2,233,722・**unknown 0・witness 0**。
  - 全構成で**充填フェーズ到達 0**（reachedFill=0・nodes max 34・
    sum 7,729,446）。全ペアが需要ベース DFS 内で排除された。
- Σ=18 は排除不要（18 石 witness が実在）。
- よって Σ ≤ 17 の極大安全配置は存在せず、**μ(4,13) = 18**。

## 手法（プロファイル別2固定行探索）

K1672 の一般化2不足行探索をさらに一般化: プロファイルの**2本の最小行**
（同サイズは低い行番号・arrangementOf）を固定し、残る2行をプロファイルの
目標石数（targets）へ需要ベース分枝探索で充填する。

- **完全性**: 66 構成はサイズ多集合の全順序をカバーし、各構成内では
  任意の該当プロファイル配置の2最小行がまさに固定行になる
  （固定行の部分集合対を全列挙）。自由行の配置は安全性
  （各円 c で f[c]+a[c] ≤ 5）・需要充足・充填完了時の completion check
  のもとで網羅的に列挙され、実在する極大安全配置の自由石集合は
  必ずその探索経路に現れる（K1672 と同一の議論・3/4/5 石固定行に拡張）。
- **安全性**: カタログ円 c（4×13 で 114 個の ≥6 点円）ごとに
  f[c] + a[c] ≤ 5。円は各水平行と ≤2 点で交わるため f[c] ≤ 4 は
  常に成立し NEED[c] = 5−f[c] ≥ 1（infeasible 分岐は発火しない・防御的）。
- **極大性**:
  - 5 石未満の固定行の空セルは**円ブロック必須**: DFS の需要として分枝
    （ブロック円 c は a[c] = NEED[c] ちょうど）。満杯固定行の空セルは
    自動ブロック（行に 6 石目は 6 共線）。
  - 目標が 5 石未満の自由行の空セルは充填完了時点で **completion check**。
- **quick check**: 各需要セルが f[c]+cntFree[c] ≥ 5 を満たす円を持たない
  ペアを即排除（全体の 79.7%）。
- 実測: m=13 は 66 構成の合計走査が約 80 秒（Node・1プロセス）。

## 検証スタック

1. **円カタログ較正**: 円生成（既刊 q48_q6_exclusion.js 系譜から verbatim）
   が m=6..16 の既知 census 17,24,35,46,61,76,95,114,137,162,191 と完全一致
   （search_mu413.js calib・m=13 は 114）。
2. **独立カタログ（m=13）**: 三点組→Fraction 外接円の全然別手法で再構築し
   Node カタログと**点集合として集合一致**（114 = 114・過不足 0・
   catalog_compare_m13.log）。
3. **正の対照（3 種・Node/Python 両実装で実行）**:
   - control13: m=13 18 石 witness を fix (0,1) = (3石, 満杯) で探索 →
     公表 witness 自身を再発見（Node 10 ノード / Python 11 ノード）。
     3 石固定行の需要機構を実地確認。
   - control13z: 同 witness を fix (2,3) = (満杯, 満杯)・需要ゼロ →
     自由行 (0,1) を targets (3,5) で充填 + 3 石行 completion で再発見
     （**fillLeafs 122,446 が Node と Python で完全一致**）。
   - control10z: m=10 (4,5,5,4) 18 石 witness を fix (1,2) = (満杯, 満杯)・
     需要ゼロ → 充填 (4,4) + 両行 completion で再発見
     （**fillLeafs 133 が両実装で完全一致**）。
4. **負の対照（m=14）**: 既刊 per-A 排除により m=14 は全行 ≥4 石なので、
   3 石行を含むプロファイルは m=14 では実現不可能。Σ=12 (3,3,3,3)・
   Σ=13 {3,3,3,4}・Σ=14 {3,3,4,4}+{3,3,3,5}・Σ=15 {3,3,4,5}+{3,4,4,4} の
   全 31 構成を m=14 で走査し **witness 0・unknown 0**（誤検出なし・
   μ(4,14)=19 と整合）。
5. **独立実装による全数検証（全 66 構成）**:
   - **Stage 2**: Python 独立実装（Fraction 外接円カタログ・frozenset 状態・
     itertools 選択肢・コード共有なし）が Node の searched ペア**全件**
     （合計 2,233,722・66 構成すべて）を再探索し全て eliminated・
     witness 0・unknown 0・quickfail 0・other 0。
   - **Stage 1**: quickfail 分類の独立再計算を step=7 系統サンプル
     （66 構成・合計 1,577,576 ペア）で比較し Node の searched 集合と
     **不一致 0**（両方向）。
6. **幾何検証器**（verify_geometry.py・K1672 実験と同一 bytes・
   Fraction 厳密・カタログ不使用）: m=13 18 石 witness PASS。
7. **決定性**: 全 6 Σ 掃引を DUMP_SEARCHED 付きで不改変再実行し
   全統計 byte-identical（ms を除く）。searched ペア CSV（66 ファイル・
   合計約 16MB）は本体に同梱せず md5 を checksums.txt に記録し
   再生成コマンドで再現可能。

## 範囲と限界

- μ(4,13)=18 の主張は「既刊 per-A 排除（m=13・全 unknown=0）により
  全行 ≥3 石」という帰着に依存する（本実験で再証明はしない・出版済み
  機械検証結果を引用）。行 ≤5 は 6 点共線の水平行排除（自明）。
- Stage 1 は系統サンプル（step=7）。ただし Stage 2 が searched 全件
  （= quickfail を通過した全ペア）を独立再探索しており分類の両側をカバー。
- witness の最小性は保証しない（上界は「このサイズの極大が実在する」
  ことのみを主張）。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
- check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。

## 再現

```bash
node scripts/search_mu413.js calib                    # census m=6..16 全一致
node scripts/search_mu413.js control13                # m=13 witness 再発見 (3石固定行)
node scripts/search_mu413.js control13z               # m=13 witness 再発見 (需要ゼロ+completion)
node scripts/search_mu413.js control10z               # m=10 witness 再発見 (需要ゼロ+両行completion)
for s in 12 13 14 15 16 17; do node scripts/search_mu413.js run 13 $s; done   # 主走査
# 負の対照 (m=14・3石行プロファイルは m=14 で不可能):
for s in 12 13 14 15; do node scripts/search_mu413.js run 14 $s; done
# 独立検証:
python3 scripts/verify_stage13.py control13           # Python 独立実装の正の対照
python3 scripts/verify_stage13.py control13z
python3 scripts/verify_stage13.py control10z
for s in 12 13 14 15 16 17; do
  np=$(node -e "console.log(require('./output/run_m13_s${s}.json').perms)")
  for p in $(seq 0 $((np-1))); do python3 scripts/verify_stage13.py stage2 $s $p; done
  for p in $(seq 0 $((np-1))); do python3 scripts/verify_stage13.py stage1 $s $p 7; done
done
python3 scripts/verify_geometry.py output/w_m13_published18.json   # 上界 witness
# searched ペア CSV は DUMP_SEARCHED=<prefix> 付き run で決定的に再生成可能
# (md5 は output/checksums.txt)。
```

## ファイル

- `scripts/search_mu413.js` — プロファイル別2固定行探索器（円生成は既刊
  verbatim・calib/control/run モード・DUMP_SEARCHED 対応）
- `scripts/verify_stage13.py` — Stage 1/2 独立検証器（独立実装・
  正の対照 3 種付き・m=13 カタログ 114 円 assert）
- `scripts/verify_geometry.py` — 幾何検証器（K1672 実験と同一 bytes）
- `output/summary_m13.json` — 66 構成の全統計・検証スタック要約
- `output/run_m13_s{12..17}.json` — m=13 全走査結果（6 ファイル・66 構成）
- `output/rerun_m13_s{12..17}.json` — 決定性再実行（byte-identical）
- `output/negctl_m14_s{12..15}.json` — m=14 負の対照（4 ファイル・31 構成）
- `output/catalog_node_m13.json` + `catalog_compare_m13.log` — Node カタログ
  と独立比較（114 = 114・集合一致）
- `output/stage1_m13_*.log` / `output/stage2_m13_*.log` — 独立検証結果
  （Stage 2 全 66 構成・Stage 1 サンプル）
- `output/w_m13_published18.json` + `verify_m13_published18.log` —
  上界 witness と幾何検証
- `output/checksums.txt` — 本体出力と searched ペア CSV（非同梱）の md5
