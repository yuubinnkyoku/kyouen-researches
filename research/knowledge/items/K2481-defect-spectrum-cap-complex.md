---
id: K2481
title: "欠陥 cap の完全な spectrum — 4 盤すべてで欠陥サイズごとに単一軌道・軌道上で一定の共線 profile。W(3,3) の 90 個の 4-cap は PG(3,3) の非等方直線そのもの（座標から集合一致）、doily の 20 個は triad で perp は補 triad。Δ = M ∪ Y の Mayer–Vietoris が Δ の超過 Betti を説明し、W(3,3) の 89 は 90 − 1 として出る"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the defect spectrum of the cap complex
- defect caps form one orbit per size with a constant collinearity profile
- the ninety defect caps of W(3,3) are the non-isotropic lines of PG(3,3)
- the defect complex and Mayer-Vietoris
- 欠陥 cap の spectrum
- 非等方直線と欠陥 cap
- 欠陥複体の Mayer-Vietoris
relations:
- type: extends
  target: K2479
  note: "K2479 は欠陥を「最大でない極大 cap」と同定し、他の 3 盤での意味を未同定として残した。本項がその spectrum と幾何を与える"
- type: depends_on
  target: K2476
  note: "Δ と M の面数・Betti 数（f_2）は K2476/round 111 の出版値をゲートとして使う。本項の増分は欠陥複体 Y・M ∩ Y・Mayer–Vietoris"
- type: related
  target: K2034
  note: "W(3,3) の欠陥 90 個は K2034 の『捕捉された 4-cap』と同じ集合。本項はその 90 個を PG(3,3) の非等方直線と同定する"
- type: related
  target: K2033
  note: "M(W(3,3)) の mod 2 ホモロジー。本項の 89 = 90 − 1 は Δ 側の話で、M の CP³ 型 Betti とは別の成分"
- type: related
  target: K2090
  note: "37,084 リンクの整ホモロジー球面性と M の閉位相 6 多様体性。本項は M を多様体と仮定しない"
- type: related
  target: K1827
  note: "alpha と最大 cap の網羅 census。本項は alpha を独立に再計算してゲートにした（5, 6, 7, 9 が一致）"
- type: related
  target: K2011
  note: "Δ の整ホモロジー。Mayer–Vietoris の右辺と突き合わせる出版値として使う"
artifacts:
- path: research/experiments/w3q-defect-spectrum-20261216/defect.py
  role: solver
  note: "軌道分解・profile・Y と M ∩ Y の構成・Mayer–Vietoris の判定・W(3,3) の座標模型と非等方直線の列挙を 1 本にまとめたドライバ"
- path: research/experiments/w3q-defect-spectrum-20261216/output/defect-spectrum.json
  role: data
  note: "4 盤の spectrum・profile_classes・betti_f2_Y・betti_f2_meet・mayer_vietoris・欠陥 90 個と非等方直線 90 本の集合一致。canonical JSON、sha256 0026edb6241af2ac80d94d4ead905cda2cb4ba903c38676a05d3065a9a449fa1、再実行で byte 一致"
- path: research/experiments/w3q-defect-spectrum-20261216/test_defect.py
  role: verifier
  note: "38 テスト。単一軌道・profile 一定・Mayer–Vietoris の適用条件と数値・非等方直線の集合一致・triad の perp・alpha の独立一致を固定する"
- path: research/experiments/w3q-defect-spectrum-20261216/mutate.py
  role: verifier
  note: "15 種の mutation。非等方直線の rank を 3 に、triad の perp を triad 自身に、Mayer–Vietoris から Y 項を落とす、などを別 module で再実行して全種が落ちることを確認"
- path: research/experiments/w3q-defect-spectrum-20261216/mutation.log
  role: data
  note: "mutation 15 種の判定と落ちたテスト名。欠陥を全ファセットにする変異は Y が Δ 全体になって 240 秒で終わらないため、Y を M ∩ Y の代わりに読む変異に差し替えた（前者は『終わらない』であって駆動ではないので数えない）"
- path: research/experiments/w3q-defect-spectrum-20261216/brief.md
  role: proof
  note: "opencode CLI の 2 モデルに投げた 5 主張と測定値（そのまま渡した本文）"
- path: research/experiments/w3q-defect-spectrum-20261216/output/audit-muse.log
  role: data
  note: "muse-ember-1.1-free の監査。C1–C3 と C6 を正しいとし、C5 を誤りと判定して『perp 4 個 ⟹ span は平面でなく直線、非等方直線が 130 − 40 = 90 本』を与えた。本項はその訂正を座標から独立に検証した"
- path: research/experiments/w3q-defect-spectrum-20261216/output/audit-deepseek.log
  role: data
  note: "deepseek-v4.1-flash-free の監査。同じ C5 訂正を独立に与え、さらに最小極大 cap が s+1 であることを指摘した（本項の max(s,t)+1 の観察のもと）"
---

# 設定

`GQ(s,t)` の点グラフをとる。cap は pairwise 非共線な点集合（= 独立集合）、`Δ` はその
単体複体、`alpha` は最大 cap サイズ、`MAX` は最大 cap 全体、`M` は `MAX` が生成する
部分複体。**欠陥 cap** は包含について極大で最大でない cap で、K2479 により `Δ` の
「サイズ `alpha` でない極大面」と一致する。

cap `C` の **profile** を `(N_0, ..., N_k)`、`N_t` = `C` の外側で `C` のちょうど `t` 点と
共線な点の数、とする。`N_0 = 0` は `C` が極大であることと同じ。`N_k` は
`perp(C) = {p not in C : p は C の全点と共線}` のサイズ。

# 命題 1（`Delta = M union Y`）

`Y` を欠陥 cap が生成する `Δ` の部分複体とすると `Delta = M union Y`、しかも面集合と
して一致する。

**証明.** `Δ` の極大面は極大 cap で、それは最大 cap か欠陥 cap。任意の面はある極大面に
含まれるから `M` か `Y` に入る。逆は明らか。∎

4 盤すべてで面集合の一致を確認した（`M_union_Y_equals_delta`、`M_cap_Y_equals_meet`）。
`M` の外にある `Δ` の面は W(3,3) でちょうど 90 個 = 欠陥数。

# 命題 2（Mayer–Vietoris の形）

        A = H_k(M)+H_k(Y) -> B = H_k(Delta) -> C = H_{k-1}(M cap Y)
          -> D = H_{k-1}(M)+H_{k-1}(Y) -> E = H_{k-1}(Delta)

が完全列。`B` での完全性から `beta_k(Delta) = rank im(A->B) + rank(B->C)`、`C`・`D` での
完全性から `rank(B->C) = beta_{k-1}(M cap Y) - rank(D->E)`。よって
**`H_{k-1}(Delta) = 0` かつ `H_k(M) = H_k(Y) = 0` のとき**

    beta_k(Delta) = beta_{k-1}(M cap Y) - beta_{k-1}(M) - beta_{k-1}(Y).

条件が 2 つ要ることに注意。`H_{k-1}(Delta) = 0` だけでは足りない（W(3,3) の `k = 6` が
反例で、`H_6(M) = Z` が `H_6(Delta)` に同型に入るため式は成り立たない）。実装は
適用できない次数を理由つきで表に残す。

# 4 盤の spectrum

欠陥サイズごとに**単一軌道**で、軌道上で profile は一定。

| 盤 | `(s,t)` | 点 | `alpha` | 最大 cap | 欠陥 | 軌道長 | 固定群 | profile | `perp` |
|:--|:--|--:|--:|--:|:--|--:|--:|:--|--:|
| doily | (2,2) | 15 | 5 | 6 | 20 × 3-cap | 20 | 36 | 0 9 0 3 | 3 |
| `GQ(2,4)` | (2,4) | 27 | 6 | 72 | 216 × 5-cap | 216 | 240 | 0 10 0 10 0 2 | 2 |
| `W(3,3)` | (3,3) | 40 | 7 | 2,880 | 90 × 4-cap | 90 | 288 | 0 32 0 0 4 | 4 |
| `H(3,4)` | (4,2) | 45 | 9 | 200 | 216 × 5-cap | 216 | 240 | 0 30 0 10 0 0 | 0 |
| `H(3,4)` | (4,2) | 45 | 9 | 200 | 4,320 × 7-cap | 4,320 | 12 | 0 9 12 17 0 0 0 0 | 0 |

同じサイズの cap のうち `N_0 = 0` の profile は 1 種類だけである（`N_0 = 0` は極大性
そのものなので、内容は「そのサイズの極大 cap がすべて同値で同じ profile を持つ」こと）。

**最小の極大 cap は 4 盤すべてで `max(s,t) + 1`。** doily 3、`GQ(2,4)` 5、`W(3,3)` 4、
`H(3,4)` 5。`H(3,4)` は 2 つ目の欠陥サイズ 7 を持つ。この等式は 4 例の観察であって
証明ではない。

# 幾何（同定できた 2 盤）

**doily。** `S_6` 模型（点 = 2-部分集合、共線 = 交わらない）で、極大な pairwise 交わる
族は星（サイズ 5）か三角形 `{ab, ac, bc}`（サイズ 3）。欠陥 20 個は三角形全体と集合として
一致し、`perp` は補集合 `{d,e,f}` 上の 3 個の duad に一致する。マスクで検証した。

**`W(3,3)`。** 欠陥 90 個の 4-cap は `PG(3,3)` の**非等方直線**と集合として一致する。
`perp` が 4 点だから `(span C)^perp` は 2 次元、よって `span C` も 2 次元で `C` は
射影直線。`C` は cap だから等方でない。`PG(3,3)` の直線は 130 本、うち等方（`W(3,3)` の
直線）が 40 本なので非等方直線は 90 本で、個数も一致する。座標から列挙した 90 本と
欠陥 90 個の集合一致を確認した（`defect_is_exactly_the_nonisotropic_lines`）。

当初この項目は「`perp` 4 個 ⟹ span は平面、`C` は平面内の 4-arc」と書いていた。これは
誤りで、`opencode` の 2 モデルが独立に同じ訂正を与えた（`perp` の 4 点は
`P((span C)^perp)` であって `span C` の点ではない）。座標からの再計算で訂正を確定した。

**`GQ(2,4)`・`H(3,4)` は未同定。** 個数・軌道・profile・`perp` だけが計算で確定している。

# `Delta` の超過 Betti は欠陥で説明される

`f_2` 係数。`M`・`Δ` の Betti は K2476/round 111 の出版値（ゲート）、`Y`・`M ∩ Y` は
本項で計算（小さい 3 盤は整で計算し、torsion なし・`f_2` と一致を確認）。

| 盤 | `beta(Y)` | `beta(M cap Y)` | 適用次数 | 予測 | 実測 |
|:--|:--|:--|--:|--:|--:|
| doily | `beta_1 = 26` | `beta_1 = 46` | 2 | 46 − 10 − 26 = 10 | `beta_2(Delta) = 10` |
| `GQ(2,4)` | `beta_3 = 334` | `beta_3 = 550` | 4 | 550 − 190 − 334 = 26 | `beta_4(Delta) = 26` |
| `W(3,3)` | `beta_1 = 231` | `beta_2 = 90` | 3 | 90 − 1 − 0 = 89 | `beta_3(Delta) = 89` |
| `H(3,4)` | `beta_2 = 1, beta_4 = 202, beta_5 = 159` | `beta_2 = 1, beta_3 = 1997, beta_4 = 40, beta_5 = 160` | 8, 9（自明） | 0 | 0 |

適用できる次数はすべて一致した。`W(3,3)` の 89 は K2476 が独立に計算した値で、
本項はそれが `beta_2(M cap Y) - beta_2(M) = 90 - 1` であることを示す。`H(3,4)` は
`beta_4(Delta) = 387` を含め非自明な次数で適用条件が満たされず、超過分は説明できていない。

# 限界

- `GQ(2,4)`・`H(3,4)` の欠陥の幾何は未同定。
- `H(3,4)` の `Y` は 68,445 面で、整 Smith 標準形は予算外。`f_2` のみ。
- `min maximal cap = max(s,t)+1` は 4 例の観察。`W(3,4)`（`alpha = 17`、249 万面）は
  予算外で検証していない。
- 「thick `GQ(s,t)`（`s,t >= 2`）の点グラフは well-covered でない」は 4 盤で成り立つが、
  全 `s,t` の証明も文献も確認していない。`s = 1` の格子 `GQ(1,t)` は `K_{t+1,t+1}` で
  well-covered なので、thick という仮定は本質的である。Bese の thesis
  （"The well-covered dimension of the adjacency graph of generalized quadrangles"、
  Cal State ScholarWorks）が「全点が regular」という追加仮定つきで非 well-covered 性を
  示すという指摘を監査が与えたが、本文は未読で、仮定の内容も未確認。
- `M` の多様体性・`M(W(3,3)) ≅ CP^3` の同相性は本項の範囲外（`K2090`・`K2096`・
  `K2095`）。
