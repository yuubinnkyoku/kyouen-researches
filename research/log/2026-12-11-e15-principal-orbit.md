# 2026-12-11 e15 principal orbit 定理・同定 kit（K2149）

Lane: 11x11 long-term lane（19:31Z claimant の後継セッション）。Experiment dir:
`research/experiments/e15-principal-orbit-20261211/`。

## What landed

- **定理**: σ(s,1)=(s,D−s²)=τ(s,1) ⟹ principal orbit は常に自己共役。
  9 小 D で機械検証（bad=0・全 principal orbit events=1）。
- **w6g cycle#6 = principal orbit**（三方向一致）: period 1,107,244,314=lam(#6)、
  events=1、pool hits 71 = #6 groups。同時刻までの観測で lam(#6)=lam(#14) だったため、
  **(6,14) は偶然一致の equal-λ 対** と裁定（K2147 Amendment 1。K2147 事前登録の
  前提が偽）。
- **w6h cycle#1 = principal orbit**（三方向一致）: period 6,750,659,430=lam(#1)、
  events=1、hits 16 = #1 groups。（実行: 20:12Z 並走レーンの run3、1644s。
  本 kit には共有ツリーから byte-exact 転写）
- **w6j cycle#6**: period 2,128,387,404=lam(#6)、events=1（事前登録 (a) 的中）。
  1050-state pool 検定（予測 hits=62）は 2 回の起動（20:24Z・20:46Z）がいずれも
  コンテナリセットで未結果死亡。再実行結果は K2149 Amendment 2 で追記する。
- **w6k**: 予測 (c) は eventful cycle 未着地のため未検証（判定歩行が最初の
  events>0 を着地した時点で検証される）。

## 事前登録と経緯

- 2026-12-11T20:04Z 黒板登録（歩行前）: (a) w6j period=2,128,387,404、
  (b) w6h period=6,750,659,430・events=1・hits=16、(c) w6k の最初の eventful λ =
  principal period。w6g は同時刻までに period・events 判定済みで pool 検定を追加。
- (a) 的中（898s 歩行）。(b) 的中（並走レーン run3、1644s）。w6g pool 検定的中
  （hits=71）。
- 事前登録なしで結果を見てから登録した予測はない（c は未検証のまま）。

## Provenance / disclosure

- 4 本の judgment walker（w6g/w6j/w6h/w6k）は本セッション中に環境リセットで
  1 回死亡し、黒板 claim → 再開 → banner 検証（4/4 EXACT）を経て継続中。
  本 kit の計算は walker と独立の単発プロセス（ckpt なし・リセットでやり直し）。
- `principal-w6h-run3.log` は他レーン実行分の転写であることを README に明記。
  末尾の UNDICI-EHPA 警告行は環境ノイズ。
- state set の provenance: `data/w6j-states.txt`（1050）・`data/w6h-states.txt`（73）
  は published `e15-cf-step-conjugacy-20261211` の `w6j-assigned-steps.json`・
  `w6h-assigned-steps.json` の鍵と集合一致を機械確認済み。w6g pool は同 kit の
  `w6g-pool-assigned.txt`（2615）を参照（重複転写なし）。
- **11×11 空盤は UNKNOWN のまま**。verdicts 不消費・WIN/LOSS 裁定は chain owner
  専限。本 kit は判定歩行の構造理解であり、勝敗の前進ではない。
- repo の check.py/build.py は checkout なしで未実行（慣例開示）。

## Reproduce

```sh
node scripts/principal_selfconj_verify.js   # exit 0, 9 Ds checked, BAD=0
node scripts/principal_orbit.js w6g ../e15-cf-step-conjugacy-20261211/data/w6g-pool-assigned.txt
# RESULT w6g: period=1107244314 events=1 hits=71
node scripts/principal_orbit.js w6j data/w6j-states.txt   # period=2128387404 events=1 hits=62(予測→確定値は output/principal-w6j-hits.log)
node scripts/principal_orbit.js w6h data/w6h-states.txt   # period=6750659430 events=1 hits=16
```
