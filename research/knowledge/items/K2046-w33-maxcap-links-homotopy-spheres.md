---
id: K2046
title: "M(W(3,3)) の全リンクは homotopy 球面 — PSp(4,3) 軌道で 11 個（ファセットの軌道 S⁻¹ を含む。抽象型は 10：S⁰ の 2 軌道は同じ 2 点）（S⁵×40, S⁴×540, S³×360/2,880, S²×2,880/6,480, C₄×8,640, C₅×5,184, S⁰×8,640/1,440）。次元 ≥2 の 5 型は π₁=0、次元 1 の 2 型は pure な cycle、次元 0 の 2 型は 2 点。K2033 のホモロジー球面を homotopy 球面に上げ、K2045 と合わせて M は単連結な 6 次元ホモロジー多様体で局所 homotopy 型が球面になる"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "every link of the maximum-cap complex of W(3,3) is a homotopy sphere"
- "the links of M(W(3,3)) are ten PSp(4,3)-orbits, all homotopy spheres"
- "M(W(3,3)) is a six-dimensional homology manifold with spherical links"
- "リンクは homotopy 球面"
- "局所ホモトピー型が球面の多様体"
relations:
- type: depends_on
  target: K2033
  note: "M の全リンクがホモロジー球面であることと面数表。本項は同じ 11 軌道について π₁ と縮約 Betti を計算し、homotopy 球面に上げる"
- type: depends_on
  target: K2034
  note: "リンクは M（= Δ から 90 個の捕捉 4-cap を除いたもの）のリンクとして取る。Δ のリンクで計算すると頂点リンクの三角形が 945 になり（K2034 の 9 個の余分な 2-cell）、結果が変わる"
- type: depends_on
  target: K2045
  note: "π₁(M)=1。本項のリンクの π₁=0 と合わせて、M は単連結で各面の局所 homotopy 型が球面の 6 次元ホモロジー多様体になる"
- type: depends_on
  target: K1890
  note: "層 4 の拡張スペクトル {0:90, 8:2880, 12:6480} は「4-cap を含む 7-cap の数」として一致する（含む 5-cap の数は 6 と 8）。本項のリンク型の分裂と同じ分割"
- type: related
  target: K2021
  note: "環 F₂[a]/(a⁴) はリンクの計算からは出ない。本項は環ではなく局所構造を与える（環が CP³ のもの、局所型が球面、π₁=1 が揃う）"
- type: related
  target: K1972
  note: "双対盤 Q(4,3) の spread 複体 Σ は閉多様体でない。本項の手法（軌道ごとの π₁）は Σ と P にまだ適用していない"
artifacts:
- path: research/experiments/w33-fundamental-group-20261210/output/fundamental.json
  role: data
  note: "links（11 行：face_size, dim, multiplicity, representative, vertices, f_vector, betti_f2（縮約）, two_skeleton, pi1_status, pi1_generators_left, pi1_max_word_length, homotopy_sphere）、gates（caps_by_size と M_faces_by_size）、pi1_M、conclusion。canonical JSON、sha256 523cff8139d53cc86f6f6965a371a4231f0b5fddc8a3b22211fa04562bee3d62、2 回連続実行で byte 一致"
- path: research/experiments/w33-fundamental-group-20261210/run.py
  role: solver
  note: "リンクを「M のファセット（2,880 個の 7-cap）から F を除いたもの」で構成し、リンクの完全な面集合・縮約 Betti（F_2 の境界行列 rank）・2 骨格の π₁ を計算。軌道は PSp(4,3)=25,920 の生成元 40 個による BFS で取り、重複度の和が各サイズの M の面数に一致することを assert する。全 10 型で homotopy_sphere が真でなければ落ちる"
- path: research/experiments/w33-fundamental-group-20261210/w33.py
  role: solver
  note: "F_3^4 の symplectic 形式からの W(3,3) 構成（40 点・40 直線）、cap の全列挙（40,054）、極大 cap（2,970 = 90 + 2,880）、M の構成、ファセットとリンクの 1 パス構成"
- path: research/experiments/w33-fundamental-group-20261210/test_pi1.py
  role: verifier
  note: "31 テスト。リンク表（面サイズ・次元・重複度・f-vector の 11 行）を厳密に固定し、f-vector の入れ替えでは通らない。縮約 Betti が球面であること、次元 ≥2 の π₁ が trivial で生成元が 0 であること、重複度の和が M の面数に一致すること、360 個の 8 頂点 S³ リンクが捕捉 4-cap の内側の三角形と集合一致すること、K1890 の層 4 スペクトルとの一致、artifact sha256 を検査する"
- path: research/experiments/w33-fundamental-group-20261210/README.md
  role: proof
  note: "「ホモロジー球面を homotopy 球面に上げるには π₁ しかない」（最上位集中のホモロジーには環も Massey 積も障害にならない）という動機、Hurewicz+Whitehead の論法、10 型の表、交差検証、限界"
---

## なぜ π₁ が唯一の道具か

リンク `X` が次元 `d` で `H̃_*(X) = Z`（次数 `d` のみ）のとき、環の積はすべて
`H^d × H^d → H^{2d} = 0` に落ちるので環では何も検出できない。Massey 積も次数の勘定で
消える。効くのは

    X 単連結, dim X = d, H̃_*(X) = Z（次数 d） ⟹ X ≃ S^d

である（Hurewicz で `π_i = 0` (i<d), `π_d = Z`、Whitehead で `S^d → X` が homotopy 同値）。
`d ≤ 1` はもっと易しく、`d=1` は「連結グラフで `b₁=1`」＝ cycle、`d=0` は 2 点。

## 結果：11 軌道すべてが球面

リンクは `PSp(4,3)`（位数 25,920、生成元 40 個の transvection）で写されるので、軌道ごとに
1 本計算すればよい。**面は 11 軌道**（サイズ 1〜6 の 10 個＋ファセット 1 個）で、重複度の
和は 39,964 = `M` の面数に一致し、各サイズの和は `M` の面数（40, 540, 3,240, 9,360,
13,824, 10,080, 2,880）に一致する（すべて assert 済み）。f-vector は 10 種類で、`S⁰` の
2 軌道だけが同じ 2 点である。

| 面 | 次元 | 重複度 | `f` | 縮約 Betti | `π₁` | 型 |
|--:|--:|--:|:--|:--|:--|:--|
| 1 | 5 | 40 | (27,243,936,1728,1512,504) | (0,0,0,0,0,1) | trivial | `S⁵` |
| 2 | 4 | 540 | (18,104,256,280,112) | (0,0,0,0,1) | trivial | `S⁴` |
| 3 | 3 | 360 | (8,24,32,16) | (0,0,0,1) | trivial | `S³` |
| 3 | 3 | 2,880 | (12,45,66,33) | (0,0,0,1) | trivial | `S³` |
| 4 | 2 | 2,880 | (6,12,8) | (0,0,1) | trivial | `S²` |
| 4 | 2 | 6,480 | (8,18,12) | (0,0,1) | trivial | `S²` |
| 5 | 1 | 8,640 | (4,4) | (0,1) | — | `C₄` |
| 5 | 1 | 5,184 | (5,5) | (0,1) | — | `C₅` |
| 6 | 0 | 8,640 | (2,) | (1) | — | `S⁰` |
| 6 | 0 | 1,440 | (2,) | (1) | — | `S⁰` |
| 7 | −1 | 2,880 | () | () | — | `S⁻¹`（空複体＝ファセット） |

したがって `M` の全リンクは homotopy 球面である。`π₁(M)=1`（K2045）と合わせて、`M` は
**単連結な 6 次元ホモロジー多様体で、各面の局所 homotopy 型が球面**になる。

## 分割の意味

- **3-cap の 360/2,880**: 8 頂点 `S³` リンクを持つ 360 個は、ちょうど捕捉 4-cap の内側に
  ある三角形（90 × 4 = 360、集合として一致）である。Δ ではこの 360 個のリンクだけが
  2 成分に割れていた（K2034）。`M` では連結な `S³` に戻るが、頂点数 12 の型とは別型である。
- **4-cap の 2,880/6,480**: リンクの頂点数は「4-cap を含む 5-cap の数」で 6 と 8。
  一方 K1890 の層 4 スペクトル `{0:90, 8:2880, 12:6480}` は「4-cap を含む 7-cap の数」で、
  1 個の 7-cap は 4-cap を含む 5-cap をちょうど 3 個含む。6 頂点型の 6 個の 5-cap は
  どれも 4 個の 7-cap に含まれ `6·4/3 = 8`、8 頂点型は 4 個が 5 個・4 個が 4 個の 7-cap に
  含まれて `(4·5+4·4)/3 = 12`。どちらも K1890 の値に一致する。
- **5-cap の `C₄`/`C₅`**: 5-cap を含む 7-cap の数が 4 か 5。

## 限界

- **ホモロジーは mod 2 でしか計算していない。** `H̃_*(X;F₂)` が球面でも、奇数位数の
  torsion は見えない（`S³ ∨ M(Z/3,2)` は単連結・3 次元で mod 2 では球面と同じ）。したがって
  「dim ≥ 2 のリンクは homotopy 球面」の根拠は π₁=0（**整**命題）＋ mod 2 ホモロジーであって、
  奇数 torsion の不存在は本項では証明していない。K2033 の §限界と同じ穴である。
  なお次元 0/1 の 4 型は torsion を持てない（2 点、または全頂点次数 2 の cycle）。さらに
  8 頂点 `S³` は 1-骨格の補グラフが 2 点 4 個に分かれるので `S⁰*S⁰*S⁰*S⁰`（16-cell）、
  6 頂点 `S²` は 3 個に分かれるので `S⁰*S⁰*S⁰`（八面体）、`C₄` は 2 個に分かれるので
  `S⁰*S⁰` で、いずれも計算なしに球面と分かる。したがって mod 2 の穴が残るのは
  12・18・27 頂点の 3 型だけである。この 3 型を含む 9 型すべてで、縮約 Betti が
  `p ∈ {2,3,5,7}` で一致することが後に分かった（K2060）。したがって本項の穴は
  「p > 7 の torsion」に狭まっている。
- **join の判定法。** 上の「join 分解」は次の判定で出した：flag 複体では、1-骨格の
  **補グラフ**が非連結なら、その成分が join 分解を与える。2-section（共通のファセットを
  持つ頂点を結ぶグラフ）の連結性は join 分解の**必要**条件であって十分条件ではない
  （八面体は 2-section が連結だが `S⁰*S⁰*S⁰`）。初版はここを逆に書いていた。
  この問いは後に K2061 が懸垂判定で決着させた：4 型は完全に `S⁰` 分解し、5 型は
  懸垂でない（8 頂点 `S²` は `ΣC₆` ではない）。
- 位相多様体・PL 多様体かは決まっていない。リンクが homotopy 球面でも（double
  suspension のように）多様体性は従わない。
- 整ホモロジーの torsion は `p ≤ 11` までしか排除していない（K2011）。したがって
  「Poincaré 複体」という主張は fundamental class の存在に載せない。
- 他の 7 複体（doily, GQ(2,4), H(3,4) の Δ/M、Q(4,3) の Σ/P）と `q ≥ 4` は未計算。
