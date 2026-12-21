# Claim: SHARP-core (fast lane s11)

- claim_id: 2026-12-19-1930z-sharp-core-claim
- session: 2026-12-19 ~19:30Z fast lane s11
- status: CLOSED
- opened: 2026-12-19T19:30Z
- closed: 2026-12-19T20:30Z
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
- artifacts:
  - research/experiments/sharp-core-1930z-20261219/ (kit: proof.md,
    README.md, MANIFEST-sha256.txt, scripts/, outputs/ 14 JSON)
  - research/knowledge/items/K2680-sharp-core.md (kind: theorem,
    status: proved)
  - research/log/2026-12-19-sharp-core-1930z.md
- constraints: repo checkout なし (check.py/build.py 未実施・慣例開示)。
  PC 到達不可 (scheduled task)。11x11 空盤 UNKNOWN 不変・verdicts 不消費。

## 予備観察 (claim時点)

- K2679 near-miss (t=28, t=14): box <= 1.02 Delta の 5 点集合は 12 個のみ
  (T の 4 符号変形 = Delta、鏡像 8 個 = minV)。D と minV の間に競合なし。
- 値多重集合の等価性 (u = v) と (u,v) swap 対称性は本セッションの見立て。
  精確間隔恒等式 (b) は導出済み (未検証)。

## 結果 (closure)

**成功。scope を全達成し予想 SHARP を定理に格上げした。**

- **[PROVED] 定理 SHARP-core**: t = A/B > 1 有理、s = round(π/(2φ)) 偶数
  ≥ 18 (⟺ φ ≤ π/35)、k = s/2+1 の family spot で
  D = D(T) = M·Δ (Δ = 2 sin2φ(cos e+sin e)、e = |sφ−π/2| ≤ φ/2)、
  かつ box = D(T) を達成する 5 点部分集合は T−, T+ = σT−, νT−, νT+
  の 4 個のみ (T± = {pair@p1, pair@p2, single@p3})。
- **[PROVED] 系 SHARP**: inf minV/D = 1 (有理 t > 1, P ≥ 3)。
  K2679 予想 SHARP を閉じる。
- 証明は claim の見立て (a)-(d) を前提に、点分類を Pa/Pb/Pc/Pd + q0
  に精密化し、ケース木 C0/C1/C2/C5a/C5b に再構成。
  C5b の等号強制 (Q(σ₂,σ₃) = Δ) + K2649 無理性補題で β = π/4 境界を
  排除し S = T∓ のみを導出。4 機械不等式 (T2/Tj2/T5a/Δ<1) は
  φ_max = 22/245 endpoint の厳密有理数チェックで全区間を担保。
- 機械検証 [COMPUTED] 全 PASS: trig allOK、lemmas 60 スポット
  (t ∈ [4,130])、family 120、rational 94、enum (WD_core vs 独立全列挙
  一致)、nearmin (box < minV は 4 集合のみ、@1.02 で 12 個 =
  K2679 nearmiss 再現)、sweep-repro 39/39。決定性 2 回バイト一致。
- 追加成果 [OBSERVED]: D の第 2 値 = min{minV, g[p1]−f[s/2−2]}
  (F4 族 {Pa@(s/2−2), Pa@p1, Pa@p2, Pa@p3, Pb@p1} の
  box = M·2sin2φ·g(2φ−e)、t = 15/24/33 で厳密一致、27/60 スポット)。
- 途中で nearmin モードの多重カウントバグを発見・修正
  (u-min/u-max 点固定方式に変更) し、修正後に全検証を再実行。
