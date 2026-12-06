# μ(4,19)=15 の独立全再掃引（第二ホスト検証・単一セッション完走）

date: 2026-12-06
lane: 高速レーン（q=5 μ表・出版済み m19 Σ=14 掃引の独立再現）
status: computed（μ(4,19) = 15 の第二ホスト確認。新規の数学主張なし・出版済み結果の独立再現と記録強化）

## 位置づけ

`four-row-q5-mu-m19-s14-20261206/`（commit `82791052`）が出版した
**μ(4,19) = 15**（下界: Σ=14 全 10 構成・8,284,950 固定行ペアの完全排除。
上界: K1501 outer15 witness 15 石）に対する**独立な全再掃引**である。
本セッションは出版とは無関係に同じ結論に到達し（毎時並走タスクの別実行）、
重複出版を避けて本実験は第二ホスト検証として出版した。

本再掃引の出版レコードに対する付加価値:

1. **単一セッション・単一ホストで全 10 構成をフル再掃引**
   （出版版は 2 セッション協調で、かつ prev セッションの v1 ドライバ不具合で
   perms 4, 7, 9 の一部チャンクは JSONL レコードを紛失し `.log` 集計のみ残存）。
   本実験は**全 61 チャンクが完全な JSONL レコード**で、出版版で
   レコードが欠けていた perms 4, 7, 9 も記録レベルで完全である。
2. **nodes 総和（チャンキングに依存しない探索不変量）が出版値と厳密一致**:
   * perms 0..3: 出版 `summary_s14.json` の `nodes_sum_all_chunks` は
     prev+this 両ホストのフル走査の和（2 倍）なので、本ホスト単独値は
     出版値の半分と厳密一致（84,594,824 / 55,279,859 / 31,447,633 / 44,460,617）。
   * perms 5..9: 出版値と本ホスト値が**完全一致**
     （perm 5 は出版が prev [330000,938961) + this [0,330000) の分割被覆で
     その和が本ホストのフル走査と一致。perms 6,8 は出版が prev 単独・
     perms 7,9 は this 単独のフル走査で、いずれも本ホスト値と完全一致）。
   * perm 4: 出版値 49,841,634 は this のフル走査 + prev の紛失分 `.log`
     集計の和であるため本ホストのフル走査値 38,979,112 とは単純比較不可
     （`comparison_vs_published.json` の `relation` 参照）。
3. **補完的な検証カバレッジ**: stage2（独立 Python 再排除）は出版版が
   30,000 ペア × perms 0,1,5,9 であるのに対し、本実験は 60,000 ペア × perms 0,5
   （計 120,000 ペア・両プロファイル型）。決定性再実行は出版版が perm 9
   [300000,330000) であるのに対し perm 1 [0,200000) と perm 5 [0,100000)。

## 主張の再確認（本実験の結果）

* Σ=14 全 10 構成・**8,284,950 固定行ペアを完全排除**
  （unknown 0・witness 0・quickfail 0・reachedFill 0・nodes 総和 488,113,907）。
  (2,4,4,4) 型 4 構成（perms 0,4,7,9・各 662,796 ペア）+
  (3,3,4,4) 型 6 構成（perms 1,2,3,5,6,8・各 938,961 ペア）。
* よって μ(4,19) ≥ 15（Σ≤13 の既刊排除 `four-row-q5-mu-m19-20261205/` と併せ）。
* 上界 μ(4,19) ≤ 15 は出版済み K1501 outer15 witness（本実験でも
  controlW・幾何検証で 5/5 PASS・下記）。
* **μ(4,19) = 15 を第二ホストの独立全再掃引で確認**。

witness.jsonl は存在しない（witness 0・engine は発見時のみ書き出す）。

## 手法

出版済み探索器 `search_mu5.js`（**不改変**・m19 実験と同一）を
m=19・Σ=14 に適用。実行は PAIR_FROM/PAIR_TO チャンク分割
（`scripts/drive_s14.sh`・2 並列・abort 時自動半分割リトライ・.done 冪等管理）。
1 コマンド 290 秒 cap のため、タイムアウトしたチャンクは半分割して再実行した
（`output/aborts.txt`・`output/chunk_rc.log` に正直記録・親レンジの再実行で
完走したものは `.abort` マーカーのみ残存）。

## 検証（すべて PASS）

1. **較正（カタログ）** `output/verify/calib.json`:
   m=4..20 全一致（m=19: 434 円・内訳 5 点 152・6 点 266・8 点 16）。
2. **タイリング検証** `output/verify/tiling.txt`
   （出版実験の `verify_tiling.py` を**不改変**使用）:
   全 10 構成について本実験の 61 チャンクの区間和集合が
   [0, permPairs) を過不足なく被覆（union = 8,284,950・unknown 0・witnesses 0）。
   さらに重複なし検査（pairs 総和 == permPairs・各区間重複なし・全 10 構成）
   を README 出版時に実施済み（`merged_s14.json` の pairs == permPairs が記録）。
3. **出版値との一致** `output/verify/comparison_vs_published.json`:
   上記「位置づけ」2 の通り。pairs 総和 8,284,950・unknown 0・witness 0 が
   出版 `summary_s14.json` の grand と完全一致。
4. **陽性対照 controlW** 5/5 `output/verify/controlw_node.json`
   （witness は出版実験の `controlw_witnesses.jsonl` を不改変使用:
   m=15..18 の μ witness 4 件 + K1501 m=19 outer15 witness 1 件の
   2 最小行固定から探索器が witness 完了を再発見）。
5. **幾何検証** 5/5 `output/verify/controlw_geometric.json`
   （`verify_witness_q5.py`・カタログ不使用 Fraction 幾何で安全+極大を直接検証。
   m=19 上界 witness を含む）。
6. **stage2（独立 Python 再排除）** `output/verify/stage2_summary.json`:
   perms 0（(2,4,4,4) 型）・5（(3,3,4,4) 型）の searched 60,000 ペアずつ
   （計 120,000 ペア）を `verify_stage_q5.py`（Node とコード共有なし）で
   再探索し全件 eliminated・unknown 0・verdict PASS（12,000 ペア × 5 スライス × 2 perm）。
   dump CSV 2 件（md5 pin）とスライス結果 10 件を同梱。
7. **決定性** `output/verify/determinism.json`:
   perm 1 [0,200000) と perm 5 [0,100000) の再実行が元チャンクレコードと
   byte-identical（md5 `0c5a7d52…` / `d310fb0d…`・再実行レコード同梱）。
   レコード JSON にタイムスタンプなし。
8. **ホスト間一致（出版チャンクとの直接比較）**:
   出版実験の perms 0..3 について本ホストの nodes 総和が出版の両ホスト
   値（=出版値の半分）と厳密一致することは 3 で確認。
   チャンクレコードの byte 比較は出版版が perms 0..3 をチャンキング違いで
   完走しているため区間単位では不可（nodes 不変量で一致を確認）。

## 範囲と限界

有限機械列挙（q=5・m=19・Σ=14・全 10 構成・全ペア）。完全性は出版済み
E 特徴づけ（L4）と円カタログ（盤上 ≥5 点円・m=19 で 434 個）に依拠
（出版実験と同一の依拠構造）。本実験は独立再現であり新規数学主張なし。
Σ=15 witness 全数 census は範囲外（μ 決定に不要・出版実験と同じく
K1501 witness の検証のみ）。m=20 は open（別 kit `_fastlane-q5-m20-s14-kit/`
で Σ=14 掃引が進行中）。

check.py / build.py は本 sandbox では実施していない（repo 全体が
sandbox に無いため・慣例的開示）。

## 再現コマンド

```sh
node scripts/search_mu5.js calib                     # census m=4..20
# 1 chunk: perm P, pairs [FROM,TO)
OUT=output/chunks/pP_FROM_TO.jsonl PAIR_FROM=FROM PAIR_TO=TO \
  DUMP_WITNESS=output/witness.jsonl \
  node scripts/search_mu5.js run 19 14 P $((P+1))
python3 scripts/verify_tiling.py output/chunks       # tiling PASS
node scripts/search_mu5.js controlW output/controlw_witnesses.jsonl
python3 scripts/verify_witness_q5.py output/controlw_witnesses.jsonl
# stage2: dump then independent re-elimination
OUT=output/stage2/dump_p0.jsonl PAIR_FROM=0 PAIR_TO=60000 \
  DUMP_SEARCHED=output/stage2/s14p0_s14_p0 \
  node scripts/search_mu5.js run 19 14 0 1
SEARCHED_PREFIX=<csv prefix> RESULT_FILE=output/merged_s14.json \
  python3 scripts/verify_stage_q5.py stage2 19 14 0 <limit>
```

## ファイル

- `scripts/search_mu5.js` — 出版済み探索器（不改変）
- `scripts/verify_stage_q5.py` — 独立 Python 検証器（不改変）
- `scripts/verify_witness_q5.py` — カタログ不使用幾何検証器（不改変）
- `scripts/verify_tiling.py` — タイリング検証（出版実験のものを不改変使用）
- `scripts/drive_s14.sh` — 本セッションのチャンクドライバ
- `output/chunks/` — 全 61 チャンクレコード（単一ホスト・全 10 構成で
  [0, permPairs) の完全分割）
- `output/merged_s14.json` — 全 10 構成の統合統計
- `output/aborts.txt`, `output/chunk_rc.log` — abort・リトライの正直記録
- `output/controlw_witnesses.jsonl` — 陽性対照 witness 5 件（出版実験と同一）
- `output/verify/` — calib・tiling・controlW・幾何・stage2・決定性・出版比較
- `output/stage2/` — stage2 dump 2 件（CSV+md5）・スライス結果 10 件
- `output/determinism/` — 決定性再実行レコード 2 件
- `output/MANIFEST-sha256` — 全ファイルの sha256
