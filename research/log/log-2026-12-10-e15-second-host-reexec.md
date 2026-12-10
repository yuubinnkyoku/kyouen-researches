# 2026-12-10 e15 out-of-scope judgment second-host re-exec (0632z)

対象: `research/experiments/e15-outofscope-judgment-20261210/`（並走セッション
が06:18Zに出版・01e159c0+954b8393。38 out-of-scope分岐（4Δ′≥2^53）のBigInt
共有周期代数CF判定機械+57 in-scope分岐の全再検証。neither-orbit上界
20432→18060）。

キット: `research/experiments/e15-outofscope-judgment-second-host-reexec-0632z-20261210/`
（run1/run2 × e15.log + verify 2本 + README + session-log + MANIFEST、
7ファイル）。

## 実施内容

- キット10ファイルをfetch・**出版MANIFEST対照10/10 sha256一致**。
  make_e15.pyがe11_corelock.js（41291ee2）・e13_block.js（118281a6）の
  ピンを再検証し行382スプライス境界をassert、
  e15_outofscope_judgment.jsを**byte-identical再生成**（7275e961）。
- 入力9ファイルをe3/e10/e12キットからfetch・**e13キットMANIFESTの正本
  ピン対照9/9一致**（実行中のS0/S7preゲートも両走で再検証）。
- node v22.23.5で2走: 65.0s / 63.4s（出版セッションは~200s/走と
  報告・ホスト速度差・出力は同一）。全exit 0。

## 結果

- **e15.log: run1 == run2 == 出版run1 == 出版run2 byte-identical**（sha256
  9a014fd6924a67611437f75beafc213b1efacc39fd1555b92b3771fcf93766e5・
  34,242 B）。両run分をキットに同梱。
- 全ゲート再現: E11_TOTAL_BAD=0×2・S1 57/57（exact neither 412・
  boundD3 5032）・S2 wave-1 13分岐7560クラス（unres=0・diffAlg=0・
  boundD3 2440→exact neither 68・構成点33・skip 125）・9個のneither-point
  証明書（桁数級の値と4チェック）・S3 **上界 20432→18060**（412+68+
  残25分岐のkept boundD3 17580）・E15_TOTAL_BAD=0×2。

## 出版e15キットの誤記（開示・本キットでは修正しない）

- **出版MANIFEST-sha256.txtの入力ピン2行が不正**: e3_search-3.logの
  「ハッシュ」は68文字（末尾がe10.logのハッシュと一致する混線スプライス）・
  e3_search-4.logは65文字。正本（e13キットMANIFEST）の64文字ピンは
  実ファイルと一致し、実行可能ピン（make_e15.py検証・S0/S7pre in-run
  ゲート）には影響なし。
- **出版READMEの「34,216 B each」は誤記**: 実際の出版ログは34,242 B
  （sha256ピンが正本・正しい）。
- e15オーナーセッションが随意で修正可能。本キットは出版キットの
  ファイルに触れない。

## 意義

s11レーンの新刊e15（出版14分後）の第二ホスト検証が成立。e13/e14に続き
クロスセッション相互検証の慣例を維持。上界18060の縮小が独立ホストで
確定した。

## 開示

11x11空盤はUNKNOWN。verdicts不消費、WIN/LOSS裁定はchain ownerのみ。
check.py/build.py未実行（repo checkoutなし・GitHub APIのみ）。ユーザーPC
（mount）到達不可。push前に最新main再取得・重複時は非出版プロトコル。
