# K1438 完了: T2 境界の鋭さ (q=16 境界サンプル + 構成的 T5)

- 日時: 2026-11-29
- 宣言: `research/log/2026-11-29-ag2q-q16-t2-boundary-K1438-declaration.md` (commit fa20e5bf)
- kit: `research/experiments/ag2q-q16-t2-boundary-20261129/` (commit a727c169)
- knowledge item: `research/knowledge/items/K1438-t2-boundary-sharpness.md`

## 結果 (宣言の事前登録表どおり・偏差ゼロ)

1. **T5 [PROVEN-constructive・全称・初等]**: 任意の偶数 q ≥ 4 で、
   hinf=0 の hyperoval H・d ∈ ℓ∞\H に対し d を通る H-secant (q/2+1 本)
   から 1 点ずつ選ぶ構成で |S| = q/2+1・u(S) ≥ 1 > 0 = hinf の cap が
   得られる。**K1437 T2 の仮定 t ≥ q/2+2 は最適**。
2. **Part A [HEURISTIC・SEED=73002]**: t=10/11 (=q/2+2 以上) は違反
   0/4000。t=9 (=q/2+1): 181/2000・t=8: 891/2000 (最大 u=4)。
   T2/T5 の予言する境界が実験でもちょうど q/2+2 で切れる。
3. **Part B**: T5 構成 witness 100/100 (u_hist {1:95, 2:5})・hinf=0・
   d 未決定全数 (検証器が d 方向 secant の不在を独立確認)。

## 検証 (fail-closed・すべて PASS)

- Python 独立検証器 `verify_q16_t2.py` (GF(16) 多項式乗算・行列式共線・
  u 斜率再計算・self-test で失敗能力確認): **482 checks ALL_OK**。
  T5 の核心 (d 方向の secant 不在) も独立再確認。
- 決定性: 2 走 byte-identical (md5 f6e34801cbad909df3bb54823a1dab27)。
- fetch-back: kit commit a727c169 から probe_q16_t2boundary.json を取得し
  byte-exact 確認 (1/1)。

## スコープ外・不消費

t ≤ q/2+1 での u の最大値の一般式・違反の必要十分条件は未解決のまま。
標準 11×11 空盤・19 roots・二石 root・第三手・S2・closure class は不消費。
