---
id: K2048
title: "3×m・q=5 δ₂ の漸近支配と δ/δ₁ → 1 — S2[t≤2] = o(S2[t=4])（原子対の点_incidence 上界 O(m³ log⁴m) と分子上界 m^{2+t} から厳密に従う）、ゆえに δ₂ = 15·N₆·C(m−2,2)³/D·(1+o(1)) = m^{−4+o(1)}・δ₂/δ₁ = O(1/m) → 0・Bonferroni 下側から **δ/δ₁ → 1・δ(m) = m^{−3+o(1)} が無条件確定**（3×m q=5 レーンの漸近プログラムが log 因子を除き完了）"
kind: proposition
date: 2026-12-10
experiment: research/experiments/three-row-q5-deficiency-ie-20261210/
topics: [rectangles, asymptotics, maximal-safe, verification]
aliases: [q5 delta asymptotic, q5 S2 domination, δ漸近定理]
relations:
- type: extends
  target: K2042
  note: "K2042 の IE 分解（S2_by_overlap・t=4 恒等式 15·N₆·C(m−2,2)³・t=3 構造的ゼロ・Bonferroni 有限検査）を漸近まで推し進げる。本項の原子対モデルは K2042 の出版 S2_by_overlap・pairs_by_overlap を m=20/30/45 で完全再現（独立実装）"
- type: depends_on
  target: K2044
  note: "供給上界 S(N)=O(N log²N)・N₅=O(m² log²m) を incidence 補題で使用（点を通る円 ≤ 6·テンプレート数）"
- type: depends_on
  target: K2047
  note: "N₆ = Ω(m²/log m) を S2[t=4] の下界に使用。δ₁ = m^{−3+o(1)}（K2044 上界+K2047 下界）と δ/δ₁ → 1 から δ = m^{−3+o(1)}"
- type: extends
  target: K1671
  note: "K1671 の q=4 で確立した「δ₂/δ₁ → 0 ⟹ δ/δ₁ → 1」パターンを q=5 で無条件に実現。K1671 の O(1/m²) から始まった本レーンの δ 上界は K2044 で O(log²m/m³) になり、本項で δ = m^{−3+o(1)}（両側）まで確定"
artifacts:
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/scripts/verify_s2_asymptotics.py, role: verification-script}
- {path: research/experiments/three-row-q5-deficiency-ie-20261210/output/s2_asymptotics_verification.json, role: primary-output}
---

## 主定理

3×m・q=5 レーンにおいて、**すべての m ≥ m₀ に対して無条件に**

1. **S2[t≤2](m) = o(S2[t=4](m))**（t = 原子対の共有点数）
2. **δ₂(m) = 15·N₆(m)·C(m−2,2)³/D·(1+o(1)) = m^{−4+o(1)}**
3. **δ₂(m)/δ₁(m) = O(1/m) → 0**
4. **δ(m)/δ₁(m) → 1**（Bonferroni 下側 δ ≥ δ₁−δ₂ より）
5. **δ(m) = m^{−3+o(1)}**（δ₁ = m^{−3+o(1)}・K2044+K2047 と合成）

K1671 の O(1/m²) から始まった本レーンの δ の位置づけが、
**log 因子を除いて両側から確定**した。残課題は定数付き Θ(1/m³)
（供給 Θ(m)・N₅=Θ(m²) 予想の証明）のみ。

## 証明（紙証明・有限構成要素は機械検証済み）

### 原子対モデル（K2042 と同一・独立再実装で全照合）

原子 = カタログ円の 5 点部分集合（5 点円は 1 個・6 点円は 6 個 →
N₅ = N₅c + 6N₆c 個）。対の IE 第2項は P[両方の 5 点が filled] =
Π_r C(m−u_r, 4−u_r)/D（u_r = 行ごとの和集合点数・u_r ≥ 5 なら 0）。
t = |S₁∩S₂| で分解すると: t=3 は構造的ゼロ（3 点が円を一意決定）・
t=4 ⟺ 同一 6 点円の 2 個の 5 部分集合（C(6,2)=15 対/円）・
t=5 は不可能（5 共有点 → 同一円 → 同一原子）。
機械検証: m=20/30/45 で pairs_by_overlap・S2_by_overlap が出版値と
完全一致（m=45: 2,682 原子・3.6M 対を独立列挙）。

### 支配定理 S2[t≤2] = o(S2[t=4])

**Incidence 補題**（K2043 の円↔(テンプレート,cx) 全単射と
K2044 の供給上界から）:

- 点 p を通る円 ≤ 6·S(⌈√2m⌉) + O(log m) = O(m log²m)
  （p は ≤6 スロットのいずれかに入り、テンプレート+スロットが
  cx を決定する → 単射）。
- 点対 {p,q} を通る円 ≤ 6·S(⌈√2m⌉) + O(log m) = O(m log²m)
  （p のスロットが cx を決定し、円が確定 → q の通過は条件）。
- ゆえに原子を通る点/点対の数 a_p ≤ 6·(円数) = O(m log²m)。

**恒等式**: Σ_p a_p = 5·N₅ = O(m² log²m)（K2044）・
Σ_{p<q} a_{pq} = 10·N₅ = O(m² log²m)。

**対数上界**:
- t ≥ 1 共有点を持つ原子対 ≤ Σ_p C(a_p,2) ≤ max(a_p)·Σa_p/2
  = O(m log²m)·O(m² log²m) = **O(m³ log⁴m)**。
- t = 2 の原子対 ≤ Σ_{p<q} C(a_{pq},2) ≤ max(a_{pq})·Σa_{pq}/2
  = **O(m³ log⁴m)**。
- t = 0 の原子対 ≤ C(N₅,2) = O(m⁴ log⁴m)。

**分子上界**: 任意の対の分子 Π_r C(m−u_r,4−u_r) ≤ m^{Σ(4−u_r)}
= **m^{2+t}**（Σu_r = 10−t・u_r ≥ 5 なら分子 0）。

**合成**:
- S2[t=0] ≤ O(m⁴ log⁴m)·m² = O(m⁶ log⁴m)
- S2[t=1] ≤ O(m³ log⁴m)·m³ = O(m⁶ log⁴m)
- S2[t=2] ≤ O(m³ log⁴m)·m⁴ = O(m⁷ log⁴m)
- S2[t=4] = 15·N₆·C(m−2,2)³ ≥ Ω(m²/log m)·Ω(m⁶) = **Ω(m⁸/log m)**
  （K2047・t=4 恒等式は K2042 で 42/42 検証済み）

ゆえに S2[t≤2]/S2[t=4] = O(log⁵m/m) → 0。∎

### 帰結

δ₂ = S2[t=4](1+o(1)) = 15·N₆·C(m−2,2)³/D·(1+o(1))。
N₆ = m^{2±o(1)}（K2047 下界・K2044 上界）より δ₂ = m^{−4+o(1)}。

δ₂/δ₁ ≤ (1+o(1))·15·N₆·C(m−2,2)³/(6·N₆·C(m−2,2)²·C(m−1,3))
= (1+o(1))·2.5·C(m−2,2)/C(m−1,3) ~ **7.5/m → 0**
（δ₁ ≥ 6N₆·C(m−2,2)²·C(m−1,3)/D を使用）。

Bonferroni（K2042・m=4..20 で有限検査済み）: δ₁−δ₂ ≤ δ ≤ δ₁ より
1 − δ₂/δ₁ ≤ δ/δ₁ ≤ 1 → **δ/δ₁ → 1**。δ₁ = m^{−3+o(1)} と合わせて
**δ = m^{−3+o(1)}**（無条件・両側）。∎

## 機械検証（s2_asymptotics_verification.json）

- **原子対モデルの独立再現**: m=20/30/45 で atoms/pairs/S2 が出版値と
  完全一致（m=45: 2,682 原子・t=4 6,270 対すべて同一円・t=3=t=5=0）。
- **Incidence**: Σa_p = 13,410 = 5N₅・Σa_pq = 10N₅・
  max circles/点 = 32 ≤ 6·16 テンプレート・max circles/点対 = 6。
- **分子上界**: m=45 の全 3.6M 対で分子 ≤ m^{2+t}・違反 0。
- **有限境界の全点検査**: δ₂/δ₁ ≤ 2.5·C(m−2,2)/C(m−1,3) +
  S2[t≤2]/(6N₆C(m−2,2)²C(m−1,3)) が m=4..45 全 42 点で成立
  （m=45: 0.1634 ≤ 0.1748・t4 項 0.1705）。
- S2[t≤2]/S2[t=4] は m=45 で 0.0254（t=1 が 0.56%・t=2 が 1.82%・
  t=0 が 0.09% — t=1 の 65% は和集合行形状 (4,3,2)・
  t=2 の 59% は共有 2 点が異なる行・和集合 (3,3,2)）。

## エピステミック状態

- 主定理（S2 支配・δ₂/δ₁ → 0・δ/δ₁ → 1・δ = m^{−3+o(1)}）は
  **無条件の数学的定理**（紙証明・K2042/K2043/K2044/K2047 に加えて
  incidence 補題が本項の新規要素。有限構成要素は機械検証済み）。
- 定数付き Θ(1/m³)・δ₂ = Θ(1/m⁴)・供給 Θ(m) は引き続き予想
  （log 因子の除去が残課題）。
- δ₂[t=1]/δ₂[t=2] の幾何学的完全分類（どの円対が点を共有するかの
  模様）は本項では上界のみを使用し、分類としては未完了
  （有限データの構造観察は上記のとおり記録）。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・check.py/build.py 未実行
  （repo checkout なし・慣例開示）。
- K2048 は仮番号（main 反映時に空きを確認して付番）。
