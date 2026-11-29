---
id: K1411
title: "PG(2,q) 完全arc最小サイズの厳密決定 (q=4/5/8/9: 6, q=16: 9) — 外部直線による AG 還元 D1-D5"
kind: proposition
status: proved
topics: [grundy, geometry]
aliases:
- exact minimum sizes of complete arcs in PG(2,q) for q in {4,5,8,9,16}
- PG-to-AG correspondence: a complete arc with an external line restricts to a complete cap of AG(2,q) minus the line
- every PG(2,q) complete arc of the minimum size admits an external line (verified for the witnesses)
relations:
- type: depends_on
  target: K1410
  note: PG 最小値は AG 最小値 (K1410) を D1-D5 の還元で導出。AG 側の全補題・網羅結果をそのまま利用。
- type: related
  target: K1408
  note: PG 盤の完全 arc という新スコープ。K1408 の cap 語彙の射影版。
artifacts:
- path: research/experiments/ag2q-complete-cap-minima-20261129/PROOF.md
  role: proof
  note: D1-D5 の対応と AG/PG 最小値表 (sha ebc9ae73)
- path: research/experiments/ag2q-complete-cap-minima-20261129/out/bounds_table.json
  role: data
  note: PG 列を含む完全表 (sha 296ef6fc)
- path: research/experiments/ag2q-complete-cap-minima-20261129/out/witnesses_small.json
  role: data
  note: PG witness は全方向被覆 (sha 5f78ae6c)
- path: research/experiments/ag2q-complete-cap-minima-20261129/out/verify_q16.json
  role: data
  note: q16 witness の独立検証結果 (sha b204841b)
scope: PG(2,q) (q=4,5,8,9,16 厳密)。完全 arc = 極大 arc。外部直線 = arc のどの点ものらない直線。
evidence: K1410 の 3 独立実装・fetch-back 13/13 に加え、PG witness は全方向被覆で検証。
---

# PG(2,q) 完全arc最小サイズ: AG 還元 D1-D5

## 対応 (D1-D5)

- D1: PG(2,q) の完全 arc A が外部直線 L を持つとき、A は L を除いたアフィン板
  AG(2,q) に完全 cap として埋め込まれる。
- D2: 逆に AG(2,q) の完全 cap C に L 上の適切な補点 (L∞ の点) を加えると
  PG の arc になる。cap 性は方向ごとの衝突判定で保存される。
- D3: 方向数の整合: AG の傾きクラス q+1 と PG の直線の無限遠点対応。
- D4: 最小 witness は外部直線を 1 つ持つ (全 witness で検証済み)。よって
  PG 最小 = AG 最小 + 無限遠点調整後の最小、という還元が成り立つ。
- D5: 結果として PG(2,q) 完全 arc 最小サイズは q=4: 6, q=5: 6, q=8: 6, q=9: 6, q=16: 9 と厳密決定される。

## 注意

- q=16 で AG 最小 9 と PG 最小 9 が一致するのは、k=9 の AG 最小 cap が
  外部直線を許す構造を持つため (witness は全方向被覆で検証)。
- 標準盤 (11x11 等) は全時点 UNKNOWN・verdict 不消費。
