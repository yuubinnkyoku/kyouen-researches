# 2026-12-12 窓表sw64..sw69第三者完全再計算 + 窓証人第二系統完走（長期レーン 2130zセッション）

対象: `research/experiments/2d-diagonal-chain-ext-1830z-20261212/`（S₆₄・334面）
と `research/experiments/2d-diagonal-chain-ext-2015z-20261212/`
（S₆₅..S₆₉・21+312+3+3面・addendum含む）の2出版キット。
第三者検証キットを出版:
`research/experiments/2d-window-tables-secondsystem-xcheck-2130z-20261212/`
（13ファイル・fetch-back 13/13 byte-exact確認済み）+ K2214 amend。

## 実施内容と結果

### Work A: 窓表 sw64..sw69 の第三者完全再計算（X-TAB）

- 新規独立実装 `scripts/indep_sw_tables_2130z.js`（出版レーン・
  sw64_faces.py・sw64_audit.py・sw_chain_audit.js・windowlib.js・
  indep_sw*_verify.js とコード共有ゼロ・**クランプなし・orientationごとの
  bbox掃引** = 2020z xcheck の修正機械方式）で、出版証人 S₆₄..S₆₉ から
  sw64..sw69 全6表 **13,475エントリ（2080+2145+2211+2278+2346+2415）**を
  再計算し、**全件が出版表と値一致（mismatch 0・過大0・過小0）**。
- **sw67（2278）と sw68（2346）は本セッションが初の第三者全件再計算**
  （2020z xcheck X8 は S₆₅/S₆₆/S₆₉ の3表のみカバー・1958zレーンの
  次回候補⑤を閉鎖）。
- **W7（クランプ探査）**: 修正機械が出版値を上回る面は6表全体で **0件**
  （2020z A1 の横長証人族クランプ問題は S₆₄..S₆₉ 縦長証人族の表に
  影響しないことを独立確認）。
- **X-ARG**: 出版表の (d,x0,y0) が全13,475エントリで出版値を達成
  （1830z規約: 盤面全面 d&1/d&2/d&4・2015z規約: タイトbbox trs配列）。
  W5単調性0違反。W6主張（312+3+3面の newLower）全件一致。
- **W1（連鎖証人・第3系統）**: S₆₄..S₆₉ の6証人（T=71..76）を BigInt
  Bareiss + float64 で再検査: 禁止4点組0・quadsScanned=C(T,4) 全件一致・
  タイトボックス 34×64/34×65/34×66/36×66/36×68/36×69 一致。
- **W2（入れ子・第3系統）**: witness(64) ⊂ … ⊂ witness(69) を座標単位で
  再確認（追加点 (24,64),(21,65),(35,52),(32,67),(32,68) は method 記録と
  一致）。

### Work B: 窓証人第二系統（Python完全整数）の完走（X-PY2）

- 対象は 2015z README が「チェイン実行中・完了結果は次回レーンが追記」と
  宣言しリセットで喪失した軸 + 1830z verify_swfaces64.txt の残り196行。
- 出版独立述語 verify_witness.py（1830zキット版・sha256 9c1346e3…・
  出版ピン一致）で完走:
  **sw64 334/334**（出版138行 + 本レーン196行・INVALID 0）・
  **sw67 312/312**・**sw68 3/3**・**sw69 3/3**、すべて WITNESS-OK
  （1958z次回候補③を閉鎖）。
- **X1 輸送**: 検証対象514ファイル（swfaces64残り196 + swfaces67 312 +
  swfaces68 3 + swfaces69 3）を GitHub connector で取得し
  **git blob SHA 514/514 byte-exact**。
- **X-PROV（provenance・第3系統）**: 514ファイルすべてが「出版表 argmax窓に
  よる S_a 切り出し」の独立再実装（`scripts/regen_provenance_2130z.js`）と
  **byte-identical 514/514**。出版138ファイル（未取得）は verdict レベル
  一致（138/138）→ 後半のAddendumでbyte完走化（下記）。

### Addendum（同セッション後半・次回候補③を閉鎖）

- 出版 swfaces64 138ファイル（1830zキット・当初 verdict レベル一致のみ）
  を GitHub connector で取得し、**X1 拡張: swfaces64 全334ファイルの
  git blob SHA 334/334 byte-exact**（X1 合計 652/652）。
- **X-PROV 完走**: `regen_provenance_2130z.js` 再実行で **sw64 334/334
  byte-identical**（mismatch 0・notFetched 0）。X-PROV 全体は
  **652/652 byte-identical**（sw64 334 + sw67 312 + sw68 3 + sw69 3）で
  verdict レベルの例外消滅。キット README・provenance_2130z.json・
  MANIFEST-sha256 を更新して出版。

これにより S₆₄ 334面・S₆₇ 312面・S₆₈ 3面・S₆₉ 3面の窓証人が両系統
（float64 JS・出版済み + Python完全整数・本セッション）完走となった。
S₆₅/S₆₆ 21面は出版時に両系統済み（変更なし）。

## 使用技法（環境制約への対応）

- 1コアcgroup・bashバックグラウンドプロセスは呼び出し終了時にkillされる
  → Python検証は `scripts/verify_runner.sh`（1ファイル1行・再開可能な
  増分トランスクリプト）で300秒分割フォアグラウンド実行。
- GitHub connector get_file_contents は直列で~2.6秒/件 → **並列度4の
  Promise.allSettledチャンクで36件/27秒・失敗0**（並列度40はレート制限で
  失敗・実測）。514ファイル取得は並列4で完走。
- **run_typescript の60秒予算超過で kill されたプログラムの書き込みは
  一部喪失する**（48件書き込みのうち12件のみ残存を観測・実測）→
  18-40件/プログラムの小チャンク+取得後の blob SHA 全件照合で対処。
- git blob SHA は sha1("blob <len>\0"+content) を node crypto で計算
  （`scripts/transport_check.js`）。

## エピステミック状態

- 本セッションは検証・輸送・provenance の機械事実のみ。新しい下限・
  新しい面・UNSAT は一切なし。verdicts 不消費。
- **11×11 空盤は UNKNOWN のまま**。勝敗の断定なし。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。
- パソコン到達不可（スケジュール実行）・repoへの反映はGitHub connector
  経由（push前の最新main再取得・fetch-back検証を実施）。

## 次回候補

1. **2121zレーン出版の a=70..73キット**（3114eacf・
   `2d-diagonal-chain-ext-2121z-20261212`）の第三者検証（sw70..73表の
   独立再計算・provenance・本レーンと同一手法で拡張可）。
2. 2121z boxfaces_70to73（cap(37,69)≥77 等）の全ソース監査は
   「S₇₃窓表セッションで実施予定」とK2214未解決①に記載 → **S₇₃窓表の
   独立再計算+監査**が価値高い。
3. ~~1830zキットの出版138ファイル分もblob取得すれば provenance byte比較を
   完走化できる（現状はverdictレベル）~~ → **同セッション後半のAddendumで
   完了**（652/652 byte-identical・上記）。
