---
id: K8364
title: "CAPS クロス除数問題 m=4 行: g = NumL_a(t,v)/t^{(M+1)} の構造 — 厳密部分 (整除性の独立再導出・行 0 変化数 var ∈ {0,1} かつ var = 1 ⟺ A_a(v) < 0 の全 M 拡張・g 整数符号の単一交叉・尾部恒等式回帰・5,446 チェック ALL PASS) と根系観測 (実根性は (16,2) から失敗し実根性経由の C2 証明路は閉鎖・複素対の核生成鎖 (16,2) t≈2.07 → (29,2) t≈4.08・実根の 81.6% が有理骨格 j/(v+1) ∪ i/v の 0.05 以内・出口根の線形成長 v=2 傾き≈2.46・v=3 傾き≈6.66) — numpy.roots は悪条件で garbage・mpmath 50 桁必須"
kind: computation
status: verified
topics: [caps-counting-class-theory, cross-divisor-problem, m4-row, g-polynomial, exact-division, row0-variation, sign-a-equivalence, tail-identity, root-system-observation, real-rootedness-failure, complex-pair-nucleation, rational-skeleton, exit-root-growth, mpmath-high-precision, numpy-roots-pitfall]
relations:
  - extends K8363
  - related K8359
  - related K8358
  - related K8362
  - related K8310
artifacts:
  - research/experiments/caps-m4row-g-roots-20261231/README.md
  - research/experiments/caps-m4row-g-roots-20261231/scripts/verify_row0_structure.py
  - research/experiments/caps-m4row-g-roots-20261231/scripts/analyze_roots.py
  - research/experiments/caps-m4row-g-roots-20261231/output/row0_structure_verification.json
  - research/experiments/caps-m4row-g-roots-20261231/output/root_census.json
  - research/experiments/caps-m4row-g-roots-20261231/MANIFEST.sha256
scope: |
  2つの等級を明確に区別する。

  **厳密部分 (有限完全列挙・グリッド v ∈ [2,10] × a ∈ [6,60]・495 案例・
  M ∈ [0,3] を含む全 M)**: 検証器 verify_row0_structure.py (標準ライブラリ
  のみ・厳密 Fraction/整数・浮動小数点なし・fail-closed・決定論的)。
  - S1: 厳密多項式除算 t^{(M+1)} | NumL_a(t,v) (EXT-ZROW K8358 の整除性の
    独立再導出・剰余 0) + 商の 3 点再評価 q·t^{(M+1)} = Num。
  - S2: 行 0 符号列 (k = M+1..a+1) の変化数 var は {0,1} に限り、
    **var = 1 ⟺ A_a(v) < 0**・var = 0 ⟺ A > 0 (A ≠ 0 はグリッドで確認)。
    K8359 G5 (M ≥ 4 限定・全行) の行 0・全 M 拡張。尾部符号 = sign(A)
    (K8359 G5-iii) と C2-ii (行単一交叉) の行 0 版の合流。
  - S3: g の整数点符号 (t ∈ [M+1, a+2]): 先頭 = + (K8362 BFP-ALL)・
    符号変化 ≤ 1・変化は必ず +→− (t 線三位一体 K8359 C1 の差分表範囲
    制限と整合)。
  - S4: d_{a+1}(0,v) = (a+1)!·A_a(v) (K8310 閉形式への独立経路回帰)。

  **観測部分 (mpmath 50 桁・v ∈ {2,3} × a ∈ [6,45]・80 案例・法としては
  未提出)**: analyze_roots.py + output/root_census.json。
  1. **g の実根性は失敗**: 全根実は 24/80 (v=2: a ≤ 15・v=3: a ∈ [7,20])。
     最初の非実根は **(a=16, v=2)**。よって「g 実根 ⇒ Newton 係数符号の
     古典的理論 ⇒ C2-ii」という証明路は閉じた (K8363 ログの次の一手 2 の
     否定的解決)。
  2. **複素対の核生成鎖**: (16,2) で t ≈ 2.069・|im| = 0.117 の対が発生し
     a 増加で |im| 単調増加 (a=30 で 0.502)・実部は 2.069 → 1.947 に漂動。
     第 2 対は (29,2)・t ≈ 4.078・|im| = 0.080 から。v=3 は a=21 が最初。
     根衝突による分岐構造。
  3. **有理骨格追跡**: 実根 1,329 個の 81.6% が
     {j/(v+1) : j ∈ [1,a−1]} ∪ {i/v : i ∈ [1,a−1]} の 0.05 以内
     (N 系 (t1–t4) の根 j/(v+1) と t5/t6 系の根 i/v の摂動)。
  4. **出口根の線形成長**: 最大実根は a に対しほぼ線形 (v=2: 傾き ≈ 2.46・
     a=45 で 105.669 ∈ (105,106)。v=3: 傾き ≈ 6.66・a=45 で 279.233)。
     K8359 の e(2)(60)=142・e(3)(60)=375 と整合。

  **方法論的警告**: numpy.roots はこれらの悪条件多項式 (係数が天文的
  スケール) で garbage を返す ((45,2) で真の 6 複素根に対し 22 を報告・
  存在しない「フロント直上の重根」を生成・実根性判定を 92/495 に偽造)。
  mpmath 50 桁以上 + Fraction 係数の厳密変換が必須。

  スコープ外: 核生成鎖の厳密化 (衝突点の特定・|im| の漸近則)、骨格追跡の
  摂動論的定式化、C2-i/C2-iii/C3 の全称証明、行 ≥ 5・v ≥ 4 の根系、
  11×11 判定 (11×11 空盤は UNKNOWN のまま・verdicts 不消費・全行
  adoption-pending scratch)。
evidence: |
  検証器 verify_row0_structure.py: 4 ゲート **5,446 チェック・0 失敗・
  ALL GATES PASS** (12.5 秒・再実行で完全一致)。S1 整除 + 再評価 1,980 /
  S2 var vs sign(A) 1,980 / S3 g 整数符号 991 / S4 尾部恒等式 495。
  観測スクリプト analyze_roots.py (mpmath dps=50・extraprec=1000・
  Fraction→mpf 厳密変換・maxsteps=300): 80 案例 48.9 秒・全案例で根数 =
  次数の厳密確認。output/root_census.json (28,367 chars・v 毎ケースの
  実根・複素対・出口根・骨格近接数)。check.py / build.py は未実行
  (PC 到達不可・repo tooling への network なし)。
---

# K8364: g = Num/t^{(M+1)} の構造 — 実根性の失敗と根衝突の核生成

K8363 の補題 ROW0-NEWTON は行 0 の符号構造を g の Newton 係数に帰着させた。
その自然な次の一手「g は実根か?」に対する答えは**否**である: 全根実の案例は
24/80 に限り、最初の失敗は (16,2)。ただし失敗の仕方に構造がある。

- **核生成鎖**: (15,2) では t ≈ 2.02 と 2.12 の実根対が存在し、(16,2) で
  この対が衝突して |im| = 0.117 の複素対になる。以後 |im| は a とともに
  滑らかに成長し、別の骨格間対が (29,2) で同じ運命を辿る。根系は
  「有理骨格 j/(v+1) ∪ i/v の摂動」としてほとんどの根が実のまま残り、
  特定の骨格間の対だけが順に衝突して複素化していく。
- **出口根**: 最大実根は常に実で単独に存在し (105.67 at (45,2))、
  a に対し線形成長する。t 線三位一体 (K8359 C1) の「出口」の多項式的実体。

この観測により「実根性 ⇒ 古典的 Newton 符号理論 ⇒ C2-ii」の証明路は閉じた
が、同時に C2-ii の証明戦略の方向が定まった: g の根は骨格の摂動 + 少数の
衝突対 + 単独の出口根であり、Newton 係数の符号パターンはこの
「ほとんど実根」構造から摂動論的に導出できる可能性が残る。

次標的: (1) 核生成点の特定 (どの骨格間の対がいつ衝突するかの a 値の法則)、
(2) 骨格摂動の定式化 (各実根の骨格点からの偏差の閉形式)、(3) C2-i
(beyond 非消滅) の全称証明。
