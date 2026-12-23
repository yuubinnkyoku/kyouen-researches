---
id: K3049
title: "偶数 q の Coxeter トーラス不変スペクトル: W(3,q) (q = 4, 8, 16) はすべての m ∈ {0..q+1} で点側 σ 不変 m-ovoid と直線側 σ 不変 m-cover を持ち (σ = 位数 q²+1 のトーラス元、射影位数 q²+1、点・直線とも q+1 軌道)、不変解の個数は両側とも C(q/2, ⌊m/2⌋)。構造は「q/2 個の互いに素な不変 2-ovoid (直線側 2-cover) の対 + 1 つの特殊軌道 (点側は楕円 2 次曲面 ovoid、直線側は spread)」。これにより K1688 の q=8 未決スコープ (m=2..7) が解決し、K1732 の完成予想の 7 番目 (q=8) と 8 番目 (q=16、公刊 q≤9 を超える初の値) の値が構成的に埋まる。奇数 q (K1822) では点側は偶数 m のみで不変 ovoid が存在しないのに対し、偶数 q では楕円 2 次曲面軌道が奇数 m を可能にする"
kind: proposition
status: proved
topics: [geometry, verification, search-methods]
aliases:
- the Coxeter torus element of order q^2+1 acts freely with q+1 orbits on points and lines of W(3,q) for even q
- for q in {4,8,16} every m from 0 to q+1 is realized by a torus-invariant m-ovoid and m-cover of W(3,q), C(q/2, floor(m/2)) of them on each side
- the q/2 torus-invariant 2-ovoids are pairwise disjoint and together with the special ovoid orbit partition the points
- the special point orbit is a symplectic elliptic quadric ovoid at q=4,8,16
- the m-ovoid spectrum of Q(4,8) and Q(4,16) is complete for every m
- the even-q torus census fills the 7th and 8th values of the K1732 completion conjecture
relations:
- type: extends
  target: K1822
  note: "K1822 が奇数 (素数) q で Singer 不変解の閉形式 (点側: 偶数 m のみ C((q+1)/2, m/2)、直線側: m ∈ {0,1,(q+1)/2,q,q+1}) を与えた。本項は偶数 q での対応する完全 census で、射影位数が (q²+1)/2 から q²+1 へ、軌道数が 2(q+1) から (q+1) へ、点側が「偶数 m のみ」から「全 m」へ変わる対比を含む。奇数 q との差の機構は不変 ovoid (楕円 2 次曲面) 軌道の存在"
- type: extends
  target: K1688
  note: "K1688 (even-q census) は q=8 の m=2..7 を 90〜112 秒の MIP limit で未決としていた。本項は σ 不変 witness を明示構成して全 m の存在を確定し、q=4 の行も軌道法で独立に再現した (全 m 両側 feasible、両側一致、K1688 の公刊 census と整合)。witness は K1688 kit (geom_even.build_W(8)) 座標への輸送写像つきで公開"
- type: supports
  target: K1732
  note: "K1732 の完成予想 (W(3,q) は全 m で m-cover を持つ = Q(4,q) は全 m で m-ovoid を持つ) の q=8 が 7 番目、q=16 が 8 番目の検証値。q=16 は公刊検証範囲 q ≤ 9 を超える初めての値。q=8 の m=2..7 は K1688 が残していた穴で、双対辞書 (m-cover of W(3,q) = m-ovoid of Q(4,q)、K1691/K1732 の枠組み) により Q(4,8) のスペクトル完成を意味する"
- type: supports
  target: K1663
  note: "K1663 の「q 偶数では W(3,q) ≅ Q(4,q) なので点側と直線側が一致する」予言の q=8/q=16 での構造的確認。σ 不変解の個数自体が両側で一致 (C(q/2, ⌊m/2⌋)) している"
- type: related
  target: K1716
  note: "K1716 が q=2,3,5 の両側スペクトルを MIP で決めた前例。本項は対称性による軌道還元で q=8,16 を解き、MIP の時間制限に依存しない witness を与える"
artifacts:
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/scripts/stage1_singer.py
  role: source
  note: "x⁶⁵−1 の F_8 上 4 次因子のうち根の位数が正確に 65 のものを 12 個に絞り (位数 5/13 の根も F_8 上次数 4 になるので除外が必須)、companion C (位数 65) と C^T A C = A を満たす非退化交代形式 A を線形解法で構成"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/scripts/stage2_orbits.py
  role: solver
  note: "W(3,8) の構成 (585 点 585 直線、直線サイズ・点次数・等方性を全検査) と σ の軌道分解 (9+9 × 65)、接続行列 P/Lm、軌道合併 2⁹ の完全探索。点側は行マスク、直線側は列マスク (旧版の行マスク直線側探索は誤りで、stage3 の要素レベル検証が捕捉した。軌道サイズ相等 ⟹ P = Lm でも P は非対称なので両探索は一致しない)"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/scripts/stage3_verify.py
  role: verifier
  note: "全 64 σ 不変解を 585 直線和・585 点被覆数で要素レベル検算し、シンプレクティック基底による輸送 G (G^T M_kit G = A) で geom_even.build_W(8) の座標に写して kit 直線集合に対して再検証 (独立検証)。q=4 回帰 (K1688 公刊結果と照合) と q=4 輸送検証も含む"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/scripts/stage4a_q16.py
  role: solver
  note: "自作 GF(16) (x⁴+x+1) 上で x²⁵⁷−1 の 4 次因子 64 個から位数 257 の σ を構成し標準シンプレクティック形式へ輸送、W(3,16) (4369 点 4369 直線) を perp 法で構成、17+17 軌道、Gray code による 2¹⁷ 両側完全探索"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/scripts/stage4b_q16_verify.py
  role: verifier
  note: "q=16 の構造検証: 特殊軌道は ovoid/spread、8 個の対は 2-ovoid/2-cover、互いに素で 4112 点/本を覆うこと、全 m の代表 witness の全直線和・全点被覆数検算、個数 C(8, ⌊m/2⌋) の照合、特殊軌道の 2 次曲面検定 (零点 257 = 軌道、極形式 = 8·B_std)"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/scripts/quadric_test.py
  role: verifier
  note: "特殊 ovoid 軌道への 2 次形式フィット (char 2、10 係数): q=8 で rank 9/自由度 1、零点 65 = 軌道、極形式 = A。q=4 でも同様 (零点 17、極形式 = 2A)。両側とも楕円 2 次曲面 ovoid であることの計算的同定"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/outputs/stage2.json
  role: data
  note: "q=8 の完全模型: 585 点・585 直線、両側の軌道 (9+9)、P/Lm 行列、全 σ 不変解のマスク (両側 32+32、m=0..9 で C(4, ⌊m/2⌋))"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/outputs/transport-q8-kit-coords.json
  role: data
  note: "stage1 座標系から K1688 kit (geom_even.build_W(8)) 座標系への輸送写像 G と点・直線の index 対応。stage2 の軌道と組み合わせると witness が K1688 kit の座標で明示される"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/outputs/q8-verification.txt
  role: data
  note: "q=8 の全解要素レベル検算・kit 輸送再検証・q=4 回帰・q=4 kit 検証の全ログ"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/outputs/stage4a.json
  role: data
  note: "q=16 の完全模型: GF(16) 表示の 4369 点・4369 直線、17+17 軌道、P/Lm、全 512+512 解マスク、σ と輸送行列"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/outputs/q16-stage4b.txt
  role: data
  note: "q=16 の構造検証・全 witness 検算・個数公式照合・2 次曲面検定の全ログ"
- path: research/experiments/evenq-singer-spectrum-1212z-20261223/outputs/MANIFEST-sha256.txt
  role: audit
  note: "outputs 全ファイルの sha256"
scope: "本項の量化範囲は q ∈ {4, 8, 16} と m ∈ {0..q+1} に限る。この範囲では主張は (1) 明示 witness による存在 (構成 + 要素レベル検算)、(2) 軌道合併 2^(q+1) の完全列挙による不変解個数の決定、(3) q=8 については kit 座標への輸送による独立再検証、によって証明される (§「根拠」参照)。すべての偶数 q への拡張 (同じ構造・個数 C(q/2, ⌊m/2⌋)) は予想であって本項の主張に含めない (実験キット notes §10)。σ 不変解の完全性はあくまで σ 不変という制約つきであり、W(3,q) の m-ovoid 全体の個数や分類は主張しない。直線側特殊軌道 (spread) の Desarguesian 性は未判定。「楕円 2 次曲面 ovoid」の同定は零点集合と極形式の計算的事実であって一般 q の分類定理ではない。"
evidence: |
  **(0) 記号**: q = 2^h。σ は x^{q²+1}−1 の根の位数が正確に q²+1 の
      F_q 上 4 次不可約因子 g の companion 行列 C。A は C^T A C = A を
      満たす非退化交代形式 (線形解法で構成、det ≠ 0 検査)。W(3,q) は
      点 = PG(3,q) 全点、直線 = A 等方 2 次元部分空間。σ 不変集合は
      軌道合併に限る。

  **(1) 軌道構造 [証明 + 実測]** (notes §2): 偶数 q では
      gcd(q²+1, q−1) = 1 なので C の射影位数は q²+1 (奇数 q では
      gcd = 2 で (q²+1)/2、K1822 の設定)。C^k が PG(3,q) の点を固定
      するのは C^k の固有値に F_q の元がある場合のみで、それは
      (q²+1) | k を要求するので作用は自由、点・直線とも q+1 軌道 ×
      q²+1 (直線側の自由性は 3 値で実測のみ)。q=8: 9 軌道 × 65、
      q=4: 5 × 17、q=16: 17 × 257 を各軌道サイズ検査つきで確認。

  **(2) P = Lm 補題 [証明]** (notes §3): 点軌道 O_i、直線軌道 Λ_j が
      同じサイズなら、隣接対の二重計数で P[i][j] = Lm[i][j]。ただし
      行=点軌道・列=直線軌道というラベル付けは変わらないので、点側
      探索 (行マスク) と直線側探索 (列マスク) は P が対称でない限り
      異なる解を与える。旧実装の直線側行マスク探索はこの混淆で誤って
      おり、stage3 の要素レベル検証 (直線側 m=1 の被覆数が 1 にならない)
      が捕捉した。

  **(3) 完全 census [完了計算]** (notes §4): 軌道合併 2^(q+1) 全てを
      列挙し、点側は各直線の交点数が一定 m、直線側は各点の被覆数が
      一定 m を要求した。結果 (両側の個数、m = 0..q+1):

      - q=4: 1,1,2,2,1,1 = C(2, ⌊m/2⌋)
      - q=8: 1,1,4,4,6,6,4,4,1,1 = C(4, ⌊m/2⌋)
      - q=16: 1,1,8,8,28,28,56,56,70,70,56,56,28,28,8,8,1,1 = C(8, ⌊m/2⌋)

      全解を要素レベルで検算 (q=8: 64 解 × 585 直線和/585 点被覆数、
      q=16: 構造 + 全 m 代表 witness × 4369)。q=8 の全解はさらに
      G (G^T M_kit G = A) で geom_even.build_W(8) 座標へ輸送し、kit の
      585 直線集合に対して再検証した (点・直線の全単射、直線集合の
      集合としての一致を assert)。q=4 は K1688 の公刊 HiGHS census と
      同一の結論 (全 m 両側 feasible) を独立実装で再現。

  **(4) 構造 [完了計算]** (notes §5): 3 値とも点側は 1 つの all-ones 行
      (特殊軌道 = ovoid) と q/2 個の対 (対和 = 2·1、2-ovoid)。q/2 個の
      2-ovoid は互いに素で q(q²+1) 点を覆い、残る q²+1 点が特殊軌道。
      直線側は双対に 1 つの特殊軌道 (spread、全点を 1 回ずつ被覆) と
      q/2 個の 2-cover。したがって不変 m-ovoid は「k 個の対 (+特殊
      軌道)」と一意に書け、個数 C(q/2, k) (m = 2k, 2k+1) が (3) の
      個数列と一致する。補集合対称 m ↦ q+1−m と
      C(q/2, k) = C(q/2, q/2−k) の整合も確認。

  **(5) 特殊軌道の同定 [完了計算]** (notes §6): 点側特殊軌道に 10 係数
      の 2 次形式 Q (char 2) をフィットすると 3 値とも rank 9・自由度 1
      (スカラー倍を除き一意)。Q の射影的零点はちょうど軌道の q²+1 点、
      極形式はシンプレクティック形式に比例 (q=4: 2A、q=8: A、
      q=16: 8·B_std)。よって特殊軌道は楕円 2 次曲面 ovoid。奇数 q の
      W(3,q) は ovoid を持たない (古典) ので、この軌道が偶数 q で奇数 m
      の不変解を可能にする機構である (notes §8 の対比表)。

  **(6) K1688 スコープの解決と K1732 の埋め**: q=8 の m=2..7 の witness
      は stage2.json のマスク + transport-q8-kit-coords.json で K1688
      kit 座標に明示される。双対辞書 (m-cover of W(3,q) = m-ovoid of
      Q(4,q)) により Q(4,8) の m-ovoid スペクトルは全 m で完成
      (K1732 の 7 番目の値)、Q(4,16) も同様 (8 番目、公刊 q ≤ 9 を
      超える初の値)。σ は 1 個のトーラス元であって Singer 群全体の
      不変性は主張していない。
