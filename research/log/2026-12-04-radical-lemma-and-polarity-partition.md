# 2026-12-04 根基補題と極性分割

## 発端

第 9 ラウンド。「数え上げ・LP・スペクトル・SOS・対称性」は既に閉じている（K1520, K1523, K1528, K1530, K1582）。
残った入口は K1523 定理 L（平面の 2 値性）だったが、これは
`|S ∩ x^⊥| = (q+1)m − q[x ∈ S]` という**点の等式**で、「`x` を通る `q+1` 本が `x^⊥∖{x}` を分割する」
から 1 行で出る。そこで「分割」そのものを幾何の事実として取り出すと何が出るかを試した。

## 得たもの

1. **定理 A(2)（根基補題）**: `x^⊥` に含まれる isotropic line はすべて `x` を通る。
   これは「接平面の中に根基を通らない isotropic line は無い」ということで、
   `M ⊆ M^⊥` かつ `x ∈ M^⊥` から `M^⊥ = M` で 2 行。
2. **定理 B（局所クリック定理）**: `(S ∩ x^⊥) ∖ {x}` の誘導部分グラフは
   `q+1` 個の clique（サイズ `m − [x∈S]`）の disjoint union で、他の辺は無い。
   `x ∉ S` の場合（`(q+1)K_m`）が新しく、K1523 定理 H はその `x ∈ S`, `m = 3` の場合だった。
3. **系 C(4)**: 非共線 2 点の共通近傍は coclique で、サイズは非等方 line 上の `S` 点数。
   これで `μ` がグラフの量ではなく幾何量 `|S ∩ ⟨p,q⟩^⊥|` になった。
4. **定理 D の別証明**: 非等方 line `M` 上の和を取ると `|S∩M| + |S∩M^⊥| = 2m` が 3 行で出る。
   命題自体は K1579 が既に持っているので、**新規主張としては立てない**ようにした
   （第 7 ラウンドで K1520 と重複した項目を作った反省）。
5. **定理 E**: BLP 4 分割に対し `e_i = #{L : |S∩L∩P_i| = 2}`、`Σ_i e_i ≤ ⌊m/2⌋·400`。
   既知の `m = 2,4,6,8` はすべて等号達成、line のパターンは 1 種類のみ。

## 検証

`geom.py` で `W(3,q)` を一から構成（外部の line リストを使わない）。8 個の witness で
定理 B・D を全点／全非等方 line について検査して失敗 0。定理 A(2) は `q = 3,5,7` で全数検査。
系 D2 の 3 モーメントは分布からの値と独立計算値が一致。定理 E は各 part で等式成立。

stored witness の index 規約は仮定せず、2 通りの自然な列挙を試して
「本当に m-ovoid になる方」を採用した（`lex` 規約で一致）。

## 決まらなかったこと

`(7,3)` の極性分割系は整数解 **55,089 個**で feasible。K1579 の PP 系の値の独立な再現であり、
**極性分割は数え上げ系を強めない**。3 次モーメントは 2 次に代数的に吸収される（`Σ C(k,2)(k−2) = 3Σ C(k,3)`）。
したがってこの路線では Q9.1 は決まらない。Q9.1 は依然として未決。

## 反省

* 途中で「`Σ_i e_i ≤ 400` から 800 本の cross edge が出る」と書きたくなったが、
  `W + T = 400` を使うと `1200 − W ≥ 800` は `W ≤ 400` と同値で**恒真**だった。
  定理 E は不等式としては m = 3 で無内容で、意味があるのは等式 `e_i = #{L : k_i = 2}` の側だけ。
* `λ = m−2` を「新定理」と書く前に K1523 定理 H を読み直した。m = 3 の場合は既出で、
  一般 m と μ-coclique が新規部分。

## 並行 lane の結果

### 文献 lane: Q9.1 は未解決、ただし「双対問題」は解決済み

* 逐語で確認した 2 つの引用を K1515 に追記した。
  - BLP 2009 Example 5: "The union of a particular choice of orbits on points of this subgroup of
    lengths 6, 24, 24, 48, 48 is a 3-ovoid of Q(4, 7)."（和は 150 = 3(7²+1)）
  - Thas–Thas, Innov. Incidence Geom. 10 (2009) 135: "the GQ Q(4, q) is isomorphic to the dual of
    W(q), and Q(4, q) (and then also W(q)) is self-dual if and only if q is even"。
* したがって `q = 7` では `W(3,7) ≇ Q(4,7)` で、BLP の 150 点集合は `W(3,7)` の **3-cover**
  （150 本の line で各点がちょうど 3 本に載る）であって 3-ovoid ではない。`150 = 3·50` が両方に出るのが罠。
* BLP の計算探索（Example 5）は `Q(4,q)` 側。`W(3,7)` の m=3 を探索した記録は readable な範囲では無い。
  よって「`W(3,7)` に 3-ovoid が知られていない」は**文書化された失敗ではなく未報告**。
* 判定: "Q9.1 open in the literature as of 2026-12"。

###  solver lane: MILP/SAT は決定せず（`research/experiments/w37-3ovoid-milp-20261204/`）

* 独立実装の幾何（400 点・400 line・2850 個の 2 次元部分空間・共線ペア 11,200）が一致。
* **2-ovoid の MILP 制御が `Optimal`（11.8 s、277 node）で、参照ファイルに無い新しい 2-ovoid を発見**。
  これは私の実装で独立に 2-ovoid であることを確認した（2 実装の相互検証）。
* 本番（400 バイナリ、x_p0 = 1、420 s）は `Time limit reached`、25,213 node、incumbent なし → **UNKNOWN**。
* SAT は k=2 制御を通せず（budget kill）、証拠力ゼロ。
* 訂正: 私が lane に渡した「`x ≡ 3/8` が唯一の実解」は誤り。rank 225 / nullity 175 で、LP 多面体は
  175 次元アフィン空間、1 座標が [0,1] 全体を動く。無力な理由は「一意」ではなく**極端な退化**で、
  K1520 Theorem A と一致する。

### corpus lane: 重複 id 3 件を解消し、K1528 がパーサに落ちていた原因を特定

* `K1528-relaxation-closure` → K1644、`K1617-f25-f26-f27-death-structure` → K1645、
  `K1638-289-window-second-period-verified` → K1646（fan-in と ancestry で所有者を決定）。
* その過程で **K1528-e2-family の frontmatter が YAML として壊れていた**（relation の flow mapping が
  `}` で閉じていない）ことが判明。`load_items` がこの項目を丸ごと落とすため、check.py は
  K1528 の重複 id を一度も報告せず、K1525/K1527/K1529 の target も解決していなかった。
* 修復後に語彙違反（`kind: theorem`、topic `group-theory`、relation `extended_by`、
  artifact role `independent-verifier`/`output`）が現れたので、すべて VOCABULARY に合わせた。
  これで K1528 は check.py エラー 0。総エラー 1468 → 1467（うち unknown target 3 件が消え、
  新たに見えた K1528 の artifact role 2 件は修復済み）。

## 次にやること

* `W(3,7)` の 3-ovoid は依然未決。数え上げ・スペクトル・SOS・対称性・極性分割はすべて盲目。
* 残っている非加法的な入口は K1520 の ghost 列と K1523 の K₄ 窓だけ。3 次モーメントが 2 次に吸収される
  以上、次は 4 点配置（Pasch / quadrangle）を幾何的に数える必要がある。
* MILP 路線を続けるなら、2-ovoid 制御が 277 node で解けるのに対し本番が 25,213 node で incumbent 無し
  という非対称性が手がかり。分割の 4 パーツごとの `t_i ≤ 99` を明示制約として入れる改良が未試行。
