# 宣言ノート: 9×9 K_9 上界のSAT決着（ge19 判定）— 手法の実行環境適応（2026-12-08）

[2026-12-03のテイクオーバー宣言](2026-12-03-n9-ge19-takeover-declaration-note.md) を引き継ぐ。
判定対象・受入条件・非対象は同宣言のまま、手法 (a) の kissat 4.0.4 が本実行環境で利用不能
（インターネット非到達・インストール不可・repo外バイナリ持ち込み不可）のため、
同一 plain CNF に対する 2 つの独立 CDCL 実装の一致に置き換える適応を宣言する。
AGENTS.md の first-published-priority 規則に従い、より新しい先行宣言が確認された場合は本宣言を無効とする。

- 宣言日時 (UTC): 2026-12-08T20:47:00Z（push時刻）
- 宣言時点の main HEAD: `0f8dea11ccbf36b1c51cd51f8c73f794bb9eed2f`（2026-12-08T20:30:16Z）
- 競合確認: 直近30コミット（20:0x-20:4xZ・n11レーン・dimcirc等）に ge19 / K_9 上界への
  着手・宣言なし。code search で ge19 関連ファイルは既知の3レーン分のみ
  （n9-k9-upper-sat-20261115・n9-ge19-k9-upper-decision-20261120・両宣言log）。

## 手法の適応（2026-12-03 宣言との差分のみ）

- (a) 主判定: minicdcl.js（本レーンでスクラッチ実装した競争的CDCL・1UIP・VSIDS・phase saving・
  Luby restart・clause reduction。乱数3-SAT 900インスタンスを総当たり参照と差分検証して
  0不一致・Pigeonhole PHP(3..7, holes-1) UNSAT / PHP(2..6, 同数) SAT 全正解）による
  plain CNF `n9_ge19.cnf` の判定。スクリプトは本宣言と同時に
  research/experiments/n9-ge19-plain-two-solver-20261208/scripts/ で公開済み。
- (b) 交差判定: fastsat.js（repo標準・sat-fastcdcl-20261114 から取得・16,954 bytes・
  取得時SHA 8bc27d03bfa38f37c866824938a5e38e687fd4e5・本セッションでbyte-exact再照合済）による
  同一 CNF の判定。
- 両系の UNSAT 一致を出版条件とする（不一致なら出版しない）。
  fastsat が予算内に閉じず minicdcl 単独の UNSAT のみが得られた場合は、K_9<=18 は出版せず
  INDET 記録 + DRAT 証跡の保存のみとする（単一実装の UNSAT を上界の出版根拠にしない）。
- SAT の場合の取り扱いは 2026-12-03 宣言どおり（19石証人の復号・独立検証・K_9>=19 出版）。
  SAT は1実装の結果でも、証人の独立検証（det4 全組 + census 交差の第三系）で確定させる。
- 主判定を plain CNF とする点は不変（強化符号化 n9_ge19_strong.cnf は加速・交差用・
  付加版のみ UNSAT の場合はその旨を明示して出版形式を判断する）。

## 対照・較正（本宣言時点で全て現環境で再現済み・詳細は実験dir README）

1. gen_n9_cnf.mjs（n9-k9-upper-sat-20261115 と byte-exact・18,478 bytes）ALL CHECKS PASSED:
   F_9=29,152（共線 3,156・共円 25,996）・n9_ge18.cnf FNV-1a-64 `071f58f725768801`
   （586,502 bytes）・n9_ge19.cnf FNV-1a-64 `e7dfa0c0c01cbf81`（590,502 bytes・
   1,449 vars / 34,525 clauses）— 2026-12-03 宣言のピン値と一致。
2. W9 の ge18 充足（陽性対照）: 第三系モデル検査で違反 0 節・det4x4 全 3,060 組で 0。
3. n=7 既知値の再現: minicdcl で n7_ge15 = UNSAT（conflicts=572,840・決定論的・
   同日の別実行と衝突数完全一致）→ K_7=14 再現 ✓。n7_ge14 = SAT ✓。
4. fastsat 制御: n5_ge9 SAT ✓・n5_ge10 UNSAT ✓・n7_ge14 SAT ✓・n8_ge15 SAT ✓。
   開示: fastsat は n7_ge15 を閉じられない（180秒・269万conflicts TIMEOUT・
   4設定ポートフォリオも220秒 TIMEOUT）。主判定を minicdcl とする根拠。
5. 開示: n8_ge16 は minicdcl 270秒（>160万conflicts）で未完。スケーリング較正として記録
   （n7_ge15=572,840 conflicts → n8_ge16>1.6M → n9_ge19 は長時間ランが必至）。

## 実行計画

- minicdcl（デフォルト設定・DRAT記録付き）と fastsat（--vdecay=0.995 --base=8192 --mini=1・
  DRAT記録付き）を plain n9_ge19.cnf にバックグラウンド長時間実行する（2コア環境・1コア1本）。
- 実行は resume 非対応のため、環境リセットで死亡した場合は同一コマンドで最初から再実行する。
- 予算内に両系一致が得られない場合は INDET 記録のみ出版する（不在主張・上界主張は一切しない）。
- 判定後の成果は本レーンの実験dir research/experiments/n9-ge19-plain-two-solver-20261208/
  に保存する。n9-ge19-k9-upper-decision-20261120・n9-k9-upper-sat-20261115 両dirは改変しない。
- K 番号は push 直前に3点確認（items 前方一致 grep・新規番号 item 404・README grep）して決める。

## 正直な開示（時系列）

- 本セッションは 20:19Z/20:23Z に一度 main run（両ソルバ・同一CNF・DRAT付き）を起動したが、
  判定を観察する前に 20:3xZ に両方を停止し、本宣言 push 後に起動し直した。
  停止時点で verdict は一切観測していない（出力なし・DRATは学習節のみで判定には未達）。
- 20:0x-20:4xZ の本セッション内の作業（ツールチェーン再構築・CNF再生成・較正・制御実行）は
  上記較正として本宣言に反映済み。

## 非対象（2026-12-03 宣言どおり・変更なし）

- 10×10 20石問題（n10 レーン所有）・s_9・9×9証明書・n11 全般・misère 版・他盤面サイズへの拡張。
- n9-k9-upper-sat-20261115・n9-ge19-k9-upper-decision-20261120 両dirの改変。

2026-12-08 高速レーン（n9-ge19）
