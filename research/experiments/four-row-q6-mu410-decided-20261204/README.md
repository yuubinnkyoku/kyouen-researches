# μ(4,10) = 16 の決定（プロファイル別2固定行探索・行ごと下限 {2,1,2,1}・Σ=6..15 全 332 構成排除）

作成: 2026-12-04。高速レーン。K1675（μ(4,11)=17・同機構の m=11 適用）の
直接継続で、行下限が行ごとに異なる盤への一般化。構成列挙を
σ多集合順列から行ごと下限付きタプル直列挙に置き換えたもの
（探索核心は不変・1 石行の需要機構と completion が新規に動く）。

## 主張

**μ(4,10) = 16**（q=6・4×10 盤・極大安全配置の最小サイズ）。
これにより **q=6 の μ 表は m=6..15 全確定**
（12,13,14,16,16,17,17,18,19,19・m≥16 は μ=20・K0302）。

- 上界 μ ≤ 16: 既刊の 16 石 witness（rows [2,3,4,5,6],[0],
  [1,3,4,5,8],[3,4,5,6,7]・profile (5,1,5,5)・
  four-row-q6-bounds-m10-m15-20261204 の best_witnesses）。本実験の独立
  幾何検証器（Fraction 厳密・カタログ不使用）で再検証 PASS（安全:
  6 点共円なし・行 ≤5、極大: 全 24 空セルブロック）。
- 下界 μ ≥ 16: 既刊の per-A 完全排除（four-row-q6-bounds-m10-m15-20261204・
  m=10 は行下限 {2,1,2,1}（外側行 ≥2・内側行 ≥1）・全 unknown=0）と
  行 ≤5（6 点共線の水平行排除）により、Σ ≤ 15 の極大安全配置の行構造は
  タプル (a0,a1,a2,a3)（a0,a3∈[2,5]・a1,a2∈[1,5]）に限り、プロファイルは
  Σ=6: (2,1,2,1)×1 / Σ=7: 4 / Σ=8: 10 / Σ=9: 20 / Σ=10: 33 / Σ=11: 46 /
  Σ=12: 56 / Σ=13: 60 / Σ=14: 56 / Σ=15: 46 の**全 332 構成**
  （Σ=6 が 2+1+2+1=6 で実現可能な最小Σ）。本実験はこの全 332 構成を
  完全列挙で排除した:
  - 合計 **1,296,775 ペア**を走査し quickfail 1,079,599 +
    探索完了排除 217,176・**unknown 0・witness 0**。
  - Σ=6・Σ=7 は全ペアが quickfail（searched 0）。
- Σ=16 は排除不要（16 石 witness が実在）。
- よって Σ ≤ 15 の極大安全配置は存在せず、**μ(4,10) = 16**。

## 手法（行ごと下限付き構成列挙・1 石行拡張）

K1672〜K1675 の機構をそのまま行ごと下限に一般化: 構成列挙を
「σ多集合の全順列」から「行ごと下限付きタプル直列挙」（外側行は
[2,5]・内側行は [1,5]）に置き換える。各構成でプロファイルの
**2本の最小行**（同サイズは低い行番号）を固定し、残る2行を
プロファイルの目標石数へ需要ベース分枝探索で充填する。

- **完全性**: 332 構成は行ごと下限を満たす全タプルをカバーし、
  各構成内では任意の該当プロファイル配置の2最小行がまさに固定行になる
  （K1672〜K1675 と同一の網羅議論・1 石行を含む固定行に拡張）。
- **安全性**: カタログ円 c（4×10 で 61 個の ≥6 点円）ごとに
  f[c] + a[c] ≤ 5。円は各水平行と ≤2 点で交わるため f[c] ≤ 4 は
  常に成立し NEED[c] = 5−f[c] ≥ 1（infeasible 分岐は発火しない・防御的）。
- **極大性**: 5 石未満の固定行の空セルは DFS の需要（**1 石行は需要 9 個**
  ・行ブロック不能・ブロック円 c は a[c] = NEED[c] ちょうど）・
  満杯固定行の空セルは自動ブロック・目標 <5 の自由行の空セルは
  充填完了時の completion check（**1 石自由行**を含む）。
- **quick check**: 各需要セルが f[c]+cntFree[c] ≥ 5 を満たす円を持たない
  ペアを即排除（全体の 83.2%・Σ=6/7 は 100%）。
- 実測: 332 構成の合計走査が約 12 秒（Node・1プロセス）。

## 検証スタック

1. **円カタログ較正**: 円生成（既刊 verbatim）が m=6..16 の既知 census
   17,24,35,46,61,76,95,114,137,162,191 と完全一致
   （search_mu410.js calib・m=10 は 61）。
2. **独立カタログ（m=10）**: 三点組→Fraction 外接円で再構築し
   Node カタログと**点集合として集合一致**（61 = 61・過不足 0・
   catalog_compare_m10.log・dump_catalog_node.js + compare_catalog.py）。
3. **正の対照（2 種・Node/Python 両実装で実行）**:
   - control10: m=10 16 石 witness を fix (0,1) = (満杯, 1石) で探索 →
     公表 witness 自身を再発見（Node 7 ノード / Python 6 ノード）。
     **1 石固定行の需要機構**（需要 9 個・行ブロック不能）を実走。
   - control10z: 同 witness を fix (2,3) = (満杯, 満杯)・需要ゼロ →
     自由行 (0,1) を targets (5,1) で充填 + 1 石行 completion で再発見
     （**fillLeafs 3,531 が Node と Python で完全一致**）。
4. **負の対照（m=11）**: 既刊 per-A 排除により m=11 は全行 ≥2 石なので、
   1 石行を含むプロファイルは m=11 では実現不可能。Σ=6..15 の全 332 構成
   （1 石行の固定ペア機構を含む）を m=11 で走査し
   **witness 0・unknown 0**（誤検出なし・μ(4,11)=17・K1675 と整合）。
5. **独立実装による全数検証（全 332 構成）**:
   - **Stage 2**: Python 独立実装（verify_stage10.py・コード共有なし）が
     Node の searched ペア**全件**（合計 217,176・332 構成すべて）を再探索し
     全て eliminated・witness 0・unknown 0・quickfail 0・other 0。
   - **Stage 1**: quickfail 分類の独立再計算を step=7 系統サンプル
     （332 構成・合計 200,195 ペア）で比較し Node の searched 集合と
     **不一致 0**（両方向）。
6. **幾何検証器**（verify_geometry.py・K1672〜K1675 実験と同一 bytes・
   Fraction 厳密・カタログ不使用）: m=10 16 石 witness PASS
   （1 石行を含む witness の初検証）。
7. **決定性**: 全 10 Σ 掃引を DUMP_SEARCHED 付きで不改変再実行し
   全統計 byte-identical（ms を除く）。searched ペア CSV（332 ファイル・
   合計約 3MB）は本体に同梱せず md5 を checksums.txt に記録し
   再生成コマンドで再現可能。

## 範囲と限界

- 行下限 {2,1,2,1} という帰着は出版済み per-A 排除の引用であり本実験で
  再証明しない。この前提が崩れれば Σ ≤ 15 に 0 石行を含む行構造が現れるが、
  m=10 では機械検証済み（unknown=0）。行 ≤5 は 6 点共線の水平行排除（自明）。
- Stage 1 は系統サンプル（step=7）。ただし Stage 2 が searched 全件
  （= quickfail を通過した全ペア）を独立再探索しており分類の両側をカバー。
- witness の最小性は保証しない（上界は「このサイズの極大が実在する」
  ことのみを主張）。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
- check.py/build.py は sandbox に repo 全体がなく未実行（慣例的開示）。

## 再現

```bash
node scripts/search_mu410.js calib                    # census m=6..16 全一致
node scripts/search_mu410.js control10                # m=10 witness 再発見 (1石固定行)
node scripts/search_mu410.js control10z               # m=10 witness 再発見 (需要ゼロ+1石行completion)
for s in 6 7 8 9 10 11 12 13 14 15; do node scripts/search_mu410.js run 10 $s; done   # 主走査
# 負の対照 (m=11・1石行プロファイルは m=11 で不可能):
for s in 6 7 8 9 10 11 12 13 14 15; do node scripts/search_mu410.js run 11 $s; done
# 独立検証:
python3 scripts/verify_stage10.py control10          # Python 独立実装の正の対照
python3 scripts/verify_stage10.py control10z
for s in 6 7 8 9 10 11 12 13 14 15; do
  np=$(node -e "console.log(require('./output/run_m10_s${s}.json').perms)")
  for p in $(seq 0 $((np-1))); do python3 scripts/verify_stage10.py stage2 $s $p; done
  for p in $(seq 0 $((np-1))); do python3 scripts/verify_stage10.py stage1 $s $p 7; done
done
node scripts/dump_catalog_node.js 10 output/catalog_node_m10.json
python3 scripts/compare_catalog.py 10 output/catalog_node_m10.json output/catalog_compare_m10.log
python3 scripts/verify_geometry.py output/w_m10_published16.json   # 上界 witness
# searched ペア CSV は DUMP_SEARCHED=<prefix> 付き run で決定的に再生成可能
# (md5 は output/checksums.txt)。
```

## ファイル

- `scripts/search_mu410.js` — プロファイル別2固定行探索器（行ごと下限付き
  構成列挙・行サイズ外側 {2..5}/内側 {1..5}・円生成は既刊 verbatim・
  calib/control10/control10z モード・DUMP_SEARCHED 対応）
- `scripts/verify_stage10.py` — Stage 1/2 独立検証器（独立実装・
  正の対照 2 種付き・m=10 カタログ 61 円 assert・行ごと下限付き構成列挙）
- `scripts/verify_geometry.py` — 幾何検証器（K1672〜K1675 実験と同一 bytes）
- `scripts/dump_catalog_node.js` — Node カタログの点集合ダンプ
- `scripts/compare_catalog.py` — Fraction 外接円カタログとの集合一致比較
- `output/summary_m10.json` — 332 構成の全統計・検証スタック要約
- `output/run_m10_s{6..15}.json` — m=10 全走査結果（10 ファイル・332 構成）
- `output/rerun_m10_s{6..15}.json` — 決定性再実行（byte-identical）
- `output/negctl_m11_s{6..15}.json` — m=11 負の対照（10 ファイル・332 構成）
- `output/catalog_node_m10.json` + `catalog_compare_m10.log` — Node カタログ
  と独立比較（61 = 61・集合一致）
- `output/stage1_m10.log` / `output/stage2_m10.log` — 独立検証結果（332 行）
- `output/w_m10_published16.json` + `verify_m10_published16.log` —
  上界 witness と幾何検証
- `output/checksums.txt` — 本体出力と searched ペア CSV（非同梱）の md5
