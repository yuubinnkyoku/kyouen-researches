# 手証明メモ: XR・H・M0/M1・三分割定理・A1・(f)帰着・対称弧機構（1840z）

記号は 1815z キットに準ずる。奇数 m に対して
B = {(x,y) ∈ Z²: x²+y² = m², x ≡ 0 (mod 4)}（coset・K2623 補題 0）、
rung = B に点を持つ x 座標（x ≡ 0 mod 4）。rung r の点は (r, ±h(r)) の
2 点のみ（h(r) = √(m²−r²) > 0、r ≠ 0）。h は |x| について狭義単調減少。
5 点部分集合 S に対して span(S) = max(range_x, range_y)、
rot(S) = {(x−y, x+y)}、span_rot(S) = span(rot(S))。
W = min_{|S|=5} span(S)、D = min_{|S|=5} span_rot(S)、gap = D − W。
in-zone 構成: span_rot(S) ≤ W+6 を満たす S（脅威解析の探索窓）。

## §0 補題 R0（点ごとの単調性・全称・初等）

**R0**: 任意の S で span_rot(S) ≥ span(S)。特に D ≥ W。

証明: max_i (u_i+v_i)/2 ≤ (max u + max v)/2 ≤ max(range_u, range_v)
（u = x−y, v = x+y, (u+v)/2 = x）。よって range_x ≤ span_rot。range_y も
同様（(v−u)/2 = y）。∎

## §1 補題 XR（全チャネル・全称・初等）

**XR**: span(S) = range_y(S) のとき、P± = argmax/argmin y として
δ(S) = span_rot(S) − span(S) ≥ |x(P+) − x(P−)|。

証明: range_y = y(P+) − y(P−) = span。
v(P+) − v(P−) = (x+ − x−) + (y+ − y−) = (x+ − x−) + span ≤ range_v、
u(P−) − u(P+) = (x− − x+) + (y+ − y−) = (x− − x+) + span ≤ range_u。
x+ ≥ x− なら span_rot ≥ range_v ≥ span + (x+−x−)、そうでなければ
span_rot ≥ range_u ≥ span + (x−−x+)。∎

機械検証: xr_census.py（w ≤ 20000 の全 w2 クラス・in-zone 2832 構成・違反 0）。
チャネル（edge/arc/other/top）に依存しない点が 1530z E2（edge 限定）との違い。

## §2 補題 H（半平面バンド・全称・初等・Theorem Q の半平面一般化）

**H-band**: rung b < a（a − b = 4、b ≥ 0）に対し、上半分の B 点で
y ∈ [h(a), h(b)] を満たすものは (±a, h(a)), (±b, h(b)) の高々 4 点
（b = 0 なら 3 点）。

証明: 上半分の B 点は (x, h(x)) の形。h の単調性から
h(a) ≤ h(x) ≤ h(b) ⟺ b ≤ |x| ≤ a。rung 間隔は 4 なので
|x| ∈ [b,a] の rung は x ∈ {±a, ±b}（b=0 なら {0, ±a}）のみ。∎

**H**: 5 点 S がすべて y > 0（またはすべて y < 0）で、y 極値 P± が
隣接 rung（|x(P+) − x(P−)| = 4）にあれば矛盾（このような S は存在しない）。

証明: P± は上半分なので各々の rung の頂点: y(P+) = h(r+)、y(P−) = h(r−)。
隣接 rung r± ∈ {b, a}（b = a−4）とすると 5 点はすべて
y ∈ [h(a), h(b)]（P± が極値）かつ上半分。H-band よりこのバンドの
上半 B 点は高々 4 点。5 点の存在と矛盾。下半分も対称。∎

## §3 補題 M0・M1（rung 高さの mod 8 パリティ・全称・初等）

**M0**: すべての rung 高さ h は h ≡ ±m (mod 8) を満たす。

証明: x ≡ 0 (mod 4) なので x² ≡ 0 or 16 (mod 64)。h² = m² − x²。
h, m は奇数（x² ≡ 0 mod 16 より h² ≡ m² mod 16）。h−m = 2A, h+m = 2B
（A, B ∈ Z）とおくと h² − m² = 4AB ≡ −x² (mod 64)、つまり
AB ≡ 0 (mod 16)（x² ≡ 0 のとき）または AB ≡ −4 ≡ 12 (mod 16)
（x² ≡ 16 のとき）。いずれも右辺は偶数なので A'B'（A=2A', B=2B' と
書けば AB = 4A'B'）は偶数、A' または B' が偶数。A' 偶 ⟺ h ≡ m (mod 8)、
B' 偶 ⟺ h ≡ −m (mod 8)。∎

**M1**: w2 クラス（W ≡ 2 mod 4）の in-zone 構成で P± が隣接 rung・
異符号（P+ = (b, h(b))、P− = (a, −h(a))）なら、
h(a) ≡ h(b) ≡ εm (mod 8)（ε 一致、以下「同符号」）。

証明: このとき span = range_y = h(b) + h(a)（W2y より span = range_y、
span ≡ 2 mod 4）。M0 より h(b) ≡ ε₁m、h(a) ≡ ε₂m (mod 8)。
ε₁ = −ε₂ なら span ≡ 0 (mod 8)、しかし span ≡ 2 (mod 4) は
span ≡ 2 or 6 (mod 8) を強制し矛盾。∎

## §4 脅威三分割定理（全称・手証明・W2y は 1530z §10.1 を引用）

**定理**: w2 クラスの in-zone 構成 S（span_rot ≤ W+6）の y 極値 P± は
(i) 同一 rung（P± = (r, ±h(r))、span = 2h(r) ∈ {W, W+4}）か、
(ii) 隣接 rung・異符号（span = h(a)+h(b)）のいずれか。
arc/other/top チャネルに追加の脅威空間はない（edge の case 分解
（1815z addendum-7）と同じ 2 形状に全チャネルで帰着）。

証明: W2y（1530z proof.md §10.1・全称・初等: in-zone w2 構成は
span = range_y > range_x、span ∈ {W, W+2, W+4, W+6} ≡ 2 mod 4）より
XR が適用でき、δ ≤ (W+6) − W = 6、よって |x+ − x−| ≤ 6。
B の点は x ≡ 0 (mod 4) なので |x+ − x−| ∈ {0, 4}。
(i) |x+−x−| = 0: 同一 rung。span = 2h(r)、span ≡ W ≡ 2 (mod 4) より
span − W ≡ 0 (mod 4)、span − W ∈ {0,2,4,6} と合わせて 2h(r) ∈ {W, W+4}。
(ii) |x+−x−| = 4: H より 5 点が同一半平面に全て入ることはできない。
P± は極値なので、ある点は y > 0、ある点は y < 0、したがって
P+ > 0 > P−（異符号）。M1 より高さは同符号パリティ。∎

機械検証: xr_census.py（20k 以下全 w2 クラス・in-zone 2840 構成:
δ ≤ 6 ⟺ |x+−x−| ∈ {0,4} の違反 0・arc 324 構成はすべて XR-tight）。

## §5 A1（族A の全チャネル パラメータ化・全称・初等）

**A1**: w2 クラスの in-zone 構成で P± が隣接 rung・異符号のとき、
c = h(x+)（上側の高さ）、d = h(x−)（下側の高さ）、span = c + d とおくと:
(a) c ≡ d (mod 8)（M1）、k = (c−d)/8 は奇数、
(b) x± = σ(k·span ± 2)（σ = ±1）、
(c) 4m² = (4k²+1)(span²+16)。

証明: (a) は M1。x±² + h±² = m²（rung の定義）より
c² − d² = x−² − x+² = (x−−x+)(x−+x+) = ±4(x++x−)。
(c−d)(c+d) = ±4(x++x−) より 8k·span = ±4(x++x−)、
x++x− = ±2k·span。x+ − x− = ±4 と合わせて
x± = (±2k·span ± 4)/2 = σ(k·span ± 2)（符号の組合せは σ に吸収）。
次に m² = x+² + c² = (k·span+2)² + ((span−8k)/2)²（c − d = 8k、c + d = span
より d = (span−8k)/2）と計算すると
4m² = (4k²+1)(span² + 16)。k の奇奇性: m 奇より 4m² ≡ 4 (mod 32)。
span ≡ 2 (mod 4) で span² ≡ 4 (mod 32)·（span = 4j+2: span² = 16j²+16j+4:
j²+j 偶 ⟺ span² ≡ 4 mod 32·... 正確には span² + 16 ≡ 20 (mod 32) は
span ≡ 2 mod 4 から従う）、(4k²+1)(span²+16) ≡ 4 (mod 32) と
4k²+1 奇より 5(4k²+1) ≡ 1 (mod 8)、k² ≡ 1 (mod 2)。∎

検証: 反例 4 クラスすべてで (b)(c) が witness 座標と一致
（verify-ce-bruteforce.txt）。1815z FA3（case D チャネル）の
チャネル非依存版。脅威（span = W）では 4m² = (4k²+1)(W²+16) と
Pell 面 m² = (4k²+1)(w²+4)（W = 2w）が 1815z の族A センサス面に一致。

## §6 (f) 帰着とスコープ（修正予想の分解）

**系 (f')**: w2 クラスで gap ≤ 2 なら、
[Family V: 2h(r) = W の実現（δ ≤ 2）] または
[Family A: W = 2w（FA4・1815z）かつ D ≤ 2w+2]
のいずれかが成り立つ。

証明: gap ≤ 2 は D ≤ W+2、すなわち span_rot ≤ W+2 ≤ W+6 の
in-zone 構成の存在。三分割定理で (i)(ii) に分岐。(i) は
span = 2h(r) ∈ {W, W+4} かつ span ≤ span_rot ≤ W+2 より 2h(r) = W。
(ii) は FA4 により W = 2w。∎

本キットのセンサス（§7 参照）では第二枝は空（180 クラスすべてで
W = 2w ⟹ D = 2w+4、D ≤ 2w+2 の w2 クラスは 0）。したがって
センサス範囲では「修正予想 ⟺ Family V の 2h=W 実現が w2 に存在しない」。
第二枝の全称空虚性（W = 2w ⟹ D ≥ 2w+4）は open。

**スコープの区切り（gap-0 境界例）**: 主張 4 のクラス
m = 72361670123381105 は w0（W ≡ 0 mod 4）で gap = 0。その最適構成は
y 対称の下弧 5 点（§7）で span = range_x。w2 クラスでは W2y により
in-zone 構成は span = range_y を強制されるため、この機構は w2 では
in-zone に現れない（下の系 S'）。つまり三分割の w2 仮定は本質的で、
(f') の分解は w0 では偽（Family V でも Family A でもない gap-0 が
存在する）。修正予想（w2 スコープ）への影響はない。

## §7 対称弧機構（Lemma S・gap-0 の構造・全称・初等）

**S**: S = {(0,−m), (±a,−y₁), (±b,−y₂)}（m > y₂ > y₁ > 0 > 0、a > b > 0、
a²+y₁² = b²+y₂² = m²）とし、a − b ≥ |y₁ − y₂| かつ 2a ≥ m − y₁ とする。
このとき span(S) = span_rot(S) = 2a（δ = 0）。

証明: span(S) = max(2a, m−y₁) = 2a（仮定）。rot(S) の u = x−y 座標は
{m, a+y₁, y₁−a, b+y₂, y₂−b}: a−b ≥ y₂−y₁ より最大は a+y₁、
a−b ≥ y₁−y₂ より最小は y₁−a、range_u = 2a。v = x+y 座標は
{−m, a−y₁, −a−y₁, b−y₂, −b−y₂}: 最大は a−y₁、最小は −a−y₁、
range_v = 2a。よって span_rot(S) = 2a = span(S)。∎

m = 72361670123381105 では a = 5162106403706168、b = 2680896283693184、
y₁ = 72177309180391599、y₂ = 72311991385669263 で両条件を満たし、
この構成の span = 2a = 10324212807412336 がクラスの W と一致、
span_rot も同値なので D ≤ W、R0 より D = W（gap = 0）。
 witness は verify-ce-bruteforce.txt（総当たりで W = D を直接検証）。

**系 S'**: w2 クラスでは対称弧構成は in-zone に現れない
（span = range_x となり W2y に矛盾）。gap-0 のこの機構は w0 限定。

## 検証プロトコル

- 反例 4 + gap-0 の 5 クラス: verify_ce.py が span ≤ W の witness 列挙と
  span ≤ W−2 / span_rot ≤ D−2 の不存在を rung 窓総当たり（window ≤ 40 点）
  で直接確認（min_span 二分探索に依存しない独立経路）。
- famA_extend.py calibrate: 出版 64 クラス（K2631 famA-census-wd.jsonl）の
  W side・COUNTEREXAMPLE を再決定し 0 mismatch。
- 交差検証: 1815z addendum-7（Node.js）と本キット（Python）の重複 29 クラス
  が W/D 29/29 完全一致（crosscheck-1815z-addendum.json）。
- すべてのスクリプトは決定的（Pollard rho の c は 1,2,3,... の固定順）。
