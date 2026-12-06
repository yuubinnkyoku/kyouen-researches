# 4×m・q=5 μ表の完結: μ(4,20)=15 の決定（Σ≤13 + Σ=14 完全排除・表は m=4..22 で完結）

date: 2026-12-06
lane: 高速レーン（q=5 μ表の最後の未確定幅 m=20 の決定・m19-s14 実験の続き）
status: computed（μ(4,20) = 15。q=5 の μ(4,m) 表は m=4..22 で完結）

## 主張

4×m 盤・q=5（禁止配置: 同一円・同一直線上の 5 点）における極大安全配置の
最小サイズ μ(4,m) の m=20 の値:

**μ(4,20) = 15**。

* 下界: Σ=0..13 全 610 構成・**15,164,513 固定行ペアを完全排除**
  （unknown 0・witness 0・タイリング完全・本実験で統合記録を初出版）。
  さらに Σ=14 全 10 構成・**11,479,800 固定行ペアを完全排除**
  （unknown 0・witness 0・タイリング完全・本実験）。よって μ(4,20) ≥ 15。
* 上界: 15 石 witness `s4x20q5_rowY3`（profile (4,4,4,3)・rows
  `[[7,8,12,13],[4,5,6,14],[2,7,9,11],[1,4,19]]`・出典
  four-six-row-q4-q5-witness-search-20261114・kissat SAT）。
  m21-m22 実験で第三系統（カタログ不使用 Fraction・verify_witness_q5.py）
  により安全+極大を再検証済み PASS。よって μ(4,20) ≤ 15。

**q=5 の μ(4,m) 表は m=4..22 で完結**:
8, 8, 8, 9, 10, 11, 11, 12, 12, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16
（m=4..22。m=15..22 で μ = 13 + ⌊(m−15)/2⌋ が成立。
m ≥ 23 は M_{4,5} 前線と同じ問題〔K0857/K1197 scope〕で
全称キャップ μ ≤ 16〔K1730〕のみ確定済み）。

Σ=14 の構成は行キャップ 4（K1501 L1）から exactly 10 個:
(2,4,4,4) 型 4 構成（perm 0,4,7,9・各 920,550 ペア）と
(3,3,4,4) 型 6 構成（perm 1,2,3,5,6,8・各 1,299,600 ペア）。
Σ=0..13 の 610 構成のペア数は output/summary_s0_13.json 参照
（m19 実験の 610 構成と同一集合で m=20 のペア数に拡大）。

## 手法

出版済み探索器 `search_mu5.js`（K1677 系譜のプロファイル別 2 固定行探索の
q=5 移植・m19/m19-s14 実験と同一・**不改変**・sha256 は MANIFEST 参照）を
m=20 に適用。実行は PAIR_FROM/PAIR_TO チャンク分割
（1 コア cgroup のためシングルプロセス・.done マーカーで冪等・
毎時並走セッション間で協調）。

* Σ=0..13: 構成別チャンク（kit `_fastlane-q5-m20-kit/`・queue 610 行・
  複数セッションで完了・2026-12-06 07:04 UTC 完了・151 チャンク記録 +
  abort 5 件は分割リトライで被覆・区間タイリング PASS）。
* Σ=14: perm 別 100,000 ペアチャンク（kit `_fastlane-q5-m20-s14-kit/`・
  118 チャンク・**3 セッション協調**で完了: 2026-12-06 早朝セッションが
  perms 0,4,7,9（(2,4,4,4) 型）と perms 1,2,3 を完走・本セッションが
  残り perms 5,6,8 を完走。.done マーカーで冪等・環境リセットをまたいで
  単一チャンクの重複なし・全チャンク rc=3（no-witness 完走））。

## 検証（多系統）

* タイリング: Σ=14 は全 10 perm のチャンク区間が [0, permPairs) を
  過不足なく被覆（verify_m20.py tiling14）。Σ≤13 は全 610 (σ,perm) 组の
  区間が [0, permPairs) を過不足なく被覆（verify_m20.py tiling0_13）。
* 統合: Σ=14 は pairs 総和 11,479,800 == 全 permPairs 和・unknown 0・
  witness 0・searched == eliminated == pairs（verify_m20.py summary14）。
  チャンキングに依存しない探索不変量 nodes 総和は **681,613,211**
  （perm 別: 108,705,818 / 81,860,892 / 43,853,409 / 65,104,575 /
  57,352,563 / 108,529,381 / 43,366,565 / 31,635,081 / 82,229,679 /
  58,975,248・perms 0..9・将来の cross-host 再掃引の照合対象）。
  Σ≤13 は pairs 総和 15,164,513・unknown 0・witness 0
  （verify_m20.py summary0_13）。
* controlW: m=15..19 の μ witness 5 件を Node 探索器が再発見
  （output/controlw_node.json・5/5・output/controlw_witnesses.jsonl）。
* 幾何検証: controlW 5 witness はカタログ不使用 Fraction で安全+極大を
  直接検証（output/controlw_geometric.txt・5/5）。m=20 上界 witness
  s4x20q5_rowY3 は m21-m22 実験で第三系統により PASS 済みに加え
  本セッションでも再検証 PASS（output/witness_verify_m20.txt）。
* stage2: 独立 Python 実装（verify_stage_q5.py・Node とコード非共有）で
  Σ=14 の標本ペア（perm 0 = (2,4,4,4) 型・perm 1 = (3,3,4,4) 型・各 30,000
  ペア）を再探索し全件 eliminated
  （output/stage2_s14_p0.txt・output/stage2_s14_p1.txt）。
* 決定性: Σ=14 の代表チャンク 2 件（perm 0・perm 1 の [0,100000)）の
  再実行が byte-identical（output/determinism_s14.txt）。
  追加で本セッション完走チャンク 2 件（perm 5 [0,100000)・
  perm 8 [1200000,1299600)）の再実行も byte-identical
  （output/determinism_s14_addendum.txt・3 セッション分のチャンクを被覆）。
* Σ≤13 統合: 全 610 (σ,perm) 组の区間タイリング PASS・ペア総和
  15,164,513・unknown 0・witness 0
  （output/tiling0_13.txt・output/summary0_13.txt・verify_m20.py）。
* calib/census: m=20 カタログ 487 円（5 点 168・6 点 302・8 点 17・
  7 点円 0）が K1641 公表値と一致（kit STATUS.md 記録・census モード・
  決定セッションでも再実行し同一値・addendum 記録）。

## 範囲と限界

有限機械列挙（q=5・4×20・Σ≤14 の全構成の完全排除 + 15 石 witness）。
μ(4,20)=15 は両側から厳密。m=20 のサイズ 16 クラス（安全な満行配置）は
K1730（m ≥ 7 で存在・ブロック構成）と独立に存在するが μ には影響しない。
Σ=15 の全数 census は未実施（μ 決定には上界 witness の存在確認のみが
必要・幾何検証済み）。m ≥ 23 は本実験の scope 外。
check.py / build.py は本 sandbox では実施していない（repo 全体が
sandbox に無いため・慣例的開示）。

## 再現コマンド

```sh
node scripts/search_mu5.js calib 20          # catalog census (487 circles)
node scripts/search_mu5.js run 20 14 0 1     # Sigma=14 perm 0 full range
PAIR_FROM=0 PAIR_TO=100000 OUT=rec.jsonl node scripts/search_mu5.js run 20 14 1 2
python3 scripts/verify_m20.py tiling14  <m20s14 chunk dir>
python3 scripts/verify_m20.py summary14 <m20s14 chunk dir>
python3 scripts/verify_stage_q5.py stage2 20 14 <perm>   # with SEARCHED_PREFIX
python3 scripts/verify_witness_q5.py output/witness_upper15_m20.jsonl
```

## ファイル

- `scripts/search_mu5.js` — 探索器（m19-s14 実験と不改変・sha256 一致）
- `scripts/verify_stage_q5.py` — 独立 Python 検証器（同上）
- `scripts/verify_witness_q5.py` — カタログ不使用幾何検証器（同上）
- `scripts/verify_m20.py` — タイリング・統合検証（本実験用）
- `scripts/make_result.py` — stage2 用 result 構築（本実験用）
- `scripts/batch.sh` — Σ≤13 掃引ドライバ（出典記録・kit パスを含む）
- `scripts/drive_m20s14.sh` / `scripts/master_s14.sh` — Σ=14 掃引ドライバ（出典記録）
- `scripts/finish_battery.sh` — 検証 battery（出典記録）
- `output/summary_s0_13.json` — Σ=0..13 統合統計（610 構成・15,164,513 ペア）
- `output/summary_s14.json` — Σ=14 統合統計（10 perm・11,479,800 ペア）
- `output/tiling_s14.txt` / `output/summary_s14.txt` — Σ=14 タイリング・統合記録
- `output/tiling0_13.txt` / `output/summary0_13.txt` — Σ≤13 タイリング・統合記録
- `output/chunks_s14_manifest.txt` — Σ=14 チャンク記録一覧（118 件）
- `output/chunks_s14/` — Σ=14 チャンク JSONL 記録（118 件・1 チャンク 1 行）
- `output/chunks_s0_13_manifest.txt` — Σ≤13 チャンク記録一覧（151 件）
- `output/chunks_s0_13/` — Σ≤13 チャンク JSONL 記録（151 件）
- `output/stage2/` — stage2 標本ダンプと result（perm 0/1・各 30,000 ペア）
- `output/controlw_node.json` / `output/controlw_geometric.txt` — controlW 5/5
- `output/controlw_witnesses.jsonl` — controlW 対象 witness（m=15..19）
- `output/witness_upper15_m20.jsonl` — 上界 witness（m21-m22 実験と同一）
- `output/witness_verify_m20.txt` — 上界 witness 幾何検証記録
- `output/stage2_s14_p0.txt` / `output/stage2_s14_p1.txt` — stage2 独立再排除
- `output/determinism_s14.txt` — 決定性再実行記録
- `output/determinism_s14_addendum.txt` — 決定性追加（本セッション分チャンク・calib 再実行）
- `output/MANIFEST-sha256` — 全ファイルの sha256
