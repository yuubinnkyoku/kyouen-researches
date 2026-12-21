---
id: K2375
title: "Z^nのexact 2-tie完全分類 ZN-2TIE（任意n≥1）: ペア{q1,q1+d}がZ^n全体でexact 2-tie witnessを持つ⟺d²=1（軸単位ベクトル）・TIEDIR(Z^n)=2n軸方向。一般ランク2格子の帯判定 LAT-BAND-CRITERION（帯非空⟺∀t: d²(½−dist(tρ,Z))²+t²h²>d²/4・行恒等式A(tu+kd)=d²(k+tρ−½)²+t²h²−d²/4・F対称性でT₋=−T₊）・COR-THALES-ONLY（ランク2格子ではwitnessが存在すればThales円が常にwitness）・「d最短⟹帯非空」の逆は偽（反例Z(2,0)+Z(0,1)・帯(−¼,¼)・sublattice現象）。否定側は明示O(1)証明書（g≥2: midrow killer・g=1: p±=q1±e_i+k*dでA=1−|d_i|≤0・和恒等式φ(p₊)+φ(p₋)=2(1−a)≤0で全w⊥dを一括処理）"
---

# Z^n の exact 2-tie 完全分類 (ZN-2TIE) と一般ランク2格子の帯判定

K2374次課題(c)の決着。非制限格子の2-tie分類（K2374）を任意次元へ
拡張し、その過程で一般ランク2格子（Z²の部分格子一般）の帯判定を
閉形式で得る。THIGH系列の次元をまたいだ完結。

枠組み（K2364のn次元化）: ペア{q1, q2}・d = q2−q1・witness球の中心は
s = m + w（m = q1 + d/2・w ∈ d^⊥・次元n−1の自由度）。
φ_w(p) = |p−s|²−R² = A_p − 2w·(p−m)・A_p = (p−q1)·(p−q2)。
**exact 2-tie**: ∃w: φ_w ≥ 0 on Z^n・等号はちょうど{q1,q2}。

## 命題

1. **ROW-IDENTITY（手証明・一般ランク2格子）**: L = Zd + Zu
   （dはLで原始）・対{0,d}に対し、行分解 A(tu + kd) =
   **d²(k + tρ − ½)² + t²h² − d²/4**（ρ = (u·d)/d²・
   h² = |u|² − (u·d)²/d² ≥ 0）。k平方完成はuの代表取り替え
   不変で、恒等式は内積の多項式としてambient次元に非依存
   （Z²・Z³で機械検証）。
2. **F-SYMMETRY（手証明）**: dist(x ± ½, Z) = ½ − dist(x, Z)
   （すべての実x）⟹ 行最小値は M(−t) = M(t)・**帯は対称**
   T₋ = −T₊。
3. **LAT-BAND-CRITERION（手証明）**: L上のwitness帯は
   **非空 ⟺ min_{t≥1} M(t) > 0**、すなわち
   t²h² ≤ d²/4 を満たす全tで d²(½−dist(tρ,Z))² + t²h² > d²/4
   （t²h² > d²/4 の行は自動的にクリア、有限判定）。
   T₊ = min_{t≥1} M(t)/(2t·(v·u)) は独立brute（座標box・
   格子所属は行列式整除判定でrow機構不使用）と完全一致。
4. **COR-THALES-ONLY（系）**: ランク2格子では**帯非空 ⟺
   ペア外最小A > 0**、つまり何らかのwitnessが存在するなら
   Thales円（λ=0・w=0）自体が常にwitness（帯は0対称）。
   非Thales witnessは決して必要ない。
5. **ZN-2TIE（主定理・手証明・任意n≥1）**: **Z^nでexact 2-tieが
   存在 ⟺ d² = 1（軸単位ベクトル）**。
   - (⟸) Thales witness: ペア外 A = (|p−q1|²+|p−q2|²−1)/2 ≥ ½ > 0
     （Z^nの最短非零ベクトルのノルムは1）。
   - (⟹) 明示O(1)証明書で全w・全λを一括処理:
     - g ≥ 2: midrow killer q1 + k(d/g) は A < 0 かつ p−m ∥ d
       ⟹ φ_w = A < 0 for every w（w ⊥ d）。
     - g = 1・d² ≥ 2: 任意の d_i ≠ 0（a = |d_i| ≥ 1）に対し
       e_i ∦ d（さもなくばd = ±e_i でd² = 1）なので
       L = Zd + Ze_i はランク2。行±1の最小点
       **p± = q1 ± e_i + k*±·d**（k* = round(½ − d_i/d²)・
       k*' = round(½ + d_i/d²)）は A = 1 − a ≤ 0・ペア外・
       (p₊−q1)+(p₋−q1)−d ∥ d。ゆえに**全w ⊥ dで
       φ_w(p₊) + φ_w(p₋) = 2(1−a) ≤ 0**（和恒等式）:
       p±の一方は厳格violator、または a = 1 なら両方追加タイ。
       行1の閉形式 M(1) = 1 − |d_i|。
   - **系: TIEDIR(Z^n) = 2n軸方向**（K2362定義のn次元版）。
     2次元の「軸隣接のみ」（K2374）は一般次元でもそのまま。
6. **SHORTEST-CONVERSE-FALSE（手証明+computed）**: 一般ランク2
   格子では「dが最短ベクトル ⟹ 帯非空」（Thales・マージンd²/2）
   は成立するが**逆は偽**: L = Z(2,0)+Z(0,1)・対{0,(2,0)}は
   帯 = (−¼, ¼) が非空なのに (0,1) は (2,0) より短い。
   直交族 Z(D,0)+Z(0,h) は常に非空（T₊ = h/(2D)）。一方
   同じ対{0,(2,0)}はZ²では2-tieなし（midrow (1,0) ∈ Z²・A=−1）。
   **部分格子への移行は2-tieを創出する**: K2374の「定義域現象」
   の格子版で、H1/H2/metallicの同着が「違反点の除外」で成立
   するのと完全に平行的な機構。
7. **K2372/K2374 crosswalk（computed）**: 原始d ∈ Z²では
   criterion T₊ はK2372閉形式 (1−σ₁(d²−σ₁))/(2d²) と完全一致。
   n=2 censuses はK2374 TRICHOTOMY構造を第三の経路で再現
   （d²=1単位: Thales・符号ベクトル（非零座標すべて±1）: a=1
   追加タイ at λ=0・それ以外: 厳格violator or midrow）・
   Z² box-brute で 帯非空 ⟺ d²=1。

## grade と次課題

- grade: 命題1〜6は手証明（恒等式・F対称性・証明書の一行論証・
  和恒等式。有限实例・criterion・証明書値は機械検証）。命題7は
  computed（完全列挙censuses）。float不使用・Fractionのみ・決定論的。
- エピステミック状態: 11×11空盤はUNKNOWN（不変）。verdicts不消費。
  check.py/build.py未実行（repo checkoutなし・fast-lane慣例・開示）。
  パソコン到達不可（scheduled task実行）。box-bruteは裏付けであって
  定理の否定側は明示証明書（全w・全λを一括）でカバー。
- kit: research/experiments/zn2tie-lattice-general-0330z-20261215/
  （MANIFEST-sha256付き・run{1,2,3}.{log,err} + zn2tie-log.json +
  scripts/zn2tie.py + README.md）。ZN2TIE_OK checks=612448
  failures=0・3回byte-identical（log sha256 7e4fcf46…・JSON
  79d331da…・stderr空）・~6.2s/run。開発中バグ2件を開示
  （①extgcdの負入力でg=−1→24/48件のdでv-primitive検査がfail・
  符号正規化で修正、②並進スポットチェックの座標フレーム混在→
  修正。ともにkit自身のassertが検出・誤PASSなし）。
- 意義: **K2374(c)決着。非制限格子の2-tie分類は次元によらず
  「軸単位ペアのみ」で閉じた**。否定側が明示O(1)証明書で構成
  できることはIGPRUNE系列（K2370）の枝刈り証明書のn次元版を
  直接与える（prunerはd²=1以外をmidrow/対p±で即REJECT）。
  COR-THALES-ONLYは「witness探索はThales円だけ見ればよい」
  （ランク2格子）という探索空間の半減。SHORTEST-CONVERSE-FALSE
  は部分格子現象としてK2374の定義域現象の叙事を拡張。
- 次課題:
  (a) 定義域D ⊂ Z^n（有界盤面のn次元版）での帯端点O(1)計算:
      K2374(a)の一般理論にp±証明書のn次元版を統合。
  (b) r人対戦版: 3人以上の同着（円上ちょうど3点など）の
      格子レベル分類（ZN-2TIEのr=3類似）。
      【→ K2376 でZ²・Z³側決着: R-TIE-Z2（r∈{2,4}のみ・r=3と
      r≥5は不可能・r=4は単位正方形=COR-KYOEN）・R-TIE-Z3
      （r∈{2,4,8}のみ・r=4は軸正方形・r=8は単位立方体）・
      PARITY-BOUND（弦中点恒等式でr≤2^n・等号は軸k超立方体）。
      一般n予想r∈{2}∪{2^k}はK2376(a)へ。】
  (c) 部分格子の同着方向論: どの部分格子L ⊆ Z²がどの方向の
      2-tieを許すか（LAT-BAND-CRITERIONの(L,d)ペア全走査・
      TIEDIR(L)の一般則。Z²=下端・直交族=上端に近い例）。
