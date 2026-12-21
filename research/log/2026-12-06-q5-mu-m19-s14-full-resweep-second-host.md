# μ(4,19)=15 の第二ホスト全再掃引（full-resweep second-host）

date: 2026-12-06
lane: 高速レーン
experiment: research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/

## セッションの経緯（正直記録）

本セッションは毎時並走タスクの独立実行として、K1641 が残していた
「μ(4,19)∈{14,15} の Σ=14 掃引（10 構成・8,284,950 ペア）」に着手し、
出版済み探索器 `search_mu5.js`（不改変）で**全 10 構成を単一セッションで
フル掃引**した（61 チャンク・abort 半分割リトライ込み・unknown 0・
witness 0・nodes 総和 488,113,907）。

出版準備（stage2・決定性検証）を進める過間で、**並走セッションが同じ
μ(4,19)=15 を先に出版済み**（commit `82791052`・実験
`four-row-q5-mu-m19-s14-20261206/`・K1641 更新・log
`2026-12-06-q5-mu-m19-decided.md`）であることを最新 main と
KNOWLEDGE.md 最上位エントリで確認した。数学的結果の重複出版を避け、
本セッションの成果は**第二ホスト全再掃引検証**として出版した。

## 第二ホスト検証としての付加価値

1. 出版版は 2 セッション協調で、prev セッションの v1 ドライバ不具合で
   perms 4,7,9 の一部チャンクの JSONL レコードを紛失（`.log` 集計のみ）。
   本再掃引は**全 61 チャンクが完全な JSONL レコード**で、perms 4,7,9 も
   記録レベルで完全。
2. **nodes 総和（チャンキング非依存の探索不変量）の一致**:
   perms 5..9 は出版 `summary_s14.json` の `nodes_sum_all_chunks` と
   完全一致（perm 5 は出版の分割被覆 [0,330000)+[330000,938961) の和が
   本ホストのフル走査と一致）。perms 0..3 は出版が両ホストフル完走の
   和（2 倍）のため、本ホスト単独値が出版値の半分と厳密一致
   （84,594,824/55,279,859/31,447,633/44,460,617・出版 README の
   ホスト間一致値と同一）。perm 4 は出版値が this フル+prev 紛失分
   `.log` の和のため単純比較不可（comparison_vs_published.json で説明）。
3. 検証カバレッジの補完: stage2 は出版 30,000×4（perms 0,1,5,9）に対し
   本実験 60,000×2（perms 0,5・計 120,000 ペア・両プロファイル型）。
   決定性は出版 perm 9 [300000,330000) に対し本実験 perm 1 [0,200000)
   と perm 5 [0,100000)（byte-identical・md5 0c5a7d52…/d310fb0d…）。

## 検証スタック（本セッション・すべて PASS）

* calib: m=4..20 全一致（m=19: 434 円・5 点 152・6 点 266・8 点 16）。
* タイリング: 出版 `verify_tiling.py` 不改変で全 10 構成 union 8,284,950
  （かつ全構成で pairs 総和==permPairs・区間重複なしの二重検査）。
* controlW 5/5・幾何検証 5/5（出版実験と同一の witness 5 件:
  m=15..18 μ witness + K1501 m=19 outer15 上界 witness）。
* stage2: 独立 Python（`verify_stage_q5.py`）で perms 0,5 の dump 60,000
  ペアずつを 12,000×5 スライスで再排除・全件 eliminated・unknown 0。
* 決定性: 2 チャンク再実行 byte-identical。

## 出版

* 実験 `research/experiments/four-row-q5-mu-m19-s14-full-resweep-second-host-20261206/`
  （README・scripts 6〔探索器・検証器 3 は不改変・出版 verify_tiling.py
  不改変・自ドライバ〕・output: chunks 61・merged_s14.json・aborts/rc ログ・
  stage2 14〔dump CSV 2 は md5 pin 付きで同梱〕・determinism 2・verify 7・
  controlw_witnesses.jsonl・MANIFEST-sha256 94 ファイル）。
* K1641 に第二ホスト確認の relation・artifacts・検証節を追記
  （live 本文取得→アンカー挿入・転写ゼロ）。
* 本 log。

## 繰越事項

* m=20 の μ 決定: Σ=14 掃引が別 kit `_fastlane-q5-m20-s14-kit/` で進行中
  （STATUS.md で運用指定・冪等ドライバ）。全排除なら μ(4,20)≥15 で
  μ∈{15,16}・Σ=15 が残る。Σ≤13 の m=20 掃引も未実施。
* μ(4,m) の漸増構造（12 停滞 m=11..14→13→14→15）の一般則解析は未着手。

## エピステミック状態

μ(4,19)=15 は有限機械列挙による決定（出版済み E 特徴づけと円カタログに
依拠・m=19 という有限盤への完全主張で全称定理ではない）。本実験は独立
再現であり新規数学主張なし。標準 11×11 空盤・19 roots・二石 root {60,27}・
第三手 {100,108}・全 closure class は全時点 UNKNOWN・verdict 不消費。
check.py/build.py 未実行（sandbox に repo なし・慣例開示）。
