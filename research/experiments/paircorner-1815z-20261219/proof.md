# pair-corner 等号分類と winner-is-TT への還元 (1815Z fast lane s11)

claim: 2026-12-19-1815z-paircorner-claim / kit: paircorner-1815z-20261219

本書は以下の定理群の手証明と、機械検証 (scripts/paircorner_verify.py、
全数・厳密整数・決定性 2 回バイト一致) の結果を記録する。

- 補題 PC (pair-corner lemma、任意点集合) [PROVED]
- 系 PC1 (W ≤ D、failure の D-winner は等号部分集合) [PROVED]
- 命題 T2V ((T2) の恒真性、K2669 への簡約) [PROVED]
- 命題 VP (垂直 partner 特徴づけ |x_c| ≥ max(|x_R|, |H_R|)) [PROVED]
- 定理 EQ (モデル等号部分集合の完全分類) [PROVED]
- 定理 RED (水平型 D-winner ⟹ TT 同時勝者、W = D = minTT) [PROVED]
- 系 k2 (k = 2 での無条件 winner-is-TT) [PROVED]
- 開放問題 V-EXCL (鋭形垂直排除) [OPEN] + 機械データ [COMPUTED]

## 1. 記法・前提

W(S) = max(xspan(S), yspan(S))、D(S) = max(uspan(S), vspan(S))、
u = x − y、v = x + y。W = min over 5 点部分集合 W(S)、D = 同様。

k-ladder モデル (K2649 系 Tka): t = A/B > 1 有理 (整数スポットは B=1、
t ≥ 2)。rung 0: (0, ±H₀)、rung r: (±x_r, ±H_r) (4 符号)、
H_r + i·x_r = (A−iB)^{k+r}(A+iB)^{k−r}、|H_r + i x_r| = m = (A²+B²)^k = H₀。
φ = arctan(B/A)。x_r = −m sin 2rφ、H_r = m cos 2rφ。

**φ/π の無理性**: φ/π ∈ ℚ とすると tan(φ) = B/A は有理度の有理数。
Conway–Jones (有理度の有理 tan は 0, ±1 のみ) より B/A ∈ {0, ±1}。
A > B ≥ 1 (t > 1) より B/A ∈ (0,1) で矛盾。よって φ/π ∉ ℚ。

**系 (cross-rung 一致の排除)**: |x_r| = |x_{r'}| (r ≠ r') なら
sin²2rφ = sin²2r'φ ⟹ (r ± r')·2φ ≡ 0 (mod π) ⟹ φ/π ∈ ℚ で矛盾。
|H_r| = |H_{r'}| も同様 (cos²)。x_r = 0、H_r = 0 も同様に排除。
したがってモデル内の軸平行ペア (等 y または等 x の 2 点) は次に限る:

- 水平 (等 y): 同一 rung 同側ペア {(x_r, H_r), (−x_r, H_r)} (ギャップ 2|x_r|)
- 垂直 (等 x): 同一 rung ペア {(x_r, H_r), (x_r, −H_r)} (ギャップ 2|H_r|)
- rung 0 垂直ペア {(0, H₀), (0, −H₀)} (ギャップ 2H₀)

**大きさの単調性** (X = |x_r|、h = |H_r|、X² + h² = m²):
f(X) = X − h = X − √(m²−X²) は X に関して狭義単調増加
(f′ = 1 + X/√(m²−X²) > 0)。
g(X) = X + h は X = m/√2 まで狭義増加、以降狭義減少 (単峰)。
g(X) ≥ m 常に (|sin| + |cos| ≥ 1)、g(√(m²−X²)) = g(X) (対称)。
ε_r := dist(2rφ, πℤ) ∈ [0, π/2] とおくと X_r = m sin ε_r、h_r = m cos ε_r
(sin の [0, π/2] 単射性より X 順序 = ε 順序、h はその逆順)。

## 2. 補題 PC (pair-corner lemma) [PROVED・任意有限点集合]

**主張**: |S| ≥ 2 の任意の有限点集合 S ⊂ ℝ² に対し、

(a) xs ≤ (us + vs)/2 ≤ D(S)、ys ≤ (us + vs)/2 ≤ D(S)。特に W(S) ≤ D(S)。

(b) W(S) = D(S) ⟺ S が次のいずれかの**コーナーペア** {p, q} を含む:
   - H 型: y_p = y_q かつ p が u 最大値と v 最大値を**同時に**達成し、
     q が u 最小値と v 最小値を同時に達成する (ギャップ g = x_p − x_q)。
   - V 型: x_p = x_q かつ p が u 最小値と v 最大値を同時に達成し、
     q が u 最大値と v 最小値を同時に達成する (ギャップ g = y_p − y_q)。
   このとき W(S) = D(S) = g であり、S の全点はコーナーペアの張る
   (u, v) 箱 [u_q, u_p] × [v_q, v_p] (V 型は対応する組) に含まれる。

**証明** (a): x = (u+v)/2 より 2·xs = span(u+v) ≤ span(u) + span(v) =
us + vs ≤ 2·max(us, vs) = 2·D(S)。ys についても y = (v−u)/2 で同様。∎

(b) (⟸): H 型とする。us ≥ u_p − u_q = (x_p − y_p) − (x_q − y_q) = x_p − x_q = g、
また us = umax − umin = u_p − u_q = g (p, q が両極値)。同様に vs = g。
よって D(S) = g。一方 xs ≤ (us+vs)/2 = g (a より) かつ xs ≥ x_p − x_q = g
より xs = g、ys ≤ g より W(S) = g。V 型は対称
(us = u_q − u_p = y_p − y_q = g、vs = v_p − v_q = g、ys = g、xs ≤ g)。∎

(b) (⟹): W(S) = D(S) =: v とする。xs = v の場合 (ys = v の場合は鏡像):
2v = 2·xs = span(u+v) ≤ us + vs ≤ 2·max(us, vs) = 2v なので等号が全域で成立。
特に us = vs = v と span(u+v) = us + vs。一般に
span(u+v) ≤ (umax + vmax) − (umin + vmin) = us + vs であり、
等号は max(u+v) = umax + vmax (ある 1 点が u 最大と v 最大を同時達成)
かつ min(u+v) = umin + vmin (ある 1 点が両最小を同時達成) のときに限る。
よって p: (u_p, v_p) = (umax, vmax)、q: (u_q, v_q) = (umin, vmin) が存在。
us = vs より (u_p − u_q) − (v_p − v_q) = 0。u_p − u_q = x_p − y_p − x_q + y_q、
v_p − v_q = x_p + y_p − x_q − y_q なので、差は 2(y_q − y_p) = 0、
すなわち **y_p = y_q**。ギャップ x_p − x_q = (us + vs)/2 = v。
{p, q} は H 型コーナーペアでギャップ = v。ys = v の場合も同様に
p: (umin, vmax)、q: (umax, vmin) が存在し、us = vs より x_p = x_q
(V 型)、ギャップ y_p − y_q = v。∎

**機械検証 [COMPUTED]**: {0..5}² の全 5 点部分集合 376,992 件
(等号 7,244 件、bad 0)、{0..3}² のサイズ 2..7 全部分集合 26,316 件
(等号 428、bad 0)、乱数 5 点部分集合 200,000 件 (等号 1,138、bad 0、
W > D 違反 0)、構成コーナー配置 40,000 件 (H/V 各 20,000、
W(S) = D(S) = ギャップの違反 0)。outputs/lemma.json。

## 3. 系 PC1: W ≤ D と failure の構造 [PROVED]

(a) の部分集合不等式より、大域でも **W ≤ D**
(W = min_S W(S) ≤ W(S_D) ≤ D(S_D) = D、S_D は D-winner)。

**系**: failure (W = D) で S* を任意の D-winner とすると
W(S*) ≤ D(S*) = D = W ≤ W(S*) より W(S*) = D(S*) = W = D。
すなわち **failure の任意の D-winner は等号部分集合**であり、
補題 PC のコーナーペア構造を持つ。∎

## 4. 命題 T2V: (T2) は恒真 [PROVED・K2669 への簡約注記]

rung ペアを |x| ラベル (x_{r'} ≤ x_R) で選ぶ。ε_{r'} ≤ ε_R (§1) より
min(h_R, h_{r'}) = h_R。よって (T2) は
2x_R + h_R ≥ H₀ ⟺ 2 sin ε_R + cos ε_R ≥ 1。
ε ∈ [0, π/2] で h(ε) = 2 sin ε + cos ε は h′ = 2 cos ε − sin ε より
ε = arctan 2 で最大 √5、端点で h(0) = 1、h(π/2) = 2。
よって h(ε) ≥ 1 が全区間で成立し、**(T2) は全 rung ペアで常に真**。

帰結: K2669 の定理 TT において (T2) は条件として空 (vacuous) であり、
タイ条件は (T1) のみに簡約される。また同側構造の W(S) = 2x_R は
(T2) なしで常に成立する。K2669 の証明書 (8832 ケース) には影響しない
((T2) が真であることの検証としては正しい)。

**機械検証 [COMPUTED]**: k = 2..24 × t = 2..40 (897 スポット) の全
rung ペアで (T2) 違反 0 件、tt_ties の出力 == (T1) のみによるペア集合
(不一致 0)、全ペアで構成クラスターの直接スパンが
W(S) = 2x_R (常時)・D(S) = 2x_R ⟺ (T1) (不一致 0)。outputs/grid.json。

## 5. 命題 VP: 垂直 partner の特徴づけ [PROVED]

**主張**: rung R ≠ c に対し、
f_c ≥ f_R かつ g_c ≤ g_R ⟺ |x_c| ≥ max(|x_R|, |H_R|)。
(f_c = |x_c| − |H_c|、g_c = |x_c| + |H_c|。)

**証明** (⟸): X_c ≥ max(X_R, h_R) ≥ m/√2 より c は g の減少側。
X_R ≥ m/√2 なら X_c ≥ X_R より g_c ≤ g_R (減少性)・f_c ≥ f_R (f 増加性)。
X_R < m/√2 なら X_c ≥ h_R = √(m²−X_R²) > m/√2 で
g_c ≤ g(h_R) = g(X_R) = g_R (g の対称性)、f_c ≥ f(X_R) = f_R (f 増加性、
X_c ≥ h_R ≥ X_R)。
(⟹): f_c ≥ f_R より X_c ≥ X_R (f 増加性)。X_R ≥ m/√2 なら
max(X_R, h_R) = X_R で完了。X_R < m/√2 とし X_c < h_R を仮定して矛盾。
X_c ≥ m/√2 なら g 減少性より g_c > g(h_R) = g_R で矛盾。
X_c < m/√2 なら g 増加性より g_c ≤ g_R ⟹ X_c ≤ X_R、さらに
f_c ≥ f_R と f 増加性より X_c ≥ X_R、よって X_c = X_R ⟹ (同一円上)
ε_c = ε_R ⟹ c = R で矛盾 (§1 無理性)。∎

**機械検証 [COMPUTED]**: 同グリッド全順序対 (R, c) で不一致 0 件。

## 6. 定理 EQ: 等号部分集合の完全分類 [PROVED・有理 t > 1]

**主張**: k-ladder (有理 t > 1) の 5 点部分集合 S が W(S) = D(S) を
満たすのは、次の 2 型のいずれかのとき、かつそのときに限る。

**(H) 水平型**: コーナーペア = 同一 rung 同側水平ペア@R
(§1 より水平コーナーペアはこれのみ)。その (u,v) 箱の内部の
モデル点は次のすべて:
- ペア自身 (2 点);
- **同側の rung-0 点** (0, sign(H_R)·H₀): 常に入る
  (所属 ⟺ |x_R| + |H_R| ≥ H₀、§1 の |sin|+|cos| ≥ 1 で恒真);
- partner rung r (f_r ≤ f_R ∧ g_r ≤ g_R) の**同側ペアの両点**
  (片方だけの所属は不可能: 両点の所属条件が同一)。
  f_r ≤ f_R は X_r < X_R から自動 (f 増加性)、よって partner 条件は
  **(T1) g_r ≤ g_R のみ**。
- 反対側 rung 点・反対側 rung-0 点: 入らない
  (所属は g_r ≤ f_R ≤ m ≤ g_r 等の退化条件のみで成立)。
等号部分集合はペア@R + 「同側 rung-0 点と partner 同側ペアの点」から
**任意の 3 点** (rung-0 点は最大 1 点なので、partner rung が
1 個なら TT クラスター {rung-0, pair@r, pair@R} に限り、
2 個以上なら rung-0 を含まない組成も可)。
値 = W(S) = D(S) = 2|x_R|。

**(V) 垂直型**: コーナーペア = 同一 rung 垂直ペア@R
(§1 より垂直コーナーペアはこれと rung-0 ペアのみ、後者は退化)。
その (u,v) 箱に入るモデル点は、x 符号がペアと同じ側にある
rung c の点 (x_c, ±H_c) のみで、所属は
f_c ≥ f_R ∧ g_c ≤ g_R、すなわち命題 VP より
**|x_c| ≥ max(|x_R|, |H_R|)** に同値 (両 y 符号とも同じ条件)。
rung-0 点は入らない。5 点成立にはペア以外の 3 点が必要なので
**2 個以上の異なる partner rung** が必須。
値 = W(S) = D(S) = 2|H_R|。

**証明**: 等号部分集合は補題 PC よりコーナーペアを含み、§1 の
ペア分類によりコーナーペアは水平 (同 rung)・垂直 (同 rung)・rung-0 垂直
のいずれか。rung-0 垂直ペアの箱 [−H₀, H₀]² には rung 点が入らない
(g_c ≥ H₀ で g_c ≤ H₀ は退化) ので 5 点部分集合は不成立。
各箱の内容は上記の直接計算 (WLOG x 鏡像・y 鏡像で正規化し、
f/g の単調性と §1 の退化条件の排除のみを使用)。
逆に、挙げた構成はすべてコーナーペアを含み全点が箱内なので
補題 PC (⟸) で等号、値はギャップに等しい。∎

**機械検証 [COMPUTED]**: 65 スポット (k = 2..6 × t = 2..10、
k = 7..8 × t = 2..6、有理 t = 5/2, 7/3, 8/3 の 10 スポット) で
全 5 点部分集合を列挙: 等号部分集合 5,862 件すべてが
H 型 3,062 件 / V 型 2,800 件に分類され (両型同時 0 件)、
cross-rung コーナー 0 件、箱所属予測との不一致 0 件、組成違反 0 件。
等号部分集合の存在 ⟺ (タイ存在 ∨ 垂直 config 存在) の予測不一致 0 件。
outputs/model.json。
注: 初回検証で「H 型は rung-0 点を必ず含む」という手解析の組制約が
**反例** (rung-0 なしの 3 partner 点組成、37 スポットで 74 件) により
訂正された。上記の「任意の 3 点」が正しい記述。

## 7. 定理 RED: 水平型 D-winner ⟹ TT 同時勝者 [PROVED]

**主張**: (k, t) が failure (W = D) で、ある D-winner が H 型
(コーナー rung R) なら、W = D = minTT かつ TT クラスター
{同側 rung-0 点, pair@r, pair@R} は W と D の同時勝者 (tt_winner)。

**証明**: H 型等号部分集合はペア@R 以外の 3 点を
{同側 rung-0 点 (最大 1)} ∪ {partner 同側ペア} から取るので、
partner rung r が少なくとも 1 個存在する。r は (T1) g_r ≤ g_R を満たし
(定理 EQ)、X_r < X_R (f 条件から自動)、(T2) は恒真 (命題 T2V) より
(r, R) は値 2x_R の正当なタイ。よって minTT ≤ 2x_R = W。
逆に W ≤ W(クラスター{rung-0, pair@r, pair@R}) = 2x_R
(クラスターの全点は箱内: rung-0 は常に所属、pair@r は partner、
補題 PC (⟸))。また W ≤ minTT (minTT を達成するクラスターの W が
その値なので)。よって W = minTT = 2x_R であり、このクラスターは
W-winner、かつ D(クラスター) = 2x_R = D より D-winner。∎

**機械検証 [COMPUTED]**: 518 failure (K2672 census、k ≤ 60, t ≤ 500) 全てで
(a) W = D の再現、(b) tt_winner と win_ties の再現、(c) **全 win-tie
クラスターの直接スパンが W(S) = D(S) = W = D** (RED 証明書、518/518)、
(d) dpair/wpair が同一 rung 同側 H 型コーナーペア (518/518)。
grid 範囲の 46 failure でも RED 違反 0。outputs/failures.json, grid.json。

## 8. 系 k2: k = 2 での無条件 winner-is-TT [PROVED]

k = 2 では rung は 1, 2 の 2 個のみ。V 型は 2 個の異なる partner rung
(R ≠ c) を必要とするため**不可能**。よって任意の failure の D-winner
は H 型となり、定理 RED により winner-is-TT が**無条件で成立**する。
(K2671 の k=2 完全地図と整合する構造証明。)
機械: 496 個の k=2 failure すべてで垂直 config 不存在を確認。

## 9. 開放問題 V-EXCL (鋭形垂直排除) [OPEN] と機械データ [COMPUTED]

**V-EXCL (強形)**: 任意のスポット (k, t) と任意の垂直 config
(R, partners) について 2|H_R| > D。
これが証明されれば、winner-is-TT が従う: failure なら D-winner は
等号部分集合 (系 PC1)、V 型なら値 ≤ D で V-EXCL に矛盾、
よって H 型、定理 RED で tt_winner。

**機械データ**: grid (k = 2..24 × t = 2..40) で垂直 config が存在する
572/897 スポットすべてで **minV > D** (垂直値は D 最小値すら達成しない)。
最接近は (23, 28) と (24, 28) の minV/D = 1.0005 (minV/W = 1.0026)。
518 failure では 22 sparse スポットに垂直 config が存在するが
minV/W ∈ [1.61, 16.7] ですべて W を上回る (最小マージン 4,210,650)。
k=2 の 496 failure では垂直 config は存在しない。
no-tie スポットは grid 内 3 つ ((2,2), (2,3), (3,3)) で、いずれも非 failure
((3,3) は垂直 config あり — V 型が発火すれば no-tie failure になり得る
はずのスポットだが発火していない)。

**帰結の要約**: winner-is-TT 予想は「V 型 failure の不在」に完全還元され、
さらに V-EXCL (垂直値は D を達成しない) という有限の明示的命題に
帰着した。(23,28) 型 (t ≈ 28, k ≈ 23..24) が最接近帯であり、
V-EXCL の検証・証明の優先レンジをなす。

## 10. 検証環境と制約 (慣例開示)

- repo checkout なし (scheduled task 環境、PC 到達不可)。
  check.py / build.py 未実施。モデル機械語 (cipow, model_points,
  rung_coords, WD_core, tt_ties, structure_spans) は K2672 kit から
  verbatim 収録 (K2666 kit 検証済み、本 kit でも出版アンカー 7/7・
  WD_core vs 全数列挙 6/6 を再検証)。
- 全演算厳密整数 (Python int)、決定性 2 回実行バイト一致
  (lemma / model / grid / failures / anchors 全モード)。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費。
