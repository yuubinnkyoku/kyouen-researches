---
id: K1748
title: 二値超立方体の共円4点容量 a(6)=15（2系統の独立完全探索で決定）、分割上界 a(d+1)≤2a(d)、a(7)≥24・a(8)≥32
kind: proposition
status: computed
topics: [circle-4, hypercube, sidon, capacity, higher-dimension]
aliases: [a(6)=15, hypercube Sidon a6, splitting bound a(d+1)<=2a(d), a(7) at least 24]
relations:
- type: depends_on
  target: K1742
  note: 命題C/D（共円4点=共面4点=Z^d-Sidon）とa(d)表・計数上界を引用。本項目はその繰越課題 a(6)∈[12,27] を解決
- type: related
  target: K0526
  note: a(3)=5（共面版）は本実験の較正値の一つ
- type: related
  target: K0714
  note: a(4)=7（共面版）は本実験の較正値の一つ
artifacts:
- path: research/experiments/hypercube-sidon-a6-20261206/README.md
  role: proof-note
  note: a(6)=15の2系統決定、分割上界の証明、検証スタックV1-V8の説明
- path: research/experiments/hypercube-sidon-a6-20261206/scripts/bb3.js
  role: code
  note: 系A: 差分クラスB&B（xor簡約+最小重みw枝分かれ+軌道代表+4上界+最小次数分支）
- path: research/experiments/hypercube-sidon-a6-20261206/scripts/twohalf.js
  role: code
  note: 系B: two-half分解（S_5標準形Bの全列挙+ΔB回避T探索）。系Aとコード・分解を共有しない
- path: research/experiments/hypercube-sidon-a6-20261206/scripts/verify_independent.py
  role: verifier
  note: V1-V7: Python独立再計算（a(1..5)・dec(a+1)不成立・witness対和検証・対称性不変性・被覆性全数検証）
- path: research/experiments/hypercube-sidon-a6-20261206/scripts/sa.js
  role: code
  note: 焼きなまし（衝突ペナルティ）。a(7) 24点・a(8) 32点witnessの発見器
- path: research/experiments/hypercube-sidon-a6-20261206/output/dec16_bb3_w1.json
  role: data
  note: 系A w=1枝の完走（41,709,326ノード・witness 0）
- path: research/experiments/hypercube-sidon-a6-20261206/output/twohalf_dec16.json
  role: data
  note: 系B 完走（標準形B 11,312個すべて不成立・182,845,523ノード）
- path: research/experiments/hypercube-sidon-a6-20261206/output/dec15_witness.json
  role: data
  note: a(6)=15 witness（bb3 dec-15・23ノード）
- path: research/experiments/hypercube-sidon-a6-20261206/output/sa_d7_32.json
  role: data
  note: a(7)≥24 witness（対和直接検証済み）
- path: research/experiments/hypercube-sidon-a6-20261206/output/sa_d8_51.json
  role: data
  note: a(8)≥32 witness（対和直接検証済み）
- path: research/experiments/hypercube-sidon-a6-20261206/output/verify_independent.json
  role: data
  note: V1-V7 全PASS記録
- path: research/experiments/hypercube-sidon-a6-20261206/output/determinism_record.json
  role: data
  note: 再走一致（modulo elapsed_s）・w1/w2走間ノード数完全一致・dec-16総ノード数82,734,809
- path: research/experiments/hypercube-sidon-a6-20261206/output/split_lemma_check.json
  role: data
  note: 分割上界の機械検証（d=4/5全最大集合・witnessの全座標分割で0違反）
- path: research/log/2026-12-06-hypercube-sidon-a6.md
  role: log
  note: 新規性確認・実施内容・限界の記録
scope: >-
  二値超立方体 {0,1}^d の共円4点ゲーム容量 a(d)（K1742 命題C/Dにより Z^d-Sidon (B_2) 集合の
  最大サイズと一致）のうち、a(6)=15 の有限完全決定（2系統独立・総計約2.65億ノード）、
  分割上界 a(d+1)≤2a(d)（全称証明）、a(7)∈[24,30]・a(8)∈[32,60] の区間更新
  （下界は検証済みwitness・上界は分割補題）、d=4/d=5 の最大Sidon集合計数（240/192・全数）。
  a(7) の厳密化は未解決。
---

## 命題

1. **a(6) = 15**（有限完全決定）。下界は15点witness、上界は「16点Sidon集合は
   {0,1}^6 に存在しない」の2系統独立な完全探索による証明。
2. **分割上界（全称）**: a(d+1) ≤ 2a(d)（d ≥ 1）。系として a(7) ≤ 30、a(8) ≤ 60、
   a(d) ≤ 15·2^(d−6) (d ≥ 6)。この上界は計数上界 ⌊(1+√(8·(3^d−1)/2+1))/2⌋ を
   7 ≤ d ≤ 12 で改善する（d ≥ 13 では計数上界が優る）。
3. **区間更新**: a(7) ∈ [24, 30]、a(8) ∈ [32, 60]（下界は検証済みwitness）。
4. **計数（有限全数）**: {0,1}^4 の最大7点Sidon集合は240個、{0,1}^5 の最大12点Sidon集合は192個
   （対称性簡約なし）。

## 証明

a(6) の上界: 系A（bb3）はxor平行移動で0∈Sとし（対差への座標別符号反転作用によりSidon性保存）、
S∖{0} の最小ハミング重み w=1..6 で枝分かれし（標準点 canon(w)=(1<<w)−1 を含むと仮定してよい）、
第2点を Stab(canon) の軌道代表に制限して、差分クラス（364類）上のB&Bを完走した
（上界: alive計数・予算 m(m−1)/2≤364・D-bound t≤⌊D/k⌋・強両立グラフの貪欲彩色。
 総計82,734,809ノード・witness 0）。系B（twohalf）は最上位ビットで S=B∪T（B∋0）に分解し、
条件が (i) B は Z^5-Sidon、(ii) T は Z^5-Sidon、(iii) T の全対差ベクトルが
ΔB={b−b′: b≠b′∈B} を回避、に分解することを用い（(iii)は交叉差の全相異と同値）、
S_5標準形のB 11,312個すべてについて b+|T|≥16 を完全否定した（182,845,523ノード）。
両系はコード・分解・言語レベルで独立（系Bは系Aの対称性簡約のうちxor平行移動のみを共有し、
その妥当性はV6・V7で別系統検証）。

分割上界: S ⊆ {0,1}^{d+1} を任意の座標 c で分割し、B=S∩{x_c=0}、T=S∩{x_c=1} とし、
座標 c を落として d 次元ベクトルとみる。B 内の対和の一致はそのまま Z^{d+1} 内の一致を
与えるので B は Z^d-Sidon、同様に T もそうである。よって |S|=|B|+|T| ≤ 2a(d)。

a(7)・a(8) の下界は対和直接検証済みのwitnessによる。

## 根拠と限界

- a(6)=15 は2系統の独立な有限完全探索による決定。較正: 両系とも a(1..5)=2,3,5,7,12 を再現。
  Python独立検証器（JSとコード非共有・対和直接判定・対称性簡約なし）が a(1..5) と
  dec(a(d)+1) の不成立を再計算し（V1）、witness 4件の対和直接検証（V2）、xor平行移動・座標置換の
  不変性を d=4,5,6 各300試行で検証し（V6）、bb3の対称性スキームが d=4 の全240個・d=5 の全192個の
  最大集合を被覆することを全数確認した（V7）。分割補題は全最大集合の全座標分割で0違反（V8）。
  決定性: 再走は elapsed_s を除き全フィールド一致、w1/w2は独立2走でノード数完全一致。
  陽性対照: 両系とも target=15 ではwitnessを発見する。
- a(6)=15 は有限盤 {0,1}^6 への完全主張であり全称定理ではない。円4点ゲームとの等価性は
  K1742 命題C/D（全称証明）に依存。
- a(7)∈[24,30]・a(8)∈[32,60] の下界はヒューリスティクス発見・検証済みwitnessに基づく。
  a(7) の厳密化には {0,1}^6 側のSidon部分集合の全数が大きく（0を含むものだけでも本実験の計数
  手法では d=6 で実行時間超過の見込み）、two-half系の d=7 拡張は別課題。
- 240/192・1,081,473 は対称性簡約なしの有限全数列挙。

## フォローアップ（2026-12-08・K1838）

- 繰越課題「d=6 の15点集合の個数」は K1838 で解決: 0含有 15点 Sidon 集合は N0=4730850 個、
  対称性簡約なしの総数は TOTAL = 64×N0/15 = 20184960 個（有限完全計数・1953サブジョブ完走・
  軌道恒等式 TOTAL=(2^d/target)×N0 による変換・d=4/d=5 で出版値 240/192 を再現）。
- 「0を含むものだけでも本実験の計数手法では d=6 で実行時間超過の見込み」は過大評価と判明:
  exactly-once (w,p,r) 分割（最小ハミング重み・その重みの最小番号・残りの最小番号）により
  2コア約2時間で全数計数が完走した。two-half 系の d=7 拡張に必要なサイズ別 0含有計数は
  K1838 の計数器の拡張で見通しが立つ。
