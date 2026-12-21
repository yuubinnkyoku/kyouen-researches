# DECLARATION (publish-then-execute)

- 日時: 2026-11-29
- レーン: 高速レーン (自実行・GitHub API 出版のみ・branch/PR なし)
- HEAD pin: 58d11c6a (main、本宣言直前に再取得)
- 主題: AG(2,2^e) 偶数qのサイズq+1 cap の完全性なし定理 (T1: u=0 常時・
  T2: 完全cap不存在) + 偶数qサイズq cap の u=0⟹不完全 (T3: Segre 代数包絡
  上下界の文献引用により K1421 開放(i) / K1418 開放(a) を全称完結)。
- K番号: K1423 (仮。K1422 は並走奇数qレーンが使用済み・主題非重複:
  K1422 は奇数qサイズq、本宣言は偶数qサイズq+1と偶数qサイズqの開放(i)。
  K1422 備考「開放 (i) は偶数qレーンのまま」と明示済み)。
- 標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全 closure class は全時点 UNKNOWN・verdict 不消費。

## 事前登録 (sha256)

実行前に計算・登録。出版後の fresh run は出版 byte からの再生成で
byte 一致を要求する (FRESH-RUN-OK)。

- scripts/enum_caps.js  dbca361f2600f3f8e398d51acba00ed132bd189e48e37e387339d445100d772c
- scripts/verify_b.py   7f6cb72bbdda53382736d738c0da4e16ce1639e17222e78c60a43c8ec7f36749
- scripts/fresh_run.sh  3a5889a2ff22b48b31d6467965b9e38a97c7f6ffd816869d73e8ae2e2bd587d6
- PROOF.md             c41940c63e3ccb54e7467c1594e868a387d329019256df63a87f42b94a139147
- out/q4_node.json     eaed6d631de8c35f1a155e6933d1a0e73687e56a0270ac0bf65b0bd07b8177fa
- out/q8_node.json     4675596e8d5b1e3426974e83704463fab43904f9430d7258071edc3dfe4879cc
- out/verify_b.json    990ca3eaa86475ee911313480667a4c026c407cbd4bc4c13a2b1c14ca5418286

## 予測 (実行前に確定値として登録・完了logで確認)

1. [EXHAUSTIVE] q=4: 全 cap 1,792 (空込み 1,793)・完全 cap 分布 {4:120, 6:48}・
   サイズ4 u-hist [720,0,120] (完全⟺u=2) — K1408/K1421 較正。
   **サイズ5: 288 個・u-hist [288,0,0,0,0,0]・全個 u=0 かつ不完全。**
2. [EXHAUSTIVE] q=8: 全 cap 9,136,800・完全 cap 分布 {6:959616, 8:20160, 10:12544}・
   サイズ8 u-hist [564480,0,20160] — K1408/K1418/K1421 較正。
   **サイズ9: 125,440 個・u-hist [125440,0,...,0]・全個 u=0 かつ不完全。**
3. [WITNESS] e=2..7: 円錐曲線 witness (conic C + Tr(β)=1 直線 ℓ_∞) が
   |S|=q+1・cap・u=0・不完全・核未攻撃・核を通る直線が S とちょうど1点。
4. [HEURISTIC] q=16 (seed 2): サイズ17ランダムgreedy arc 標本 60 個・全 u=0・完全 0 個。
   q=32 (seed 3): 60,000 restarts 中 6 個がサイズ33到達・全 u=0・完全 0 個
   (到達率の低さは開示事項であり非存在主張ではない)。

## 既知の開発中バグ (開示)

- impl A (Node) の完全性判定で JS の符号付きシフト (1<<31 < 0) により
  q=8 の mask 比較が偽陰性になった。`>>> 0` 正規化で解決し、修正後は
  放物線 witness (既知の完全 cap・u=2) が complete=true を返すことを確認。
  修正前に q=4 は正しく動作していた (W=1 経路)。
- impl B の初期ドラフトに未完成関数 (task_witnesses) が残っていたが、
  出版版では削除済み。
