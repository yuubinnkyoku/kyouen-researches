# 2026-12-12 2d strip embed embed_gen 修正 + addendum 第三者検証 (1556z・長期レーン)

- セッション: 2026-12-12 15:08z 開始の長期レーン実行（継続セッション・
  K2203 xcheck 1548z 出版に続く第2成果）
- 対象: `research/experiments/2d-strip-embed-1520z-20261212/`（K2202）と
  その第三者検証補遺 `2d-strip-embed-1520z-xcheck-addendum-1530z-20261212/`
- 成果: 修正キット `research/experiments/2d-strip-embed-embedgen-fix-1556z-20261212/`
  の出版 + K2202 amend（未解決⑤解決・A1/A2 第三者検証記録）。

## 成果1: embed_gen2.py（K2202 未解決⑤クローズ）

- 出版 embed_gen.py の再現性ギャップ（21面 vs 出版83面・1545z 所見2・
  1530z addendum A4 も独立確認）の修正ジェネレータ。
- 修正内容: 「new」伝播からターゲット面のソース盤面サイズ制限
  (ww≤a, bb≤max(a,srcb)) を除去。タイトボックス (ew,eh) は
  7≤w≤17・w≤b≤24 の全正準面へ ew≤w かつ eh≤b で伝播。
- **検証**: 出版 improved_faces.json と JSON 全比較 a==b で完全一致
  （83面・newLower/baseline/source/box 全フィールド・tie-break 順含む）。
  入力は出版 boxes.json のみ（決定的・~1秒）。
- これにより witnesses.json → bbox_analyze.py（A4 byte-identical）→
  boxes.json → embed_gen2.py の自己再現チェーンが完結。

## 成果2: 1530z addendum A1/A2 の第三者検証

`scripts/verify_addendum.py`（Fraction 外接円述語・独自矩形 dihedral・
出版実装とコード共有ゼロ・~5秒）:

- **A1 PASS**: extras2 a=32 T=49（inputs/extras_32x32.json・違反0）の
  タイトボックスは (31,32)/(32,31) で正方形でない — erratum を独立確認。
  出版キット bbox_report.txt 行29とも一致。
- **A2 PASS**: 6基準証人（(7,7)@14・(7,9)@16・(7,12)@18・(8,8)@15・
  (8,9)@17・(9,9)@16・全て違反0）のタイトボックスは全てソース盤面
  サイズ — addendum 計算値 ((7,9)/(9,7)・(7,12)/(12,7)・(8,9)/(9,8)・
  正方形3件) と完全一致。
  - (7,9)@16・(7,12)@18 は 2d-a7-row-precision kit から取得
    （git blob eb1aa80e…/67f17a49… repo 一致・byte-exact）。
  - (7,7)@14・(8,9)@17 は 1415z kit output（sha256 MANIFEST pin 一致）。
  - (8,8)@15・(9,9)@16 は 1545z xcheck 輸送証人（X1/X3 pin）。
- **closure-42 PASS**: 36ソース+6基準の42ボックス閉包は出版83面と
  完全一致（pub_only=[]・c42_only=[]・値全一致）→ 83面リストは
  点集合付き出版証人すべてに対して完全であることが第3実装で確認。

## 所見

- なし（A1 erratum は 1530z addendum の指摘どおり・K2202 本文は
  1530z amend で既に修正済み。本キットは独立確認のみ）。

## その他のセッション状況

- (8,14)@24 colfull6 sym ジョブは稼働中（15:11:09Z 起・期限 ~18:11Z）。
  本キットの計算は単発 ~5秒で CPU 競合なし。
- 1540z kit の第三者検証（K2203 xcheck 1548z）は本セッション第1成果
  として出版済み（commit 299daa01）。

## エピステミック状態

- 11×11 空盤は **UNKNOWN** のまま。本キットは構成的下限の再現性・
  既出版証人の幾何確認であり新しい数学的主張は追加しない。
  verdicts 不消費。check.py / build.py 未実行（repo checkout なし・慣例開示）。

## 次回

- colfull6 (8,14)@24 の完了回収（UNSAT なら cap(8,14) ≤ 23 →
  position(8) ≥ 15、SAT なら position(8) = 14 が補題S下界と一致して確定）。
- 1520zキット本体の embed_gen.py in-place 置換は係レーンの判断に委ねる
  （修正版は出版済み）。
