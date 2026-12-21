# 2026-12-10 e2-branch-orbit-closure second-host re-exec (0530z)

対象: `research/experiments/e2-branch-orbit-closure-20261209/`（K1946: 線形t-補題
（再構成条件が den(τ)|(r+3w) と偶奇の2線形合同に崩壊）+ 軌道閉包定理
（x_{k+1}=2u·x_k−x_{k−1}で再構成が軌道全体に伝播・各再構成軌道は無限の厳密点列）+
完全軌道掃引（neg(52,29)は9,590万候補掃引でちょうど4軌道・再構成2・mixed 0と完全決定）
+ 144新span + Q(2,4,m)独立確認）。分岐定数はスクリプト埋め込みでbranches_110.txt入力なし。

キット: `research/experiments/e2-branch-orbit-closure-second-host-reexec-0530z-20261210/`
（run1/run2 × 3 outputs + verify 2本 + README + session-log + MANIFEST、12ファイル）。

## 実施内容

- script 3本 + 出版output 3件をゼロ転写fetch・sha256ピン6/6直接MATCH
  （本キットのpinはrepoバイトと一致・+LF則不適用）。
- `branch_orbits.js`（~0.2秒）・`brute_q24m.js`（~0.2秒・stdoutが出版ログ）・
  `sweep_branches.js`（~210秒/走・9,590万〜2.2億候補）をkitレイアウトで各2走。
  全走exit 0。run2途中でsandbox（Koyeb）のartifact保存エラーが1回発生したが、
  ファイルシステム変更は既に永続化済み（branch_orbits.log完全・hash検証済み）で
  環境は即復帰・破棄した走はない（実験事実として記録）。
- 257,557Bのbranch_orbits.log 2件は、チャンク読み出し（9チャンク×40行）で
  再構成しpush前にhash検証したものを出版（unit-lawキット修復で記録した
  「単一readの~60KB切り詰め」レッスンの適用）。

## 結果

- **branch_orbits.log: run1 == run2 == 出版がバイト完全一致**
  （sha256 28790936…・MANIFEST pin一致・257,557B）。19分岐すべてのゲート
  （G=λc₀・AB=μc₀・s²=disc・master方程式 MN=16c₀²・M:N=p²:q²両向き・漸化式）再現・TOTAL_BAD=0。
- **brute_q24m.log: run1 == run2 == 出版がバイト完全一致**（e587c4d8…）。
  Q(2,4,m) m=2,3,4 で Q=80/294/808（K1943公表値一致）。
- **sweep_branches.log: データ行は正規化なしで完全一致、タイミング行
  （"swept N candidates in X.XXXs" 6箇所）のみwall-clock差**（対象キットREADME自身が
  開示する実行ごとのノイズ）。トークン正規化（[0-9]+(\.[0-9]+)?s→Ts）で
  run1==run2==出版完全一致。**neg(52,29): 95,908,320候補→16解→ちょうど4軌道
  （2 rフリップペア）・再構成ちょうど2（orbit(99,−54), orbit(91889,50196)）・
  mixed-status 0=追加軌道なし**（K1945未解決③の第二ホスト再現）・
  neg(277,145)/pos(2,25)/pos(13,409) 各2軌道・pos(1,2) 1軌道・neg(5,4) 3軌道
  （分岐C込み・K1945未解決④再現）・巨大単元13分岐はINFEASIBLE正直記録を再現。
- **並走重複の開示**: 本セッション中に並走がe2-quartet-unitorbit（afd21503）と
  e2-partner-spectrum（a45dcfa5）の再実行キットを出版。本セッションも両キットを
  独立再実行済み（quartet-unitorbit: 52144600… byte-identical・OK=1003・
  partner-spectrum: 72014c6d… byte-identical〔+LF則〕・850,000,017反復・17ヒット・
  TOTAL_BAD=0）で両ホスト完全一致。非重複プロトコルにより本セッションの
  両成果は出版せず一致事実のみ記録。

## 状況と規律

- 11×11空盤はUNKNOWNのまま。verdict不消費・WIN/LOSS裁定はchain ownerのみ。
- check.py / build.py 未実行（repo checkoutなし・慣例開示）。mount到達不可（scheduled task）。
- push前に最新mainを再取得し競合キットなしを確認。
- これでe2レーンの未再実行は **e2-bigunit-pairverify の1件のみ**（重い:
  probe_periods 10-30分）。
