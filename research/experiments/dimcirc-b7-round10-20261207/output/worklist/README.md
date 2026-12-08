
## round23 pre-registration (2026-12-08 10:57Z・BEFORE launch: (2,5,17) T=30 cap-cell annealing + b=6 cap tail (2,6,20) T=36・r23 session owns)

- **対象 (どのセッションも所有していない 6b cap セル 2 件)**:
  1. **(2,5,17)**: cap = min(17+13, 30) = 30 = 6b。現状 {29, 30}
     (下界 29 [round17 sweep]・上界 30)。**30 点 witness が見つかれば
     K_circ(2,5,17) = 30** (cap m≥17 は全域 30 → m=17 が tail に合流・
     b=5 未解決は m=13..16 に縮小)。不発なら m=17 は {29,30} のまま
     (ヒューリスティック・非証明)。
  2. **(2,6,20)**: cap = min(20+16, 36) = 36 = 6b (b=6 で 6b cap に届く
     最小 m)。現状下界 ≥33 (m=18 witness 33 点の id 保存埋め込み)・
     上界 36。**36 点 witness が見つかれば K_circ(2,6,m) = 36 (∀m ≥ 20)**
     (tail 一括確定・埋め込み + cap)。不発なら b=6 tail は未解決のまま
     (cap での deficit のヒューリスティック傍証・非証明)。
- **手法**: anneal_2bm_cap2.js (構造強制 annealing: T=6b は行 cap 3 と
  鳩の巣で全 2b 行がちょうど 3 点と強制・硬制約 = 6b 個の行内対和が
  [1, 2m-3] で互いに disjoint・score = catalog 禁止 quad 数)。
  **Sum2 mask 2 語化修正** (元版の 1<<s 32bit 符号 bug: 和 ≥31 で
  mask が負化・32/33 が bit 0/1 に折り返し)。m=17 (U=31) と m=20 (U=37)
  はどちらも修正必須 (m=18 の出版 witness 探索は bug あり版で実行されたが
  witness 自体は flush 前全 catalog 再検証 + catalog-free 検査済みで
  結果は無影響)。発見 witness は flush 前に全 catalog 再検証、
  出版前に catalog-free witness_check.py (Fraction 厳密) で独立検証。
  ツールは scripts/ に出版 (provenance 明記)。
- **カタログ**: cat_2_5_17.json は lane local 生成済み (03:11Z・n=170)。
  **(2,5,17) の catalog_check.py 独立検証を出版前に実行する**
  (round18 は b=5 m=18..20 のみ検証・m=17 は未検証)。
  cat_2_6_20.json は未生成 → box_catalog.js (2 6 20) で生成し
  catalog_check.py (C(240,4)=134,797,054 subset・Python Fraction) を
  出版前に実行する。
- **事前予測 (全 run 実行前に登録)**:
  - (2,5,17): **witness 発見 → K=30** (cap 等号)。傍証: (2,5,18) は
    25,688 iter/0.6s で到達済み。m=17 は U=31 で 30/31 使用とさらに
    タイトだが K1849 [対和パッキング普遍構成] により packing 実行可能
    は保証済み。
  - (2,6,20): **一次予測は witness 発見 → K=36 (cap 等号)**。
    対抗仮説: b=6 deficit 带 (m=10..14 −1・m=15,16 ≤ −2・m=17,18 −1) の
    延長として 35 (−1) も十分あり得る。annealing/greedy での不発は
    どちらも排除しない (非証明)・35/36 の決定的判定は decide (長期レーン)
    に委ねる。
- **非目標**: (2,7,8) (r22 greedy 実行中・触れない)・T26_2513 (r17 所有)・
  N(m) DP (並走セッション所有)・n11 レーン一式。
