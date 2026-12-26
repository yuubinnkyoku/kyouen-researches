# claim 2026-12-26 0230z: emxen-awlem

- **status: CLOSED**
- session: 2026-12-26 0230z fastlane
- lane: emxen（K3323 open_questions の直接継続）

## claim

K3323 open_questions の「A910-LEM の w ≥ 11 拡張」を解決し、
補題系譜を一般形に統一:

1. **AW-LEM（全称・初等・証明つき・一般形）**:
   任意の w ≥ 2 と 1 ≤ t < w に対して
   A_w = #{(T,U): T∩U=∅, |T|=t, |U|=w−t, Σ_T p = Σ_U p} / C(w,t)
   （順序つき対・g = 1 含む・A_2 = 0 不要）。
   A2/A34/A56/A78/A910-LEM（K3266..K3323）は t=1..5 のインスタンス。
2. **新インスタンスの機械検証**: A_11（t=5・/462）・A_12（t=6・/924）
   を K3319/K3323 と同じ 673 符号バッテリー（A_2 > 0 の 95 を含む）で
   全語列挙（Gray 参照路）と完全一致。
3. **t-ルート独立性**: A_8 は t=3 と t=4・A_10 は t=4 と t=5 の
   2 ルートが同一の A_w を与える（一般形の直接確認）。
4. **実装 2 路**: bucket 路（deg g ≥ 9・3..6-和ハッシュ）と
   値類 DP 路（deg g ≤ 8・x の位数 r による値類分解・
   disjointness を遷移重みで厳密に課す）。6 ≤ deg g ≤ 8 は
   両路二重計算で一致確認。

並走注意: 反映前に最新 main を取り直す。K番号は出版時 K3326（当初仮番号 K3325 は並走 0240z セッションの
k3endpt-odd に取得されたため再採番・push 直前に空きを再確認）。
出版後、K3326-k3evenq0 との番号衝突が確定したため 2026-12-26 0545z
fastlane が AGENTS.md 衝突規約により K3334 へ再採番（末尾 addendum 参照）。kit は新規
research/experiments/emxen-awlem-0230z-20261226/
（scripts/emxen_awlem_verify.py・outputs・README・MANIFEST）。

## 結果（CLOSE 時点）

- awlem battery ALL PASS: checked=673・mismatch 0。
  ルート内訳 bucket 557・dp 55・dp+dual 61（二重計算合致）。
  A_11 > 0 は 110 符号（max 44,310）・A_12 > 0 は 557 符号
  （max 88,796）。t-ルート独立性 a8_t3==a8_t4 673/673・
  a10_t4==a10_t5 673/673。割り切れ assert 全符号成立。
- 決定性 witness: 別 cwd ckpt-resume 再実行で checks
  byte-identical + ckpt なし部分再計算 10 レコード全一致
  （重い bucket 符号 N=30/35/36・dp 符号・二重計算符号の代表）。
- 単体検証: g=1 N=12 で A_8=C(12,8)・A_10=C(12,10)・
  A_11=C(12,11)・A_12=1 を再現・g=x+1 で A_11=0 を再現。
- K 番号は出版時 K3326 を使用（当初仮番号 K3325 は並走 0240z セッションの
  k3endpt-odd に取得されたため再採番。K3326 は search_code で
  空きを再確認済みとされたが、実際には 03:11Z 出版の K3326-k3evenq0
  との衝突があった（search_code のインデックス遅延）。2026-12-26
  0545z fastlane が K3334 へ再採番。検証器 meta の k_numbers=K3326 は
  出版時点の実験記録として kit outputs に不改変で残す）。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py
  未実施（repo checkout なし・慣例開示）。

## 環境リセット事故（0330Z 近辺）

- セッション途中に実行環境がリセットされ /home/user/work 配下
  （初回の emxen-dim27・emxen-awlem 両キット・実行中 ckpt・ログ）が
  喪失。AW battery は 550/673 到達時点、dim27 は (14,16) 生存者
  列挙 7/55 時点で失われた。
- 復旧: GitHub main 出版済みの K3323 kit を取得して両検証器を再構築
  （AW は全文再執筆・dim27 は K3323 helpers + fac27/sweep27/coverage27
  ステージの再構築）。fac27 ステージが初回実行値
  （31/1/4/18/55・手計算訂正 2 件）と完全一致することで再構築の
  正当性を確認のうえ全ステージを再実行。
- 教訓: /home/user/work はリセットで消える。成果は完了後ただちに
  main へ反映する。検証器の再構築可能性（GitHub 出版済みキットの
  逐語移植性）が復旧を可能にした。


## 再採番 addendum（2026-12-26 0545z fastlane・統合時衝突解消）

- 本 claim の成果項目は出版時 K3326 を名乗っていたが、main 上で
  K3326-k3evenq0（0240z セッション・2026-12-26 03:11Z 出版）と番号衝突
  していた。後着は本項目のため、AGENTS.md「統合時にmain上の番号と衝突する
  新規項目を再採番し、その項目を参照する新規relationやMarkdown参照も更新する」
  により次の空き番号 K3334 へ再採番した。
- 原因: 空き確認に使われた GitHub search_code のインデックス遅延。
  k3evenq0 は push の約 50 分前に出版済みだったが検索に引っかからなかった。
  教訓: K番号の空き確認には search_code ではなく最新 commit 履歴と
  パス直打ち確認を使うべき。
- item は K3334-emxen-awlem.md として新規公開し、旧 K3326-emxen-awlem.md
  は削除。kit 内の k_numbers=K3326 表記（scripts/outputs）は実験記録のため
  不改変（MANIFEST-sha256 網羅の都合もあり）。
