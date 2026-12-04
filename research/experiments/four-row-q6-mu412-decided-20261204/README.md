# μ(4,12) = 17 の決定（プロファイル別2固定行探索・Σ=8..16 全 221 構成排除）

作成: 2026-12-04。高速レーン。K1673（μ(4,13)=18・プロファイル別2固定行探索）の
直接の派生で、行下限が 2 石になるよう σ多集合の下限を 3→2 に拡張したもの。

## 主張

**μ(4,12) = 17**（q=6・4×12 盤・極大安全配置の最小サイズ）。

- 上界 μ ≤ 17: 既刊の 17 石 witness（rows [0,10],[0,3,4,7,10],
  [0,1,4,7,10],[1,2,3,6,9]・profile (2,5,5,5)・
  four-row-q6-bounds-m10-m15-20261204 の best_witnesses）。本実験の独立
  幾何検証器（Fraction 厳密・カタログ不使用）で再検証 PASS（安全:
  6 点共円なし・行 ≤5、極大: 全 31 空セルブロック）。
- 下界 μ ≥ 17: 既刊の per-A 完全排除（four-row-q6-bounds-m10-m15-20261204・
  m=12 は全行 ≥2 石・全 unknown=0）により Σ ≤ 16 の行構造は行サイズ
  {2,3,4,5}（行 ≤5 は 6 点共線の水平行排除）に限り、プロファイルは
  Σ=8: (2,2,2,2)×1 / Σ=9: {2,2,2,3}×4 / Σ=10: {2,2,2,4}×4+{2,2,3,3}×6 /
  Σ=11: {2,2,2,5}×4+{2,2,3,4}×12+{2,3,3,3}×4 / Σ=12: {2,2,3,5}×12+
  {2,2,4,4}×6+{2,3,3,4}×12+(3,3,3,3)×1 / Σ=13: {2,2,4,5}×12+{2,3,3,5}×12+
  {2,3,4,4}×12+{3,3,3,4}×4 / Σ=14: {2,2,5,5}×6+{2,3,4,5}×24+{2,4,4,4}×4+
  {3,3,3,5}×4+{3,3,4,4}×6 / Σ=15: {2,3,5,5}×12+{2,4,4,5}×12+{3,3,4,5}×12+
  {3,4,4,4}×4 / Σ=16: {2,4,5,5}×12+{3,3,5,5}×6+{3,4,4,5}×12+(4,4,4,4)×1 の
  **全 221 構成**。本実験はこの全 221 構成を完全列挙で排除した:
  - 合計 **5,894,757 ペア**を走査し quickfail 4,979,784 +
    探索完了排除 914,973・**unknown 0・witness 0**。
- Σ=17 は排除不要（17 石 witness が実在）。
- よって Σ ≤ 16 の極大安全配置は存在せず、**μ(4,12) = 17**。

## 手法（プロファイル別2固定行探索・2 石行拡張）

K1673 の機構をそのまま行サイズ {2,3,4,5} に拡張（σ多集合の下限 3→2 のみ
変更・探索核心は不変）: プロファイルの**2本の最小行**（同サイズは低い行番号）
を固定し、残る2行を目標石数へ需要ベース分枝探索で充填する。

- **完全性**: 221 構成はサイズ多集合の全順序をカバーし、各構成内では
  任意の該当プロファイル配置の2最小行がまさに固定行になる
  （K1672/K1673 と同一の網羅議論・2 石行を含む固定行に拡張）。
- **安全性**: カタログ円 c（4×12 で 95 個の ≥6 点円）ごとに
  f[c] + a[c] ≤ 5。円は各水平行と ≤2 点で交わるため f[c] ≤ 4 は
  常に成立し NEED[c] = 5−f[c] ≥ 1（infeasible 分岐は発火しない・防御的）。
- **極大性**: 5 石未満の固定行の空セルは DFS の需要（2 石行は需要 10 個）・
  満杯固定行の空セルは自動ブロック・目標 <5 の自由行の空セルは
  充填完了時の completion check。
- **quick check**: 各需要セルが f[c]+cntFree[c] ≥ 5 を満たす円を持たない
  ペアを即排除（全体の 84.5%）。
- 実測: 221 構成の合計走査が約 40 秒（Node・1プロセス）。

## 検証スタック

1. **円カタログ較正**: 円生成（既刊 verbatim）が m=6..16 の既知 census
   と完全一致（search_mu412.js calib・m=12 は 95）。
2. **独立カタログ（m=12）**: 三点組→Fraction 外接円で再構築し
   Node カタログと**点集合として集合一致**（95 = 95・過不足 0・
   catalog_compare_m12.log）。
3. **正の対照（2 種・Node/Python 両実装で実行）**:
   - control12: m=12 17 石 witness を fix (0,1) = (2石, 満杯) で探索 →
     公表 witness 自身を再発見。**2 石固定行の需要機構**（需要 10 個）
     を実走。
   - control12z: 同 witness を fix (2,3) = (満杯, 満杯)・需要ゼロ →
     自由行 (0,1) を targets (2,5) で充填 + 2 石行 completion で再発見
     （**fillLeafs 452,409 が Node と Python で完全一致**）。
4. **負の対照（m=13）**: 既刊 per-A 排除により m=13 は全行 ≥3 石なので、
   2 石行を含むプロファイルは m=13 では実現不可能。Σ=8..12 の全 66 構成
   （(2,2)/(2,3) 固定ペア機構を含む）を m=13 で走査し
   **witness 0・unknown 0**（誤検出なし・μ(4,13)=18 と整合）。
5. **独立実装による全数検証（全 221 構成）**:
   - **Stage 2**: Python 独立実装（verify_stage12m.py・コード共有なし）が
     Node の searched ペア**全件**（合計 914,973・221 構成すべて）を再探索し
     全て eliminated・witness 0・unknown 0・quickfail 0・other 0。
   - **Stage 1**: quickfail 分類の独立再計算を step=7 系統サンプル
     （221 構成・合計 864,017 ペア）で比較し Node の searched 集合と
     **不一致 0**（両方向）。
6. **幾何検証器**（verify_geometry.py・K1672/K1673 実験と同一 bytes・
   Fraction 厳密・カタログ不使用）: m=12 17 石 witness PASS。
7. **決定性**: 全 9 Σ 掃引を DUMP_SEARCHED 付きで不改変再実行し
   全統計 byte-identical（ms を除く）。searched ペア CSV（221 ファイル・
   合計約 7MB）は本体に同梱せず md5 を checksums.txt に記録し
   再生成コマンドで再現可能。
8. **相互再現**: Σ=16 (4,4,4,4) 構成は K1672 と同一構成（fix [0,1]・
   m=12 は C(12,4)²=245,025 ペア）・Σ=12 (3,3,3,3)・Σ=13 {3,3,3,4}・
   Σ=14 の {3,3,3,5}/{3,3,4,4}・Σ=15 の {3,3,4,5}/{3,4,4,4}・
   Σ=16 の {3,3,5,5}/{3,4,4,5} は K1673 の m=13 掃引と同じ機構の
   m=12 版として機構の継続性を確認。

## 範囲と限界

- μ(4,12)=17 の主張は「既刊 per-A 排除（m=12・全 unknown=0）により
  全行 ≥2 石」という帰着に依存する（本実験で再証明はしない・出版済み
  機械検証結果を引用）。行 ≤5 は 6 点共線の水平行排除（自明）。
- Stage 1 は系統サンプル（step=7）。ただし Stage 2 が searched 全件
  （= quickfail を通過した全ペア）を独立再探索しており分類の両側をカバー。
- witness の最小性は保証しない（上界は「このサイズの極大が実在する」
  ことのみを主張）。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
- check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。

## 再現

```bash
node scripts/search_mu412.js calib                    # census m=6..16 全一致
node scripts/search_mu412.js control12                # m=12 witness 再発見 (2石固定行)
node scripts/search_mu412.js control12z               # m=12 witness 再発見 (需要ゼロ+completion)
for s in 8 9 10 11 12 13 14 15 16; do node scripts/search_mu412.js run 12 $s; done   # 主走査
# 負の対照 (m=13・2石行プロファイルは m=13 で不可能):
for s in 8 9 10 11 12; do node scripts/search_mu412.js run 13 $s; done
# 独立検証:
python3 scripts/verify_stage12m.py control12          # Python 独立実装の正の対照
python3 scripts/verify_stage12m.py control12z
for s in 8 9 10 11 12 13 14 15 16; do
  np=$(node -e "console.log(require('./output/run_m12_s${s}.json').perms)")
  for p in $(seq 0 $((np-1))); do python3 scripts/verify_stage12m.py stage2 $s $p; done
  for p in $(seq 0 $((np-1))); do python3 scripts/verify_stage12m.py stage1 $s $p 7; done
done
python3 scripts/verify_geometry.py output/w_m12_published17.json   # 上界 witness
# searched ペア CSV は DUMP_SEARCHED=<prefix> 付き run で決定的に再生成可能
# (md5 は output/checksums.txt)。
```

## ファイル

- `scripts/search_mu412.js` — プロファイル別2固定行探索器（行サイズ
  {2,3,4,5}・円生成は既刊 verbatim・calib/control12/control12z モード・
  DUMP_SEARCHED 対応）
- `scripts/verify_stage12m.py` — Stage 1/2 独立検証器（独立実装・
  正の対照 2 種付き・m=12 カタログ 95 円 assert）
- `scripts/verify_geometry.py` — 幾何検証器（K1672/K1673 実験と同一 bytes）
- `output/summary_m12.json` — 221 構成の全統計・検証スタック要約
- `output/run_m12_s{8..16}.json` — m=12 全走査結果（9 ファイル・221 構成）
- `output/rerun_m12_s{8..16}.json` — 決定性再実行（byte-identical）
- `output/negctl_m13_s{8..12}.json` — m=13 負の対照（5 ファイル・66 構成）
- `output/catalog_node_m12.json` + `catalog_compare_m12.log` — Node カタログ
  と独立比較（95 = 95・集合一致）
- `output/stage1_m12_*.log` / `output/stage2_m12_*.log` — 独立検証結果
- `output/w_m12_published17.json` + `verify_m12_published17.log` —
  上界 witness と幾何検証
- `output/checksums.txt` — 本体出力と searched ペア CSV（非同梱）の md5
