---
id: K2096
title: "M(W(3,3)) の空でないリンク 37,084 個すべてが PL 球面であり、M(W(3,3)) は combinatorial（したがって PL）6 多様体である。判定は『facet を 1 枚落として 1 点まで elementary collapse する』証明書で、Perelman・Freedman・Poincaré を一切使わない"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- "M(W(3,3)) is a PL 6-manifold"
- "the cap complex of W(3,3) is a combinatorial 6-manifold"
- "every link of M(W(3,3)) is a PL sphere, not only a homotopy sphere"
- "M(W(3,3)) は PL 6 多様体"
- "最大 cap 複体の三角分割は combinatorial"
- "the triangulation of M(W(3,3)) is combinatorial"
relations:
- type: depends_on
  target: K2033
  note: "M(W(3,3)) の定義（2880 個の 7-cap が生成する部分複体）と f-vector。本項はこの 2880 facet から 37,084 個のリンクを作り、1 個ずつ判定する"
- type: depends_on
  target: K2090
  note: "リンクの整数 homology・χ と、M が閉位相 6 多様体であること。本項はその『homotopy 球面』を『PL 球面』に上げる。χ の一致は本項の独立な gate に使う"
- type: related
  target: K2095
  note: "M ≃ CP³。本項はその土台（三角分割が PL であること）を供給する。PL 同相は主張しない"
- type: related
  target: K2011
  note: "リンクの列挙に使う board loader（`board_complexes`）。本項の計算は圧縮も SNF も使わない"
artifacts:
- path: research/experiments/w33-pl-manifold-20261211/pl.py
  role: solver
  note: "face algebra、coface index によるリンク抽出、elementary collapse の engine（free face の worklist、決定的な順序）、purity・連結性・Euler の検査"
- path: research/experiments/w33-pl-manifold-20261211/run.py
  role: solver
  note: "dim 5 から dim 0 へ 1 パスで 37,084 リンクを判定する driver。多重度が K2090 と一致しない・リンクが球面でない・χ が球面の値でない、のいずれでも gate が raise する"
- path: research/experiments/w33-pl-manifold-20261211/output/pl.json
  role: data
  note: "9 型の表（dim・頂点数・f-vector・多重度・χ・facet 候補数の分布・steps・per-type digest）、collapse steps 合計 693,320、最大 facet 候補 13。sha256 6e5d37e3624143a01fc88ee87d104a63a6490e0e78156c6757dbbe06d63d0dcd（この**ファイル自体**の sha256。2 回の実行で byte 一致することを確認済み。以前ここに載っていた baf72ee5... は artifact 内に埋めた compact 直列化の digest で、ファイルの hash ではなかった — round 80 の監査で発見し訂正）"
- path: research/experiments/w33-pl-manifold-20261211/test_pl.py
  role: verifier
  note: "18 tests。engine を単体（collapse する）・∂Δ³・∂Δ⁴・3×3 grid torus（collapse しない）・本物の 4-ball で較正し、torus が球面証明書に落ちることを負の制御にし、頂点リンク 1 個を走り直し、artifact hash を pin する。round 80 で 3×3 grid torus の錐（engine の偽陰性と、頂点リンク節の負の制御）を追加"
- path: research/experiments/w33-pl-manifold-20261211/audit/audit_engine.py
  role: verifier
  note: "round 80 の独立監査が書いた別実装の collapse engine。教科書の定義（free face = ただ 1 個の codim-1 余面を持つ）から書き直し、3,000 個のランダム複体と 14 個の手計算例で判定・手数ともに一致（不一致 0）。本項の engine の正しさはこの照合に依存している"
- path: research/experiments/w33-pl-manifold-20261211/audit/audit_links.py
  role: verifier
  note: "同じ監査による独立のリンク抽出・面集合再構成。2,880 facet から 39,964 面を独立に作り、repo の coface index の key 集合と完全一致（True）することを確認。37,084 という数の独立性はここに依る"
---

# 命題

`M(W(3,3))` の空でないリンク 37,084 個はすべてその次元の **PL 球面**であり、
したがって `M(W(3,3))` は **combinatorial 6 多様体**、すなわち **PL 6 多様体**である。

K2090 は同じリンクたちを整数 homology で球面と判定し、分類定理を次元ごとに
つないで `M` が閉**位相** 6 多様体だと述べた。その時点で三角分割が PL かは
分かっておらず、K2095 も「4 次元リンク 540 個が PL 標準かは 4 次元 PL Poincaré
問題そのもの」と留保した。本項はその留保を外す。使うのは collapse だけで、
Perelman も Freedman も次元 5 の Poincaré も使わない。

# 証明

補題は 3 つで、どれも古典的である。

1. **Whitehead**: 境界をもつコンパクト PL 多様体が 1 点に collapse するなら、
   それは PL ball である。
2. `K` を PL `d` 多様体、`σ` を facet とする。`K` から `σ` の内部を除いたものが
   1 点に collapse するなら、`K` は PL `d` ball に 1 枚の `d`-単体をその境界で
   貼ったもの、すなわち PL `d` 球面である。
3. 有限単体的複体のすべてのリンクが（次元の合った）PL 球面なら、頂点の星は
   PL ball で、PL chart を与える。よって `K` は PL 多様体である。

計算は (2) の仮定をリンクごとに確かめる。次元の小さい方から:

| `dim lk` | 判定 | 個数 |
|--:|:--|--:|
| 0 | ちょうど 2 点 | 10,080 |
| 1 | 連結かつ 2-正則、つまり 1 本の cycle | 13,824 |
| 2 | combinatorial 2 多様体（頂点リンクが cycle）＋ facet 1 枚を除いて collapse | 9,360 |
| 3 | combinatorial 3 多様体（頂点リンクが 2 球面）＋ 同 | 3,240 |
| 4 | combinatorial 4 多様体（頂点リンクが PL 3 球面）＋ 同 | 540 |
| 5 | combinatorial 5 多様体（頂点リンクが PL 4 球面）＋ 同 | 40 |

「頂点リンクが 1 次元下の PL 球面」は同じパスが次元の降順に埋めるので、
これは帰納であって循環ではない。(3) により `M` は PL 6 多様体になる。

# 型ごとのデータ

`dim/頂点数` は K2090 のラベルと同じで、多重度も K2090 と一致する。`first` は
「facet を 1 枚落とす」候補を辞書順に試して何回目で collapse に成功したか。

| 型 | 多重度 | `f` | χ | 1 回目で成功 |
|:--|--:|:--|--:|--:|
| `0/2` | 10,080 | `(2)` | 2 | 直接 |
| `1/4` | 8,640 | `(4,4)` | 0 | 直接 |
| `1/5` | 5,184 | `(5,5)` | 0 | 直接 |
| `2/6` | 2,880 | `(6,12,8)` | 2 | 2,880/2,880 |
| `2/8` | 6,480 | `(8,18,12)` | 2 | 6,480/6,480 |
| `3/8` | 360 | `(8,24,32,16)` | 0 | 360/360 |
| `3/12` | 2,880 | `(12,45,66,33)` | 0 | 2,871/2,880 |
| `4/18` | 540 | `(18,104,256,280,112)` | 2 | 512/540 |
| `5/27` | 40 | `(27,243,936,1728,1512,504)` | 0 | 11/40 |

collapse の総数は 693,320 回、facet 候補は最大 13 回。ただし **693,320 は f-vector から
決まる数**である：成功する collapse は 1 点で終わるので、リンク 1 個あたりの手数は
`(|L| − 2)/2` に固定され、上の表の値を多重度で足すと 693,320 になる。したがってこの
総数は独立な測定ではなく、内容は各リンクの真偽値の側にある。

**5 次元の頂点リンクだけは 1 回目の候補が 40 個中 11 個でしか当たらない**ので、探索は
飾りではない。ただしこの種の「何回目で当たったか」は**探索順序に依存する量**である：
決定論的な LIFO 順での値であって幾何の不変量ではない（round 80 の独立 engine 監査では、
別順序だと edge link の 1 個で `tried=1` になり、repo の `tried=2` と食い違った）。

# Gates

1. 多重度が K2090 の 9 型と一致する（総和 37,084 = 39,964 − 2,880）。
2. 各リンクの `χ` が球面の値 `1 + (−1)^dim` に一致する。K2090 の整数 homology から
   独立に導かれる値で、collapse とは別経路の検査になる。
3. 各リンクが連結で、`dim ≥ 2` では頂点リンクが 1 次元下の球面である。**purity は
   ここでは独立な gate にならない**：リンクの生成元はどれも「7-cap から `σ` を
   除いたもの」なので、facet のサイズは構成から一定になる（round 80 の監査で
   「失敗しえない gate を検証済みとして数えている」と指摘され、記載を訂正した）。
   実際に効いているのは頂点リンクの帰納と連結性の側である。
4. どの型でも 1 個でも未判定なら driver は raise する（`assert` は `python -O` で
   消えるので gate に使わない）。ただし 1 段上流の `morse.py` の
   `assert info["exhausted"]`（最大 cap 列挙の完走）は `-O` で消えるので、
   driver 側で最大 cap 数を数え直して raise する gate を round 80 で追加した。

# 何を主張しないか

- **collapse の失敗を「球面でない」の証明として使わない。** free face の貪欲探索は
  完全ではない：round 80 の監査で、3×3 grid torus の錐（数学的には collapsible）に
  対して engine が collapse を見つけられない例が出た。したがって「collapse する」は
  証明（collapse 列そのものが certificate）だが、「collapse しない」は何も証明しない。
  本項の 37,084 個の合格はこの非対称性の影響を受けない。
- **`CP³` との PL 同相は主張しない。** K2095 が与えるのは homotopy 同値で、
  PL 同相に上げるのは surgery の structure set の問題である。本項が言うのは
  「その問いを PL の圏で正しく立てられる」ところまで。
- **smooth 構造は主張しない。**
- **三角分割の最小性は主張しない。** 40 頂点・2,880 facet は cap 複体がそうである
  というだけで、下界ではない。

# 射程: `Δ(W(3,3))` は多様体ではない

同じ盤の `Δ`（すべての cap が生成する複体）は本項の対象外だが、多様体ではない。
f-vector は `(40,540,3240,9450,13824,10080,2880)` で `M` と 3 次元だけ 90 個違い、
その 90 個は**どの facet にも含まれない極大面**である（極大面は 3 次元が 90 個、
6 次元が 2,880 個）。よって `Δ` は pure でなく、多様体ではありえない。K2094 の
`Δ` の `H₃ = Z^89` はこの 90 個の dangling な四面体と整合する。**本項の結論は
`M` に固有**で、「W(3,3) の cap 複体は PL 多様体」と言ってはいけない。

# 証明書の向きに注意

補題 1 は一方向である。1 点に collapse する PL 多様体は ball だが、ball が必ず
collapse するわけではない（Bing の house は collapse しない 3-ball）。したがって
**失敗しても「球面でない」は言えない**。今回は 37,084 個すべてが成功したので
結論に影響しないが、この非対称性は明記しておく。
