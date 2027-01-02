---
id: K8490
title: "CAPS m4 行キット族の G-certificate E_N 走査は単一スカラー r(N) = k^(N−1)/(k−1)^N のみに依存する (Newton 係数変換の線形性による全 k ≥ 2 成立の補題; 失敗表は固定された有理閾値表 t_{i,j} = ncS_{i,j}/ncP_{i,j} との比較に帰着し、sign-quadrant 判定は ncP>0 なら r < t で失敗・ncP=0 なら N 非依存・ncP<0 なら r > t で失敗; r(N+1)/r(N) = k/(k−1) の幾何格子と閾値分布だけで階段・stall・初回 pass が決まる)"
kind: proposition
status: proved
topics: [caps, caps-m4-row, en-scan, threshold-mechanism]
aliases: [en-scan single-scalar lemma]
relations:
  - type: depends_on
    target: K8486
    note: "E_N 走査 (基底103・N=55..74) の定義と famP/famS 物体は T31-EXACT キットで確立"
  - type: depends_on
    target: K8487
    note: "E_N 走査 (基底108・N=55..78・degenerate pair N=77/76) は T32-EXACT キットで確立"
  - type: depends_on
    target: K8488
    note: "E_N 走査 (基底112・N=55..81) は T33-EXACT キットで確立"
  - type: depends_on
    target: K8489
    note: "E_N 走査 (基底117・N=55..85・degenerate pair N=84/83) は T34-EXACT キットで確立"
  - type: generalizes
    target: K8491
    note: "k=31..34 の閾値表・exit 表の完全計算は本補題の特殊ケース"
artifacts:
  - path: research/experiments/caps-m4row-t34exact-20270102/scripts/verify_t34exact.py
    role: source
    note: "E_N 走査の走査式と newton_from_values の実装本体 (g4 内 scan ループ・最新版)"
    commit: cee0a0092d85cc3422ceff8c859a791501b9a1c6
---

## 命題

caps m4 行キット族の G-certificate E_N 走査: 行 i (0 ≤ i ≤ k−1) と走査指数 N に対し

  E_i^{(N)}(a) = k^N · P_i(a) − k · (k−1)^N · S_i(a)

を固定された k+1 点の Newton 基底 (基底 a₀(k)−2) で評価して Newton 係数に変換し、「負係数が1つでもあれば行 i は指数 N で失敗 (定数係数は ≤ 0 でもう1カウント)」と判定する。このとき:

**走査の失敗表 (どの行がどの N で何個の係数で失敗するか、および全行 all-nonneg の成立) は N を単一スカラー r(N) = k^(N−1)/(k−1)^N のみを通して依存する。**

より精密には、P_i, S_i の同基底での Newton 係数ベクトルを ncP_i, ncS_i とすると、Newton 係数変換 (newton_from_values) の線形性より

  nc(E_i^{(N)}) = k^N · ncP_i − k · (k−1)^N · ncS_i = k · (k−1)^N · ( r(N) · ncP_i − ncS_i )

であり、正のスカラー倍 k·(k−1)^N > 0 は符号を保存する。したがって各係数位置 j の判定は r の1変数の判定になる:

- ncP_{i,j} > 0 のとき: r(N) < t_{i,j} = ncS_{i,j}/ncP_{i,j} なら負 (閾値 t は r の上昇とともに脱失)
- ncP_{i,j} = 0 のとき: 係数 = −k·(k−1)^N·ncS_{i,j} で N 非依存 (ncS > 0 なら全 N で負)
- ncP_{i,j} < 0 のとき: r(N) > t_{i,j} なら負 (逆方向の閾値)

これは任意の k ≥ 2・任意の固定基底・任意の多項式族 {P_i}, {S_i} で成立する (走査の線形構造のみを使い、物体の内容に依存しない)。

## 証明

newton_from_values は値ベクトルの線形写像である (Newton 形式の差分商構成の各成分は値の線形結合)。E_i^{(N)} の値ベクトルは各点 a で k^N·P_i(a) − k·(k−1)^N·S_i(a) であり、評価写像も線形。よって nc(E_i^{(N)}) = k^N·nc(P_i) − k·(k−1)^N·nc(S_i)。右辺を正スカラー k·(k−1)^N で割っても符号分布は不変で、r(N)·ncP_i − ncS_i に等しい。r(N+1)/r(N) = k/(k−1) > 1 なので r(N) は N について公比 k/(k−1) の真に増加する幾何格子を成す。∎

## 帰結と限界

- 走査表の全構造 (階段・stall・束分割異常・初回 pass) は固定有理数表 {t_{i,j}} と格子 {r(N)} の相対位置だけで決まる。stall (隣接 N の失敗集合の完全一致) は「区間 (r(N), r(N+1)] に閾値が1つも入らない」ことと同値。
- 本項目は依存性の構造のみを主張する。閾値表の具体的分布 (ncP ≥ 0 か、行ごとの非零個数、j=0 の位置、束構造) は k ごとの有限計算の対象であり、k=31..34 の完全計算は K8491 に置く。
- T35 以降のキットでは E_N スキャンを「閾値表→exit 束→stall 予報→走査→突合せ」の順で設計できる (K8491 の指針参照)。
