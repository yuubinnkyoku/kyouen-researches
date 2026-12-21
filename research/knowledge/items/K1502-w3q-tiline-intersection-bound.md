---
id: K1502
title: "W(3,q) pencil族の t.i. 直線交叉補題: 任意の t.i. 直線 ℓ と族インスタンス B で 1 ≤ |ℓ∩B| ≤ q−1（全称証明）。q=3 の追加空軌道 {z,z+p} の空性が系として導かれ小q現象の機構が確定"
kind: proposition
status: proved
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: extends, target: K1499, note: "K1499の空軌道定理（{e2,e1},{e2,e0}が族に現れない）の「なぜ」を交叉補題の見地から一般化: 族インスタンスと任意の t.i. 直線の交わりは1以上q−1以下。これにより K1499/K1500 の未証明だった q=3 追加空軌道の空性（{z,z+p}={z,z−p}、代表(1,2)）が系として全称証明され、小q現象の機構（q−1<3 ⟺ q≤3 で3点交叉不可能）が確定"}
  - {type: extends, target: K1500, note: "K1500 の観察(4)「小qの追加空軌道の機構は未解明」を解明。また K1499 の q=8 インスタンス数誤記（根拠節「2,822,400+10,694,080」・log「10,694,080」→正10,698,480）を erratum として訂正（総インスタンス数=(q³+q²+q+1)(q²+q)(2^q−2)、q=2..9で実測一致。q=7 の 2,822,400 は正しい。X・n_i 表は影響なし）"}
  - {type: related, target: K1490, note: "上界の下側（≥1）は K1490 の blocking 性そのもの。q=2 では上下界がともに1となり、K1490 の q=2 分類と合わせ W(3,2) の全最小 blocking set が sharp（各 t.i. 直線とちょうど1点）と確定"}
  - {type: related, target: K1498, note: "q=5 の全最小 blocking set=pencil族（分類確定）と本補題から、W(3,5) の全最小 blocking set は各 t.i. 直線と1点以上4点以下で交わり、上界4は達成される（13,050 line-setペアで実測）"}
  - {type: extended_by, target: K1503, note: "本項の限界だった hist 対称性（hist[t]=hist[q−t], 2≤t≤q−2）の機構が K1503 の直線交叉スペクトル定理（全称証明）で解明された（through-r bin 値 q−k と through-x0 bin 値 k が各インスタンスちょうど q 本ずつ）。交叉値 c の完全な分布も K1503 で決定済み"}
artifacts:
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/w41-PROOF.md, role: proof, note: "完全証明: 補題0（射影幾何の基本）・補題1（A/M純粋性）・補題2（A側 ≤ q−1）・補題3（M側 ≤ k ≤ q−1）・定理・系A-D・族インスタンス計数公式と誤記訂正"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/README.md, role: manifest, note: "再現手順・結果表・sha256・開示"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/linecheck.js, role: verifier, note: "全0含有distinct族集合×全t.i.直線で |B∩ℓ| を計数し上界違反を検査（ストリーミング）"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/w41_pairquery.js, role: solver, note: "w39gf.js に QPAIR（G0軌道ペア所属照会）を注入したコピー"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/linecheck_q2.txt, role: data, note: "q=2: violations=0, max=1, hist=30×1（全直線ちょうど1点=sharp）"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/linecheck_q3.txt, role: data, note: "q=3: violations=0, max=2（3点交叉なし→系Bの機械的裏付け）"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/linecheck_q4.txt, role: data, note: "q=4: violations=0, max=3（3点交叉が出現、上界sharp）"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/linecheck_q5.txt, role: data, note: "q=5: violations=0, max=4, hist=1370250/43500/43500/13050（0なし）"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/linecheck_q7.txt, role: data, note: "q=7: violations=0, max=6, hist回文的 452760/754600/754600/452760（観察・未説明）"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/linecheck_q8.txt, role: data, note: "q=8: violations=0, max=7"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/linecheck_q9.txt, role: data, note: "q=9: violations=0, max=8（1.98M集合×820直線、ストリーミング検証）"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/pairquery_q3.txt, role: data, note: "q=3 で {z,z+p}=(1,2) と {z,z−p}=(1,3) が同一G0軌道（rep(1,2), size12）"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/family_counts_verify.txt, role: data, note: "q=2..9 インスタンス総数実測+K1499誤記訂正の記録"}
  - {path: research/experiments/w41-tiline-intersection-lemma-20261201/outputs/sha256_w41.txt, role: data, note: "kit全ファイルのsha256"}
---

# W(3,q) pencil族の t.i. 直線交叉補題

## 命題（全称・PROVED）

W(3,q)（K1490 pencil構成、記号は w39 kit PROOF.md の F1–F7）において、**任意の素数冪 q、族の任意のインスタンス B、任意の t.i. 直線 ℓ に対して 1 ≤ |ℓ ∩ B| ≤ q−1**。

- 下界 ≥1 は K1490 の blocking 性。上界 ≤ q−1 が本項の新規全称証明。
- 証明は3補題: **(1) A/M純粋性**（u∈A∩ℓ, v∈M∩ℓ なら u⟂r・u⟂v → u∈m_j^⊥=T_j → u∉A で矛盾し、ℓ∩B は A 側のみか M 側のみ）、**(2) A側**（r∈ℓ なら ℓ⊆Π_r で除去点勘定により ≤ q−1、r∉ℓ なら ℓ∩Π_r=1点）、**(3) M側**（m_i∩ℓ≤1、r∈ℓ なら M∩ℓ=∅、よって ≤ k ≤ q−1）。

## 系

- **系A（q=2）**: 全 t.i. 直線とちょうど1点ずつで交わる（sharp）。K1490 の q=2 分類と合わせ、W(3,2) の全最小 blocking set が sharp。
- **系B（q=3）**: |ℓ∩B| ≤ 2。0含有インスタンスが {z, z±tp} を両方含めば L_pz∩B ≥ 3 で矛盾。**ペア {z,z+p}={z,z−p}（G0軌道・代表(1,2)・size12、機械確認）の軌道は q=3 で空**。K1499/K1500 で観察され未証明だった「小q追加空軌道」の正体であり、その機構は **q−1 < 3 ⟺ q ≤ 3 では3点交叉が不可能**という一点に帰着。
- **系C（q=5）**: K1498 分類と合わせ、W(3,5) の全最小 blocking set は各 t.i. 直線と1..4点で交わり、上界4は達成される。
- **系D（q≥4）**: 上界は3点交叉を禁じない。q=4,5,7,8,9 の全てで |ℓ∩B|=q−1 が達成（linecheck 実測）。

## 副産物（計数公式・K1499 erratum）

族の構成 tuple 総数は per-root 一様に (q²+q)·(2^q−2)、**総インスタンス数 = (q³+q²+q+1)·(q²+q)·(2^q−2)**（q=2:180, 3:2,880, 4:23,800, 5:140,400, 7:2,822,400, 8:10,698,480, 9:37,638,000、実測一致）。**K1499 の q=8 インスタンス数は誤記**（根拠節「R0/R1分割2,822,400+10,694,080」・w39 log「10,694,080」→ 正しく 10,698,480、585 root × 18,288 一様・分割なし。q=7 の記載 2,822,400 は正しい）。X・n_i 表・恒等式など K1499 の主結果は影響なし（q=7 全 n_i・X、q=8 X を自ホスト再列挙で再現済み）。

## 現在の根拠

- w41-PROOF.md: 全称証明（上記3補題+定理、場合分け完結）。
- linecheck.js: q=2,3,4,5,7,8,9 の全0含有distinct族集合 × 全t.i.直線で violations=0、max=q−1。Sp(4,q) は族・t.i.直線・0含有性を保ち点推移的なので、0含有代表での検証は全インスタンスを被覆。
- pairquery: 系Bで使う {z,z+p}={z,z−p} の同一軌道性を機械確認（rep(1,2), size12）。
- q=9 の linecheck は K1500 の streaming 出力（keys0 1,977,669行）をそのまま検証入力に使用。

## 限界・未検証

- 【K1503で解決済み】|ℓ∩B| の分布の対称性（hist[t]=hist[q−t], 2≤t≤q−2）は K1503 のスペクトル定理で全称証明された（q−1 が1本・q−k と k が各 q 本・残り c=1）。
- 11×11標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は全時点UNKNOWN・verdict不消費。

## 接続

- q=11,13 での「空軌道は定理2つ+系B型の有無」の検証は計算のみで済む（交叉補題が機構を与えたので予想は q≥4 で空軌道ちょうど2つ、q=3 で3つ）。q=11 は約395Mインスタンスで長期レーン規模。
- 【K1503で解決済み】hist の対称性の一般式は K1503 スペクトル定理で確定（母関数は不要になった）。残る次タスクは a_k（k別0含有distinct集合数）の閉式。
