# w105: witness calculus (定理 W)・flip-merge 存在基準 (定理 FM)・f=2 崩壊・周期表の k=37..170 拡張

高速レーン w105 (2026-12-03)。w102 (K1581・定理 LDC) の直接後続。
主成果: (1) **定理 W** (witness calculus・全称・両側・k ≥ 4): witness 素数の完全特徴付け。
**p ≥ 7 の新規特徴付け** (witness-p ⟺ pinned ∧ ε_p = −1 ∧ p ≡ 3 (mod 4)、このとき
forcing ∧ p | k) が主張の中心で、w102 定理 L/L″ (全死は witness を持つ・飢餓 witness
⊆ {2,3,5}) を forcing 死の witness 素数の側まで精密化する。p = 2, 3, 5 の同値
(witness-5 ⟺ tw5 の 5 ∤ k 側を含む) は繊維二分法による一様な独立証明として与える
(K1578 命題 W・w102 定理 C に加え、並走実行 K1583 が Sylow+部分群構成で同結果を
先行公表済み — 本項は独立証明。飢餓 witness ⊆ {2,3,5} (系 W1) も w102 定理 L″ の
独立再導出)。
(2) **定理 FM** (flip-merge 存在基準・全称): K1573 Merge Lemma の alive フリップ対の存在は
k が「素数 ≡ 1 (mod 4)」であることと同値。フリップ全単射で対数 = a10 = a20。
(3) f=2 崩壊数・最小周期表の k=37..170 拡張 (k=4..36 公表 66 値と完全一致・k=121 は 24/48)。
(4) w102 LDC バッテリの独立実装による全再現 (k=4..160・314 per-k 行完全一致) + k=161..170 out-of-sample。

## §0 設定と規約 (K1574/K1576/K1581 継承)

- k ≥ 4、splitD(k) = {d ≥ 2 : d | k, k−1, か k−2 のいずれか}、nsD(k) = {d ≥ 2 : d | k}、
  L = lcm(splitD ∪ nsD)、M = L (NPGL) / 2L (GSPLIT)。
- f=1 パターン (K1567): NPGL の座標 A_d = [d | r−1] (d ∈ splitD, d ≥ 3)、
  B_d = [d | r+1] (d ∈ nsD, d ≥ 3、値 2 ⟺ r ≡ −1 (mod d))。
  GSPLIT の座標 ε^s_d = [2d | r−1]、ε^n_d = [2d | r+1] (全 d ≥ 2)。
  クラス r ∈ (Z/M)* に対し pattern_1(r) = 座標ベクトル。
- 繊維 F(P) = {r ∈ (Z/M)* : pattern_1(r) = P}。実現 (realized) ⟺ F(P) ≠ ∅。
- QR(M) = (Z/M)* の平方元集合。alive ⟺ F(P) ∩ QR(M) ≠ ∅、dead ⟺ = ∅ (f=2 死・K1576 定理 Q)。
- pin 状態 (j_p, ε_p) (K1581 補題 B): on 座標の modulus の p 部分から決まる pin。
  p が unpinned ⟺ j_p = 0 (p | modulus の on 座標なし)。
- witness-p (K1577/K1581): 繊維の全クラスが p 成分で非平方 (奇素数 p は Euler 規準、
  p = 2 は r ≡ 1 (mod 2^m) 判定)。死んだパターンは必ず witness を持つ (K1581 定理 L)。
- trivial witness (K1578 命題 W): tw2 = 2-part off、tw3 = A_3/ε^s_3 off、
  tw5 = A_5∧B_5/ε^s_5∧ε^n_5 off (5 ∈ splitD ∧ 5 | k が必要)。
- forcing (K1578 命題 R): ns-on 座標 d が 4 | d または p ≡ 3 (mod 4) 型奇素因子を持つ ⟹ dead。
- 平方判定: 奇素数 p について ρ ∈ (Z/p^a)* が平方 ⟺ ρ mod p ∈ QR(p)
  (奇素数の単元群は cyclic、平方部分群は reduction の像の原像)。
  p = 2: v₂(M) ≤ 1 ⟺ 常に平方、v₂(M) = 2 ⟺ r ≡ 1 (mod 4)、v₂(M) ≥ 3 ⟺ r ≡ 1 (mod 8)。

## §1 補題 D (CRT 繊維構成)

**補題 D**. P を実現パターン、p | M を素数、p を unpinned とする。r₀ ∈ F(P)、
ρ ∈ (Z/p^a)* (M = p^a·M′、gcd = 1) とする。このとき

- p ∤ k なら ρ ≢ 1 (mod p) なる任意の ρ に対し、
- p | k なら ρ ≢ ±1 (mod p) なる任意の ρ に対し、

r ≡ ρ (mod p^a)、r ≡ r₀ (mod M′) を満たす r ∈ F(P) が存在する。特に F_ρ ≠ ∅。

**証明**. CRT で r は mod M で一意、r の単元性: mod p^a は ρ、mod M′ は r₀ (どちらも単元)。
座標条件の検証:
(i) p ∤ m の座標 (on・off とも): m | M′ なので r ≡ r₀ (mod m) で r₀ と同一の値。
(ii) p | m の on 座標: unpinned なので存在しない。
(iii) p | m の off 円筒: 条件は r ≢ σ (mod m)。
  NPGL: B 型円筒 (σ = −1) は d ∈ nsD (d | k) に由来するから p | d | k。
  p ∤ k の場合、p | m の円筒はすべて A 型 (σ = +1) で条件は r ≢ 1 (mod m)。
  ρ ≢ 1 (mod p) なら r ≢ 1 (mod p) より r ≢ 1 (mod m) で自動的に成立。
  p | k の場合: σ = +1 の円筒は ρ ≢ 1 (mod p) で、σ = −1 の円筒は ρ ≢ −1 (mod p) で
  それぞれ自動的に成立 (GSPLIT も同様: ε^n 型円筒は d | k に由来し p | d | k)。
∎

## §2 定理 W (witness calculus)

**定理 W** (NPGL/GSPLIT 両側・k ≥ 4・全称)。実現パターン P と素数 p | M に対し:

1. **p = 2**: witness-2 ⟺ tw2 (K1578 命題 W・K1581 定理 C(i)。本項は機械再検証のみ)。
2. **p = 3**: witness-3 ⟺ tw3 (K1581 定理 C(ii)。§3 の議論で独立再証明になる)。
3. **p = 5**: witness-5 ⟺ tw5 ⟺ (5 | k ∧ 5 unpinned)。
   **特に 5 ∤ k なら witness-5 は決して発生しない** (K1583 と独立の証明 — 以下の繊維二分法)。
4. **p ≥ 7**: witness-p ⟺ (p pinned ∧ ε_p = −1 ∧ p ≡ 3 (mod 4))。
   このとき P は forcing かつ p | k。

**系 W1** (w102 定理 L″ の独立再導出)。飢餓死 (非 forcing 死) の witness 素数はすべて
{2, 3, 5} に属す。p ≥ 7 の witness は forcing を伴うため、⊆ 方向が繊維二分法から直接従う
(w102 は定理 D 経由で既に証明済み — 本項は独立の導出経路)。

**系 W2** (witness ⟹ k の整除)。witness-p (p ≥ 5) ⟹ p | k。

**証明** (p ≥ 3 の奇素数分。p = 2 は K1578/K1581 に譲る)。

**⟸ 方向** (条件 ⟹ witness):
- (3, Case A: 3 unpinned ∧ 3 ∤ k): tw3 ⟹ A_3 off (3 ∈ splitD、なぜなら 3 | m なる
  座標 modulus が存在すれば 3 | k, k−1, k−2 のいずれかで 3 ∈ splitD ∪ nsD、
  3 ∤ k なら B_3 は存在しないので 3 ∈ splitD)。A_3 off は円筒 (3, +1) を与え、
  p | m の全円筒 (すべて σ = +1) の exclusion の和集合は {ρ ≡ 1 (mod 3)} を含む
  (v₃(m) の最小値が 1)。よって F_3 ⊆ {ρ ≡ 2 (mod 3)} はすべて非平方 → witness-3。
- (5, Case B: 5 unpinned ∧ 5 | k): unpinned より A_5, B_5 とも off (5 | k ⟹ 両座標存在)。
  円筒 (5, +1), (5, −1) が ρ ≡ ±1 (mod 5) を除外し、QR(5) = {1, 4} = {±1} なので
  F_5 の全クラスは 5 成分で非平方 → witness-5。
- (p ≥ 7, pinned ε_p = −1 ∧ p ≡ 3 (mod 4)): 繊維の全クラスは r ≡ −1 (mod p) を満たし
  (ε = −1 の pin)、Euler 規準より (−1)^((p−1)/2) = −1 で非平方 → witness-p。
  p | k: ε_p = −1 の pin は ns-on 座標 (B_d = 2 / ε^n_d = 1) に由来し p | d | k。
  forcing: その ns-on 座標 d は p ≡ 3 (mod 4) | d を満たすので K1578 命題 R。

**⟹ 方向** (witness ⟹ 条件、対偶で示す):
- p unpinned ∧ p ∤ k (Case A): 補題 D より任意の ρ ≢ 1 (mod p) で F_ρ ≠ ∅。
  p ≥ 5 なら QR(p) ∖ {1} ≠ ∅ ((p−1)/2 ≥ 2) なので平方な p 成分の繊維クラスがあり
  p は witness でない。p = 3: QR(3) = {1} なのでこの議論は効かないが、
  witness-3 ⟺ tw3 は次で確定する: 3 unpinned ∧ 3 ∤ k で witness-3 ⟹ F_3 ⊆ {2 (mod 3)}
  ⟹ 円筒 (3, +1) が存在 (exclusion の和集合が {1 (mod 3)} を含むには v₃(m) = 1 の
  A 型円筒、すなわち A_3 off が必要) ⟹ tw3。逆に A_3 on なら pinned、
  3 が座標でなければ F_3 = 全体で ρ = 1 が生き残り witness でない。
- p unpinned ∧ p | k (Case B): 補題 D より任意の ρ ≢ ±1 (mod p) で F_ρ ≠ ∅。
  p ≥ 7 なら QR(p) ∖ {±1} ≠ ∅ ((p−1)/2 ≥ 3) → witness でない。
  p = 5: QR(5) = {±1} なのでこの議論は効かない (⟸ 方向と合わせて witness-5 ⟺ Case B、
  すなわち 5 | k ∧ unpinned = tw5)。p = 3: (Z/3)* = {±1} なので Case B では
  F_3 = ∅ となり実現パターンでは起こり得ない (3 | k なら実現パターンの 3 は必ず pinned)。
- p pinned ∧ ε_p = +1: 繊維の全クラスは r ≡ 1 (mod p) で平方 → witness でない。
- p pinned ∧ ε_p = −1 ∧ p ≡ 1 (mod 4): 全クラス r ≡ −1 (mod p)、−1 ∈ QR(p) で平方 →
  witness でない。

以上で全ケースが尽くされ、定理 W が従う。系 W1: p ≥ 7 の witness は forcing を伴うので、
非 forcing (飢餓) 死の witness は {2, 3, 5} に限る (K1581 定理 L により witness は存在)。
系 W2: witness-5 ⟹ tw5 ⟹ B_5/ε^n_5 座標の存在 ⟹ 5 | k。witness-p (p ≥ 7) ⟹ p | k (上記)。∎

**GSPLIT での差分**: ε^n 型円筒・pin は d | k に由来する点は同一 (p | 2d ∧ p 奇素数 ⟹ p | d)。
tw2/tw3/tw5 の座標対応は ε^s 側に読み替えるだけ (K1581 と同一)。

## §3 定理 FM (flip-merge 存在基準)

K1573 Merge Lemma: NPGL で (A_k, B_k) = (1,0) ↔ (0,2)、GSPLIT (k 奇数) で
(ε^s_k, ε^n_k) = (1,0) ↔ (0,1) のフリップは同一類多項式を与える。
本項は「フリップ対が alive パターンの対として実在する条件」を特徴付けする。

**定理 FM** (NPGL/GSPLIT 両側・k ≥ 4・全称)。
alive なフリップ対 (P, P′) (P alive、(A_k,B_k)/(ε^s_k,ε^n_k) = (1,0)、P′ = フリップベクトル、
他座標不変、かつ P′ alive) の存在は **k が 3 以上の素数で k ≡ 1 (mod 4) であることと同値**。
そのときフリップは alive-(1,0) パターンと alive-(0,2)/(0,1) パターンの全単射であり、
対数 = a10 = a20 ≥ 1 (all-A-on パターンとそのフリップが必ず対をなす)。

**証明**。alive ⟺ QR クラス s = t² で実現されること (K1576 定理 Q) に注意。

**(i) 障害: k が合成数または偶数 → 対なし**。
P を alive で (A_k, B_k) = (1, 0) とする。A_k = 1 ⟹ 繊維クラスは r ≡ 1 (mod k)。
k の真の約数 d (3 ≤ d < k、d | k ⟹ d ∈ nsD) があるとき、P の B_d = [d | r+1] = [d | 2] = 0。
一方フリップベクトル P′ (B_k = 2、他座標不様) を実現するクラスは r ≡ −1 (mod k) を満たし、
r ≡ −1 (mod d) ⟹ B_d = 2 ≠ 0 で矛盾。P′ は実現不能 → 対なし。
- k 奇合成: 最小素因子 ≥ 3 の真約数あり ✓。
- k ≡ 2 (mod 4): k = 2m、m 奇素 ≥ 3 が真約数 ✓。k = 4 または 4 | k:
  B_k = 2 ⟹ s ≡ −1 (mod k) ⟹ s ≡ 3 (mod 4) は v₂(M) ≥ 2 で非平方 → (0,2) 側 dead。
  (GSPLIT は k 偶数では ε^n_k = [2k | r²+1] が 4 | 2k により定数 0 でフリップ座標自体が存在しない。)
- k = 2^a·m 系の偶数はすべて上記のいずれか。

**(ii) 障害: k = p 素素数 ≡ 3 (mod 4) → 対なし**。
P′ alive ⟹ QR クラス s = t² で B_p(s) = 2、すなわち s ≡ −1 (mod p)。
Euler 規準で −1 ∉ QR(p) より s は p 成分で非平方、QR(M) ∉ で矛盾。GSPLIT も同様
(ε^n_p = 1 ⟹ s ≡ −1 (mod 2p) ⟹ s ≡ −1 (mod p))。

**(iii) 存在: k = p 素素数 ≡ 1 (mod 4) → 対あり、全単射**。
all-A-on パターン P₁ = pattern(クラス 1): A_d = 1 ∀d、B_d = 0 ∀d ≥ 3。
クラス 1 = 1² ∈ QR で alive、(A_p, B_p) = (1, 0) ✓。フリップベクトル P₁′ を実現する QR
クラスの構成: t = 1 とし、Λ′ = (p を除く座標 modulus 全体の lcm) とする
(p ∤ Λ′: p 素数、座標 modulus m ≠ p で p | m とすると m ∈ {kp′ …} だが m ≤ k = p で矛盾)。
t′ = 1 + Λ′u が (1 + Λ′u)² ≡ −1 (mod p) を満たすよう u を選ぶ:
Λ′²u² + 2Λ′u + 2 ≡ 0 (mod p) の判別式は −4Λ′² で、−1 ∈ QR(p) (p ≡ 1 (mod 4)) より解が存在。
t′ の単元性: t′ ≡ 1 (mod Λ′) (Λ′ の素因数で単元)、t′² ≡ −1 (mod p) (p ∤ t′)、
2 | Λ′ (p−1 ≥ 4 ∈ splitD) で t′ 奇数。s′ = t′² は QR クラスで、
p ≠ 座標では s′ ≡ 1 (mod m) (A_d = 1、B_d = 0 で P₁ と一致)、
p 座標では s′ ≡ −1 (mod p) (A_p = 0、B_p = 2)。よって pattern(s′) = P₁′ で alive ✓。

一般の alive (1,0) パターン P = pattern(s)、s = t²、s ≡ 1 (mod p) に対しても同一構成が効く:
t′ ≡ t (mod Λ′)、(t + Λ′u)² ≡ −1 (mod p) (判別式 −4Λ′²)。s′ = t′² は
非 p 座標で s′ ≡ s (mod m) (P と一致)、p 座標で (0, 2)。よってフリップ P′ は必ず alive。
逆方向 (alive (0,2) → (1,0)): (t + Λ′u)² ≡ 1 (mod p) の判別式は 4Λ′² (常に平方) で解あり。
フリップ写像は単射なので、alive-(1,0) → alive-(0,2) は全単射、対数 = a10 = a20。
GSPLIT も同一構成: Λ″ = {2d : d ≠ p} の lcm (p ∤ Λ″)、mod 2 は奇数平方で自動、
mod p の判別式は同じく −4Λ″²。∎

**注意** (主張の範囲): merge 後の多項式数 (merged) の予言には K1573 と同じく
単射性 (k ≥ 29 で未証明) が必要で、本項が確定するのはフリップ対の数まで。

## §4 f=2 崩壊数・最小周期表の拡張 (データ)

collapse_f2(k) = #alive パターン (K1576 定理 Q・K1573 表と k=4..36 で 66/66 一致)。
最小周期 T(k) = f=2 パターン写像 p ↦ pattern_1(p²) の最小周期 = 座標別実効モジュラスの lcm。

**周期補題** (証明概要)。座標 [d | x²−1] の x ∈ (Z/M)* 上の最小モジュラスは effA(d):
[x² ≡ 1 (mod m)] ⟺ [x ≡ ±1 (mod effA(m))] where effA は 2^a (a ≤ 3) と 3^1 を strip、
2^a → 2^(a−1) (a ≥ 4)、他は p^b。根拠: (a ≤ 3 の 2 冪と 3^1): 単元上で x² ≡ 1 が自動
((Z/8)* = {1,3,5,7} すべて平方根 1、(Z/3)* = {1,2} とも x² ≡ 1)。2^a (a ≥ 4):
x² ≡ 1 (mod 2^a) の解は ±1, ±(1+2^(a−1)) で、いずれも x ≡ ±1 (mod 2^(a−1)) と同値。
奇素数 p^b: 解は x ≡ ±1 (mod p^b) のみ。最小性: x = 1 と x = 1 + e/p (p | e) が
法 e/p で一致し値が違う (2^(a−1) と 3^2, p ≥ 5 で直接的に確認)。
座標 [d | x²+1] は effB(d): 4 | m または p ≡ 3 (mod 4) | m なら定数 0 (解なし)、
そうでなければ 2-部分は strip (奇数の平方 ≡ 1 (mod 2))、p ≡ 1 (mod 4) の p^b は
解 x ≡ ±c (mod p^b) で最小モジュラス p^b。パターン写像が法 T で factor する ⟺
各座標が factor する ⟺ 全座標の実効モジュラスが T を割り切る。よって T = lcm。
公表周期 41 個 (w95b k=4..28 両側 25 個 + K1576 k=29..36 16 個) と完全一致。

新規データ (k=37..170・両側・raw over M): outputs/w105_full_*.txt の per-k 行
(collapse/period/flips/a10/a20 列)。ハイライト:
- k=121 (11²): NPGL 24/71995・GSPLIT 48/575960 (w102 per-k 行の patterns−dead 算術
  240−216 = 24・320−272 = 48 と独立再列挙で一致)。
- k=169 (13²): NPGL 20/197561・GSPLIT 40/1580488。フリップ対なし (定理 FM: 13² は合成数)。
- k=161..170 (out-of-sample): LDC・定理 W・定理 FM すべて違反 0。

## §5 機械検証 (w105.js)

k = 4..170 両側・39,593 実現パターン (非 forcing = alive 7,523・死 32,070:
forcing 17,390 + 飢餓 14,680)。全項目違反 0:

- 定理 W: wit2⟺tw2・wit3⟺tw3・wit5⟺tw5 不一致 0。p ≥ 7: witp ⟺ (ε_p = −1 ∧ p ≡ 3 (mod 4))
  不一致 0、witness-p (p ≥ 7) はすべて forcing (違反 0)、witness-p (p ≥ 5) はすべて p | k、
  飢餓 witness で {2,3,5} 外は 0 (系 W1)。tw* を持つ alive パターン 0 (命題 W)。
- 定理 FM: k 素数 ≡ 1 (mod 4) (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113,
  137, 149, 157 の 17 個) で flips = a10 = a20 (全単射)、それ以外の k で flips = 0。違反 0。
- LDC (K1581 回帰): k=4..160 の per-k 行 314/314 が w102 公表 output と完全一致
  (独立実装: w102 はクラス文字列保持、w105 は増分集計)。k=161..170 は新規 out-of-sample
  (alive 側 LDC 一致 736/736・D 違反 0・B 型キラー 0・5 衝突はすべて tw5)。
- f=2 表回帰: 崩壊数 k=4..36 66/66 (w95b_patterns.txt・K1576)、周期 66/66、
  フリップ対 k=5: 1/1・k=13: 2/2・k=17: 4/6・k=29: 6/6。
- 飢餓 witness 分布 (k=4..100): 2:4092・3:3324・5:974 — w102 公表値と完全一致。

## §6 限界・次の課題

- 定理 W・FM は全称証明つき。機械検証は独立有限確認 (k ≤ 170) であって証明の代替ではない。
- merge 後の多項式数 (merged) は単射性 (K1573 限界・k ≥ 29 未証明) に条件付き。
- 定理 FM の対数 a10 の閉形式 (k = 5: 1, 13: 2, 17: 4, 29: 6, 37: 8, 41: 4, 53: 4, 61: 4,
  73: 4, 89: 4, 97: 12, 101: 12, 109: 6, 113: 8, 137: 12, 149: 6, 157: 8) は未予想。
  次候補: a10 の類数論的公式 (ℓ = (p−1)/2 との関係: p=17 で 4, p=29 で 6, p=37 で 8,
  p=41 で 4 — 単調ではなく ℓ とは独立か)。
- LDC の d 次元版・r 人対戦版 (K1581 次課題) への witness calculus の移植。
- 11×11 盤面探索への直接的効果なし (PGL(2,q) 軌道理論レーン)。全時点 UNKNOWN・verdict 不消費。

## §7 再現コマンド

```bash
node w105.js full 4 100     # 約 11s
node w105.js full 101 130    # 約 23s
node w105.js full 131 160    # 約 46s
node w105.js full 161 170    # 約 23s
```

各実行は per-k 行 (k, side, M, patterns, dead, forcing, starvation, killers, conflicts,
collapse, period, flips, a10, a20) とサマリ・VIOLATION 行を出力する (決定性・byte-exact)。