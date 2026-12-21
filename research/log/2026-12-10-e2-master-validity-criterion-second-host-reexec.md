# 2026-12-10 e2-master-validity-criterion second-host re-exec (0433z)

対象: `research/experiments/e2-master-validity-criterion-20261209/`（K1973/K1974: 統一
master-validity判定定理の機械検証 + K1956正誤の機械コア）。e2チェーン根（K1944・同セッション
0428z再実行済み）とK1947 big census（0410z再実行済み）の直上に位置する判定層で、668点census
logと110分岐表をsha256ピン入力として消費する。

キット: `research/experiments/e2-master-validity-criterion-second-host-reexec-0433z-20261210/`
（run1/run2 + verify 2本 + README + session-log + MANIFEST、8ファイル）。

## 実施内容

- script 1本 + ピン済み入力2件（census ef6249ba…・branches e9935149…）+ 出版run log 2件を
  ゼロ転写fetch・git blob 5/5 OK・sha256ピン5/5 直接MATCH（本キットのpinはrepoバイトと一致・
  79ba75b5キットで発見した+LF則は別作者セッション由来で本キットには不適用と確認）。
- `node master_validity_criterion.js` を隔離ディレクトリで2走（~25秒/走）。scriptは実行時S0で
  入力pinを再検証するため、両走のS0通過が取得入力バイトの再保証にもなる。

## 結果

- **run1 == run2 == 出版: バイト完全一致**（正規化不要・タイムスタンプなし出力）。
  sha256 91c7b1a802c36d3225284c4f7857d822d5823c7c060fc0754a66c8f9be27eca3（MANIFEST pin一致）。
- **9211アサーション ALL PASS を再現**: S0 pin/パース（668行・110分岐）・S1 分岐方程式110/110
  と a+c=9b・M:N再計算（pos(823021,1537)の1桁印刷誤りは元キット通り文書化）・S2 668行一意
  マッチ+真円D=0+in-grid+span再計算（最大515,376,118）・S3 統一判定 C|(r+3w) 668/668+閉形式d2
  +K1946 L1条件・S4 pos(2,1) Pell(10) in-gridはk=0..5ちょうど+44行集合一致+独立|r|≤44M掃引22点
  +k=6..15の80円D=0（任意kでmaster阻害なし）・S5 K1956正誤コア（ε⁵=(12484830,39480499)・
  印刷値12498330はr²−10w²=1に失敗）・S6 neg(5,4)三分法 |w|≤33M掃引58点+76行集合一致+flip
  36/76+鎖spanアンカー・S7 110分岐判定表+K1946アンカー。

## 状況と規律

- 11×11空盤はUNKNOWNのまま。verdict不消費・WIN/LOSS裁定はchain ownerのみ。
- check.py / build.py 未実行（repo checkoutなし・慣例開示）。mount到達不可（scheduled task）。
- push前に最新mainを再取得し競合キットなしを確認。
- これにより e2チェーンの「根（K1944）→ 判定層（K1973/K1974）→ big census（K1947）」の
  幹3キットがすべて第二ホスト検証済み。残るe2-*オリジナルキットの未再実行は13件。
