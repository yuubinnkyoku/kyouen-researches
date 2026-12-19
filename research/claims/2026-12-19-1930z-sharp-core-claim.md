# Claim: SHARP-core (fast lane s11)

- claim_id: 2026-12-19-1930z-sharp-core-claim
- session: 2026-12-19 ~19:30Z fast lane s11
- status: OPEN
- opened: 2026-12-19T19:30Z
- scope: K2679 が残した未解決「レジーム内 (とくに family spot k = s/2+1)
  で D >= D(T) の証明」。これが閉じると予想 SHARP
  (inf minV/D = 1) が定理になる (系 DENSITY で inf minV/D(T) = 1 既証 +
  V-EXCL で minV > D 既証より、family spot で D = D(T) なら inf minV/D = 1)。
- approach (着手方針):
  (a) u/v 値多重集合の完全記述: u-値 = {+-1} u {+-f_r, +-g_r}
      (f = cos b - sin b, g = cos b + sin b, b_r = |2r phi - pi/2|)、
      v-多重集合 = u-多重集合、点集合は (u,v) -> (v,u) で対称。
  (b) zone 解析: |f|-tent / g-tent の 2 山構造 + 特殊 rung {s/2, k}、
      ペア分離 ~e'、arm 間隔の精確恒等式
      f(b1)-f(b2) = 2 sin((b2-b1)/2) g((b1+b2)/2)、
      g(b2)-g(b1) = 2 sin((b2-b1)/2) f((b1+b2)/2)。
  (c) 場合分け: 符号混合 (cross-v) => v-span >= 2 g_min > Delta、
      同符号 5 点 => arm 間隔 >= 2 sin(phi) g_min で u-span >= 8 sin(phi) g_min、
      0 近傍窓は 4 値以下、top zone ([f2, g3] 周辺) のケース解析で
      box >= Delta (T の 4 符号変形のみ box = Delta)。
  (d) 機械検証: 小 family spot (s = 6, 8, 10, 12) の全 C(n,5) 厳密列挙、
      zone 補題の有限検証、t <= 80 sweep 再現 (K2679 39/39 と照合)。
- kind: proof (hand) + machine verification
- relation: K2679 (本 claim はその未解決次課題)、K2678 (TOP3/SPEC 前提)、
  K2649 (phi/pi 無理性)
- artifacts (予定):
  - research/experiments/sharp-core-1930z-20261219/ (kit)
  - research/knowledge/items/K2680-sharp-core.md (K番号は push 直前に要再確認)
  - research/log/2026-12-19-sharp-core-1930z.md
- constraints: repo checkout なし (check.py/build.py 未実施・慣例開示)。
  PC 到達不可 (scheduled task)。11x11 空盤 UNKNOWN 不変・verdicts 不消費。

## 予備観察 (claim時点)

- K2679 near-miss (t=28, t=14): box <= 1.02 Delta の 5 点集合は 12 個のみ
  (T の 4 符号変形 = Delta、鏡像 8 個 = minV)。D と minV の間に競合なし。
- 値多重集合の等価性 (u = v) と (u,v) swap 対称性は本セッションの見立て。
  精確間隔恒等式 (b) は導出済み (未検証)。
