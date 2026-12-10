---
id: K2095
title: "M(W(3,3)) は CP³ と homotopy 同値 — 原始生成元の分類写像は次数 −1 で、次数 1 写像は integral homology の split 全射を誘導する。K2094 の H_* = H_*(CP³) と Whitehead により homotopy 同値。系として H^*(M;Z) = Z[ι]/(ι⁴)、SW 類はすべて消え spin 構造は一意。同相・微分同相は主張しない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "M(W(3,3)) is homotopy equivalent to CP^3"
- "the maximum-cap complex of W(3,3) is a CP^3 up to homotopy"
- "the classifying map of the primitive generator has degree -1 and is a homotopy equivalence"
- "the integral cohomology ring of M(W(3,3)) is Z[iota]/(iota^4)"
- "M(W(3,3)) は CP³ と homotopy 同値"
- "最大 cap 複体の homotopy type は CP³"
relations:
- type: depends_on
  target: K2094
  note: "H_*(M(W(3,3));Z) = Z(0,2,4,6)、torsion なし。split 全射を同型に上げる唯一の入力。mod p の Betti だけでは奇数 torsion を排除できず、この段階が本項の要"
- type: depends_on
  target: K2067
  note: "H^2(M;Z) の原始生成元 w と ⟨w³,[M]⟩ = -1、および分類写像 M → CP³ の次数 -1。本項はこの写像を仮定ではなく証明の主役にする"
- type: depends_on
  target: K2059
  note: "π₁(M) = 1。Hurewicz と Whitehead の仮定、および H^2 = Hom(H_2,Z) の根拠"
- type: depends_on
  target: K2090
  note: "M が閉位相 6 多様体であること。基本類 [M]、Poincaré 双対、H^6 = Z の根拠"
- type: related
  target: K2033
  note: "mod 2 環 F_2[a]/(a⁴) と f-vector。K2033 は『Betti と環が CP³ と一致しても homotopy type は決まらない』と留保した。本項は次数 1 写像を足してその留保を閉じる"
- type: related
  target: K2096
  note: "本項の土台。各リンクが homotopy 球面であることを PL 球面に上げ、M が PL 6 多様体であることを collapse 証明書で示す。本項の homotopy 同値はそこで PL の圏の意味を持つ"
- type: related
  target: K2078
  note: "双対盤 Δ(Q(4,3)) は同じ 40 点・同じ SRG パラメータでも単一次数の wedge。次数 1 写像も CP³ 型の環ももたない。本項の結論は W(3,3) の点側に固有で、双対性では移らない"
artifacts:
- path: research/experiments/w33-cp3-homotopy-20261211/output/cp3.json
  role: data
  note: "cp3 節に homology・target・isomorphism・degree_of_classifying_map = -1・other_rows_with_cp3_betti = [] を記録。theorem 節に仮定・証明 6 段・系・主張しないことを計算と並べて書く"
- path: research/experiments/w33-cp3-homotopy-20261211/run.py
  role: solver
  note: "8 複体のうち 6 個を対角化し、CP³ の Betti vector を持つ行が W(3,3)/M だけであることを gate にする。theorem 節の文面も artifact に入れ、計算と証明の段を分離する"
- path: research/experiments/w33-cp3-homotopy-20261211/test_cp3.py
  role: verifier
  note: "artifact の cp3 節（homology = target、degree -1、other_rows が空）と、CP³ の Betti vector を持つ行が 1 つだけであることを pin する"
---

# 定理

`M(W(3,3))` は `CP³` と homotopy 同値である。

# 証明

仮定は 3 つで、どれも既に確立している。

1. `M` は閉位相 6 多様体（K2090）。よって基本類 `[M]`、Poincaré 双対、
   `H^6(M;Z) = Z` が使える。
2. `π₁(M) = 1`（K2059）なので `H_1 = 0`、したがって
   `H^2(M;Z) = Hom(H_2,Z) = Z`。原始生成元を `w` とする。
3. `⟨w³,[M]⟩ = -1`（K2067）。

段取りは次の 6 段。

1. `CP^∞` は `K(Z,2)` なので `[M, CP^∞] = H^2(M;Z)`。`w` の分類写像
   `f₀: M → CP^∞` を取る。
2. `M` は 6 次元 CW 複体なので、cellular approximation により `f₀` は
   `CP^∞` の 6-skeleton、すなわち `CP³` に落ちる。`f: M → CP³` で
   `f^*ι = w`。
3. `deg f = ⟨f^*ι³,[M]⟩ = ⟨w³,[M]⟩ = -1`。
4. 次数 `±1` の写像は転送（umkehr）`f^!` を持ち `f_* f^! = deg`。よって
   `f_*: H_k(M;Z) → H_k(CP³;Z)` は各次数で **split 全射**。
5. `H_*(M;Z) = H_*(CP³;Z) = (Z,0,Z,0,Z,0,Z)`（K2094）。split 全射が同型な
   有限生成自由アーベル群の間の全射なら、`Z^r/ker ≅ Z^r` から `ker = 0`。
   よって `f_*` は各次数で同型。
6. `M` と `CP³` は単連結なので、homology 同型は homotopy 同値（Whitehead）。

# なぜ K2094 の厳密さが必要か

K2011 の時点で `M` の mod 2 Betti は `CP³` と一致していた。しかし
`β_i(F_p) = β_i(Z) + t_i(p) + t_{i-1}(p)` なので、`H_3` に `Z/3` が入っていても
`p = 2` の rank は変わらない。split 全射を同型に上げるには **torsion が無いこと
そのもの**が必要で、素数を有限個試す方法では閉じない。K2094 の Smith 標準形が
そこを埋める。逆に言えば、本項の結論は「K2094 が torsion を見つけなかった」
ことに完全に依存しており、その計算が誤っていれば結論も落ちる。

# 系

- `H^*(M;Z) = Z[w]/(w⁴)`。これは mod 2 環から出るのではなく、**`f` が homotopy
  同値だから `f^*` が環同型**であることから出る（`f^*ι = w`）。mod 2 環だけでは
  整係数の環は決まらない（`ι²` が生成元の 3 倍でも mod 2 では同じ）。
- `π_i(M) = π_i(CP³)`：`π₂ = Z`、`3 ≤ i ≤ 6` で `π_i = 0`（`CP³ ⊂ CP^∞` が
  6-connected で `CP^∞ = K(Z,2)`）。
- Wu 類を 1 つずつ潰す。`H^1 = H^3 = 0` から `v₁ = 0`、`H^3 = 0` から `v₃ = 0`、
  `v₂` は `H⁴` の生成元 `w²` で試験する: `⟨v₂∪w²,[M]⟩ = ⟨Sq²(w²),[M]⟩ =
  ⟨2w³,[M]⟩ = 0`（標数 2）なので `v₂ = 0`。よって全 Wu 類が消え、
  `w(TM) = Sq(v) = 1`。すべての Stiefel–Whitney 数が消え、`H^1(M;Z/2) = 0` なので
  spin 構造は一意。
- `χ(M) = 4 = χ(CP³)`、`b₂ = b₄ = 1`。6 次元多様体の**交点形式**は `H₃` 上の
  反対称形式で、`H₃ = 0` なので階数 0 である。階数 1 で `−1` なのは
  `H²` 上の**3 重自己交差** `⟨w³,[M]⟩ = -1`（K2067）で、これは 3 次形式であって
  交点形式ではない。

# 主張しないこと

- **同相・微分同相は主張しない。** homotopy 同値は自動では同相に上がらない。
  6 次元では `CP³` の structure set に関する surgery の問題で、本項は決めて
  いない。「homotopy CP³ は CP³ に同相か」はここでは開いたままにする。
- **triangulation が PL であることは本項では主張しない。** 本項の時点では各リンクは
  整数 homology 球面（K2090）でしかなく、4 次元リンク 540 個が PL 標準かは 4 次元
  PL Poincaré 問題そのものだった。**この留保は K2096 が閉じた**: 37,084 リンクすべてが
  facet 1 枚を落として collapse する証明書を持ち、`M` は combinatorial（したがって
  PL）6 多様体である。したがって本項の homotopy 同値は PL の圏で意味を持つ。ただし
  PL 同相は依然として主張しない（上の structure set の問題）。
- したがって「最大 cap 複体は CP³ である」と言うときの「である」は
  **homotopy type** の意味に限る。
