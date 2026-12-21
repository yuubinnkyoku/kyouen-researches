# 放物線 s(n) 拡張 1350z — xcheck gap4 補完 (1400z, 2026-12-12)

1400z 長期レーンセッションによる `parabola-s-extension-1350z-20261212`
(K2200・放物線 s(n) 拡張)への補完キット。1425z 第三者検証キット
(`parabola-s-extension-1350z-thirdparty-xcheck-1425z-20261212`・X1-X7)と
その第2弾(重い k=8 不在探索 n=26..29 を引継ぎ実行中)がカバーしない
**中等コスト4探索を再実行して node-exact 一致を確認**した。

## 背景

- 1400z セッションは K2200 の第三者検証を独自に実施していたが、1425z が
  同等の検証を先行出版したため、xcheck キット出版は pivot(重複回避)した。
- コンテナリセット7回目(14:57-15:03Z)で失われた再実行証拠10探索は
  rerun_missing.sh で正直に再実行し全て一致(n=26 k=8 = 221,004,500n 含む)。
- compare の結果、出版 results_s.json の全探索に対し未再実行だったのは
  重い k=8 不在3本(n=27/28/29 = 309,200,347/426,920,014/582,361,180 nodes・
  **1425z 第2弾のレーンのため重複回避**)と中等4本だけだった。
- 本キットはその中等4本(**k=9 証人探索 n=27..29 + n=29 k=6 不在**)を
  1400z セッションで実行した記録である。

## 結果(全て出版値と node-exact 一致)

| 探索 | 出版 nodes | 再実行 nodes | wall | 判定 |
|---|---|---|---|---|
| n=27 k=9 (SAT) | 39,983,575 | 39,983,575 | 189s | **MATCH** |
| n=28 k=9 (SAT) | 59,984,227 | 59,984,227 | 259s | **MATCH** |
| n=29 k=9 (SAT) | 79,667,371 | 79,667,371 | 371s | **MATCH** |
| n=29 k=6 (不在) | 21,385,473 | 21,385,473 | 106s | **MATCH** |

- k=9 の3本は witness 9点を再取得(witness_idx は xcheck_runs.jsonl 参照・
  found=true・witness_popcount_check=9)。n=29 k=6 は exhausted=true・found=false。
- **compare_xcheck_runs.py: XCHECK_RUNS OK=36 BAD=3**(BAD は1425z第2弾レーンの
  重い k=8 不在3本のみ・transcript 同梱)。

## 失敗の記録(実験事実)

- gap4 初回は instance_n28.json / instance_n29.json がローカルに存在せず
  (元キットは n=15..27 のみ同梱)、satsearch が即座に異常終了して
  xcheck_runs.jsonl に空フィールドの3行が追記された。
- pin 済み toolchain(gen_instances.py ae072f6b…・geom.py e73cba0f…・
  satsearch.mjs e8c02278…・出版 MANIFEST と sha256 一致)で n=28/29 の
  instance を再生成し(points 57/59・quads 4752/5284 は出版 results_s.json
  の points と一致)、破損行を削除の上 rerun_gap4b.sh で再実行して全一致。
- 教訓: 再実行の前提ファイルは実行前に存在確認する(空出力を行検証で
  検知できるよう compare は壊れた JSON 行を BAD に落とす)。

## ファイル

- `scripts/rerun_gap4.sh` — 初回 gap4 ランナー(失敗含む)。
- `scripts/rerun_gap4b.sh` — instance 再生成後の再実行ランナー。
- `scripts/compare_xcheck_runs.py` — 出版 results_s.json との全探索比較器。
- `output/xcheck_runs.jsonl` — 当セッションの全再実行36行(rerun_missing 10 +
  gap4 4 + 復元22を含む)。
- `output/compare_transcript_1400z.txt` — 比較 transcript(OK=36 BAD=3)。
- `output/rerun_gap4_progress.txt` — 実行進行記録(失敗3行を含む)。

## エピステミック状態

- s(23..30) の確定値自体は本キットの対象ではなく、再実行一致の記録のみ。
  11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- check.py/build.py 未実行(repo checkout なし・慣例開示)。
  パソコン到達不可(scheduled task 実行)。
- 有限計算の支持を無界命題の証明に昇格させない。
