---
id: K2536
title: "27 直線の置換が誘導する Neron–Severi 格子の跡は {−2,−1,0,1,2,3,4,5,7} の 9 値だけ（51840 元の全列挙）で、27 点置換指標は 1+6+20・NS 指標は 1+6 に分解する（文字表を使わず内積だけで）。t = −2 は位数 3 と同値なので跡の列は周期 3、t = 7 は単位元すなわち 27 直線が全て有理であることと同値"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- the trace of W(E6) on the Neron-Severi lattice takes exactly nine values
- 51840 elements of W(E6) enumerated in-repo give trace set {-2,-1,0,1,2,3,4,5,7}
- the 27-point permutation character of W(E6) decomposes as 1 + 6 + 20 without a character table
- trace -2 forces order 3, so the trace sequence is periodic with period 3
- 27 直線の置換から定まる NS の跡は 9 値だけ・t=−2 は位数 3
relations:
- type: supports
  target: K2531
  note: "K2531 は独立実装の報告として『W(E6) の 51840 元を列挙して t の値域が {−2..5,7}』を引用し、『本リポジトリのコードでは未再現』と限界に書いた。本項がその列挙を repo 内で再現し、値域だけでなく各値の重複度まで確定させた。K2531 の当該限界は本項で解消する"
- type: related
  target: K1965
  note: "K1965 は『PΓU(4,2) と PSp(4,3) の文字表を offline で持たないため分解は主張しない』と書いた。本項は文字表を使わず、内積 ⟨χ27,χ27⟩=3・⟨χNS,χNS⟩=2・⟨χ27,χNS⟩=2 と次元 27=1+6+20・7=1+6 だけで分解を確定させるので、GQ(2,4)（27 直線）の盤について K1965 の留保を外せる"
- type: supports
  target: K2537
  note: "K2537 の点数和の 9 値定理は、本項の値域 {−2..5,7} を有限部分として使う"
- type: related
  target: K1879
  note: "K1879 は 51840 元すべてが point graph の incidence を保つことを全数検査しており、群の列挙自体は repo 内に前例がある。本項が足したのは反射表現（NS 格子）上の跡の計算と、その 25 類への整理"
artifacts:
- path: research/experiments/w3q-e6-trace-set-20261217/e6.py
  role: verifier
  note: "格子 NS = Z^7（形式 diag(1,−1^6)）・27 直線類・72 根の全数探索・反射の置換作用・51840 元の列挙・(C^T C)^{-1}C^T P C による跡の厳密計算（整数スケーリングで割り切れなければ例外）"
- path: research/experiments/w3q-e6-trace-set-20261217/run.py
  role: verifier
  note: "41 ゲート。srg(27,10,1,5)・Σ類 = 9h・72 根の形状別個数・72 反射すべてが直線と根を保つこと・群の位数 51840・近接生成系が 1440 で終わること・跡の値域と重複度・6 が現れないこと・指標の内積と分解・25 類と characters.json の類サイズ一致・周期型が t を決めないこと・t=−2 が位数 3 を強制すること"
- path: research/experiments/w3q-e6-trace-set-20261217/output/model.json
  role: data
  note: "trace_set・trace_multiplicities・characters・classes（25 行）・class_info・order3・coverage。byte 同一で再生成（digest 3b6177ec、timing は別ファイル）"
- path: research/experiments/w3q-e6-trace-set-20261217/output/mutants.json
  role: data
  note: "変異テストの結果。無変異の対照を先に通し、対照が落ちたら全結果を無効として中断する（temp ディレクトリに写すと sibling の import が壊れ、全変異が『テストを 1 つも走らせずに』落ちるため）"
- path: research/experiments/cap-complex-equivariant-20261209/output/characters.json
  role: data
  note: "既存の独立成果物。GQ(2,4) の 25 類のサイズを本項の (位数, 周期型, 跡) による 25 群と突き合わせる（自分のコード同士で閉じないための外部照合）"
scope: "W(E6) の 27 直線への作用（27 点置換群）と、その NS 格子への線形延長の跡。NS = Z^7 に基底 (H, e_1..e_6) と形式 diag(1,−1,−1,−1,−1,−1,−1) を取り、超平面類 h = 3H − Σe_i（h·h = 3）、27 直線類は e_i・H−e_i−e_j・2H−Σ_{j≠i}e_j。27 類は rank 7 を張り Σ_{i=1..27}[L_i] = 9h。格子の判別式は 1（H² は unimodular）で、h^⊥ が判別式 3 の E6 格子。"
evidence: "27 類の交点数は対角 −1・非対角 {0,1}、各点次数 10、λ=1、μ=5 で srg(27,10,1,5) に厳密一致（ゲート LATTICE/meeting_graph_is_srg_27_10_1_5）。h^⊥ の根を有界全数探索すると 72 個で、形状別に e_i−e_j が 30、±(l−e_i−e_j−e_k) が 40、±(2l−Σe_i) が 2（LATTICE/72_roots_with_expected_shapes）。72 個の反射すべてが 27 直線の集合と 72 根の集合を保つ（GROUP/all_72_reflections_permute_lines_and_roots）。生成系は e_i−e_{i+1} の 5 反射に l−e−e−e 型の根 1 本を加えた 6 元で、閉包の位数は 51840（GROUP/order_is_51840）。同じ 5 反射に 2l−Σe_i の反射を加えると位数 1440 で止まる（GROUP/near_miss_2l_root_gives_only_1440）ので、生成系の選び方は結果に効く。跡は C を 27×7 の類行列として tr((C^T C)^{-1}C^T P C) を整数スケーリング（分母 54）で厳密に計算し、割り切れない場合は例外にした。全 51840 元で値域は {−2:80, −1:3465, 0:11664, 1:20820, 2:13104, 3:2430, 4:240, 5:36, 7:1}（和 51840、TRACE/set_and_multiplicities）、6 は 0 回（TRACE/six_never_occurs）、単位元で 7（TRACE/identity_is_7_and_permutation_trace_is_27）。固定直線数の分布は {0:23744, 1:16740, 2:5184, 3:4005, 5:1620, 7:270, 9:240, 15:36, 27:1}。指標の内積は ⟨χ27,χ27⟩=3、⟨χNS,χNS⟩=2、⟨χ27,χNS⟩=2、⟨χNS,1⟩=1、⟨χ27−χNS,χ27−χNS⟩=1（CHAR/*）で、次元 27=1+6+20・7=1+6 と合わせて 27 点置換指標 = 1+6+20、NS 指標 = 1+6（6 次は反射表現）。位数と周期型と跡の三つ組で 51840 元を分けると 25 群になり、そのサイズの多重集合は既存の characters.json の GQ(2,4) の 25 類サイズと完全一致（CLASSES/sizes_match_committed_characters_json）。周期型は t を決めない: 20 個の周期型のうち 4 個が 2 つ以上の t を持つ（CLASSES/cycle_type_does_not_determine_trace）。t=−2 の 80 元はすべて位数 3 で、その 2 乗の跡も −2（ORDER3/trace_minus_2_forces_order_3）。t=7 と 27 点固定はどちらも単位元のみ（COVERAGE/*）。"
---

## 何を測ったか

滑らかな三次曲面の 27 直線は階数 7 の Neron–Severi 格子 `NS` を張る。その格子の基底 `(H, e_1, ..., e_6)` と形式 `diag(1, −1, −1, −1, −1, −1, −1)`、超平面類 `h = 3H − Σe_i`（`h·h = 3`）、27 直線類

```
e_i,     H − e_i − e_j,     2H − Σ_{j≠i} e_j
```

を明示的に構成し、27 点の置換を NS 上の線形写像に延長したときの跡を全 51840 元で計算した。`NS` の判別式は 1 で（滑らかな三次曲面の `H²` は unimodular）、`h^⊥` が判別式 3 の E6 格子になる。

跡は `27×7` の類行列 `C` を使って `tr((CᵀC)⁻¹CᵀPC)` を整数スケーリングで厳密に求めた（割り切れなければ例外にする）。この定式化では跡が置換だけの関数になるので、置換作用の忠実性を仮定しなくてよい。

## 何が分かったか

1. **跡の値域は 9 値だけ。** 全 51840 元で

```
t = Tr(U|NS) ∈ {−2, −1, 0, 1, 2, 3, 4, 5, 7}
重複度  80, 3465, 11664, 20820, 13104, 2430, 240, 36, 1   （和 51840）
```

`t = 6` は 0 回。`t = −5, −6` なども出ない（`−1` は `W(E6)` に入らない）。

2. **27 点置換指標 = 1 + 6 + 20、NS 指標 = 1 + 6。** 内積だけで決まる:

```
⟨χ27,χ27⟩ = 3,  ⟨χNS,χNS⟩ = 2,  ⟨χ27,χNS⟩ = 2,  ⟨χNS,1⟩ = 1,  ⟨χ27−χNS, χ27−χNS⟩ = 1
```

次元が `27 = 1+6+20`、`7 = 1+6` なので、`χ27` は 3 個の相異なる既約、`χNS` は 1 と 6 次。**文字表を一切使っていない。**

3. **25 類。** `(位数, 27 点の周期型, 跡)` の三つ組で 51840 元を分けるとちょうど 25 群になり、そのサイズの多重集合 `{1, 36, 45, 80, 240, 270, 480, 540×3, 720, 1440×4, 1620, 2160, 3240, 4320×3, 5184×2, 5760, 6480}` は既存の `characters.json`（別の experiment が GQ(2,4) で計算した 25 類）と完全一致する。

4. **周期型は跡を決めない。** 20 個の周期型のうち 4 個（`2¹²1³`・`4⁵2³1`・`3⁹`・`6⁴3`）は 2 つ以上の `t` を持つ。したがって「有理直線の本数」だけからは点数は決まらない。

5. **`t = −2` は位数 3 と同値。** `t = −2` の 80 元はすべて位数 3 で、`t(U²) = −2`。よって `t` の列は周期 3 で `(−2, −2, 7)` を繰り返す。

6. **`t = 7` は単位元と同値。** 27 点を全て固定する元は単位元だけなので、`t = 7` ⟺ 27 直線が全て有理。

## 何が新しいか

`K2531` は「51840 元の列挙による値域 `{−2..5,7}`」を独立実装の報告として引き、**本リポジトリのコードでは未再現**と限界に明記していた。本項はそれを repo 内で再現し、値域に加えて重複度・25 類・類サイズの外部照合まで与える。さらに `K1965` が「文字表を offline で持たないので分解は主張しない」と留保した 27 直線の盤について、内積と次元だけで `1+6+20` を確定させる（留保を外せる）。

## 限界

- 値域の 9 値すべてが実際の曲面の Frobenius として実現するかは主張しない。実現は `K2537` で `−2, 4, 5, 7` の 4 値について確認している（`K2531` の 96 曲面の観測は `−1, 0, 1, 2, 3` を加える）。
- E6 格子の全等長群は `W(E6).2`（位数 103680）で、`−1` の coset は別の跡（例 `−6`、したがって `t = −5`）を与える。本項の値域は「27 直線を保つ」ものに限った値域であり、その制限が幾何から来ることは `K2537` が使う。
- 25 類の同定は `(位数, 周期型, 跡)` が類を分離するという計算事実に依存する。分離しない類の対があれば群は 25 未満になるが、実際には 25 で、外部成果物の類サイズとも一致する。

## 追記（2026-12-16 17:23Z セッション・1720z 長期レーン・第三者 xcheck・XCHECK1720Z_OK）

キット `research/experiments/w3q-e6-trace-xcheck-1720z-20261216/`（第三者・公開データのみ・
独立実装は出版キットとコード共有なし）。全層 PASS:

- **X0**: 出版 commit 69220fd8 から 12 ファイルを fetch し git blob SHA を再計算照合 —
  **12/12 完全一致**（末尾 LF 喪失なし）。依存 sibling 3 ファイル（fields/cubic/toolkit）も正本確認。
- **X1**: pipeline 全工程を再実行 — run.py ×3 が rc=0・41 gates 0 failed ×3 で
  **model.json は出版 blob と content-identical ×3**・unittest 26 tests OK・
  mutate.py は対照 PASS で 5 kill / 1 survive（生存は文書化済みの等価変異体）・
  mutants.json も content-identical・make_readme.py の再生成が README と byte 同一。
  環境適応として toolkit.points のみ出力同一のメモリ効率版に差し替え（F_64 で
  1677 万タプルを物化する元実装は ~1 GB 環境で OOM。q=4,5,16,25 で元実装と厳密一致を
  検証し kit に開示）。キットは単体では実行不能で、sibling round-130 dir と
  characters.json が前提（再現性の注記として記録）。
- **X2**: README・model.json の全数値主張 67 チェック — 跡表・指標内積・25 類の
  (fixes, t) 集計と pairs の完全一致・Σtr = Σfixes = 51840・9 値表・明示曲面・
  直線数・order3・coverage、すべて再導出で一致（66 PASS・1 erratum、下記）。
- **XR（独立実装・2 構成）**: (a) **Bourbaki E6 Cartan 行列**（det=3 確認）から
  6×6 整数行列で 51840 元を全列挙し、tr_NS = 1 + t6 の分布が本項の
  trace_multiplicities と完全一致（E6 側 {−3:80, −2:3465, −1:11664, 0:20820,
  1:13104, 2:2430, 3:240, 4:36, 6:1}・和 0）。27 直線の置換指標は
  **G/W(D5) の coset 空間（27 個）への左乗算**から独立に計算し、固定直線数の分布が
  完全一致（双対 D5 の 27* 側でも同一）。(位数, 固定直線数, tr_NS) の類集計が
  本項の 25 類表の集計と完全一致。内積 ⟨χ27,χ27⟩=3・⟨χNS,χNS⟩=2・⟨χ27,χNS⟩=2・
  ⟨χ27−χNS⟩=1・⟨χNS−1⟩=1 を自前データから再計算して一致 — 指標分解 1+6+20 / 1+6
  は文字表なしで二重に確定。t=−2 → 位数 3・t=7 → 単位元も独立に再現。
  (b) 自前有限体（出版と異なる剰余多項式）での点数計数: Fermat 45/369/4545・
  9 点曲面の正しい基底変換 9/225/4545・naive 埋め込み 273・16 項曲面 16/576・
  PG(3,4) 357 直線で Fermat 27 本・t=−2 の 2 曲面は 0 本 — すべて K2537 側の
  実測と一致。
- **MUT**: キットの mutate.py とは別 locus の外部変異 5 種（対照 PASS）:
  e6.reflect 符号反転・trace_from_count off-by-one は kill。spectrum 二重計数・
  lines3 正規化省略・pairs key シフトは survive — テストスイートが群・跡・幾何を
  独自呼び出しで再計算し残りを commit 済み model.json 経由で検査するための
  カバレッジ境界で、主張の欠陥ではない（成果物は X1/X2/XR の 3 層で固定）。

**erratum 1 件（prose）**: README「テスト 25 個」は誤りで正しくは **26**
（test_trace.py は 26 test メソッド・unittest は "Ran 26 tests" を報告。
make_readme.py 102 行目の固定文字列。本項目の artifacts ノート「25 テスト」も
同じ誤り）。数値的主張への影響はゼロ・chain-owner の修正判断待ち。

11×11 空盤は UNKNOWN（不変）・verdicts 不消費。check.py / build.py 未実施
（repo checkout なし・慣例開示）。

### 追記 2（同セッション・XR-2）: 25 類表の行単位厳密一致

XR を拡張し、Cartan 構成から (位数, 周期型, 跡) → 類サイズ の 25 行を独立に
再構成して本項の classes 表と比較したところ、**25 行すべて行単位で完全一致**
（周期型の分解を含む。双対 D5 = 27* 側の coset 作用でも同一の表）。
当初の XR は (位数, 固定直線数, 跡) の集計比較までだったものを、周期型の
全行比較に強化した（xcheck キットの scripts/xr_maru131.py・63 チェック）。
