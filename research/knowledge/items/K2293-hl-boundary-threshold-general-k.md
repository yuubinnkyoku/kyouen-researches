---
id: K2293
title: "s0モーメント曲線 cap 2Km のH+L境界閾値の一般定理 K²+K+1（全K≥2で手証明・極値証人 (K,1,K+1)・値形式 2(K+1)m−2K(K+1)・極値状態 (p,q)=(K,K²−1) は inc=cap ちょうど・Theorem Q20 のtight閾値111とq24のM24=157がK=10,12インスタンスと確定・高c証人のシャドーイング現象）"
kind: proposition
status: proved
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, exchange-graph, omega-algebra]
aliases: [hl-boundary-threshold, theorem-hl-k, hl-general-threshold, extremal-hl-witness, witness-shadowing]
relations:
  - type: extends
    target: K2288
    note: "Theorem Q20 のtight閾値111（B119=22m−220・区間[23,110]）が一般公式 K²+K+1 の K=10 インスタンスと確定。B119 は一般極値証人 (a,f,b)=(K,1,K+1) の K=10 例で、P4 が q20-boundary.json の B119 スキーマ差分（m=110 で removed {10,99}・added {−1,110}）と形式・区間・127族中の唯一の最大 m_hi を機械照合"
  - type: extends
    target: K2290
    note: "3列証人フレームのH+Lクラスに cap 2Km（cap自由）の値レベル解析を追加。定理自体はK2290の補題に依存せず独立の初等証明"
  - type: related
    target: K2287
    note: "H+L状態の2つの分解 (p,f,m−q)/(q,f,m−p) はΩ代数の状態レベル表現。正準（min-c）分解が c=2(m−q) であることが境界の定義に直結"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-hl-threshold-label-universal-2150z-20261213/scripts/hl_boundary_general.py
    role: verifier
    note: "P0（手証明の恒等式）・P1（K∈[2..16]の全 (p,q) 列挙: 最後の境界状態は常に m=K²+K・極値は (K,K²−1) に一意・閾値超えは0）・P2（極値証人の形式と正準性）・P3（m=K²+K での cap 2Km BFS: K∈[2..16] 全てで極値状態が inc=cap ちょうどで到達可能）・P4（B119交叉照合）。HL_GENERAL_OK・2回実行byte-identical"
  - path: research/experiments/parabola-ddim-moment-curve-s0-hl-threshold-label-universal-2150z-20261213/scripts/hl_shadowing.py
    role: verifier
    note: "シャドーイング（S1: W_A=(a=(A,0),f=(1,2),b=A+3) の適合窓 [A+4,⌊(A+1)(A+2)/(A−7)⌋]∖{2A+3}・S2: A=110 の窓[114,120]の全状態が cap 20m BFS で到達可能かつ一意の安定パターン P037/P056/P078/P107/P132/P162/P204 と一致・S3: A∈[100,130] の217窓点でシャドー恒等式）。HL_SHADOWING_OK・2回実行byte-identical"
---

# H+L境界閾値の一般定理 K²+K+1（cap 2Km）

## 1. 対象と主張

d = 2m・W = [0..m−1] ∪ [m+1..4m]（相対座標・4m石・ホール m）・
単位交換は和保存・cap = **2Km**（K ≥ 2・K=10 が Theorem Q20 の
census、K=12 が q24 キットの cap 24m）。

**H+L形状態**: 左ブロック [0..m−1] から2石 p < q を除去し、
−f（f ≥ 1）とホール m に添加。和保存は f = m−p−q を強制。

**定理 HL(K)（proved・全称・手証明）**:

- (i) inc = 2(m−p)(m−q)。
- (ii) 状態はH+L証人 (a,f,b) = (p, m−p−q, m−q)（別表現
  (q, m−p−q, m−p)）として有効。正準（min-c）分解は前者で
  c = 2(m−q)。状態が安定域 c ≤ 2K の外にある ⟺ m−q ≥ K+1。
- (iii) m−q ≥ K+1 かつ inc ≤ 2Km ならば **m ≤ K²+K**。
  等号は (p,q) = (K, K²−1) に一意で inc = 2Km = cap ちょうど。
- (iv) 固定証人 (a,f,b) = (K, 1, K+1)・値形式
  **2(K+1)m − 2K(K+1)** は m ≤ K²+K でのみ cap 適合・
  m ≥ 2K+2 で常に有効・各 m で極値状態 (p,q) = (K, m−K−1) を
  実現する。
- (v) 系: **H+L境界閾値は K²+K+1**——m ≥ K²+K+1 では
  cap適合なH+L形状態は全て正準 c ≤ 2K。

## 2. 証明（(iii)）

u = m−p・v = m−q とおくと u > v ≥ K+1・u+v = m+f ≥ m+1。

- **ケースA（2v ≥ m）**: u ≥ v+1 より
  uv ≥ v(v+1) ≥ (m/2)(m/2+1) > Km ⟺ m ≥ 4K−1。
  K ≥ 2 で K²+K+1 ≥ 4K−1 なので閾値以上では矛盾。
- **ケースB（2v < m）**: u ≥ m+1−v より
  uv ≥ v(m+1−v) ≥ (K+1)(m−K)（v ∈ [K+1, m/2] で増加）。
  (K+1)(m−K) ≤ Km ⟺ m ≤ K²+K。

等号解析: m = K²+K では v = K+1・u = m−K・f = 1・p = K・
q = K²−1 が全て強制され、inc = 2uv = 2K²(K+1) = 2Km = cap。∎

## 3. 機械検証（K ∈ [2..16]）

- **P0**: 手証明の算術恒等式（ケースA境界 4K−1・ケースB境界
  K²+K・極値値・証人適合窓）を整数で厳密照合。bad=0。
- **P1**: 全 (p,q) 列挙（m ∈ [1, K²+K+10]）: 最後の境界状態は
  常に m = K²+K・極値状態は (K, K²−1, 1, cap) に一意・
  閾値超えの境界状態は0。bad=0。
- **P3**: m = K²+K での cap 2Km ブロックBFS（K ∈ [2..16]）:
  **極値状態は全Kで到達可能で inc = cap ちょうど**（状態数
  5, 9, ..., 1736）。H+L閾値は到達可能集合の中でも
  attain される。bad=0。
- **P4**: K=10 で q20-boundary.json の B119 と交叉照合:
  inc [22,−220] == [2(K+1), −2K(K+1)]・区間 m_hi 110 == K²+K
  （127族中唯一の最大）・スキーマ差分（m=110）は witness
  (10,1,11) そのもの（removed {10,99}・added {−1,110}）。bad=0。

## 4. 帰結

- **Theorem Q20 の tight 閾値 111 = K²+K+1（K=10）**で、
  tightness 証人 B119 は一般極値証人 (K,1,K+1) のインスタンス。
- **q24 キットの M24 = 157（cap 24m）とトップ族 26m−312 は
  K=12 インスタンス**（証人 (12,1,13)・P3 が m=156 での
  到達可能性を再検証）。
- 値レベル予測（P1/P2 で適合性は証明・到達可能性は未検証）:
  cap 16m（K=8）→ H+L閾値 73・トップ族 18m−144 は [18,72]。
  cap 28m（K=14）→ 閾値 211・トップ族 30m−420 は [30,210]。
- K ∈ {10,12} では H+L族が境界全体の閾値決定者（computed:
  B119 は127族中唯一の最大 m_hi・q24 scan は 26m−312 を
  determinant と特定）。**H+L が常に cap 2Km の全境界閾値を
  決定するかは open**（他クラスの解析が残る）。

## 5. シャドーイング現象（高c証人は閾値超でも無害）

H+L は「適合性が閾値で完全に消える」特別なクラスだが、
他クラスはそうではない。**H+L+L 族 W_A = (a=(A,0), f=(1,2),
b=A+3)（A ≥ 8）は c = 2A+6 > 20 の値形式を持ちながら
m ≤ (A+1)(A+2)/(A−7) で cap 20m 適合**（適合窓
[A+4, ⌊(A+1)(A+2)/(A−7)⌋]∖{2A+3}・長さ約7・A とともに無限遠へ
スライドするので **全 m ≥ 111 で何らかの高c証人が cap 適合**）。

しかし各窓点 m で W_A の状態 remove {A, 0, m−A−3} /
add {−1,−2,m} の正準分解は (a=(0, m−A−3), f=(1,2), b=m-A) で
**c_canon = 2(m−A) ≤ 14 の census 証人**（シャドーイング）:

- シャドー恒等式 state(W_A, m) == state(正準, m): A ∈ [100,130]
  の217窓点で全一致（S3）。
- A=110（窓 [114,120]・閾値111の全て上）: 7状態全てが cap 20m
  BFS で**到達可能**（よって Theorem Q20 により S20(m) 状態）で、
  各 m で一意の安定パターン P037/P056/P078/P107/P132/P162/P204
  （(0,a₂,1,2,a₂+3) 族・正準 c = 8..20）の評価と一致（S2）。

**教訓**: cap適合性は境界を制御しない（H+L+L は閾値超でも
適合証人が無限に残る）。境界を制御するのは到達可能性
（Theorem Q20）。状態レベルの証人空間は高c証人では拡大しない
（W_A 族では証明済み・一般は open）。

## 6. エピステミック状態

- 定理 HL(K) 本体: **proved（全称・K ≥ 2・手証明）**。
- P1/P2/P4: 有限機械検証（K ∈ [2..16]）。P3 の到達可能性は
  computed（K ∈ [2..16]・m = K²+K の単点）。
- シャドーイング: W_A 族の窓公式とシャドー恒等式は proved、
  A=110 の到達可能性は computed（BFS）。
  「全 m ≥ 111 で cap適合な証人状態は全て S20 状態」は open。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費・n11レーン
  不接触・generated領域不接触・check.py/build.py 未実行
  （repo checkout なし・fast-lane慣例・開示）・パソコン到達不可
  （scheduled task実行）。
