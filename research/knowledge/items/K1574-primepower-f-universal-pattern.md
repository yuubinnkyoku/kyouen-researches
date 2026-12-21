---
id: K1574
title: "素数冪 q=p^f パターン理論の全 f 一括決定（定理 P/L/S/F）: 定理 P（同一パターン ⟹ 同一類多項式・GSPLIT は ε ベクトルが有無と符号を決める・全 f）・定理 L（A_d は λ(d)|f ⟺ 定数 1・B_d は x^f≡−1 非可解 ⟺ 定数 0・それ以外 live・d≥3 で定数 0/1 の裏は不可能・GSPLIT は同じ分類の法 2d 適用）・定理 S（x^f≡−1 (mod d) 可解 ⟺ f 奇、または f 偶 ∧ v2(d)≤1 ∧ 各奇素数冪 q^a で gcd(f,φ(q^a))|φ(q^a)/2）・**定理 F（f-普遍性・主成果）**: f での p のパターン = f=1 での剰余 p^f mod M のパターン（M=L for NPGL・2L for GSPLIT）で、パターン→類多項式の写像は f 非依存。**よって f=1 準多項式表（K1565..K1572）が全素数冪の値 N(k,p^f), G(k,p^f) を決定する**。系: collapse_f(k)=collapse_{gcd(f,λ(M))}(k)（300/300）・f|f' ⟹ collapse_{f'}≤collapse_f・f=3 は全座標 live（λ(d)=3 不可能・f 奇 ⟹ 全 B 可解）で 3∤λ(M) なら f=1 と一致。f=3 (q=p³) 崩壊数・最小周期表を k=4..28 で確定（NPGL raw 4,12,8,8,16,12,18,12,16,24,16,24,48,48,16,12,24,32,48,24,32,60,54,24,24・GSPLIT raw 8,18,12,16,24,16,24,24,32,36,24,48,64,60,20,24,48,48,72,48,48,80,72,48,48・raw over 正しい空間）。規約の確定: f=1 公表崩壊数は post-merge・GSPLIT は mod 2L 空間（21/21 再現）・f=2 公表値は raw over L（25/25）・f=2 GSPLIT は mod L に落ちるが奇数 f は落ちない。検証: anchors 26/26・定理 S/L brute 2400/2400・2384/2384・universality 4008/4008（f=1..6）・fit3 k=4..28 約 690 万厳密評価 0 失敗（単射性 post-merge 崩壊=distinct 多項式数・merge 完全一致）・symbolic 3596 照合+f-universality 154/154・census GF(27) k=4,5,6・GF(125) k=4 で 4/4"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, combinatorial-patterns]
aliases: [w98, primepower-f-universal-pattern, f3-pattern-theory, theorem-F]
relations:
  - type: extends
    target: K1573
    note: "f=2（q=p²）パターン理論を全 f に一般化。K1573 の定理 P（f=2 特有の L1 迂回で active を復元）は定理 P（全 f）に置き換えられ、ε ベクトルの復元は d 奇数なら ε^s_d そのもの・d 偶数なら ε^s_{d/2}（f 非依存）。K1573 の構造補題 L1-L3（24|p²−1・v2(p²+1)=1）は定理 L/S の f=2 特殊例として導出される。Merge Lemma（d=k・f 非依存）はそのまま使用し、フリップ相手が実在するときのみ merge する規約（k=9 f=1 では A₃ 相関で非実在 ⟹ merge なし）を f=3 でも機械検証。"
  - type: extends
    target: K1567
    note: "f=1 パターン理論の規約を確定: 公表崩壊数は merge 識別後（post-merge）のパターン数、NPGL は mod L・GSPLIT は mod 2L 空間（周期 24/120/420 = 2L が根拠）。本項の機構が f=1 公表値 k=4..24 を 21/21 再現（k=4 NPGL 崩壊 2 は φ(4)≤2 による d=4 merge 座標の定数化で再現）。定理 F により K1567 の f=1 表が全素数冪の決定装置になる。"
  - type: generalizes
    target: K1565
    note: "f=1 準多項式表（NPGL 側）は定理 F により全ての素数冪 q=p^f の N(k,q) を決定する（剰余は p^f mod L）。"
  - type: generalizes
    target: K1566
    note: "同（GSPLIT 側、剰余は p^f mod 2L）。"
  - type: generalizes
    target: K1568
    note: "f=1 k=17..20 の表は p³ でも p^f でも同じ表から読める（定理 F）。"
  - type: generalizes
    target: K1569
    note: "同（k=21..24）。"
  - type: generalizes
    target: K1570
    note: "同（k=25..28）。"
  - type: generalizes
    target: K1571
    note: "同（k=29..32）。"
  - type: generalizes
    target: K1572
    note: "同（k=33..35）。"
  - type: related
    target: K1560
    note: "類データ（d=2 は 1 類・d≥3 は φ(d)/2 類・Fix 分割公式・ε 符号）が定理 P の構成の基盤。anchors 26/26（f=1/2/3/4 混在 q、q=27/125/625 の素数冪を含む）で engine を独立確認。"
  - type: related
    target: K1555
    note: "k=7 anchors（q=27 は f=3! N=73・NPSL=124）と照合し全一致。f=3 の census（GF(27) k=7 相当の engine 値）は本項の census3 では k=4..6 を実施。"
  - type: related
    target: K1556
    note: "k=5 anchors（q=125 は f=3・625 は f=4）と照合し全一致。定理 F によりこれらの値は f=1 表の p^f mod M 剰余から読めることが機械検証された（universality 4008/4008）。"
artifacts:
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/proof.md
    role: proof
    note: "§1 定理 P（全 f・A/B の ε からの復元補題の証明）・§2 定理 L（生死分類・剰余類 x0·H 構造）・§3 定理 S（CRT+巡回群の可解性）と f=3 全座標 live の系・§4 定理 F（f-普遍性）と系（gcd 簡約・単調性・立方写像規準）・§5 規約の確認（f=1 post-merge / f=2 raw over L / GSPLIT mod 2L）・§6 f=3 崩壊表と単射性・census・閉形式・§7 限界。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/w98.js
    role: verifier
    note: "BigInt Burnside エンジン + 7 モード: anchors（f 混在公表値照合）・livecheck（定理 S/L brute-force d≤300×f=1..8 + k レベル 150 組両側）・patterns（f=1,2,3 崩壊/周期表・F1/F2 クロスチェック・定理 F 恒等式・gcd 簡約・merge union-find・post-merge fiber-constancy）・fit3（f=3 パターン別補間+全素数厳密照合+単射性/merge 解析・p<4·10⁶）・symbolic（f=3 記号閉形式 k=4..9・f=1 構成との恒等）・universality（定理 F: f=1..6×k=4..12×p<400 engine 照合）・census3（GF(27)/GF(125) ブルートフォース軌道計数・群位数 BFS 検証）。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_anchors.txt
    role: data
    note: "anchors 26/26 OK（q=27/125=5³/625=5⁴ の素数冪を含む f 混在）。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_livecheck.txt
    role: data
    note: "定理 S 2400/2400・λ 判定 2384 OK/0 FAIL・剰余類 x0·H 1344/1344・B 定数 1 なし 2384/2384・k レベル生死 150/150（NPGL mod L / GSPLIT mod 2L 両側）・f=3 全座標 live CONFIRMED。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_patterns.txt
    role: data
    note: "f=1,2,3 崩壊/周期表 k=4..28。F1 クロスチェック（post-merge・NPGL mod L・GSPLIT mod 2L）21/21・F2 クロスチェック（raw over L）25/25・定理 F 恒等式 25/25・単調性 25/25・立方写像規準 14/14・gcd 簡約 300/300・f=2 GSPLIT honest(2L)周期と over-L 周期の差 0 件。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_symbolic.txt
    role: data
    note: "f=3 記号閉形式 k=4..9 両側（Burnside 項構成から直接・補間非依存）・engine 照合 3596 評価 0 失敗・f-universality（f=3 多項式 === f=1 構成多項式）154/154・symbolic vs fit 154/154。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_universality.txt
    role: data
    note: "定理 F engine 照合 4008/4008（k=4..12×f=1..6×素数 k<p<400、q=p^f、f=1 記号形式を p^f mod M 剰余で評価）。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_fit3_4_16.txt
    role: data
    note: "fit3 k=4..16（p<50000）: 564 パターン多項式・133,342 厳密評価 0 失敗・merge expected=observed・broken 0・unexpected 0。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_fit3_17_19.txt
    role: data
    note: "fit3 k=17..19（p<4·10⁶）: 180 多項式・1,698,832 評価 0 失敗。k=17 の merge（N 16 対・G 20 対）含め全 merge が Merge Lemma 予測どおり。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_fit3_20_22.txt
    role: data
    note: "fit3 k=20..22（p<4·10⁶）: 272 多項式・1,698,828 評価 0 失敗。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_fit3_23_25.txt
    role: data
    note: "fit3 k=23..25（p<4·10⁶）: 292 多項式・1,698,822 評価 0 失敗。k=25 の 1 クラスしかないまれな GSPLIT パターンも fit 点 40+ で安定。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_fit3_26_27.txt
    role: data
    note: "fit3 k=26..27（p<4·10⁶）: 198 多項式・1,132,548 評価 0 失敗。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_fit3_28.txt
    role: data
    note: "fit3 k=28（p<4·10⁶）: 72 多項式・566,274 評価 0 失敗。"
  - path: research/experiments/w98-primepower-f-universal-pattern-20261203/outputs/w98_census3.txt
    role: data
    note: "GF(27)（x³+2x+1）|PGL|=19656・|PSL|=9828 BFS 確認、k=4,5,6 軌道数 5/6・8/10・34/54 全列挙。GF(125)（x³+x+1）|PGL|=1,953,000、k=4 21/26。engine と完全一致 4/4。"
  - path: research/log/2026-12-03-w98-primepower-f-universal-pattern.md
    role: log
scope: "p > k 素数、q = p^f（f ≥ 1 任意）、k = 4..28。PGL(2,q)/PSL(2,q) の P¹(F_q) k 点部分集合軌道数・分裂軌道数の類別多項式。定理 P/L/S/F の証明は k ≥ 4・f ≥ 1 全般だが、機械検証（崩壊表・fit・単射性）は k = 4..28。census は q ≤ 125"
evidence: "無条件部分（定理 P・L・S・F）は類データからの演繹で証明済み（proof.md §1-4、A/B の ε からの復元補題つき）。機械検証 8 系統: (1) anchors 26/26（f=1/2/3/4 混在公表値、q=27/125/625 を含む）。(2) 定理 S/L brute-force: d=1..300×f=1..8 で λ 判定 2384 OK・B 定数 1 なし 2384・剰余類構造 1344・可解性 2400、すべて 0 FAIL。k レベル (k,f) 150 組で定理予言 live 集合と列挙が両側（NPGL mod L・GSPLIT mod 2L）完全一致。(3) patterns: f=1 公表値（post-merge・正しい空間）21/21・f=2 公表値（raw over L）25/25・定理 F 恒等式 25/25・gcd 簡約 300/300。(4) universality: f=1..6×k=4..12×p<400 の 4008 組で engine(k,p^f) = f=1 形式(p^f mod M) が全一致。(5) fit3: f=3 で k=4..28 全パターン 1578 個の多項式を補間で決定し約 690 万厳密評価 0 失敗、post-merge 崩壊数 = distinct 多項式数（単射性）を機械実証、merge は expected=observed・broken 0・予想外の等式 0。(6) symbolic: f=3 閉形式 3596 照合 0 失敗、f=1 構成との恒等（f-普遍性の多項式レベル確認）154/154、fit との恒等 154/154。(7) census3: GF(27) k=4,5,6・GF(125) k=4 の独立全列挙 4/4（群位数 BFS 検証込み）。(8) f=3 全座標 live の定理予言（λ(d)=3 不可能・f 奇 ⟹ 全 B 可解）CONFIRMED"
---

# 素数冪 q = p^f パターン理論の全 f 一括決定（定理 P / L / S / F）

## 命題

p > k 素数、q = p^f（f ≥ 1）、splitD(k) = {d ≥ 2 : ∃t ≥ 1, k−td ∈ {0,1,2}}、
nsD(k) = {d ≥ 2 : d|k}、L = lcm(splitD ∪ nsD)、λ を Carmichael 関数とする。
パターン空間は NPGL 側が (Z/L)*、GSPLIT 側が (Z/2L)* の互素類。
座標は NPGL: A_d = [d|p^f−1]（split, d ≥ 3）・B_d = [d|p^f+1]（ns, d ≥ 3）、
GSPLIT: ε^s_d = [2d|p^f−1]・ε^n_d = [2d|p^f+1]（全 d ≥ 2）。

1. **定理 P（全 f・パターン表現）**: 同一パターン ⟹ 同一類多項式。
   GSPLIT では ε ベクトルが項の有無も符号も決める
   （復元補題: d 奇数なら A_d = ε^s_d・B_d = ε^n_d（p^f 奇数ゆえ
   p^f ≡ 1+d (mod 2d) は不可能）、d 偶数なら A_d = ε^s_{d/2}・B_d = ε^n_{d/2}。
   d ∈ splitD ⟹ d/2 ∈ splitD なので必要座標は常に存在）。
2. **定理 L（全 f・生死分類, d ≥ 3）**: A_d は定数 1 ⟺ λ(d)|f、
   それ以外 live（定数 0 は不可能）。B_d は定数 0 ⟺ x^f ≡ −1 (mod d)
   非可解、それ以外 live（定数 1 は不可能）。可解なら解集合は剰余類
   x₀·H（H = {r^f ≡ 1}）。GSPLIT 座標は同じ分類の法 2d 適用
   （ε^s_d = A_{2d}・ε^n_d = B_{2d}、live ⟺ λ(2d) ∤ f / x^f ≡ −1 (mod 2d) 可解）。
3. **定理 S（全 f・可解性）**: x^f ≡ −1 (mod d) 可解 ⟺ f 奇、または
   f 偶 かつ v₂(d) ≤ 1 かつ d の各奇素数冪 q^a について
   gcd(f, φ(q^a)) | φ(q^a)/2。
   **系 (f=3)**: f 奇 ⟹ 全 B/ε^n 可解、λ(d) = 3 は不可能
   （φ(d) = 3 なし・φ(d) = 6 の d = 7,9,14,18 はすべて λ = 6）⟹
   **f = 3 は全座標 live**。
4. **定理 F（f-普遍性・主成果）**: f での p のパターンは f = 1 での
   剰余 p^f mod M のパターン（M = L for NPGL・2L for GSPLIT）で、
   パターン → 類多項式の写像は f 非依存。**よって f = 1 準多項式表
   （K1565..K1572）が全ての素数冪 q = p^f の値 N(k,q)・G(k,q) を決定する**。
   系: collapse_f(k) = collapse_{gcd(f,λ(M))}(k)（像 ⟨g^{gcd(f,λ)}⟩ から）、
   f|f' ⟹ collapse_{f'} ≤ collapse_f、f = 3 は 3∤λ(M) ⟺ f = 1 と一致
   （立方写像全単射）。
5. **f = 3 崩壊数・最小周期表（k = 4..28・新規）**: NPGL raw
   4,12,8,8,16,12,18,12,16,24,16,24,48,48,16,12,24,32,48,24,32,60,54,24,24・
   GSPLIT raw 8,18,12,16,24,16,24,24,32,36,24,48,64,60,20,24,48,48,72,48,48,80,72,48,48
   （NPGL は mod L・GSPLIT は mod 2L。post-merge はさらに小さい場合あり、
   例 k=7 GSPLIT 16/420 → 8/60）。3∤λ(M) の k（4,5,6,12,17,24,25）は
   f = 1 と崩壊・周期とも一致（立方写像全単射・side check 14/14）。
   3|λ(M) でも崩壊が真に小さくなるのは k = 7,9,10,11,14,18,19,20,21,27,28
   （例 k=9 NPGL 24/504 → 12/168・k=28 GSPLIT 96/19656 → 48/6552）、
   k = 8,13,15,16,22,23,26 は 3|λ(M) でも f = 1 と一致。
   単射性（post-merge 崩壊 = distinct 多項式数）は k = 4..28 で機械実証。

## 現在の根拠

proof.md（実験 README の再現手順つき）。検証 8 系統:
anchors 26/26・定理 S/L brute-force（2400/2384/1344/2384・k レベル 150/150）・
patterns（F1 21/21・F2 25/25・恒等式 25/25・gcd 300/300）・
universality 4008/4008・fit3 約 690 万評価 0 失敗（単射性・merge 完全一致）・
symbolic 3596 + f-普遍性 154/154 + fit 恒等 154/154・
census3 4/4（GF(27)/GF(125) ブルートフォース・群位数 BFS 検証込み）。

## 限界

- 単射性の一般証明（k ≥ 29・任意 f での予期しなき等値なし）は未解決。
  k ≥ 29 の f = 3 崩壊数は条件付き予測として扱うこと。
- f = 1 表そのもの（K1565..K1572 の全パターン多項式の明示）は本項で
  再導出していない。k = 4..9 の記号形式は f = 1・f = 3 両側で独立構成・
  照合済みで、f-普遍性（多項式写像の f 非依存性）はその範囲の直接検証と
  universality 4008/4008（engine レベル）に依る。
- census は q ≤ 125（GF(27) k ≤ 6・GF(125) k = 4）。
- 11×11（k = 121）への接続: 定理 L/S/F は k 非依存なので座標の生死・
  gcd 簡約は同じ定理で決まるが、枝刈りへの実装は長期レーンの課題。