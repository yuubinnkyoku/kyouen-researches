# 2d diagonal chain ext 2312z — third-party xcheck (0100z, 2026-12-13)

独立（第三者）検証キット。検証対象は 2312z レーンの対角連鎖 addendum
`research/experiments/2d-diagonal-chain-ext-2312z-20261212/` のうち、
2026-12-13 00:32-01:06Z に出版された **a=78, a=79, a=80 の3ステップ**
（新規構成的主張: cap(78,78) ≥ 85・cap(79,79) ≥ 86・cap(80,80) ≥ 87、
タイトボックス 42×76・42×79・44×79 による cap(42,76) ≥ 85・
cap(42,79) ≥ 86・cap(44,79) ≥ 87、cap(a,a) ≥ a+7 の a=8..80 73連続値）。

本セッション（長期レーン 0050z 継続・scheduled task・パソコン到達不可）は
対象キットの出版レーンとコード・コンテナを共有しない。幾何述語は
出版キット（ablib.js / verify_witness.py / extdiag_fast.js）と無共有の
自作完全整数 Bareiss 4×4 行列式（行スケール [x²+y², x, y, 1]・
det=0 ⟺ 4点共円または共線）。

## 結果（XCHECK0100Z OK — 全軸PASS・BAD=0）

- **X1 輸送ピン 13/13**: 検証に使った出版ファイル14件のうち
  ピン対象13件がすべて出版 MANIFEST-sha256 と一致
  （seed_extdiag_73x73_80.json は a=74 用で本キット範囲外のため SKIP
  開示）。a=80 ファイル群は出版 MANIFEST の 01:06Z 更新版で pin。
- **X2 独立幾何（安全性）4/4**: a=77 種子（84点・1,929,501組・禁止0）・
  a=78（85点・2,024,785組・禁止0）・a=79（86点・2,123,555組・禁止0）・
  a=80（87点・2,225,895組・禁止0）。quads 総数は出版
  quadsScanned と各ステップで完全一致。→ cap(78,78) ≥ 85・
  cap(79,79) ≥ 86・cap(80,80) ≥ 87 を独立述語で確認。
- **X3 タイトボックス 4/4**: 77: 41×76・78: **42×76**（幅階梯 41→42）・
  79: **42×79**（高さ階梯 76→79）・80: **44×79**（幅階梯 42→44）。
  すべて出版主張と一致。ボックス単調性により cap(42,76) ≥ 85・
  cap(42,79) ≥ 86・cap(44,79) ≥ 87 が従う。
- **X4 入れ子（座標）3/3**: witness(77) ⊂ witness(78)（追加点 (41,36) =
  78盤 idx 3234）・witness(78) ⊂ witness(79)（追加点 (41,78) = 79盤
  idx 3317）・witness(79) ⊂ witness(80)（追加点 (43,72) = 80盤
  idx 3512）。すべて出版 method 記録と一致。**注意（開示）**: 入れ子は
  盤面座標 (x,y) での比較であり、raw idx 比較では盤幅の違いで成立しない
  （77/78/79/80 盤で同一座標の idx が異なるため）。検証器は両変換を
  明示的に行う。
- **X5 出版検証器再実行 4/4**: kit-pin の verify_witness.py で
  a=77..80 すべて WITNESS-OK（forbiddenQuads=0）。
- **X6 エンジン決定性再実行 3/3**: 出版 pin 済み extdiag_fast.js
  （1d593d7c…・改変ゼロ）+ 出版 seed（byte-exact 再取得）で
  a=78・a=79・a=80 の全ステップを別コンテナで再実行し、
  **JSON 行・抽出 JSON・ヘッダ/validity 行がすべて出版と一致**
  （a=78/79: 抽出 JSON sha256 f9f5310a… / 731a4779… が出版 pin と
  byte 一致。a=80: キット出版後の同一セッション追跡再実行
  （`output/rerun80/`・01:31-01:42Z）で確認。log 実質行
  （ヘッダ/validity/JSON）は出版と byte-identical・抽出 JSON 本体
  821B も byte-identical。出版 pin c7900d61… は出版側抽出器の末尾LF
  付き 822B であり、再実行抽出（LFなし・sha256 d97b0432…）との差は
  その LF 1バイトのみ。全比較記録は
  `output/rerun80/verify_rerun80.txt`）。
  再実行コマンドは scripts/rerun_steps.sh。
- 決定性: xcheck driver 2連続実行が byte-identical（exit 0）。

## 主張への含意

- cap(a,a) ≥ a+7 の a=78, 79, 80 リンク、cap(42,76) ≥ 85・
  cap(42,79) ≥ 86・cap(44,79) ≥ 87 のボックス面は第三者検証済み。
- 73連続値（a=8..80）の全称は未証明のまま（観測）。

## エピステミック状態

11×11 空盤は **UNKNOWN** のまま・verdicts 不消費。本キットは構成的
証人（存在主張）の第三者検証であり、UNSAT なし・勝敗の主張なし。
check.py/build.py 未実行（repo checkout なし・慣例開示）。
パソコン到達不可（scheduled task 実行）。
