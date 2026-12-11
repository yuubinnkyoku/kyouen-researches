---
id: K2131
title: "錐の上の計算 — 32 行のうち 24 行で H_*(C_H) = H_*(L) ⊕ H_*(D) が成り立ち（H_*(D) ≠ 0 を実際に使うのは 6 行）、mod 2 層は 32/32 行で一致し、台の複体が非輪状な次数にある 39 の torsion 次数は 28+12+1+0 で尽くされる"
kind: computation
status: computed
topics: [geometry, verification]
aliases:
- "H_*(C_H) = H_*(L) (+) H_*(D) on 24 of 32 rows, but the comparison is worth less than 24: ten of those rows are round 89's dead-free identity, and of the remaining 14 only six have a nonzero H_*(D), so six rows actually exercise the (+) H_*(D) clause"
- "the split prediction uses round 88's H_*(L) and F_2 ranks of the dead complex only, with no Smith normal form anywhere, and matches round 89's exact integral vectors on all 24 split rows in every degree"
- "the mod-2 cone formula reproduces round 88's independently computed dim H_k(C_H;F_2) on 32 of 32 rows, including the two rows round 89 skipped"
- "of the 58 torsion degrees of H_*(C_H) on the 30 known rows, 39 lie in a degree where the untwisted complex is acyclic; 28 of those have torsion in H_k(L) in the same degree, 12 have H_k(D) nonzero, 1 has both, and 0 have neither"
- "132 dimensions of dead homology on 664 dead chains across the grid; the dead complex is acyclic on both doily maximum-cap rows and has an identically zero differential on all four W(3,3) rows with dead orbits"
- "the dead homology dimensions were already round 88's betti_f2_dead and agree with this round on 32 of 32 rows, so the new content is the differential ranks, the bridge, and the decomposition"
- "170 checks of the necessary embedding conditions H_k(D) = 0 => Tor H_k(C_H) embeds in Tor H_k(L), with no failure; the count overstates the check, since 132 of the degrees have trivial torsion, 108 are on dead-free rows where the two lists coincide, and only 38 have torsion at all"
- "the conservative mod-2 bridge test and the empirical failure of the split coincide on all 32 rows: 24 say split and split, 8 say not proven and fail"
- "H_*(C_H) can only gain Z/2 from the dead complex, never Z/4, so every 2-exponent above 2 is inherited from the live complex"
- 錐の上の計算
- 24 行で分裂
- 39 の帰属が尽くされる
- 死んだ複体のホモロジー
- 非自明な比較は 14 行
relations:
- type: depends_on
  target: K2130
  note: "分裂の主張も mod 2 の公式も錐の完全列から出る。本項はその数値的な確認"
- type: extends
  target: K2123
  note: "round 89 の 30 行の整表を、Smith 標準形を一切使わない経路で 14 行について再現し、mod 2 の Betti 数を 32 行で再現する。数値は変えない"
- type: extends
  target: K2126
  note: "K2126 は『torsion はすべて群環から来る』を証明した。本項はその torsion を二つの複体に振り分け、39 の未解決次数を残り 0 で閉じる"
- type: related
  target: K2127
  note: "撤回された bidegree 帰属の代わりに、実際に計算できる二つの複体への帰属を与える"
artifacts:
- path: research/experiments/w3q-cylinder-les-20261211/output/cone.json
  role: data
  note: "32 行。live/dead の鎖数、H_*(D)、死んだ微分の階数、橋の次数ごとの像の階数と消滅判定、mod 2 層の予測と保存値、分裂予測、round 89 の経路、39 の帰属、170 の埋め込み検査。digest 8e717cb7… は 2 回の独立実行で一致"
- path: research/experiments/w3q-cylinder-les-20261211/run.py
  role: solver
  note: "31 の集計キー。rows 32、rows_split 24、rows_nonsplit 8、split_rows_exercising_a_nonzero_dead_homology 6、split_rows_on_the_identity_route 10、f2_rows_matching 32、dead_homology_agrees_with_round88 32、embedding_checks 170 と失敗 0、dead_chains_total 664、dead_homology_total 132、torsion_degrees_total 58、torsion_degrees_with_base_acyclic 39、calibration_rows_matching_round89 8"
- path: research/experiments/w3q-cylinder-les-20261211/verify.py
  role: verifier
  note: "31 キーすべてを行データから再計算する。予測・埋め込み・較正は保存された真偽値や保存された予測リストを読まず、`live_f2`・`dead_homology`・橋の階数から組み直す。doily と GQ(2,4) の 16 行をセル模型から再構築し、四つのブロック関係・H_*(D)・死んだ微分の階数・H_*(L;F_2)・橋・分裂判定を突き合わせ、digest を再計算する"
- path: research/experiments/w3q-cylinder-les-20261211/test_cone.py
  role: verifier
  note: "17 テスト。合成した錐を round 89 の厳密エンジンで計算した H_* と比較する 6 例、r_k ≠ 0 の mod 2 例、埋め込み判定を両方向に試す例を含む"
---

# 何を計算したか

（`status: computation` の許容 status に `verified` は無いので `computed` としてある。
成果物は `verify.py` が 31 キーすべてを再計算し、17 テストが通り、digest が独立 2 回で
一致する。以下で「一致」と書くときはこの検証を含む。）

台は 4 盤 8 複体、行は 32（各面について全体群と `p ∈ {2,3,5,7}` の Sylow 部分群、
位数を割るものだけ）。予測は round 88 の `H_*(L)`、round 89 の `H_*(C_H)`、
round 84 の台の Betti 数、そして本項で新しく計算した `H_*(D)` と橋の階数から作る。
Smith 標準形は一度も使わない。

# 分裂（整層）

`b_* = 0` の 24 行で `H_*(L) ⊕ H_*(D)` を予測し、round 89 の厳密な整ベクトルと
**全次数・全加群で一致**、不一致 0。

この 24 を分けて数えることが要る。round 89 は 16 の自由行のうち 10 行で Smith 標準形を
走らせず `C_H = L` の恒等式で答えを置いている。その 10 行では `H_*(L)` と比べることは
自分自身と比べることなので、証拠ではない。

| | 行数 |
|:--|--:|
| 分裂した行 | 24 |
| 一致した行 | 24 |
| 不一致の行 | 0 |
| うち round 89 が実際に計算した行 | 14 |
| うち round 89 が恒等式で置いた行 | 10 |
| うち死んだ軌道をもつ行 | 8 |
| うち `H_*(D) ≠ 0` の行 | **6** |

比べ物の価値はこの内訳で決まる。10 行は round 89 自身が `H_*(C_H) := H_*(L)` と
置いた行なので自分自身との比較であり、さらに 8 行は死んだ軌道をもたないか `D` が
可縮なので予測が `H_*(L)` に退化し、`⊕ H_*(D)` の項が何もしていない。`H_*(D) ≠ 0` を
実際に使うのは 6 行（`doily/Delta/G`、`doily/Delta/Sylow2`、`GQ(2,4)/Delta/G`、
`GQ(2,4)/M/G`、`H(3,4)/Delta/G`、`H(3,4)/M/G`）で、その 6 行がすべて一致する。
当初「14 行が証拠、すべて死んだ軌道をもつ」と書いたが、14 のうち 6 行は死んだ軌道を
もたず誤りだった（監査で指摘）。成果物は内訳を 7 つのキーに分けて持っている。

死んだ軌道をもつ 16 行のうち 8 行が分裂し 8 行が分裂しない。分裂する 8 行は
doily の 4 行と `GQ(2,4)`・`H(3,4)` の全体群の 4 行で、そこでの `H_*(D)` は小さい
（多くても 2 類）。

# mod 2 層（全行）

`dim H_k(C_H;F_2) = (d_k − r_(k+1)) + (dim H_k(L;F_2) − r_k)` は round 88 が独立に
計算した mod 2 Betti 数を **32 / 32 行**で再現する。round 89 が飛ばした 2 行を含む。
本項で唯一、自由性の但し書きも欠測行も無い主張であり、2 行について何かを言う唯一の
部分でもある。

# 39 の帰属

| | 次数 |
|:--|--:|
| `H_*(C_H)` の torsion 次数（既知 30 行） | 58 |
| 台の複体が非輪状な次数 | 39 |
| … 同じ次数で `H_k(L)` が torsion をもつ | 28 |
| … 同じ次数で `H_k(D) ≠ 0` | 12 |
| … 両方 | 1 |
| … **どちらでもない** | **0** |

残り 0。39 のすべてが錐の二つの複体のどちらかで説明される。どちらも `C` ではない。
だから「台が非輪状な次数に torsion が出る」という問いは前提が誤っていた：`C` の
次数ごとの台は錐にどこにも入らない。

同じ表からもう一つ出る。`rank H_k(C_H) = rank H_k(L)` が既知 30 行で成り立つので、
捻れの自由部分は `L` のもので、`H_*(D)` は `Z/2` しか寄与できない。よってグリッドの
2 より上の指数はすべて `L` のものであり、捻れは指数 1 の 2-torsion しか作らない。

# 分裂しない 8 行

`GQ(2,4)/{Delta,M}/Sylow2`、死んだ軌道をもつ `W(3,3)` の 4 行、
`H(3,4)/{Delta,M}/Sylow2`。橋がホモロジーで非零で、錐は分裂せず、分裂予測は外れる
（torsion の水準で 6 行、ベクトル全体で 8 行）。

この 8 行は保守的な mod 2 判定が「証明できない」と言う 8 行とちょうど同じである。
つまりこのグリッドで保守的な判定は**空振りが無い**：24 行で分裂と言って 24 行が分裂し、
8 行で証明できないと言って 8 行が外れた。

8 行について 2-primary 群は決めていない。拡大
`0 → coker(b_(k+1)) → H_k(C_H) → ker(b_k) → 0` の両端は計算したが、拡大類は計算して
いない。整係数の `b_k` も計算していない（mod 2 の影だけ）。この 8 行のうち 6 行は
round 89 の厳密解があるので、差は測れる：自由階数と奇数部分は既知 30 行で一致し、
`H_k(D) = 0 ⇒ Tor H_k(C_H) ↪ Tor H_k(L)` の必要条件 170 件が失敗 0 で通る。ただし
この 170 は検査の強さを過大に見せる：132 件は torsion が空で短絡し、108 件は死んだ
軌道をもたない行（`H_*(C_H)` と `H_*(L)` が同じリスト）で、torsion をもつのは 38 件
だけである。判定は片側（埋め込みは決して落ちない）なので、失敗は決定的だが通過は弱い。

# 途中で踏んだ罠（固定してある）

1. **有限加群は階数を動かさない。** 予測の最初の形は `r_k` を `H_k(L)` の自由階数から
   引いていて、`GQ(2,4)/Delta/Sylow2` の 3 次で `rank = −1` を出した。`−1` が捕まえた。
   `test_rank_is_unchanged_by_the_cone` がその例を 4 生成元に縮めて固定している。
2. **`Z^2 (+) Z/2` の `(0,0,1)` は 0 ではない。** 境界が `(0,0,1)` の鎖は輪ではない。
   `d_1` の真の核は**法の逆像**であって、成分ごとの核より大きい。逆向きの同じ誤りは
   round 89 にも記録がある。

# 何を主張していないか

- 分裂しない 8 行と round 89 が飛ばした 2 行の 2-primary 群は決めていない。自由階数・
  奇数部分・mod 2 Betti 数までが確定している。
- 埋め込みの判定は必要条件（2-primary の位数が割る・最大 2-power が増えない・単因子の
  個数が増えない）である。奇数部分は比較していない。失敗すれば決定的だが、通ったことは
  弱く、しかも `H_k(D) ≠ 0` の次数は仮説で除外しているので「失敗 0」の一部は仮説の
  帰結である。
- `H_*(D)` の 132 次元に幾何的な解釈は与えない。
- 盤 `W(3,4)`、`H(3,9)`、`q ≥ 8` は触っていない。
