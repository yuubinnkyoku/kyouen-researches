# 2026-12-11 w6j principal-orbit pool 検定完走（K2149 Amendment 2）+ w6k principal-period 歩行開始

Lane: 11x11 long-term lane（22:33Z 開始のセッション）。Experiment dir:
`research/experiments/e15-principal-orbit-20261211/`（Amendment 2）。

## 何をしたか

1. **w6j 1050-state pool 検定の完走**（K2149 Amendment 2）: 20:24Z・20:46Z の
   両起動がコンテナリセットで未結果死亡していた検定を、mid-walk ckpt
   （200M ステップごと・atomic tmp+rename）+ 正確な auto-resume つきの
   `w6j_principal_hits_resumable.js` で再実行し、単一プロセスで完走
   （22:39:34Z 起動・elapsed 1031s・リセットなし）。
   **RESULT: period=2,128,387,404 = lam(#6)（EXPECTED と一致）・events=1・
   evPos=[[0,1]]・hits=62/1050 = measure census cycle#6 の groups 62 ちょうど。**
   予測 (a) の未検証残項が的中し、w6j cycle#6 = principal orbit の
   三方向一致が確定（w6g/w6h と同型）。
2. **位置レベル回転整合（第4 leg・新規）**: published
   `e15-cf-step-conjugacy-20261211/data/w6j-assigned-steps.json` に対し、
   全 62 hit で `pi == (principal 歩行 pos + 532,094,478) (mod 2,128,387,404)`。
   δ は (s,1)=1237742654826/1 の published pi から導出（(s,1) は pos=0 で hit）。
   measure の cycle#6 と principal orbit が同一 cyclic 列の回転差のみである
   ことを位置レベルで機械確認（`w6j_hits_rotation_check.js`・V0..V4 ALL-OK・
   exit 0）。hit 62 状態 = measure cycle#6 割当済み 62 状態は τ-軌道の
   互いに素性から従う。
3. **w6k principal-period 歩行の開始**（in flight・結果ではない）: 予測 (c)
   「w6k の最初の eventful λ = principal period」の数値を、判定歩行
   （e19 run1l・21:49Z レーン所有・未触）の着地に先立って計算する装置として
   22:39:27Z に開始（ckpt 500M ごとの multi-session 設計・resume protocol は
   共有ツリー work/w6k-principal-period/LAUNCH-PLAN.md）。最初の 30M ステップの
   整除性・正値不変量を独立実装で確認済み（bad=0）。本ログ時点で未閉鎖・
   **数値の主張はなし**。

## 判定とエピステミック状態

- 「各 family の唯一の eventful cycle = principal orbit」は w6g/w6h/w6j で
  三方向一致（w6j はさらに位置レベル整合）。w6k は eventful cycle 未着地で
  未検証のまま。**一般命題としては依然予測**。
- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限。本成果は判定歩行の census 構造理解であり、勝敗の前進ではない。
- repo の check.py/build.py は checkout なしで未実行（慣例開示）。

## Provenance

- 22:4xZ 黒板 claim（w6j hits 再実行 + w6k principal 歩行の 2 項目・
  21:49Z レーンの 5 walker には触れないことを明記）→ 22:39Z 両プロセス起動 →
  22:56Z w6j 着地・即時黒板記録 → 検証 → 出版。push 直前に最新 main を再取得し
  （HEAD dc61c452 不変・Amendment 2 の先行出版なしを確認）、パスの空きを
  直接取得プローブで確認する予定。
- `output/principal-w6j-hits.log` は `principal_orbit.js` の出力形式に
  組み立てた完走結果（生ログは `-resumed-raw.log`・機械可読 hit 表は
  `w6j-principal-hits-result.json`）。初版 header-only（sha256 b46344ca…）は
  git 履歴に保存。
- pool 予備判定（P 部集合 769 件を先に照合）は純粋な高速化で、hit の意味は
  published `principal_orbit.js` と同一。

## Reproduce

```sh
node scripts/w6j_principal_hits_resumable.js            # RESULT w6j: period=2128387404 ... hits=62
node scripts/w6j_hits_rotation_check.js output/w6j-principal-hits-result.json   # ALL-OK, exit 0
```
