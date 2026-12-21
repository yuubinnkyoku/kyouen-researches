---
id: K1503
title: "W(3,q) pencilインスタンスの直線交叉スペクトル定理（全称証明）: c(ℓ)=|ℓ∩B| は q−1 が1本、q−k と k が各 q 本、残り全て 1。K1502 の hist 対称性 hist[t]=hist[q−t] が系として全称証明される"
kind: proposition
status: proved
topics: [geometry, search-methods, verification, certificates]
aliases: []
relations:
  - {type: extends, target: K1502, note: "K1502 の限界「|ℓ∩B| 分布の対称性は観察・未説明」を解決。系2 として hist[t]=hist[q−t] (2≤t≤q−2) が全称証明された（through-r bin（値 q−k）と through-x0 bin（値 k）が各インスタンスちょうど q 本ずつという機構）。系3 で signature(k)=signature(q−k) も証明（q=5:2種・q=7:3種・q=8:4種の per-set 観察を説明）。系4 で q=2 sharp（K1502 系A）も再導出"}
  - {type: extends, target: K1490, note: "K1490 pencil構成の直線交叉構造の完全決定。上界 q−1（K1502）の達成局面が列挙され、c=q−1 は span(r,x0) ちょうど1本・c=q−k は r を通る残り q 本・c=k は x0 を通る残り q 本・残り NL−2q−1 本は c=1"}
  - {type: related, target: K1499, note: "族インスタンスの構造補題。K1499 の A∪M 分解（F1–F7）と K1502 の A/M純粋性を前提に用いる。a_k（k別0含有distinct集合数）の値 q=5..9 を適合表で新規に決定"}
  - {type: extended_by, target: K1504, note: "次課題「a_k の閉式」が K1504 で解決。結果は予想と異なる形: 個別の a_k は存在せず、K1504 定理A（root-swap complement duality: B(r,x0,S)=B(x0,r,F_q∖S)・対合）により全 distinct 集合が param k と q−k の両方の生成タプルを持ち a_k=a_{q−k}（同一集合）。本項の hist-fit 値（「a_k 和」と表記）はクラス計数 b_{k,q−k}=a_k=a_{q−k} の解釈に修正（数値は不変）。接続節の a_k↔n_i 写像も n_i^{(c)} クラス細分とクラス別恒等式 Σ|O_i|n_i^{(c)}=b_c·C(K−1,2) として実現（q=5/q=7 全軌道 EXACT）"}
artifacts:
  - {path: research/experiments/w42-spectrum-theorem-20261201/w42-PROOF.md, role: proof, note: "完全証明: 補題S1（span(r,x0)は常にt.i.）・S2（through-r spectrum: 1本q−1+q本q−k）・S3（through-x0のq本は全m_hに各1点）・S4（2本のmに当たる直線はx0を通る）・S5（計数: q(q+1)本/m_i、q²本シングルトン）・定理・系1–5"}
  - {path: research/experiments/w42-spectrum-theorem-20261201/README.md, role: manifest, note: "再現手順・結果表・sha256・開示（sandboxリセット後の再列挙）"}
  - {path: research/experiments/w42-spectrum-theorem-20261201/persetall.js, role: verifier, note: "0含有distinct族集合のper-set交叉ヒストグラム署名完全走査器"}
  - {path: research/experiments/w42-spectrum-theorem-20261201/outputs/perset_q5.txt, role: data, note: "q=5 完全走査: signature ちょうど2種 {1:145,2:5,3:5,4:1}×8700 と {1:150,4:6}×725（予測と完全一致）"}
  - {path: research/experiments/w42-spectrum-theorem-20261201/outputs/perset_q7.txt, role: data, note: "q=7 完全走査: ちょうど3種（×107800/64680/2695、予測と完全一致）"}
  - {path: research/experiments/w42-spectrum-theorem-20261201/outputs/spectrum_fit_global.txt, role: data, note: "q=2..9 の global 厳密適合（出版 w41 linecheck hist 使用、a_k 和は全て整数・residual なし）"}
  - {path: research/experiments/w42-spectrum-theorem-20261201/outputs/perk_q5_q7.txt, role: data, note: "k別インスタンス総数の再列挙実測（= per root (q²+q)C(q,k)）と 0含有インスタンス数"}
  - {path: research/experiments/w42-spectrum-theorem-20261201/outputs/sha256_w42.txt, role: data, note: "sha256"}
---

# W(3,q) pencilインスタンスの直線交叉スペクトル定理

## 命題（全称・PROVED）

任意の素数冪 q、任意の K1490 pencilインスタンス (r, x0, T_1..T_k)（1 ≤ k ≤ q−1）に対して、t.i. 直線 ℓ の交叉値 c(ℓ) = |ℓ∩B| の分布は:

- **c = q−1: ちょうど1本**（span(r,x0)。⟨r,x0⟩=0 より常に t.i.（補題S1））
- **c = q−k: ちょうど q 本**（r を通る t.i. 直線から span(r,x0) を除いたもの。ℓ⊆Π_r、M∩ℓ=∅、A∩ℓ = ℓ から r と T_i∩ℓ（x0∉ℓ なら相異なる k 点）を除く）
- **c = k: ちょうど q 本**（x0 を通る t.i. 直線から span(r,x0) を除いたもの。**全ての** m_h\{r} にちょうど1点ずつ当たる）
- **c = 1: 残り NL−2q−1 本**（A側 + m_i に1本だけ当たる M側シングルトン kq² 本）

検算: 本数の和 = NL、交叉値の和 = |B|·(q+1)（点線入射）。証明は Sp(4,q) の直交ペア推移性で r=e0, x0=e3 に正規化し、T_i = span((a_i,1,0,0), e3)、m_i = span(e0,(0,0,1,−a_i)) の明示座標で完結（補題S1–S5）。

## 系

- **系1**: per-instance の交叉ヒストグラムは (q,k) のみで決定: {q−1:1, q−k:q, k:q, 1:NL−2q−1+q·[k∈{1,q−1}]}。
- **系2（K1502 の観察の解決）**: 全体 hist は 2≤t≤q−2 で hist[t]=hist[q−t]（両 bin が各インスタンス q 本ずつ。端点 t=1, q−1 は非対称）。q=5 の 43500/43500、q=7 の回文、q=9 の 6055560/9083340/9083340/6055560 を完全説明。
- **系3**: signature(k)=signature(q−k)。distinct signature 数 = 分割 {k,q−k} の数（q=5:2, q=6:3, q=7:3, q=8:4）。
- **系4**: q=2 は全 bin が c=1 に退化（K1502 系A sharp の再導出）。
- **系5**: c=q−k bin（r側）と c=k bin（x0側）の双対性（m_i = T_i^⊥ の構造的双対）。

## 現在の根拠

- w42-PROOF.md: 全称証明（座標計算完結、場合分れなし）。
- per-set 完全走査: q=5（X=9,425、signature ちょうど2種・個数まで予測と一致）、q=7（X=175,175、3種・一致）。keys0 は w39gf.js（出版コード）による再列挙（blocking 全件 bad=0、X は出版値と一致）。
- global 厳密適合: 出版 w41 linecheck hist（q=2,3,4,8,9）が予測式と residual なしで一致。導かれる a_k 和: q=4: a_2=1140, a_1+a_3=304; q=5: a_1+a_4=725, a_2+a_3=8700; q=7: 2695/64680/107800; q=8: 4544/143136/178920/286272; q=9: 7209/288360/672840/1009260（全て整数、和=X）。
- perK: k 別インスタンス総数 = per root (q²+q)·C(q,k) を q=5/q=7 で実測確認。

## 限界・未検証

- 族インスタンスへの定理（分類予想は不使用）。0含有 distinct 集合での per-set 検証は点推移性により同型類を被覆。
- 【K1504で解決済み】a_k（k 別 0含有 distinct 集合数）の閉式: 個別の a_k は存在しないことが K1504 定理A・系A1 で証明された（全 distinct 集合が param k と q−k の両方を持ち a_k=a_{q−k}・同一集合）。本項の hist-fit 値はクラス計数 b_{k,q−k} で、K1504 が閉式（b_{1,q−1}=q²(q²+q−1)、b_{k,q−k}=(q²+q)(q²+q−1)C(q,k)、b_{q/2}=…C(q,q/2)/2）を導出し q=3..9 の全数値と一致。「k と q−k の分離不能」の正体はこの双対性だった。
- q=8/q=9 の per-set 署名走査は未実施（sandbox リセットで q=8 の走査結果を喪失。global 適合で検証代替。q=9 は計算量約1.98M×820）。
- 11×11標準空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class は全時点UNKNOWN・verdict不消費。

## 接続

- 【K1504で解決済み】a_k の閉式と a_k↔n_i 写像は K1504 で完了（クラス細分 n_i^{(c)}、クラス別恒等式 Σ|O_i|n_i^{(c)}=b_c·C(K−1,2)、q=5 は 9/9・q=7 は 11/11 軌道で出版 n_i と完全一致・恒等式 EXACT）。次は q=11, 13 での軌道表検証（長期レーン規模）と、K1504 が予測する X(11)=17,515,355 の列挙照合。
