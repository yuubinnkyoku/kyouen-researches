# 2026-12-27 0505z fast lane: PRE-MERGE COMPLETE 発見セッション

## 選定

最新main確認: 0445z lane が K3510 MERGE-GENERAL (conjecture・Scope Theorem proved) を
出版済み。残ギャップは「pre-merge行 z=s の構造」(PM-EXACT-IF-1 と far-2二分法の全称化)。
K3509/K3510 キット (engine.js/vtoken.js/cf.js) を main から取得し sha256 照合
(MANIFEST 3件完全一致) して開始。

## 発見の経緯

1. **子merge帰着の発見 (最初の30分)**: pre-merge行 (R;X;s) の A/B 子は
   それぞれ sum s-1・z>=s なので merge 領域に入り、v の高レジーム (z>=x+1) が
   z 非依存なことから全 A/B 子が同値 c_s(R-1)=v(s-1,s,R-1) に崩壊する。C子は行 s-1
   に行く。よって行 z>=s 全体が h_z(R)=mex{c_s(R-1), 1 XOR h_{z-1}(R-1)} という
   universal 再帰で、初期条件は行 s-1 (rho) のみ。
   - 最初の検証 (test-rowuniv): has-1 の pre-merge 行は全X一致 (492族) を確認。
   - ただし最初に立てた予測再帰 (C子を 1 XOR h_s(R-1) と誤記述) は偶数sで不一致 →
     デバッグ (debug-children) で C子が行 s-1 に行くことを確認し修正。
2. **far-zone law**: R>=M+1 では c=(s-1)%2 一定なので、mex の5場合分け (w=c̄, 1⊕c̄,
   2, 3, >=4) が全部手計算で閉じ、h∈{PM,2}・=2⟺rho(R-1)=(s-1)%2 が従う。
3. **census-main (s=3..14 全X)**: (a) far-2 ⟺ rho(R-1)=(s-1)%2 が全Xで違反0
   (lawBad=0)、(b) 1-free も再帰予測と完全一致 (recBad=0)、(c) far-2 個数が
   min(X) で決まることに気づく: s奇 floor(min/2)・s偶 floor((min-1)/2)。
   (9,8)/(9,9) の観測最大4個と整合し、0445z の暫定2トークン読み (y=2→x mod 2個等)
   も全部導出で説明できる (y=6 の「2個」は s偶ケースとの混同と判明)。
4. **PRE-MERGE COMPLETE への統一**: min=1 では K=0、すなわち PM-EXACT-IF-1 がこの
   法則の m=1 特殊例になる。個数・位置 (M+2k 連続) 込めて pre-merge行が (s,min) のみで
   完全決定される。has-1 (min=1) の全X一致はこの法則の帰結。
5. **2形法則 (test-depth→census-main B)**: has-1 の行 s-1 は非全1族共通の1形 +
   全1族 CF(s,s-1,·) の計2形 (s偶では合流して1形)。
6. **NEAR-EQUIV と L1 制約**: 近傍域 [0,M] で PM と一致 ⟺ rho の明示制約 L1(s)。
   手証明の全分岐を D7 で機械照合。定理G (Theorem A 制約の自動充足) で
   MERGE-GENERAL at sum s への帰結を組み立て。下底補題 (行1の普遍値) を手証明。
7. **scope battery**: s=15..18 を census-ext.js で全マルチセット検証
   (0445z Scope Theorem と同一範囲)。1-free 367族中 far-2保有231 = 0445z D3 と
   完全一致。s=19,20 もスポットで外挿成立。
8. **降下の最初の2レベルを手導出** (L1→L2)。一般形は次回レーンの標的。

## 検証

verify.js: D0-D8 + TAMPL 388,252点 bad 0・改ざん5種全検知・2回実行 byte-identical。
census-ext s=15..18: 119,233点 bad 0。spot s=19,20: 262点 bad 0。総約55万点 bad 0。

## 教訓

- (a) 手計算のmex分析は1箇所でも子の読み違えで崩れる (C子の行 s-1 誤り・row1(2) の
  計算誤りを2回やった)。デバッガで子の実際の値を直接見るまで仮説を信用しない。
- (b) bash の background nohup プロセスは次の call までに死ぬことがある
  (census-ext が s=16 で沈黙)。重い計算は foreground + timeout で分割実行。
- (c) 「X非依存性」の検査は行の完全一致でなく「制約の充足」で見る
  (extract-Lk の最初の抽出は bounds の完全一致を比較していて誤検知した)。
- (d) 0445z の far-2 個数の暫定読み (K3502 body から) は正解と1箇所 (y=6) ずれて
  いた。観測からの公式候補は自分の直接censusで必ず再確認する。

## 出版

- kit: research/experiments/premerge-complete-reduction-0505z-20261227/ (13ファイル)
- item: research/knowledge/items/K3511-premerge-complete-reduction.md (status: conjectured)
- log: 本ファイル
- push前最新main再取得でK3511未使用を確認の上 main 直接出版。

11×11空盤UNKNOWN不変・verdicts不消費・全row adoption-pending scratch・
WIN/LOSS adjudicationはchain-owner専権・check.py/build.py未実行 (慣例開示)・PC到達不可 (scheduled task)。
