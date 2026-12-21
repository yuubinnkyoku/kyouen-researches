# 2026-12-12 1615Z セッション: K2204 第三者検証キットのtranscript・MANIFEST出版と (8,14)@24 再起動

## 概要

- **K2204**（3×m・q=6 欠損率定理 δ(m)=Θ(m⁻⁴)）の第三者検証キット
  `research/experiments/three-row-q6-delta-theta-1600z-thirdparty-xcheck-1615z-20261212/` に
  transcript 2本と MANIFEST-sha256 を出版し、キットの独立検証可能性を閉じた。
- 11×11 空盤の勝敗は本セッションでも不変（**UNKNOWN**・verdicts 不消費）。

## 成果

### 1. transcript 出版（commit ed3c6e0c）

- `output/xcheck_rerun.json`（3,752 bytes・sha256 4dcb50b5…）: **RERUN-OK・nDiffs 0**。
  出版 script `xcheck_q6_rerun.js` を出版 input/output に実行し Part A/B/C/E/F 全再計算が
  出版 output と field-exact（maxRel 6.22e-11 = 出版値 float 経路の桁落ち）。
- `output/xcheck_indep.json`（2,446 bytes・sha256 079bf954…）: **INDEP-OK**。
  I1 独立 Diophantine 列挙（V外側ループ・7スパン解集合一致・N(m) 96/96・supply 一致）・
  I2 幾何総当たり m=5..12（4x4行列式述語と BigInt 有理数外接円述語が全 4,157,574 組合せで
  不一致 0・テンプレート円集合と missing=0/extra=0）・I3 恒等式 2V²=U²+W²+8 違反 0。
- 実行方法: 出版 input/output を GitHub から取得し `file_system.write_file` で直接転写
  （モデル経由の文字列複写を廃止）、git blob SHA1 を node crypto で検証して
  byte-exact を保証（input aebf2beb…・output 936023d0… とも MATCH）。
  script 2本は sha256 が出版版と完全一致（ecd434c9…・9538994c…）。
  実行は node v22（bash・300s予算）、rerun/indep とも exit 0。
- push後 fetch-back して差分 0（byte-exact）を確認。

### 2. MANIFEST-sha256 出版（commit c9007cce）

- キット 5ファイル（README・scripts 2本・transcript 2本）の sha256 pin。
  親実験の input/output blob SHA1 も参考 pin として記載。fetch-back byte-exact。

### 3. K2204 item amend（commit b8999996 → b8999965）

- artifacts に xcheck キット README（role: verification）を追加。
- 第三者検証セクションに transcript 出版・MANIFEST pin・所見2件（①出版 script partC の
  u_r>5 枝刈り continue は死にコード ②表見出し「依据」→「根拠」修正済み）を追記。
- 並走の 1605z レーンが先んじて K2204 item に第三者検証セクション（包括xcheck + 補遺xcheck:
  反射法幾何列挙・F(10) bitmask 13,336,920・Python Fraction 外接円）を追記済みだったため、
  本レーンは transcript/MANIFEST 出版という未完部分のみを反映（重複なし）。

## 技術的教訓

- **長文字列のモデル経由転写は不可**: base64 チャンク転写を試みたが、tool結果の表示打ち切りに
  対して補完が混入し 12,000 文字のはずが 48,253 バイト書き込まれていた（sha256/バイト数検査で
  検出・破棄）。GitHub 取得テキストは `tools.file_system.write_file` で直接ファイル化し、
  git blob SHA1 で検証する経路に切り替えた後は一切の不一致なし。
- run_typescript sandbox の 2秒計算制限を超える重い検証（Part D 総当たり）は
  bash + node で実行するのが安定。

## (8,14)@24 colfull6 ジョブ（前セッションからの継続）

- コンテナリセットで前ジョブ喪失後、**15:57:30Z に再起動済み**（PID 425・10800s予算・
  期限 ~18:57:30Z・出力 `v6s_8x14_24.json`）。エンジンは出版キット
  `2d-colfull6-engine-1210z-20261212` から再取得し sha256 3ファイル完全一致・
  較正 (3,6)@9 sym 43n・(5,11)@15 sym 111,396n 再現済み。
- 16:15:33Z 時点で生存確認（CPU 1,043秒・log 0 bytes = バッファリング中）。
  UNSAT 完走なら position(8) 下界の生結果キット出版へ。**回収は次回セッション**。

## 並走状況（重複回避）

- 1605z レーン: K2204 補遺xcheck（反射法・bitmask・Fraction）を K2204 item に記録済み。
- 1400z レーン: (8,8)@16 再実行中（結果追記予定・重複禁止）。
- 1555z レーン: (7,14)@21 colfull6 sym（15:58Z再起動・~18:58Z期限）・
  (7,10)@17 colprof5（~17:58Z期限）・(7,13)@21。
- fastlane 1550z: (8,9)@18 colprof5 再起動。
- K番号: K2205まで取得済み（放物線RSA・16:02Z）。次の空きは K2206（使用前に要再確認）。

## エピステミック状態

- 11×11 空盤: **UNKNOWN**（未解決）。本セッションの成果は証明基盤の検証可能性向上のみ。
- verdicts 不消費。check.py / build.py 未実行（repo checkout なし・慣例開示）。
