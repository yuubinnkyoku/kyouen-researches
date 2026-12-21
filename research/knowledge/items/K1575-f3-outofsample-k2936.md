---
id: K1575
title: "f=3 (q=p³) 崩壊・周期表の k=29..36 out-of-sample 確定（予言→独立機械検証）と k=36 モジュラス訂正: NPGL merged 24/7308・48/12180・16/13485・64/14880・60/32736・60/17952・48/19635・32/7140・GSPLIT merged 36/14616・72/24360・32/53940・80/29760・72/65472・72/35904・96/78540・64/14280・3|λ(M) で崩壊減少は k=29/35/36 のみ（k=30/31/32/33 は 3|λ(M) でも不変）・k=36 f=1 行 NPGL 64/21420・GSPLIT 128/42840 を新規確定・K1572 延期判断の L=235620 は d=11/33（k−3・(k−3)/3・剰余 3 で非許容）混入の off-by-one で正しくは L(36)=21420・φ(2L)=9216・fit29 全素数掃引 0 失敗・f-universality 係数比較全一致・単射性・merge 完全一致"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, combinatorial-patterns]
aliases: [w99, f3-outofsample-k2936, k36-modulus-correction]
relations:
  - type: extends
    target: K1574
    note: "K1574 定理 F の k=29..36 での out-of-sample 追証。f=3 崩壊・周期表を k=4..28 から k=29..36 に延長し、f-universality を engine 照合（4008 組）より強い係数比較（f=3 fit 多項式 === 同一パターン文字列の f=1 表多項式）で機械検証。単射性の機械検証範囲を k=4..28 から k=4..36 に拡大。"
  - type: extends
    target: K1572
    note: "K1572 の k=33..35 行に続く k=36 f=1 行（NPGL 64/21420・GSPLIT 128/42840）を確定。ただし K1572 の k=36 延期記録「L=235620・互素類 92160」は過大モジュラス: 235620 = 11·L(36) で因子 11 は非許容 d=11/33 の混入（off-by-one）、正しくは L(36)=21420・φ(2L)=9216。K1572 の k=33..35 の値には影響しない。"
  - type: extends
    target: K1571
    note: "f=1 表 k=29..32（K1571）を剰余 p³ で読んだ f=3 行の予言・検証に使用。"
  - type: extends
    target: K1570
    note: "f=1 アンカー k=25..28 を含む k=25..35 の 44 公表値が純パターン空間計算で 11/11 完全再現（w98 の F1 クロスチェック k=4..24 を k=4..35 に拡大）。"
artifacts:
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/proof.md
    role: proof
    note: "§0 規約（K1574 継承）・§1 k=36 モジュラス監査（admissibility による 235620 過大証明）・§2 予言（純パターン空間・engine 不使用）・§3 fit29 検証設計（fit→全素数掃引→f-universality→単射性→merge）・§4 結果・§5 限界。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/w99.js
    role: verifier
    note: "w98.js 全モード維持 + patterns29（純パターン空間・f=1 アンカー・k=36 監査・f=3 予言表・構造検査）+ fit29（パターン別 Lagrange fit・共通分母整数 Horner 厳密評価・全素数掃引・f-universality 係数比較・単射性・merge 解析・PMAX 適応昇格 4e6→8e6→16e6）。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_patterns29.txt
    role: data
    note: "f=1 アンカー 11/11（44 値）・k=36 監査（L=21420・φ(2L)=9216・d=11/33 非許容）・k=36 f=1 新行・f=3 予言表 k=29..36・定理 F 恒等式 12/12・単調性 12/12・立方写像規準 2/2（k=25, 34）・gcd 簡約 48/48。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_fit29_k29.txt
    role: data
    note: "fit29 k=29（4e6→8e6 昇格・539,767 素数）: f1 48/72 raw → 32/48 merged・f3 36/54 → 24/36・f-univ 90/90・2,159,068 評価 0 失敗。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_fit29_k30.txt
    role: data
    note: "fit29 k=30（p<4e6・283,136 素数）: f1 48/72（merge なし）・f3 48/72・f-univ 120/120・1,132,544 評価 0 失敗。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_fit29_k31.txt
    role: data
    note: "fit29 k=31（4e6→8e6 昇格・539,766 素数）: f1 24/48 → 16/32（merge 8/16 対）・f3 24/48 → 16/32・f-univ 72/72・2,159,064 評価 0 失敗。3|λ(M)=420 でも f=3 は f=1 と完全一致。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_fit29_k32.txt
    role: data
    note: "fit29 k=32（p<4e6・283,135 素数）: f1 64/80（merge なし）・f3 64/80・f-univ 144/144・1,132,540 評価 0 失敗。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_fit29_k33.txt
    role: data
    note: "fit29 k=33（8e6→16e6 昇格・1,031,119 素数）: f1 60/72（merge なし）・f3 60/72・f-univ 132/132・4,124,476 評価 0 失敗。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_fit29_k34.txt
    role: data
    note: "fit29 k=34（4e6→8e6 昇格・539,766 素数）: f1 60/72（merge なし）・f3 60/72・f-univ 132/132・2,159,064 評価 0 失敗。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_fit29_k35.txt
    role: data
    note: "fit29 k=35（4e6→8e6→16e6 昇格・1,031,119 素数）: f1 72/144（merge なし）・f3 48/96・f-univ 144/144・4,124,476 評価 0 失敗。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_fit29_k36.txt
    role: data
    note: "fit29 k=36（4e6→8e6 昇格・539,766 素数）: f1 64/128（merge なし）・f3 32/64・f-univ 96/96・2,159,064 評価 0 失敗。f1 64/128 は本項で新規確定した k=36 f=1 行そのもの。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/cube_fiber.js
    role: verifier
    note: "cube-fiber 規準の self-contained 検証器（補題: collapse_f3 = collapse_f1 ⟺ 全 f=1 パターン繊維が cube 像 H と交わる。定理 F の集合論的帰結）。k=4..36 両側 66/66。3|λ(M) 側の死ぬパターン（cube 代表元なし）を繊維サイズつき全列挙。"
  - path: research/experiments/w99-f3-outofsample-k2936-20261203/outputs/w99_cube_fiber.txt
    role: data
    note: "規準 66/66。k=30/31/32/33 は全繊維が H と交わり 3|λ(M)（84/420/120/120）でも不変（機構的説明）。k=29 N 12 死・k=35 N 24 死・k=36 N 32 死・G 64 死など、減少量と死ぬパターン数が過不足なく一致。"
  - path: research/experiments/w99-primepower-f3-outof-sample-20261203/w99.js
    role: verifier
    note: "w99b（独立検証レーン・w98.js の不改変包含拡張）。F1PUB に k=29..35 公表値追記・patterns ループ k≤35 拡張・新モード symbolicX（全互素類の f=1/f=3 類多項式を Burnside 項構成から BigInt 直接導出・Theorem P 違反で throw・f-普遍性係数比較・engine 照合・fit 恒等・merge/単射性の完全列挙解析）。実行方法の詳細は同フォルダ README.md。"
  - path: research/experiments/w99-primepower-f3-outof-sample-20261203/outputs/w99_patterns.txt
    role: data
    note: "w99b: F1 クロスチェック 28/28（k=4..35・k=29..35 公表値の独立再現）・F2 25/25・定理 F 恒等式 32/32・単調性 32/32・立方規準 16/16・gcd 簡約 384/384（k=4..35×f=1..12）・f=3 表 k=4..35。"
  - path: research/experiments/w99-primepower-f3-outof-sample-20261203/outputs/w99_symbolicX_29_30.txt
    role: data
    note: "w99b: k=29,30 の symbolicX 出力（f-普遍性 210 OK・engine 1172 評価 0 失敗・fit 恒等 146/146・distinct 24/36・48/72 = merged 崩壊と一致）。k=31..35 は同フォルダの w99_symbolicX_{31,32,33,34,35}.txt（f-普遍性計 834/834・engine 3508 評価 0 失敗・unexpected 0・merge 破れ 0）。"
  - path: research/experiments/w99-primepower-f3-outof-sample-20261203/outputs/w99_f3_table_29_35.txt
    role: data
    note: "w99b: k=29..35 の λ(L)/λ(2L)・f1 raw・f3 raw・f3 merged 崩壊数対照表（rawtab.js による機械出力）。k=35 の周期不変観測の一次資料。"
  - path: research/log/2026-12-03-w99-f3-outofsample-k2936.md
    role: log
scope: "p > k 素数、q = p³、k = 29..36（f=1 アンカー照合は k = 25..35）。PGL(2,q)/PSL(2,q) の P¹(F_q) k 点部分集合軌道数・分裂軌道数の類別準多項式の崩壊数・最小周期。k=36 f=1 行はパターン空間完全列挙 + fit/全素数掃引検証による確定で、記号導出（全互素類 derive）は含まない。素数冪の全称命題は定理 F（K1574・既証明）が担い、本項は有限確定 + k=29..36 での独立機械検証"
evidence: "2 独立経路の一致。(1) 予言: 純パターン空間計算（engine 不使用・互素類完全列挙）で f=3 崩壊・周期表 k=29..36 を先に計算。f=1 アンカーとして k=25..35 の公表 44 値（K1570/K1571/K1572）が 11/11 で完全再現（parity 半減 8775/13485/19635 含む）。k=36 モジュラス監査: L(36)=21420（235620 = 11·L は非許容 d=11/33 混入、剰余 3 ∉ {0,1,2} を機械確認）。構造検査: 定理 F 恒等式 12/12・単調性 12/12・立方写像規準 2/2（k=25, 34）・gcd 簡約 48/48。(2) 検証: Burnside engine + パターン別次数 k−3 有理 Lagrange fit（fit 点は各パターン最小素数 k−2 個）で全素数掃引 19,150,296 厳密評価 0 失敗（PMAX は k ごと 4·10⁶〜16·10⁶・まれパターンの fit 点不足は適応昇格）。f-universality（f=3 fit 多項式 === 同一パターン文字列の f=1 表 fit 多項式・係数比較）930 全一致。単射性（distinct 多項式数 = 予言 post-merge 崩壊数・全 k 両側）・merge（expected = observed・broken 0・unexpected 0）完全一致。崩壊数・周期は互素類の完全列挙による有限全称確定"
---

# f=3 (q=p³) 崩壊・周期表の k=29..36 out-of-sample 確定と k=36 モジュラス訂正

## 命題

p > k 素数、q = p³、規約は K1574（NPGL は mod L・GSPLIT は mod 2L の互素類、
崩壊数は post-merge、L = lcm(splitD(k) ∪ nsD(k))）。

1. **f=3 崩壊数・最小周期表（k = 29..36・新規）**: merged 崩壊/周期は
   NPGL 24/7308・48/12180・16/13485・64/14880・60/32736・60/17952・48/19635・32/7140、
   GSPLIT 36/14616・72/24360・32/53940・80/29760・72/65472・72/35904・96/78540・64/14280
   （k=29..36 の順）。raw 崩壊は NPGL 36,48,24,64,60,60,48,32・GSPLIT 54,72,48,80,72,72,96,64。
   3|λ(M) で崩壊が f=1 より減るのは k=29（N 48→36 raw・G 72→54）・k=35（72→48・144→96）・
   k=36（64→32・128→64 の半減）のみ。k=30..34 は崩壊・周期とも f=1 と一致し、
   **k=30（λ=84）・k=31（λ=420）・k=32（λ=120/240）・k=33（λ=120/240）は 3|λ(M) でも崩壊不変**
   （k=8,13,15,16,22,23,26 型の「3|λ(M) でも不変」事例が k≥29 でも継続。k=34 は λ=80 で 3∤λ・自明）。
2. **k=36 f=1 行（新規）**: NPGL 崩壊 64・最小周期 21420（= L・v₂(L)=2 で parity 半減なし）、
   GSPLIT 崩壊 128・最小周期 42840（= 2L）。フリップ相手がパターン像に非実在のため
   raw = merged。
3. **k=36 モジュラス訂正**: L(36) = 21420 = 2²·3²·5·7·17・φ(L) = 4608・φ(2L) = 9216。
   K1572 の延期判断「L=235620・互素類 92160」の 235620 = 11·L(36) で、因子 11 は
   d=11（36−3·11=3）・d=33（36−33=3）からしか入らず、いずれも
   k − t·d ∈ {0,1,2} 非許容（nsDK(36) も 11/33 を含まない）。
   **k=36 は延期が必要な規模ではなかった**（off-by-one: k−3 と (k−3)/3 の混入）。

## 現在の根拠

2 独立経路: (1) 予言 = engine 不使用の純パターン空間完全列挙（patterns29）。
f=1 アンカー 11/11 で既存公表値と完全一致する同じ機構が k=36 と f=3 表を計算。
(2) 検証 = Burnside engine + パターン別 Lagrange fit（fit29）で全素数掃引
0 失敗・f-universality 係数比較全一致・単射性（distinct 多項式数 = post-merge
崩壊数）・merge 完全一致。両経路の全数値が一致。実験 README・proof.md・
outputs/（w99_patterns29.txt・w99_fit29_k{29..36}.txt）で再現可能。
(3) 独立検証（w99b・並走レーン）: K1575 出版と互いを知らずに同一候補へ着手した
独立レーンが、Burnside 項構成による類多項式の全互素類直接導出（fit・素数掃引
不使用）で k=29..35 を検証し、本項の表と全 28 値（raw・merged・最小周期）が
node-exact 収束。f-普遍性が構成多項式の係数比較で 834/834・engine 照合
3508 評価 0 失敗・単射性が素数掃引でなく全パターン空間の完全列挙
（unexpected 0・merge 破れ 0）で確定。k=35 は崩壊 72→48 にもかかわらず
周期 19635/78540 不変（19635 = 3·6545 で周期は 3 で割れるのに縮まない
初の明示例）の観測も w99b 側。実験は
research/experiments/w99-primepower-f3-outof-sample-20261203/。

## 限界

- fit29 の素数掃引は有限（k < p < PMAX・k ごと 4·10⁶〜16·10⁶）。任意 p での
  値は定理 F（K1574・無条件証明済み）が決定し、本項はその k=29..36 での
  独立確認。崩壊数・周期の値自体は互素類完全列挙による有限全称確定。
- 単射性の一般 k 証明は未解決のまま（機械検証範囲が k=4..36 に拡大）。
- k=36 の類多項式の記号導出（K1570..K1572 流の全互素類 derive）は未実施。
