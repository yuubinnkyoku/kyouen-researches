# 2026-12-07 平面 K_2D a=7 レーン: m_stab(7)=16=2a+2 の決定、pack_enum2 の2バグ発見と修正、(7,15)/(7,14) の 3a 非存在

高速レーン・a=7 セッション（K1784/K1785 の直接の続き・2セッション構成）。

## セッション1（2026-12-07 01:55–03:33Z）: バグ発見・修正・較正と (7,15) 完走

### 出発点

前セッション（2026-12-06）は (7,14) の 3a 決定（found: false・4,096,018,654
nodes・260s・JS 単実装）まで進め、(7,15) を L0 4 分割（l0 = 231 候補・y 反射
標準形）で起動したが、環境ローテーションで 4 worker が ~345s（~3.7B nodes）で
死亡し、checkpoint を残置したまま終了していた。

### バグ1: L0LO/L0HI 分割がメタデータ専用（pack_enum2.js / pack_enum2_py.py 共通）

再開した worker の level-0 進捗を監視したところ、範囲 [58,116) の worker の
level-0 候補が位置 43（自分の範囲外）にいることを発見。精査の結果、
**L0LO/L0HI は checkpoint の l0lo/l0hi フィールドへの記録と resume 一致検査に
だけ使われ、level-0 候補リストの制限には一切使われていなかった**
（main loop は常にフル l0 を走査）。したがって:

- 前セッションの 4 worker と再開 worker は、それぞれ**同じ全空間を位置 0 から
  重複探索**していた（分割のつもりの並列化が無効）。
- 各 worker が単独で全空間を完走するため**結果の健全性には影響しない**。
- K1784 の (6,13)/(6,12) は分割なしの単発実行のため**無影響**。

修正 (v2.1): level-0 リストを `l0full.slice(L0LO, L0HI)` に制限し、level-0 の
resume は checkpoint の stack[0]（絶対 triple index）から slice-relative 位置を
逆算。較正: (6,12) フル実行が出版値と完全一致（nodes 106,147,030・
dead 105,664,544）した上で、分割 [0,55)+[55,110) の nodes/dead の和が
フル実行と完全一致（69,398,835+36,748,195 / 69,083,386+36,581,158）。

### バグ2: resume が pending candidate を丸ごとスキップ

分割較正の resume テストで dead がちょうど 1 だけ少なくなる現象から発見。
checkpoint は「候補を fetch して nodes に計上した直後・applyTriple の前」に
保存されるが、旧 resume は `idxArr[x] = ck.nextIdx`（fetch 済み index の次）
から再開するため、**保存瞬間に保留中だった候補が二度と処理されない**:

- その候補が失敗 (dead-end) なら: dead の計数が 1 だけ欠ける（探索範囲は無傷）。
- その候補が成功するはずだったなら: **その候補の部分木全体が黙って喪失する**
  （resume 起因の探索不完備。陰性の主張には致命的）。

修正 (v2.2): `idxArr[x] = ck.nextIdx - 1; nodes--` で保留候補を再処理。
較正: (6,12) 分割 [0,55) の fresh 完走と resume 完走が nodes/dead とも完全一致
（69,398,835 / 69,083,386・JS・Python 両方）。

旧コードの w0（全空間 worker）は旧 resume で 2 回再開していたため、
test_pending.js（prefix 再生 + 保留候補の適用試行）で両死亡時の保留候補を検査:
**両方とも dead-end で部分木の喪失なし**（候補 120 @ prefix [2,85,401,196]・
候補 83 @ prefix [51,300,57,454]・いずれも applyTriple false）。
よって w0 の探索範囲は完全（dead 計数のみ −2、開示済み）。
K1784 の (6,13)/(6,12) は resume なしの単発実行のため無影響。

### count_to_position.js（交叉検証ツール）

(7,15) の JS 完走は単実装になるため、独立 Python 実装との一致を prefix で
検証する位置指定計数器。checkpoint 保存点と正確に同じ位置（候補 fetch 直後・
applyTriple 前）で停止して nodes/dead を報告する。初版は保存点の意味論を誤解して
dead が +1 されるオフバイワインがあり、較正（py ckpt・JS ckpt 各 1 点）で検出・
修正。修正版は両較正で完全一致。

### catalog の独立検証（実行前）

- 7×15 catalog（56,294 組・sha256 `6ed698f4…`）: verify_catalog_fraction.py
  （Fraction 外心・D1 健全性 / D2 独立全列挙の両方向）で **PASS**。
- 7×14 catalog（46,390 組・sha256 `f7f22cea…`）: 同検査 **PASS**。
- 6×12 catalog は出版済み sha256 `05044051…` と一致再確認（較正用）。

### (7,15) の実行体制（バグ修正後）

- w0: 旧コードの全空間 worker（前セッション起動・2 回 resume・保留候補
  両方 dead-end 検査済み）。位置 ~122 がフロンティア。
- v2.1/v2.2 の分割 worker 3 本: [90,137) / [137,184) / [184,231) を fresh 起動
  （03:04:43Z・driver_note.txt に START 行）。
- 決着条件: いずれかの worker が witness を発見 → 陽性。w0 が位置 90 を通過
  かつ 3 分割が全部尽くし → 全空間 [0,231) の完走として陰性。
- py prefix 一致（修正前の全空間順序で実施・有効）: split [174,231) 相当の
  py budget-run checkpoint 3 点（31,588,352 / 63,111,168 / 88,473,600 nodes
  地点）と split [0,58) 相当 1 点（88,145,920 nodes 地点）で count_to_position
  が nodes/dead を EXACT 再現。
- 03:10:33Z に w0 を位置 121 で終了（[0,121) 完走・残余は分割 [90,231) が被覆）。
- 3 分割 worker が 03:17–03:24Z に完走し、**すべて found:false**
  （4,958,647,832 / 3,621,495,652 / 2,384,363,847 nodes）。

### (7,14) 陰性側の独立検証

旧実行の found:false は JS 単実装で raw も残っていなかったため、本セッションで
JS 再実行（v2.1/v2.2・L0 2 分割・生 raw 同梱）を実施:
[0,91) 2,771,608,567 nodes・[91,182) 1,324,410,087 nodes・両方 found:false・
**nodes 和 4,096,018,654 が旧 v2 単発実行と桁まで一致**。
Python 独立実装の全領域完走は起動したが（py_7x14_b.ck.json・108,003,328 nodes
地点で budget exit）セッション終了で未完・将来課題として開示。

### セッション1の終了

~03:33Z にセッションが終了（py (7,15) [184,231) budget-run の checkpoint
95,092,736 nodes が最後の書き込み）。結果節の未記入のまま出版ドラフト
（K-draft・README-experiment-draft・log-draft・id 仮置き K1789）を残置。

## セッション2（2026-12-07 04:06Z–）: 完結・(7,16) witness・出版

### 引き継ぎ確認

- knowledge mount の `_dimcirc7-mstab7/` は 03:33Z 以降の書き込みなし
  （並走セッションの活性なし・単独所有を確認し driver_note.txt に SESSION 行）。
- repo 最新 main: 並走が dimcrypt round9/10（K1787・K1788・b=7 列）と
  fixed-width PSTS レーン（**K1789 を 02:29Z に取得済み**）を出版。
  a=7 平面レーンの出版はなし・実験 dir `planar-k2d-saturation-a7-20261207` も
  不在。**K番号を K1789 から K1790 に再採番**（repo 規約: published namespace
  が正・衝突時再採番）。

### (7,15) 19点 witness の検証

セッション1が残した SA 結果 sa_7x15_k19_s12.json（found:true・best_score 0・
19点）を catalog-free Fraction 検査で昇格: C(19,4)=3876 組 0違反・safe。
**K_2D(7,15) ≥ 19**（上界 20 と合わせて K_2D(7,15) ∈ {19,20}）。
18点 witness（wit_7x15_k18_s3.json）も同様に safe。

### (7,16) 21点 witness の発見 → m_stab(7)=16

- 7×16 catalog を生成（67,590 組・det 法 --verify 両方向 PASS・sha256
  `548cc6f7…`）。
- SA ハンターで (7,16) k=21 を seed 1・2 で並走（300s 予算）: seed 1 は
  best_score 1 で届かず、**seed 2 が 296.8s・2,657,487 moves で found:true
  （best_score 0）**。witness:
  `[0,1,4,8,18,26,29,38,47,49,52,60,69,72,80,90,93,103,105,107,111]`
  （各列ちょうど3点・行≤3）。
- catalog-free Fraction 3D 検査: C(21,4)=5985 組 0違反・safe。
  → **K_2D(7,16) ≥ 21**。K1758 2D 予算定理で上界 21 → **K_2D(7,16)=21**。
- (7,15)≤20 と単調性で **m_stab(7)=16=2a+2**。飽和則予想 m_stab(a)=2a+1 の
  **第2反例**。修正予想: 偶数 a（と a=3）は 2a+1・奇数 a≥5 は 2a+2
  （予測: m_stab(8)=17・m_stab(9)=20）。

### (7,15) [0,90) の固定コード再検証

旧コード w0 に頼る [0,90) を v2.1/v2.2 で fresh に [0,45)+[45,90) の2分割で
完走: [0,45) found:false・9,032,886,635 nodes・1,526.7s・[45,90) found:false・
5,141,782,600 nodes・1,112.4s。これで [0,231) 全領域が固定コードで被覆
（5分割合計 25,138,576,566 nodes・全 found:false）され、旧 w0 [0,122) は
純粋な交叉検証側になった。7×16 catalog の Fraction 両方向検査もこの間に
PASS（67,590 組一致）。

### K_2D(7,15) = 20 の決定（follow-up）

SA で (7,15) k=20 を probe: seed 1（300s・4,809,594 moves）は best_score 1 で
届かず、**seed 2（254.0s・1,233,591 moves）が found:true（best_score 0）**。
20点 witness
`[1,6,9,10,19,20,23,27,40,42,43,52,61,64,73,81,93,95,98,102]`
を catalog-free Fraction 検査（C(20,4)=4845 組）で 0違反・safe。
→ **K_2D(7,15) = 20**（完全列挙の上界 20 と一致）。K1790・実験 README を
follow-up commit で更新し witness/SA raw を追加出版。

### 出版

K1790（items/K1790-planar-k2d-7x16-mstab7.md）+ 実験 dir
`research/experiments/planar-k2d-saturation-a7-20261207/`（scripts 8・
output 37+・README）+ 本 log + K1784 への更新節。catalog ファイルは非出版
（sha256 pin）。push 直前に最新 main を再取得し K1790 の空きと実験 dir/log
パスの不在を確認。

## インシデント・教訓

- ~02:41Z に infra エラー（Koyeb remote command 失敗）で環境が揺れ、4 worker が
  死亡。加えて共有 knowledge mount への cross-sandbox sync が worker の log
  ファイルを消失させた（ckpt は 15 秒ごとの path 書き込みのため無傷）。
  **活性 lane の log/ckpt は他 sandbox が持っていない専用 dir に置く**ことで
  再発防止（セッション1は _dimcirc7-mstab7/ に移設してから再開）。
- driver log に START 行を残す協調規約は有効（重複起動なし）。
- `cmd1 & cmd2 &` の `&` は `cd … && cmd1` のチェーンを分断する（cmd2 以降は
  元の cwd で起動する）。バックグラウンド起動は絶対 path で書く。
- verify_catalog_fraction.py の 7×16（C(112,4)≈6.8M 組）は 120s bash timeout を
  超える→長い検査は timeout を明示するか背景実行。
- K番号は push 直前の最新 main 再取得で必ず確認（今回も K1789 が並走に
  取られていた）。

## エピステミック状態（慣例開示）

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure
class は全時点 UNKNOWN・verdict 不消費。check.py/build.py 未実行（sandbox に
repo 全体なし）。生成物（root README・research/knowledge/generated）の再生成は
統合時。K番号は統合時に再採番される場合がある（AGENTS.md 規約）。
