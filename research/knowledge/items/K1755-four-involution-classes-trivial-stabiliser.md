---
id: K1755
title: "Aut(W(3,7)) の対合は不変量 (g^2 の平方類, 相似倍率) で 4 類に分かれ、K1714 と K1741 が扱っていない 2 類（g^2 = -I の相似倍率 +1 と -1）の m=3 セルはどちらも 1 ノードで 0 解、同じ 2 セルは m=2 で 47040 解・16464 解を持つ（正の対照）。3 つの類で 3-ovoid の安定化群に偶数位数の元が入らないことが完全になり、第 4 の類は代表元 1 個で 0 を確認"
kind: proposition
status: proved
topics: [geometry, verification, search-methods]
aliases:
- "the involutions of Aut(W(3,7)) fall into four classes, distinguished by the square class of g^2 and by the similitude factor"
- "the pseudo-involution cell and the fourth-class cell at m=3 are both zero in one node, and the same systems have 47040 and 16464 solutions at m=2"
- "no inner, pseudo or outer involution of Aut(W(3,7)) fixes a 3-ovoid, and the fourth class' representative fixes none either"
- "the two classes of involutions missing from K1714 and K1741 are g^2 = -I with similitude +1 and g^2 = -I with similitude -1"
relations:
- type: depends_on
  target: K1714
  note: "内部対合（Sp の対合の像、g^2 = I・相似倍率 +1）は K1714 の定理が閉じる: σ-不変な m-ovoid は m ∈ {0, (q+1)/2, q+1} なので q=7 では m ∈ {0,4,8} で m=3 が不可能。K1714 が数えた 2450 個は Sp の位数 2 の元であり、g^2 = -I の元は含まない。"
- type: depends_on
  target: K1741
  note: "外部対合（g^2 = I・相似倍率 -1）の 208 変数セルと素数位数 9 類の表を与える。本項は m=3 の外部セルを再実行して 21670 ノード・0 解という同じ値を得た。K1741 の完全性の主張は「素数位数 9 類 + 外部対合 1 類」の範囲で、g^2 = -I の 2 類が抜けていた。"
- type: related
  target: K1610
  note: "自明安定化群の命題の正本。本項はその根拠を対合の意味で強める: 偶数位数の群は Cauchy で位数 2 の元を持つ。本項が (g^2=I,+1)・(g^2=-I,+1)・(g^2=I,-1) の 3 類を完全に閉じ、(g^2=-I,-1) の代表元でも 0 を確認する。"
- type: related
  target: K1749
  note: "K1749 の「位数 2 は中心対合 -I で閉じる」という計画は誤りである。−I はスカラーなので Aut(W(3,7)) = ΓSp/F_7^* の単位元であり、射影点 400 個をすべて固定する（同項の「点は 200 個の 2 元軌道になる」は F_7^4 の非零ベクトル側の記述）。閉じるべきだったのは g^2 = ±I で分類される 4 類である。"
- type: related
  target: K1735
  note: "素数位数の類表（位数 3 が 2 類、5 が 1 類、7 が 6 類）。対合の類は含まない。本項の 4 類と合わせて、自明安定化群の議論に必要な類がすべて揃う。"
- type: related
  target: K1716
  note: "W(3,3), m=2 の全数 432 を較正として同じ模型で再現した（805 ノード、432 解）。"
- type: related
  target: K1756
  note: "本項の 3 つの m=2 セル（47040, 13104, 16464）の点集合としての非重なりと、2-ovoid が 1 軌道ではないことを K1756 が扱う。"
artifacts:
- path: research/experiments/w37-involution-classes-20261207/census.py
  role: solver
  note: "4 類の代表元を選び、quotient.model_for で軌道商を作って C 列挙器に渡す。g^2 = -I の 2 類は位数 4 なので fixed_line_forcing を使わない（force=False）。外部対合は K1741 と同じ force=True。"
- path: research/experiments/w37-involution-classes-20261207/class4.py
  role: source
  note: "第 4 の類（g^2 = -I かつ相似倍率 -1）を構成する。B4(x,y) = x0y3 - x3y0 + 6(x1y2 - x2y1) が B4(gx,gy) = -B4(x,y) を満たすことを全 2800 ベクトル対で確認し、B4 の symplectic 基底から B_repo(Sx,Sy) = B4(x,y) なる isometry S を作り、U = S g S^{-1} を返す。U^2 = -I・位数 4・相似倍率 6 を assert する。"
- path: research/experiments/w37-involution-classes-20261207/verify.py
  role: verifier
  note: "外部依存なしの 67 検査。群の元（g^2、位数、相似因子、固定点数、軌道型）を再計算し、dumped system と model の全方程式を比較し、保存された全解（47040 + 13104 + 16464）を bitmask で全 400 直線について検査し、g-軌道の和であること・3 族の非重なり・下界 76608 を検査する。2 回走らせて byte 一致。"
- path: research/experiments/w37-involution-classes-20261207/output/census_involutions.json
  role: data
  note: "7 セル（較正 W(3,3) m=2、4 類 × m=3/m=2 のうち 3 類）の nvars・軌道型・重み分布・rhs 分布・solutions・nodes・capped/limited/timeout。"
- path: research/experiments/w37-involution-classes-20261207/output/runs/class4-m3.log
  role: log
  note: "第 4 の類 m=3: status exhausted, solutions 0, nodes 1, capped 0。ルートで不可能が確定している。"
- path: research/experiments/w37-involution-classes-20261207/output/verify_run1.txt
  role: log
  note: "67 検査の生ログ（sha256 e1a8a7e1c0d501d559936d28bdc8fb8e033539ec0921fba868a473080e05ee8e）。"
---

## 主張

`G = Aut(W(3,7)) = ΓSp(4,7)/F_7^*`（位数 `276595200 = 2^9 · 3^2 · 5^2 · 7^4`。`q=7` は素数なので体自己同型は無く、相似倍率 `-1` の外部対合も `G` に入る）の位数 2 の元を類別する。

**(1) 不変量と 4 類.** `u ∈ ΓSp` が射影的に位数 2 であるとは `u^2 = λI`（`λ ∈ F_7^*`）であること。`u` をスカラー `μ` 倍すると `u^2` は `μ^2` 倍されるので、`u^2` の**平方類**は射影類の不変量である。`-1` は `F_7` の非平方なので `u^2` の平方類は「平方」と「非平方」の 2 値、相似倍率 `c` は `c^2 = λ^2` から `c = ±λ` で、`c/λ` がもう 1 つの不変量。よって不変量は 2 × 2 で 4 通り。

| 類 | `g^2` | 相似倍率 | `g` の由来 | 状態 |
|---|---|---|---|---|
| (A) 内部 | `+I` | `+1` | `Sp` の対合の像 | K1714 の定理で閉 |
| (B) 擬対合 | `-I` | `+1` | `Sp` の位数 4 元（`x^2+1` 既約） | 本項で閉 |
| (C) 外部 | `+I` | `-1` | 相似倍率 `-1` の对合 | K1741（本項で再現） |
| (D) 第 4 | `-I` | `-1` | `F_49` 構造で form が self-adjoint | 本項で構成・代表元 1 個 |

(D) の存在は自明ではない。`u^2 = -I` かつ `B(ux,uy) = -B(x,y)` は、`u` を `i` 倍と見たとき `B` が **self-adjoint**（`B(ux,y) = B(x,uy)`）であることを意味する。(B) は antiself-adjoint の場合である。`B4(x,y) = x0y3 - x3y0 + 6(x1y2 - x2y1)` は `B4(gx,gy) = -B4(x,y)` を満たす（48 個の非退化解のうちの 1 つ）ので、(D) は空でない。

**(2) 実行した検査**（すべて `capped = limited = timeout = 0` の完走）。

| セル | 類 | `m` | 変数 | 方程式 | 解 | ノード |
|---|---|---|---|---|---|---|
| `W33-identity-m2` | 較正 `W(3,3)` | 2 | 40 | 41 | **432** | 805 |
| `pseudo-m3` | (B) | 3 | 200 | 205 | **0** | 1 |
| `pseudo-m2` | (B) | 2 | 200 | 205 | **47040** | 7035052 |
| `outer-m3` | (C) | 3 | 208 | 206 | **0** | 21670 |
| `outer-m2` | (C) | 2 | 208 | 206 | **13104** | 3522789 |
| `class4-m3` | (D) | 3 | 200 | 226 | **0** | 1 |
| `class4-m2` | (D) | 2 | 200 | 226 | **16464** | 983655 |

`outer-m3` の 21670 ノードは K1741 の値と一致する（模型の再現）。

**(3) 系.** 3-ovoid の安定化群は (A)(B)(C) の対合を含まない。偶数位数の群は Cauchy の定理で位数 2 の元を持つので、(A)(B)(C) の完全性から安定化群は「偶数位数で、その位数 2 の元がすべて (D) に属する」場合を除いて奇数位数になる。(D) の代表元も 3-ovoid を固定しないので、少なくともその類については除外が加わる。

## 論法

1. **(B) が 1 類であること.** `g^2 = -I` なら `g` は `x^2+1` を満たし、`F_7` 上 `x^2+1` は既約（`7 ≡ 3 mod 4`）なので最小多項式は `x^2+1`、固有値は `i,i,-i,-i`、有理標準形は一意。よって `GL(4,7)` で 1 類、中心化群（`GU(2,7)` 型）が推移的なので `Sp` 内でも 1 類。
2. **(C) が 1 類であること.** `g^2 = I`・相似倍率 `-1` とすると `x ∈ V_+` に対し `B(x,x) = B(gx,gx) = -B(x,x)` なので `B|V_+ = 0`、`V_+` は 2 次元全等方で `V_-` と非退化に対になる。この形は 1 つしかない。
3. **(D) の構成.** 上の `B4` を全 2800 ベクトル対で検査し、`B4` の symplectic 基底 `(a1,b1,a2,b2)` から `P = [a1 a2 b1 b2]`、`S = P^{-1}` を作ると `B_repo(Sx,Sy) = B4(x,y)`（全対で assert）。`U = S g S^{-1}` は `U^2 = -I`・位数 4・相似倍率 `6 = -1` を満たす。
4. **模型.** `quotient.model_for(name, rep, q=7, m, force=..., side="points")`。変数は点軌道、方程式は直線軌道の代表元 `L` に対する `Σ_{P∈L} y(P) = m`（重みは `L` が各軌道から取る点数）。`g`-不変解は軌道の和なので全単射。`g^2 = -I` の 2 類は位数 4 で `fixed_line_forcing` の前提（素数位数）を満たさないため `force=False`。
5. **軌道型.** (B) と (D) は固定点 0（固有値 `±i` が `F_7` に無い）で点軌道は 200 個すべてサイズ 2。(C) は固定点 16（2 本の点ごと固定される直線）、点軌道 192 個がサイズ 2・16 個が固定。
6. **`m=3` の 0 が探索の失敗でないこと.** 同じセルが `m=2` で 47040（(B)）・13104（(C)）・16464（(D)）の解を持つ。係数行列は `m` に依存せず右辺だけが変わる。

## 検算

`verify.py` が 67 検査を実行し、`67 checks, 0 failures`。2 回走らせて byte 一致。

- 群の元: `g^2`・位数・相似因子（全 400 × 400 対）・固定点数・軌道型を再計算。`(D)` の相似因子は `6` で一意。
- 系の再構成: `output/systems/*.txt` を読み直し、`quotient.model_for` の全方程式・全 forced と一致することを比較。
- 解の再検査: 47040 + 13104 + 16464 の全解を展開し、`W(3,7)` の全 400 直線でちょうど 2 点・100 点・`g`-軌道の和であることを bitmask で確認。
- 較正: `W(3,3), m=2` で 432 解（K1716 の全数と一致）。
- sha256: `output/verify_run1.txt` は `e1a8a7e1c0d501d559936d28bdc8fb8e033539ec0921fba868a473080e05ee8e`、`census_involutions.json` は `d94491debf5fabd5cd3df07f7583312083531e2e9e0d95effc137c64446e76a6`、`runs/class4-m3.log` は `d7dc3027099ff4a48f5a9b455454c59fa4133fbd296f495111918ac017192043`。

## 範囲と限界

- **(D) が単一の `G`-共役類であることは示していない。** 示したのは (D) が空でないことと、構成した代表元 1 個が `m=3` で 0 解・`m=2` で 16464 解ということである。(D) が複数の類に分かれる場合、残りの類は未検査である。したがって「どの対合も 3-ovoid を固定しない」は (A)(B)(C) については完全、(D) については 1 代表元についてのみ成り立つ。
- **K1741 の「完全な表」は対合については完全でなかった。** 位数 2 の元は 4 類あり、内部は K1714、外部は K1741 が持ち、`g^2 = -I` の 2 類がどちらにも入っていない。
- **K1749 の「位数 2 は −I で閉じる」という計画は無意味である。** `−I` はスカラーなので `G` の単位元であり、射影点をすべて固定する。
- 本項は**不変解だけ**を排除する。Q9.1 は未決で、非不変な 3-ovoid には何も言わない。
- 群の同定 `Aut(W(3,7)) = ΓSp(4,7)/F_7^*` は標準的事実を使う（本項では証明しない）。`Sp/{±I}` だけを `PGSp` と呼ぶ流儀では位数は `138297600` になり、K1741 の見出しの定数はその流儀である。外部対合を含む `Aut` の位数 `276595200` を使うと `N` の倍数の定数は 2 倍に締まる。

---

Generated by Mistral Vibe.
Co-Authored-By: Mistral Vibe <vibe@mistral.ai>
