---
id: K2367
title: "tie-pair λ帯証明書エンジン TIECERT: 一般ペア{q1,q2}×有理λ×定義域非依存（disk identity A−2λB・行パラメータ化と実窓/境界窓・帯端点T±のO(1)計算・g≥2 midrow違反）。K2364/K2366機械結果の完全再現検証（X1-X3）と11×11盤面census（B1-B3）: ORIGIN-EDGE率は盤面で極小・λ₀-MARGIN則は1364/7260でmetallic domain特有と実測確定・盤面では行証明は点評価の約1.47倍。K2364 次課題 (d)・K2366 次課題 (d) 決着"
---

# tie-pair λ帯証明書エンジン (TIECERT)

K2364 次課題 (d)（F(a,b) 証明書の 11×11 長期レーン実装）と
K2366 次課題 (d)（帯端点判定の同時実装）の決着。一般の格子ペア
{q1, q2} ⊂ Z² と任意有理数 witness shift λ に対する exact 2-tie
証明書エンジン。定義域はパラメータ化（metallic half-plane H と
box の両方で動作・定義域非依存）、算術は float 不使用
（Fraction + Q(√D)）。既出版の K2364（tm2-log.json）・K2366
（band-log.json）機械結果を一般エンジンで完全再現検証した後、
11×11 盤 {0..10}² 全 7260 ペアの band census を新規実施。

## 命題

1. **DISK IDENTITY（恒等式・part A で機械検証）**: どの p ∈ Z²、
   λ に対しても |p−s|²−R² = A_p − 2λB_p（d = q2−q1、
   v = (−d_y, d_x)、m = (q1+q2)/2、A_p = (p−q1)·(p−q2)、
   B_p = v·(p−q1)、s = m+λv、R² = d²/4+λ²d²）。
   {q1, q2} が定義域 D 上 shift λ で exact 2-tie ⟺ q1, q2 ∈ D かつ
   他の全 p ∈ D で A_p − 2λB_p > 0。**K2364 定理A の
   F(a,b) = 4A_p + (d²+16)(a−1) は λ = λ₀ = −(d²+16)/8・
   B_p = a−1 の特別ケース**（F ≥ 0 ⟺ disk identity ≥ 0、
   strict の区別は符号側）。
2. **ROW PARAMETERIZATION + 窓（構造定理・part A で機械検証）**:
   B_p は t ∈ gZ（g = gcd(d)）を走り、行 t 上の A_p は整数2次式。
   行の（制約なし）実数最小値はちょうど t²/d² − d²/4（恒等式）。
   disk 内の点を持つ行は実窓
   [d²(λ−√(λ²+¼)), d²(λ+√(λ²+¼))] に限る（surd floor で整数化）。
   片側定義域（metallic H）では行の放物線頂点が実境界より上の行が
   境界窓（t の QS-2次不等式）でさらに除外される。行ごとの
   feasible 格子最小値は O(1)（頂点近傍+端点）なので、帯端点
   T₋ = max{A_p/2B_p : B_p < 0}（原点 seed）、
   T₊ = min{A_p/2B_p : B_p > 0}（φ₊ 打ち切り）と disk 列挙が
   巨大 metallic instance でも数行で完結する（disk 全走査再実行
   を不要にする構造改善）。
3. **MIDROW（g ≥ 2 の普遍違反）**: g ≥ 2 のとき中間線分点は
   A < 0、B = 0 で全 witness disk の厳密内側に入る。よって
   ペアを含む凸定義域では帯は空（11×11 盤面の全 g ≥ 2 ペア
   2768/2768 で実測確認）。
4. **X1/X2/X3 再検証（computed・完全一致）**: 一般エンジンが
   K2364 の 22 brute instance（ties/violators 両リスト）、
   K2366 の 180 band 行（t_low/t_high/nonempty/lam0_in/margin、
   mirror amax_hi 44 行含む）、K2366 の 350 disk-scan 行
   （verdict 350/350、complete 328 行は tie/strict 数まで一致、
   incomplete 22 行は O(1) witness 直接検証）をすべて再現。
   既出版結果に対する第三の独立実装による完全再現検証。
5. **B1 盤面 census（computed・新知見）**: 11×11 盤 {0..10}² の
   全 C(121,2) = 7260 ペア。g = 1 は 4492 ペア（band 非空 220、
   λ₀ ∈ band 20、いずれも det ≥ 0 ペアのみ: pos 10/1968・
   zero 10/299・neg 0/4993）。g ≥ 2 は 2768 ペア全て midrow
   違反。margin > 0 は 5912 ペア。
6. **B2 λ₀-MARGIN 則の反実証的観測（computed・新知見）**:
   ORIGIN-EDGE（原点が帯端を束ねる）は盤面では極小（T₋ 側
   2/4993、T₊ 側 1/1968）。恒等式 λ₀−(−q1·q2/2) = margin/2 は
   常に成立するが、「λ₀ ∈ band ⟺ margin > 0」は盤面では
   **1364/7260 (= 31/165) しか成立しない**。K2366 命題3 の
   λ₀-MARGIN 則は原点が下端を普遍に束ねる metallic domain 特有
   の法則であり、11×11 盤面では成り立たない（domain 依存性の
   実測確認）。盤面での証明書は帯端点の直接計算が必須。
7. **B3 コスト測定（computed）**: 303 ペアの固定サンプルで
   engine verdict == brute verdict 303/303。評価回数は
   engine 53999 evals（15706 行）vs brute 36663 evals、比
   4909/3333 ≈ 1.47。**有界盤面では行証明は点評価より高コスト**。
   行証明の価値は (1) 証明書の独立性（定義域非依存・float
   不使用）、(2) 非有界 domain での O(1) 帯端点判定、
   (3) nearest-lattice 解析での対象ペア事前判定。

## gradeと次課題

- grade: 命題1-3 は恒等式・構造定理（手証明、全恒等式は part A で
  機械検証）。命題4 は既出版機械結果の独立再現検証（computed）。
  命題5-7 は 11×11 盤面の新測定（computed・完全列挙）。
  float 不使用（Fraction + Q(√D)）。
- エピステミック状態: 11×11 空盤は UNKNOWN（不変）。verdicts
  不消費。check.py/build.py 未実行（repo checkout なし・慣例開示）。
  パソコン到達不可（scheduled task 実行）。
- kit: research/experiments/n11-tiecert-fab-band-0155z-20261215/
  （MANIFEST-sha256 付き、run{1,2,3}.{log,err} +
  tiecert-log.json + scripts/tiecert.py +
  scripts/expected_metallic.json + README.md）。
  TIECERT_OK checks=32958 failures=0、3回実行 byte-identical
  （out JSON の sha256 一致・stderr 空）、~6-7s/run。
  開発中バグ3件を開示・修正済み: (i) QS.sign の符号ケース漏れ
  （x>0, y<0）、(ii) Board.brange の下端計算誤り
  （−(c0 // dc) ではなく ⌈(0−c0)/dc⌉）、(iii) mirror amax_hi の
  固定オフセット変換を (e1,e2) 座標への直接求解に修正
  （a = det(p,e2)/det(e1,e2)、b = det(e1,p)/det(e1,e2)）。
  3件とも kit 自身の交叉検証パート（X1-X3・Board(6) brute
  selftest）が検出。
- 長期レーンへの接続: 任意候補ペアの witness 可否が (a,b) 座標で
  O(1) 判定できる証明書の基底が確立した。ただし B3 の測定どおり
  11×11 有界盤面での全ペア走査は brute がむしろ安価（約1.47倍）。
  実用上の価値は df-pn/coordinator の枝刈りでの対象ペア事前判定
  （g ≥ 2 は即座に帯空、g = 1 は実窓+境界窓で数行）と、
  非有界 domain への拡張性。
- 次課題:
  (a) 【→ K2368 で決着】B1 の 220 非空帯ペアの分類: どの点が各
      端点を束ねるか、盤面での ORIGIN-EDGE の代替構造（辺・角・
      対角線近傍の幾何的分類）。→ 非空帯はちょうど隣接ペア
      （d² = 1）220 で binder は常に垂直単位隣接点
      （(|ξ|,|η|) = (½,1)、辺・角・対角線構造なし）、
      ORIGIN-EDGE は原点自身が隣接点/Thales blocker の 3 ペア。
      BBOX-EMPTY + UNIT-BAND による閉形式（本項目 B1/B2 全数値の
      導出を含む）。
  (b) 【→ K2368 で O(1) blocker 枝刈りを確立・→ K2370 で実効測定を決着】
      engine を df-pn / coordinator の枝刈りに組み込む際の
      interface 設計（candidate pair → band → λ 選択 →
      証明書出力）。どの探索局面で 2-tie 枝刈りが実効的に
     効くかの測定を含む。→ bbox閉定義域では g ≥ 2 は線分中間点・
      g = 1・d² ≥ 2 は ≤4 bbox blocker の所属検査のみで reject
      （全盤面 7040/7260 ペアを各 ≤5 検査で）、d² = 1 は帯
      (−½,½) で λ = 0 witness。in-game 部分集合定義域での
      実効測定は K2370 で決着: 229 合成局面・568,836 ペアで
      reject 74.7%・false reject/avail 0・pipeline/naive 19.6%
      （交叉 ≈ 90% fill）・連続空領域では 0.022 でほぼ完全。
      実 df-pn 探索局面での測定は残り。
  (c) 【→ K2368 で bbox閉側を決着・一般条件は残り】λ₀-MARGIN
      則の成立条件の理論化: 原点 E-論法が成立する domain の
      特徴づけ（K2366 次課題 (c) の一般化と接続）。→ bbox閉
      定義域では λ₀ ∈ band は縁現象（B < 0 側が空）で margin
      と無関係、原点 binder ⟺ 原点が幾何的に隣接点/blocker。
      一般 domain の特徴づけは残り。
