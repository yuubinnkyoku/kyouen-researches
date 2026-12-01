---
id: K1504
title: "W(3,q) pencil族の k-双対性定理: B(r,x0,S) = B(x0,r,F_q∖S)（root-swap complement duality・全称証明）。すべての distinct 族集合は param k と q−k の両方を持つ（a_k = a_{q−k}）。生成タプル重複度（q+1/1/2）と 0含有クラス計数の閉式 b、X(q) = (q²+q)(q²+q−1)(2^{q−1}−1−q+q/(q+1))"
kind: proposition
status: proved
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: extends, target: K1503, note: "K1503 の次課題「a_k（k別0含有distinct集合数）の閉式」を解決。結果は予想と異なる形: 個別の a_k は存在せず、定理A の対合により全 distinct 集合が param k と q−k の両方の生成タプルを持ち a_k = a_{q−k}（同一集合）。K1503 の hist-fit 値（q=5: 725/8700、q=7: 2695/64680/107800、q=9: 7209/288360/672840/1009260）は a_k + a_{q−k} ではなくクラス計数 b_{k,q−k} = a_k = a_{q−k} の解釈（数値不変・ラベル修正）。接続節の a_k↔n_i 写像も n_i^{(c)} クラス細分とクラス別恒等式 Σ|O_i|n_i^{(c)} = b_c·C(K−1,2) として実現"}
  - {type: extends, target: K1502, note: "K1502 系5（m_i = T_i^⊥ の構造的双対）の実体が root-swap + S の補集合という明示的な点集合レベルの等式 B(r,x0,S) = B(x0,r,F_q∖S) だったことが確定。定理A の証明は K1503 の座標系（r=e0, x0=e3）をそのまま使用し、4領域 (v1,v2) 場合分けで座標完結"}
  - {type: extends, target: K1499, note: "K1499 の X（0含有 distinct 集合総数）に新規閉式 X(q) = (q²+q)(q²+q−1)(2^{q−1}−1−q+q/(q+1))（q≥3）を与える。q=2,3,4,5,7,8 は自列挙と、q=9 は K1500 出版値 1,977,669 と完全一致。クラス別 b も閉式化（b_{1,q−1}=q²(q²+q−1)、b_{k,q−k}=(q²+q)(q²+q−1)C(q,k)、b_{q/2}=…C(q,q/2)/2）。n_i の空軌道（{e2,e1},{e2,e0}）は全クラスで空であることも実測"}
  - {type: verified_by, target: K1506, note: "q=11 全件機検証: X(11)=17,515,355 が列挙で確定（K1504 接続節の予測と厳密一致）。定理A は q=11 全 395,385,408 インスタンスで不一致 0（従来の q=2..8 合計 14,067,540 全件 dualcheck を1桁更新）。定理B per-param 重複度（{1,10}: 12/集合・{k,11−k} 2≤k≤5: 1/集合）と『各 distinct 族はちょうど k と 11−k の2 param 生成』が全 17,515,355 族で mult_other=0 として列挙確定。with0_k = 17,292·C(11,k) 全 k 一致。K1504 の閉式（全称証明）自体はこの検証に依存しない"}
  - {type: related, target: K1490, note: "pencil構成の定義レベルの自己双対性。分類予想（W(3,q) 全最小 blocking set = 族）が正しければ最小 blocking set の「k」は {k, q−k} の組としてのみ定義されるという構造的帰結を持つ"}
artifacts:
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/w43-PROOF.md, role: proof, note: "定理A（root-swap complement duality・4領域座標証明・対合性）、系A1（k の曖昧性・a_k=a_{q−k}）、定理B（生成タプル重複度 q+1/1/2・スペクトル+復元による証明）、定理C（with0_k 式・b 閉式・X(q) 閉式）、§5 n_i クラス細分、§6 検証、§7 限界"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/README.md, role: manifest, note: "再現手順・検証サマリ・開示"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/w39gf.js, role: verifier, note: "w39 出版コード再転写 + dualcheck モード（全インスタンスで双対タプルを独立構成し bit 比較）+ family モードの keys0k 拡張（k hex 出力）。中核は出版値と全件一致"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/ak.js, role: verifier, note: "unique 0含有集合ごとの k-集合計測（系A1）"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/genstats.js, role: verifier, note: "クラス別生成タプル数分布（定理B 計測）"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/ncls.js, role: verifier, note: "クラス別 n_i^(c) と恒等式検証（出版 n_i 表 q=4,5,7,8 内蔵照合）"}}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/closedform.js, role: verifier, note: "定理C 閉式 vs 列挙/出版値の全件チェック"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/dualcheck_all.txt, role: data, note: "定理A: q=2..8 全 14,067,540 インスタンスで ALL_DUAL_OK・不一致 0"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/ak_multik.txt, role: data, note: "系A1: q=3/5/7 は全 0含有 distinct 集合が k と q−k 両持ち（multiK=100%）、q=8 は {1,7}/{2,6}/{3,5} が両持ち・{4} は自己ペア"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/genstats.txt, role: data, note: "定理B: クラス {1,q−1} は各 param 生成数 q+1、{2..q−2} は 1、{q/2} は 2（q=3..8 全クラスで分布が定数）"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/ncls_q4.txt, role: data, note: "§5 追記: q=4 クラス別 n_i^(c) 表・n_i 再構成 11/11 出版一致・クラス恒等式 EXACT"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/ncls_q5.txt, role: data, note: "§5: q=5 クラス別 n_i^(c) 表・n_i 再構成 9/9 出版一致・クラス恒等式 EXACT"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/ncls_q7.txt, role: data, note: "§5: q=7 クラス別 n_i^(c) 表・11/11 出版一致・恒等式 EXACT"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/ncls_q8.txt, role: data, note: "§5 追記: q=8 クラス別 n_i^(c) 表・n_i 再構成 19/19 出版一致・クラス恒等式 EXACT（4クラス全て）"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/orbits_q4.txt, role: data, note: "§5 追記: q=4 軌道表（w39 出版と一致: 11軌道）"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/orbits_q8.txt, role: data, note: "§5 追記: q=8 軌道表（w39 出版と一致: 19軌道）"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/closedform_check.txt, role: data, note: "定理C: with0_k q=2..8 全 k ALL_OK、b 全クラス OK、X は q=3..8 列挙+q=9 出版で OK、q=9 クラス値4件も OK"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/orbits_q5.txt, role: data, note: "q=5 軌道表（w39 出版と一致: 9軌道・sizes 60,125,125,375,750,1500,3000,3000,3000）"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/orbits_q7.txt, role: data, note: "q=7 軌道表（w39 出版と一致: 11軌道）"}
  - {path: research/experiments/w43-k-duality-ak-closed-form-20261201/outputs/sha256_w43.txt, role: data, note: "sha256"}
---

# W(3,q) pencil族の k-双対性定理と 0含有 distinct 集合数の閉式

## 命題（全称・PROVED、q は任意の素数冪）

**(1) 定理A（root-swap complement duality）**: 任意の pencilインスタンス (r, x0, S)
（S ⊆ F_q、k = |S|）に対し、(x0, r, F_q∖S) は有効なインスタンス（param q−k）で
**B(x0, r, F_q∖S) = B(r, x0, S)**（点集合として等しい）。双対 T-line は
m_a = T_a^⊥（a ∈ F_q∖S）。写像 (r,x0,S) ↦ (x0,r,F_q∖S) は生成タプル上の対合。
証明は K1503 の座標（r=e0, x0=e3）で (v1,v2) の4領域に分け、R1/R2 が S と S* の
正確な補集合構造、R3/R4 が S* に依らず一致することから座標完結。

**(2) 系A1（k の曖昧性）**: すべての distinct 族集合は param k と q−k の**両方**の
生成タプルを持つ。よって a_k = a_{q−k}（両 param を持つ集合の集まりとして同一）。
distinct 集合の「k」は {k, q−k} の組としてのみ定義される。

**(3) 定理B（生成タプル重複度・q≥3）**: クラス {1,q−1} の集合は各 param ちょうど q+1 個、
クラス {k,q−k}（2≤k≤q−2）は各 param ちょうど 1 個、クラス {q/2}（q 偶数）は
ちょうど 2 個（両方 param q/2）の生成タプルを持つ。証明は K1503 スペクトルからの
r/x0 復元（q+1 本の max-line の共有点、c=q−k bin の共有点）と A = B∩Π_r∖{r} から
の T-line 集合復元が決定的であることによる。

**(4) 定理C（計数の閉式・q≥3）**:
- with0_k（param-k・0含有インスタンス数）= (q²+q)·C(q,k)·(q²+q−1)
  （二重計数 + Sp(4,q) 点推移性）。
- **b_{1,q−1} = q²(q²+q−1)、b_{k,q−k} = (q²+q)(q²+q−1)C(q,k)（2≤k<q−k）、
  b_{q/2} = (q²+q)(q²+q−1)C(q,q/2)/2（q 偶数）**（with0_k = b·μ から）。
- **X(q) = (q²+q)(q²+q−1)·(2^{q−1} − 1 − q + q/(q+1))**（K1499 の X の新規閉式）。

**(5) §5（n_i のクラス細分）**: n_i = Σ_c n_i^{(c)} で
**Σ_i |O_i|·n_i^{(c)} = b_c·C(K−1,2)** が各クラスで成立（K1503 接続節の
a_k↔n_i 写像の実現。計数論証で全称証明可能: 各クラス c の 0含有集合は C(K−1,2) 個の
  ペアを持ち、各ペアはちょうど1つの軌道に属する）。
  q=4/q=5/q=7/q=8 で全軌道について EXACT 検証（11+9+11+19 = 50軌道）。

## 現在の根拠

- w43-PROOF.md: 定理A/B/C・系A1・§5 の完全証明（座標計算完結、場合分れなし）。
- 定理A 機械検証: q=2..8 の**全インスタンス 14,067,540 件**で双対を独立構成・bit 比較、
  不一致 0（dualcheck モード。双対の T-line 同定は m_i の bitmask 全等一致で実施）。
- 定理B 計測: q=2..8 の全 0含有 distinct 集合（X = 2/99/1,444/9,425/175,175/612,872）
  で生成タプル数分布がクラスごとにちょうど定数（q+1/1/2）。
- 定理C: with0_k は q=2..8 全 k で列挙と一致。b は q=3..8 全クラスで列挙と一致。
  X は q=3..8（自列挙）・q=9（K1500 出版 1,977,669）で一致。q=9 の出版クラス値
  7,209/288,360/672,840/1,009,260 も閉式と完全一致（q=9 の新規列挙不要）。
- §5: q=4 は 11/11、q=5 は 9/9、q=7 は 11/11、q=8 は 19/19 軌道の n_i 再構成が
  K1499 出版値と完全一致（追記で q=4/q=8 を含む4q体制）。クラス別恒等式は全クラス EXACT。
  空軌道 {e2,e1}/{e2,e0} は全クラスで n_i^{(c)} = 0。同一サイズの軌道はクラス内で
  n_i^{(c)} が一致する傾向（q=8 の size 256 の7軌道が全て同一値など・観察）。
- 列挙中核は w39 出版コードの再転写で、出版値（インスタンス総数・perK・X・
  軌道 reps/sizes・n_i・blocking 全件 bad=0）と全件一致で同一性確認済み。

## 限界・未検証

- q=2 は退化（X=2、0含有重複度 30/集合）で定理B/C は q≥3 対象。q=11 の追加
  機械検証は K1506 で高速レーン計算（~25分・外部 chunk ソート）により完了。
  q=13 は pass ~2時間超・pair store ~5.7GB で 3GB 環境では外部化が必要（長期レーン規模）。
- K1503 の「a_k 和」表記の解釈修正（数値は不変）。個別 a_k の概念は系A1 により消滅。
- check.py / build.py は repo 全体が sandbox に無く未実行（K1474–K1503 と同じ開示）。
- 11×11標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は
  全時点UNKNOWN・verdict不消費。

## 接続

- X(q) 閉式により q=11 の X は 132·131·(1024−1−11+11/12) = 17,515,355 と予測されていた
  （K1506 が列挙で確定・クラス和とも一致）
  （クラス和 b_{1,10}=15,851 + Σ_{k=2}^{5} 132·131·C(11,k)=17,499,504 とも一致）
  （n_i 表の検証には列挙が必要・長期レーン）。
- 定理A は族自身の性質（分類予想不使用）だが、分類予想が正しければ
  W(3,q) 最小 blocking set の k-曖昧性という帰結を持つ。
- 残る族レベルの未解決: q≥4 で空軌道が定理の2つちょうどであることの全称化
  （K1499 の未解決項目・本項の §5 はその必要条件の実測を追加）。
