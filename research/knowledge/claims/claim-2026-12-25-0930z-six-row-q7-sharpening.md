---
id: claim-2026-12-25-0930z-six-row-q7-sharpening
status: CLOSED
opened: 2026-12-25T09:30:00Z
closed: 2026-12-25T09:32:30Z
opened_by: fastlane autonomous run (0930z)
kit: research/experiments/six-row-q7-sharpening-0930z-20261225/
item: K3252
---

# claim: 六行・q=7上界259 + Melchior per-stone予算によるq=6列鋭鋭化（0930z）

## 主張

1. **MOD9-SIX**: 標準六行盤で 6 点以上の盤内格子点を持ち 5 行以上を占有する
   円は存在しない（K0072 mod9 補題の六行拡張。非連続 4 行集合が新規検証対象）。
2. **U67**: M_{6,7} ≤ 259（旧 402）。全 m ≥ 259 で全極大安全集合は 36 石・
   g(S) = (36−|S|) mod 2。よって M_{6,7} ∈ [23, 259]。
3. **MEL-PS**: 種類 1 円の各石予算は Melchior 反転で
   floor((C(N,2)−3)/(C(r−1,2)+r−4)) に置換できる。q=6 で最鋭
   （N=20 で 26 < 30 < 31）。
4. **Q6-COL**: q=6 列の一般上界 U_{w,6} が w=4..12 で系統改善
   （w=5: 249→245）。M_{5,6} ∈ [23, 245]。
5. **QGE7-NOOP**: q=7 では（全称）per-stone 予算の鋭鋭化は U_{w,7} に
   一切影響しない。q=8,9 でも w=3..12 の数値判定で U 不変。

## 検証

- `scripts/upper_bound_verify.py`: ALL PASS・決定的（再実行 byte-identical 2 回）。
  mod9 全ケース（可能組 0）・K0342 回帰（12,376 六点集合・427,350 行対）・
  per-stone 四種全表・(6,7)/(5,7)/(5,6) 整数計画・K0318 出版値 6 点
  (40, 29, 140, 77, 3870, 2022) + K1789 アンカー 138 の完全再現・全列挙交差検算。
- `scripts/circle_audit.py`: 6×6..6×12・5×6..5×12 の全三点組円完全生成
  （計 139,252 円）。6 点以上・5 行以上占有の円 0 件。

## 開示

- 上界は十分条件であり真の安定化長ではない。下界は既存 witness のまま。
- 円監査は m ≤ 12。全称根拠は手証明（mod9・Melchior・K0342）。
- blocker 円の実盤面弦対消費監査は未実施（上界の正当性に不要）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。check.py/build.py 未実施
  （repo checkout なし）。
- 6x23 SAT 前線は別レーン takeover 中。本 claim は上界のみ。

## クローズ条件

K3252 item + 実験 8 ファイルが main に反映され fetch-back で byte-exact
確認できたら CLOSE。

## クローズ記録

- 出版コミット: a6d628c4（9 ファイル 1 コミット・2026-12-25T09:32Z）
- fetch-back: 9/9 byte-exact 確認済み
- K3252 item・実験キット（README・scripts 2・outputs 2・MANIFEST-sha256）・log
  すべて main 反映済み
