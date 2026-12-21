---
id: K2283
title: "s0放物線モーメント曲線 μ₃₆..μ₄₈ 延伸と新家族 J/K/L/M/N（cap 16m/20m・右ブロック底降下とtop階段の新機構・GA=L(1)/M(2)=GC 統一・merged μ-index 予想 μ₄₈=14m−14 まで）"
kind: proposition
status: computed
date: 2026-12-13
topics: [s0-parabola-moment-curve, mu-spectrum, multi-exchange, value-model]
aliases: [mu36-mu48-extension, J-family, K-family, L-family, M-family, N-family]
relations:
  - type: extends
    target: K2281
    note: "merged μ-index を μ₃₅（14m−70）から μ₄₈（14m−14）へ延伸。μ₁₅..μ₃₅ は不変・再確認済み"
  - type: depends_on
    target: K2281
    note: "G/G2/H 族・pool・模型値と census手順を土台に使用"
  - type: depends_on
    target: K2282
    note: "新家族のチェーン合法性は Lemma C と同一の単位交換規則で検証（VJ3/VL3 box）"
  - type: related
    target: K2279
    note: "GA = L(1)、GC = M(2)（witness一致）: GA/GC が第3層族 L/M にも統一される"
  - type: related
    target: K2280
    note: "F(2,4)=G(2,4,1)、F(1,5)=G(1,5,1) が μ₄₄/μ₄₆ に現れる（F順序の模型内部主張は不変）"
artifacts:
  - path: research/experiments/parabola-ddim-moment-curve-s0-chain-lemma-1615z-20261213
    role: experiment-kit
    note: "J/K/L/M/N 族検査・μ₃₆延伸・残余解析のスクリプト11本とログ4本・MANIFEST-sha256"
  - path: research/experiments/parabola-ddim-moment-curve-s0-chain-lemma-1615z-20261213/scripts/jk_family_check.py
    role: verifier
    note: "VJ1 inc恒等式 / VJ2 witness妥当性 / VJ3 チェーンbox 29865 / VJ4 cap 16m被覆 / VJ5 cap 20m残余 / VJ6 BFS一致"
  - path: research/experiments/parabola-ddim-moment-curve-s0-chain-lemma-1615z-20261213/scripts/lmn_family_check.py
    role: verifier
    note: "VL1/VL2/VL3 族代数・チェーンbox 4594 / VL4 cap 20m被覆 / VL5 L(1)=GA witness一致"
---

# μ₃₆..μ₄₈ 延伸と新家族 J/K/L/M/N

## 1. 対象と方法

d=2m 中間レジスタ、W = candidate(2m, m)、A = min(W), H = A+m, B = A+4m。
cap を 16m・20m に上げて census（K2278 C2 と同一の単位交換 BFS）を実行し、
K2281 模型（pool Ê ∪ 模型値 ∪ G/G2/H）で説明できない余分値の witness
を解析（`unexplained_probe.py`）、族代数として記号検証した。

## 2. 新家族の代数（proved・全称・A-自由）

- **J_c(p,q)**（p > q ≥ 1, c ≥ 1, p+q+2c ≤ m, t = p+q+c−1）:
  remove {A, A+c, H−t, B}, add {A−p, A−q, H, B+1},
  inc = p²+q²−c²+1+2m·t−t²+8m。
  チェーン: exit 0 → −p（p手）, 1→0..c→c−1（c手）, exit 0 → −q（q手）,
  右階段 t 手 + B→B+1。長さ p+q+c。
  J_1(2,1) = 14m−4, J_1(3,1) = 16m−6, J_2(2,1) = 16m−14。
- **K(p,c)**（p ≥ 1, c ≥ 1）:
  remove {A, H+c, B}, add {A−p, H, B+(p+c)},
  inc = p²−2mc−c²+8m(p+c)+(p+c)²。
  チェーン: exit 0 → −p（p手）, H+1→H..H+c→H+c−1 の**右ブロック底降下
  カスケード**（c手）, B→B+1→…→B+p+c（p+c手）。長さ p+c。
  K(1,1) = 14m+4。
- **L(p)**（p ≥ 1）:
  remove {A+1, H−1, B}, add {A−p, H, B+p},
  inc = 2p²+2m+8mp−2。
  **L(1) = GA = H(1;1) と witness 完全一致（m = 13..100, VL5）**。
  L(2) = 18m+6。
- **M(p)**（p ≥ 2）:
  remove {A, H−1, B−p+2}, add {A−p, H, B+1},
  inc = 8mp−6m+4p−4。
  **M(2) = GC = H(2;0) と同一 witness**。M(3) = 18m+8。
- **N(p,q)**（p > q ≥ 1, p+q+5 ≤ m, t = p+q+2）:
  remove {A+1, A+2, H−t, B}, add {A−p, A−q, H, B+1},
  inc = p²+q²−4+2m·t−t²+8m。N(3,1) = 20m−30。

inc 恒等式は A-自由（Fraction 記号検証 VJ1/VL1）、witness は
|X| = 2d・相異なる・和保存（VJ2/VL2）、チェーンは全ステップ合法・
正増分（VJ3: 29865チェーン, VL3: 4594チェーン, params ≤ 8, m = 13..120）。

## 3. census 被覆（computed・有限完全列挙）

- **cap 16m**（VJ4, m ∈ {33,40,50,58,64,100}）: census extras は
  すべて J/K 値（m=33: [466]=J_1(2,1), m=40: [626,634],
  m=50: [696,786,794], m=58: [808,914,922], m=64: [892,900,1010,1018],
  m=100: [1396,1404,1586,1594]）。phantom なし（X1″/X2″ PASS）。
  VJ6 BFS一致: J_1(2,1), J_1(3,1), K(1,1) は MATCH、
  J_2(2,1) は DIFFERS（BFS は別の有効経路を取る。どちらも合法・
  値は一致。 Lemma C 型の構成チェーンが BFS 最短経路と一致するとは
  限らない最初の例）。
- **cap 20m**（VL4, m ∈ {33,50,58,64}）: pool ∪ 模型 ∪ G/G2/H ∪ J/K ∪
  L/M/N で m=33,50,64 は完全被覆。m=58 のみ残余2件:
  - 1046 = 18m+2: remove {1, k−1, B−1} → add {−2, k, B+1}
    （L′(2) 型: top階段を B−1 側に回す hybrid）
  - 1154 = 20m−6: remove {0, H+2, B−2} → add {−1, H, B+3}
    （右ブロック中段抜きの特異形状）
  いずれも観測記録とし、族への昇格は次回課題。

## 4. merged μ-index μ₃₆..μ₄₈（conjectured・m ≥ 50・4点検証）

| j | μ_j | tag |
|---|-----|-----|
| 36 | 14m−60 | G(1,2,4) |
| 37 | 14m−56 | pool |
| 38 | 14m−54 | G2(1,2;1,3) |
| 39 | 14m−48 | G(1,3,3) |
| 40 | 14m−44 | G2(1,3;1,2) |
| 41 | 14m−42 | pool |
| 42 | 14m−40 | G(2,3,2) |
| 43 | 14m−36 | G(1,4,2) |
| 44 | 14m−30 | F(2,4) = G(2,4,1) |
| 45 | 14m−28 | pool |
| 46 | 14m−24 | F(1,5) = G(1,5,1) |
| 47 | 14m−16 | H(1;3) |
| 48 | 14m−14 | pool |

m ∈ {50,58,64,100} でアフィン安定・tag 一意。μ₁₅..μ₃₅ は K2281 表と
完全一致を再確認（`mu36_table.log`）。

## 5. 構造的観察（新機構の非干渉）

新家族の最小値は J_1(2,1) = 14m−4 > 14m−14 = μ₄₈ ⟹
**μ₁₅..μ₄₈ は新機構（J/K/L/M/N）の影響を受けない**。K2281 の
分類（pool ∪ 模型 ∪ G/G2/H）は 14m−14 まで完全で、14m−4 で初めて
新機構が侵入する（μ₅₀ = J_1(2,1), μ₅₂ = K(1,1), m ≥ 58。
m = 50 は sporadic pool 値 688 = 2·8·43 が間に入り順序がずれる）。
深層分類が cap に依存するか（cap 20m の残余が m=58 にのみ現れる等）
は open 課題。

## 6. 限界と今後

- merged μ₃₆..μ₄₈ の全称化には「cap 以下に他値なし」の構造定理が必要
  （K2281 と同様に状態数の閉形式特徴づけが自然な路线）。
- m=58 の cap 20m 残余2件（18m+2 hybrid・20m−6 特異）の族化。
- μ₄₉以降（14m−14 超）は J/K/L/M/N と pool の交錯層。cap 20m での
  merged μ-index 延伸と tag 表は次回課題。
- 11×11 空盤は UNKNOWN のまま。check.py/build.py は実行していない
  （repo checkout なし・fast-lane慣例。generated 領域には触れていない）。
