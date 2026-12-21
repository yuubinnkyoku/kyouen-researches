# PROOF.md — K1437 一般補題 T2 / T3 / T4 の証明

補題はすべて初等 (hyperoval の 0/2 交差のみ使用)。設定: PG(2,q), q 偶数。
hyperoval H = (q+2)-arc (各線と 0 or 2 点で交わる arc)。AG(2,q) = アフィン部分、
ℓ∞ = 無限遠直線。cap/arc S ⊆ AG はアフィン点のみからなる。
u(S) = 33…一般には (q+1) 方向のうち S の secant が覆盖しない方向数
(方向 = ℓ∞ の点)。完全 AG cap: S ⊆ AG で S∪{p} が arc にならないアフィン点
p が存在しないもの (PG 拡張は ∞ 点の追加を許す)。

## T2 (u = |H∩ℓ∞| 補題)

**主張.** S ⊆ H, |S| = t ≥ q/2+2 ⟹ u(S) = |H∩ℓ∞| ∈ {0,2}。

**証明.** 方向 d ∈ ℓ∞ を固定する。d 方向のアフィン直線は AG を q 本の
互いに平行な線に分ける。

(1) d ∈ H∩ℓ∞ のとき: d を通る各 PG 直線 ℓ は H と 0 or 2 点で交わる。
ℓ ≠ ℓ∞ なら d ∈ ℓ∩H なので ℓ∩H = {d, m} (m ≠ d)。アフィン直線
(ℓ ≠ ℓ∞) の場合 m はアフィン H 点で、ℓ∩AG∩H = {m}。
よって d 方向の各アフィン線は H を高々 1 点含み、S ⊆ H から secant に
ならない。ゆえに d は未決定 (u に寄与)。

(2) d ∉ H のとき: d を通る直線のうち H の secant (ℓ∩H = 2) は
H の q+2 点を 2 点ずつ区切るのでちょうど (q+2)/2 本。そのうち ∞ 点を
含むものは H∩ℓ∞ の 2 点を結ぶ ℓ∞ 1 本のみ (hinf=2 のとき)。よって
d 方向のアフィン線で H を 2 点含むものは (q+2−hinf)/2 本。
S の secant (d 方向) が存在しない ⟺ これらの線が各々 ≤1 の S 点しか
含まない ⟸ から t ≤ (q+2−hinf)/2 ≤ q/2+1。
対偶: t ≥ q/2+2 なら d は決定される。

(1)(2) より t ≥ q/2+2 のとき未決定方向は H∩ℓ∞ ちょうどで、
|H∩ℓ∞| ∈ {0,2} (H は arc・各線との交点数は偶数)。∎

注意: 証明は同時に「t ≤ q/2+1 でのみ hinf 外の未決定方向が起こりうる」
ことを示す。実験 (Part A t=20 < 18? いや t=20 ≥ q/2+2=18 なので T2 適用内)。
Part A の t∈{20,24,27,30,33} はすべて ≥18 であり、250/250 で u==hinf。
K1435/K1436 (q=8: t∈{6}, q=16: t∈{13,14,15}) も同様に全称化される。

## T4 (完全 cap の hyperoval 包含則)

**主張.** 完全 AG cap C が hyperoval H に包含されるなら C = H∩AG、
したがって |C| = q+2−|H∩ℓ∞| ∈ {q, q+2}。特に t < q の完全 AG cap は
hyperoval に包含されない。

**証明.** C ⊆ H∩AG は明らか (C はアフィン)。p ∈ (H∩AG)\C と仮定。
C は完全なので p を通る C の secant ℓ が存在する: |ℓ∩C| ≥ 2。
C ⊆ H より |ℓ∩H| ≥ 2、H は arc なので ℓ∩H = 2 点。ℓ∩C ⊆ ℓ∩H で
|ℓ∩C| ≥ 2 = |ℓ∩H| より ℓ∩C = ℓ∩H。p ∈ ℓ∩H = ℓ∩C は C に属し矛盾。
ゆえに H∩AG ⊆ C。∎

## T3 (q=32 完全 cap スペクトラムギャップ)

**主張.** AG(2,32) の完全 cap C のサイズは ≤26 または ∈ {32,34}。
開区間 27..31 は空 (ギャップ)。23..26 の (非)存在はこの主張の範囲外。

**証明.** q=32 は偶数非平方で √(2q) = 8。Voloch (Ball–Lavrauw expository
Thm 51, arXiv:1908.10772v2): サイズ > q−√(2q)+2 = 26 の arc は
hyperoval に包含される。t ≥ 27 の完全 cap C は arc なので H ⊇ C。
T4 より |C| ∈ {32, 34}。∎

一般形 (同じ証明):
- q 偶数非平方: 完全 AG cap は ≤ q−√(2q)+2 または ∈ {q, q+2} (Voloch)。
- q 偶数平方: 完全 AG cap は ≤ q−√q+1 または ∈ {q, q+2}
  (Ball–Lavrauw Thm 49: サイズ ≥ q−√q+3/2 で hyperoval 拡張)。

## 引用 (原典照合・取得日 2026-11-29)

- S. Ball, J. Lavrauw, "Arcs in finite projective spaces", arXiv:1908.10772v2.
  https://arxiv.org/abs/1908.10772
  (HTML 版 https://arxiv.org/html/1908.10772v2 の定理文を抽出照合)
  - Thm 49: q even, arc of size ≥ q−√q+3/2 is contained in (extends to) a hyperoval.
  - Thm 50: q even, complete arc not contained in a hyperoval has size ≤ q−√q+1.
  - Thm 51 (Voloch): q even non-square, arc of size > q−√(2q)+2 is extendable.

## 限界

- T3 は Thm 49/50/51 の原典の定理文に依存する (照合済みだが、原論文の
  証明は再検証していない)。有限幾何 citation として扱う。
- T2 の境界 t = q/2+1 以下での u の値は主張しない (実験的に t=20 でも
  一致したが q/2+2=18 ≥ 20 で適用内)。
- Part B/C/D/D2 は標本調査 [HEURISTIC]。完全 cap の 23..26 帯と 15 以下の
  下限は未確定のまま。
