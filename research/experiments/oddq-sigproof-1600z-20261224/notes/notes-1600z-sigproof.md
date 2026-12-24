# 証明ノート: SIG-PROOF / XI-INV — SIG の完全場合分け証明と XI-INV の幾何学的特徴付け（PAIR-UW と XI-INV の proved-in-framework 昇格）— 1600z fastlane (2026-12-24)

1500z キット（K3193）が残した課題「SIG の有限符号場合分けの
書き下ろし」への完全回答。予想に反して場合分けは ξ(P)・β・
crossed/parallel を一切必要とせず、**flip 和は無条件にキャンセルし、
wrap 和は対蹠円（類円周）上の純組合せ論**であることが判明した。
同じ場合分けから XI-INV（ξ(sP) = ξ(P)）と ξ の新しい幾何学的
閉形式（SAME-HALF）も従う。

記号は 1500z ノート・K3181 に従う: ncls = q+1 = 2h、類円周
Z_ncls、m(c) = [c+h ≥ ncls] = [c ≥ h]（ncls−h = h）、対は
{c, d−c}（d 奇）、対レップ P = min(P, y)、y = (d−P) mod ncls。
s-写像は対への対蹠移動: s(P) = min(q1, q2)、
q1 = (P+h) mod ncls（P の対蹠類）、q2 = (d−P−h) mod ncls
（≡ (y+h) mod ncls、y の対蹠類）。q1 ≠ q2（2P ≡ d mod 2h は
d 奇で解なし）、q1 + q2 ≡ d (mod 2h)。

## §1 SIG の分解

SIG（1500z C14）: χ(κ₁κ₂)·(−1)^{Σ} = chN·(−1)^{P+Q}、
Σ = m(Q)+m(d−Q)+flip(Q)+flip(d−Q)、Q = sP、
chN = (−1)^{[q≡3 mod 4]}。C2b【proved: K3189】で χ(κ₁κ₂) = −1
（case B: {i(Q), i(d−Q)} = {1,2} は K3181 接線類=錨類 + ρ の
定義から常に成立）なので、SIG ⟺

  Σ ≡ 1 + [q≡3 mod 4] + P + Q (mod 2).   (★)

### §1.1 L1 FLIP-CANCEL（初等）: flip(Q) = flip(d−Q)

固定対 P、a = row_by_tau[P]、ra = ρ(a)、Q = sP とする。

- **i の全単射性**: i(c) = 2 iff c = cls(Y₁^{ra})。ra の接線対は
  Q（ρ の定義）なので接線類の組は {Q, d−Q}、K3181 UNIF-HALFBIT
  【proved】により錨類の組も {Q, d−Q}。ゆえに
  {i(Q), i(d−Q)} = {1, 2}、すなわち i(d−Q) = 3 − i(Q)。
- **j の全単射性**: j(c') = 2 iff c' = cls(Y₁^a)。a の接線対は P
  なので ANCHOR-SUM【proved、K3181 の系】により
  {cls(Y₁^a), cls(Y₂^a)} = {P, d−P}。h-移動は {Q, d−Q} を
  {P, y} = {P, d−P} に写す（q1+h ≡ P、q2+h ≡ y、初等）。
  ゆえに {j(img Q), j(img d−Q)} = {1, 2}、
  j(img d−Q) = 3 − j(img Q)。
- **σ_a は {1,2} の置換**（ANCHOR-SWAP、K3187 proved: 恒等か
  互換か）。

flip(c) = [σ_a(i(c)) ≠ j(c+h)] とすると、c ↦ 3−c の対合性から:

- σ_a = id のとき: flip(c) = [i(c) ≠ j(c+h)]。flip(d−Q) =
  [3−i ≠ 3−j] = flip(Q)。
- σ_a = (12) のとき: flip(c) = [3−i(c) ≠ j(c+h)] = [i(c) = j(c+h)]。
  flip(d−Q) = [3−i = 3−j] = flip(Q)。

いずれも **flip(Q) = flip(d−Q)**、和は偶数。∎

（ポイント: σ_a が奇置換か偶置換かで flip の定義式は変わるが、
両類で同時に反転するため和には効かない。crossed/parallel の
区別は Σ に現れない。）

### §1.2 L2 WRAP-SUM（初等）: m(q1)+m(q2) ≡ [P≥h] + [y≥h] (mod 2)

- P < h のとき q1 = P+h ∈ [h, 2h) → m(q1) = 1。
  P ≥ h のとき q1 = P−h ∈ [0, h) → m(q1) = 0。
  ゆえ m(q1) = 1 − [P ≥ h]。
- y < h のとき q2 = y+h ∈ [h, 2h) → m(q2) = 1。
  y ≥ h のとき q2 = y−h ∈ [0, h) → m(q2) = 0。
  ゆえ m(q2) = 1 − [y ≥ h]。

m(q1)+m(q2) = 2 − [P≥h] − [y≥h] ≡ [P≥h]+[y≥h] (mod 2)。∎

### §1.3 L3 ANTIPODE-LEMMA（初等）: [P≥h] + [y≥h] ≡ [Q = q2] (mod 2)

対レップ条件 P = min(P, y) から **P < y**（等号は 2P ≡ d で不可）。
類円周の「上半分」U = [h, 2h) について場合分け:

- **case 1**（P, y ∉ U）: q1 = P+h < q2 = y+h（ともに ∈ U）→
  Q = q1。[Q=q2] = 0 = 0+0。✓
- **case 2**（P ∉ U, y ∈ U）: q2 = y−h < h ≤ q1 = P+h →
  Q = q2。[Q=q2] = 1 = 0+1。✓
- **case 3**（P ∈ U, y ∉ U）: P < y かつ P ≥ h ゆえ y > h、
  つまり y ∈ U となり矛盾。**不可能**。✓
- **case 4**（P, y ∈ U）: q1 = P−h < q2 = y−h（ともに ∉ U）→
  Q = q1。[Q=q2] = 0 ≡ 2 = 1+1 (mod 2)。✓

（exact equality [P≥h]+[y≥h] = [Q=q2] が成り立つのは case 1, 2 のみ。
case 4 では 2 ≠ 0 だが mod 2 で成立——数値検証で exact 破れ数
12 が case 4 出現数 12 と正確に一致することを確認済み。）∎

### §1.4 L4 PARITY（初等）: P + Q ≡ h + [Q = q2] (mod 2)

mod 2h での還元は parity を保存し、−P ≡ P、−h ≡ h (mod 2) なので

  q1 ≡ P+h、q2 ≡ d−P−h ≡ d+P+h (mod 2)。

Q = q1 なら P+Q ≡ 2P+h ≡ h。Q = q2 なら P+Q ≡ d+2P+h ≡ 1+h
（d 奇）。ゆえ P+Q ≡ h + [Q=q2] (mod 2)。∎

### §1.5 L5 HALF-PARITY（初等）: 1 + [q≡3 mod 4] ≡ h (mod 2)

h = (q+1)/2。q ≡ 1 (mod 4) のとき h 奇、q ≡ 3 (mod 4) のとき
h 偶。ゆえ h ≡ 1 + [q≡3 mod 4] (mod 2)。∎

### §1.6 組み立て

(★) の右辺: 1+[q≡3 mod 4]+P+Q ≡ h + P + Q（L5）≡ h + h + [Q=q2]
（L4）≡ [Q=q2] (mod 2)。

(★) の左辺: Σ ≡ m(q1)+m(q2)（L1 で flip 和は偶数）≡ [P≥h]+[y≥h]
（L2）≡ [Q=q2]（L3）。

両辺 ≡ [Q=q2]。**SIG 証明完了。**∎

## §2 XI-INV と SAME-HALF 閉形式

### §2.1 K3181 閉形式の言い換え

ξ の閉形式【K3181 §6.1、T1c から proved】:
ξ(R) = [(R+h) mod ncls < (d−R−h) mod ncls]。R = P に対しては

  ξ(P) = [q1 < q2] = [Q = q1]  （Q = min(q1, q2)、q1 ≠ q2）。

### §2.2 SAME-HALF（新しい閉形式）

L3 の場合分けで: case 1, 4（P, y が同じ半分）では Q = q1、
case 2（分割）では Q = q2。ゆえに

  **ξ(P) = [P と y = (d−P) mod ncls が同じ半分に属する]**
  （両方 < h または両方 ≥ h）。

これは K3181 閉形式と同値（上の場合分けが同値変換）だが、
幾何学的な読みが得られる: **ξ(P) = 1 ⟺ 対 P の2類が類円周の
同じ半円に乗る**。数値検証 X5: 51/51、0 失敗。

### §2.3 XI-INV（proved）

対蹠移動 c ↦ c+h は下半分と上半分を入れ替える（c < h ⟺
c+h ≥ 2h の還元で c+h−2h < h）。よって「対の2類が同じ半分に
属する」という性質は対蹠移動で不変。s-写像は対への対蹠移動
（{P, y} ↦ {q1, q2} = pair of sP）だから

  ξ(sP) = [pair of sP の2類が同じ半分] = [pair P の2類が同じ半分] = ξ(P)。

（直接的な確認: Q = q1 のとき h-像は (P, y) の順、Q = q2 のとき
(y, P) の順（X4、51/51）。ξ(Q) = [img(rep) < img(partner)] は
Q=q1 → [P<y] = 1 = ξ(P)、Q=q2 → [y<P] = 0 = ξ(P)。）∎

## §3 帰結: PAIR-UW proved-in-framework、UW ルートの残りは T3-CF のみ

PAIR-UW の導出（1500z §3.1）の構成要素:

| 要素 | status |
|---|---|
| BRIDGE（per-class スワップチャート橋） | derived（初等: 随伴恒等式 + ext flip + スワップ定義）、102/102 |
| 対類の h シフト（pair sP → pair P） | 初等（本キットで構造検証 51/51） |
| case B（{i(Q), i(d−Q)} = {1,2}） | proved（K3181 接線類=錨類 + ρ の定義） |
| κ 因子 = χ(κ₁κ₂) = −1 | proved（C2b、K3189） |
| SIG | **proved（本キット §1、L1-L5 すべて初等）** |

**PAIR-UW: proved-in-framework**（C2-EXIST フレームの前提込み。
BRIDGE は初等導出だが書き下ろし本体は RHO-TRANSFER の一部として
残る——ただし BRIDGE の各成分（随伴恒等式 det(μx,y) = det(x,μ^q y)、
ext flip χ(det Y₁) = −χ(det Y₂)、τ_K g_c = η^{m(c)} g_{c+h}）は
全て proved 済みの框架内事実）。

**XI-INV: proved**（K3181 閉形式 + §2 の初等場合分け）。

よって UW 帰結（1500z §3）:

  T3-CF + PAIR-UW + XI-INV ⟹ C5 + C8

のうち PAIR-UW・XI-INV が proved になり、**UW (K3179) ルートの
残る未証明内容は T3-CF（CPP）の1本のみ**に確定する
（RHO-TRANSFER 本体の書き下ろしを除く）。

## §4 エピステミック区分表

| 命題 | status |
|---|---|
| L1 FLIP-CANCEL | **proved**（初等、§1.1） |
| L2 WRAP-SUM | **proved**（初等、§1.2） |
| L3 ANTIPODE-LEMMA (mod 2) | **proved**（初等、§1.3） |
| L4 PARITY | **proved**（初等、§1.4） |
| L5 HALF-PARITY | **proved**（初等、§1.5） |
| SIG | **proved**（L1-L5 の合成、§1.6） |
| SAME-HALF 閉形式 ξ(P) | **proved**（K3181 閉形式と同値、§2.2） |
| XI-INV | **proved**（§2.3） |
| PAIR-UW | **proved-in-framework**（§3 の表、BRIDGE は derived/elementary） |
| T3-CF / CPP | computed（435/435、q≤23）。UW ルートの唯一の残存 open 要素 |
| UW 帰結 | proved-as-implication（T3-CF + PAIR-UW + XI-INV ⟹ C5+C8） |

数値検証（verify_sigproof.py、q=5..23 全 51 対）: L1-L4・SIG 分解
形式・SIG 原形式（C14 積形式）・X1-X5・構造不変式（対レップ順
P<y、対構造 {Q,d−Q} = {q1,q2}、h-移動が対を対に写す）すべて
0 失敗。case 3 は不出现（証明どおり）。exact-equality の破れは
case 4 のみで出現数と一致。

## §5 次の一手

1. **CPP（= T3-CF）の証明**: 対チャート積
   V_a(Q) = v̂_a(Q)·v̂_a(d−Q) の構造。DISC-LAW
   （χ(Δ_c(a)) = γ_q(−1)^c χ(t_a+t(c))）が対の両類で評価される
   点が有望。SIG・XI-INV が proved になった分、UW ルートの
   証明負担は CPP 単独に集中した。
2. RHO-TRANSFER 本体の書き下ろし（BRIDGE が第1ステップ、
   今や SIG も閉じたので転移式の符号部分は完全に proved 構成材
   で組み上がる）。
3. q=29..47 拡大（T3-CF の追加検証。q=29, 31 は γ=−1 なので
   ξ 混合なら γ^{ξ} 因子の独立検証になる）。
