---
id: K1567
title: "クラス多項式の崩壊数と最小周期のパターン理論: published 分解における ±divisibility 状態ベクトル（パターン）の確定関数としての類別多項式・崩壊数 = パターン数（k=4..16 の 26 値で機械検証・単射性）・最小周期 = パターン fiber-constant 化（26 周期・witness 法に次ぐ独立第3経路）・parity 半減補題の独立再証明（v2(L)=1 ⟹ 全座標が r mod L/2 で決まる）・k=11 の崩壊 12 の構造的同定・k=17..20 の予測（NPGL 4080/2448/2907/3420・k=19 は第4 parity 事例・崩壊 12 は k=11 と同型）"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, combinatorial-patterns]
aliases: [w92, pattern-collapse, pattern-theory]
relations:
  - type: extends
    target: K1566
    note: "本項の直接の動機の一つ「NPGL 崩壊数の一般則」（w90 log §6 #3・w91 log §6 #3）を解決。k=14..16 の崩壊 24/24/48・36/48/64 と最小周期 1092/1365/1680・2184/5460/3360 がパターン計算で完全再現されることを確認対象として使用。k=15 の半減 1365 も v2(L(15))=1 からの独立再導出。"
  - type: extends
    target: K1565
    note: "k=10..13 の崩壊 27/12/16/16・36/24/32/24 と最小周期 360/495/660/1716・720/1980/1320/3432 がパターン計算で完全再現。**parity 半減補題の独立再証明**: v2(L(k))=1 なら表の全 d が d=m（奇）か 2m の形で、奇 r の r mod d は r mod m で決まるため、NPGL パターンは r mod L/2 のみで決まる（GSPLIT は d=2 座標が r mod 4 を要求するため半減しない）。k=11 の崩壊 12 の正体も構造的に同定（実質座標 (d3,d5,d9,d11)・d9=A ⟹ d3=A の相関で 16→12・パターン全列挙つき）。"
  - type: extends
    target: K1564
    note: "k=4..7 の崩壊 2/8/8/8・8/12/12/16 と最小周期 3/60/60/105・24/120/120/420 がパターン計算で完全再現。補題M の μ(d)=1 の特殊例（d ∈ {3,4,6} かつ k=d）がパターン枠組みから自然に現れる: merge 座標 d=k は φ(k) ≤ 2（k ∈ {4,6}）のとき互素類上常に活性（定数座標）になり、周期への寄与が消える。k=4 の周期 3 も d=4 定数座標化 + d=3 の 2 状態として再現。"
  - type: related
    target: K1562
    note: "k=8/9 の崩壊 16/24・24/32 と最小周期 168/504・336/1008 がパターン計算で完全再現（比較値は K1564 での独立再現値）。"
  - type: related
    target: K1560
    note: "定理A（一般 k の Burnside/twisted-Burnside 単一和閉形式）による項分解をパターン表現の基盤として引用。パターン fiber-constant な T が真の周期であること（無条件）の証明も定理A の分解に基づく。"
  - type: related
    target: K1541
    note: "splitD(k) = {d ≥ 2: ∃(a,b), ad+b=k, b ∈ {0,1,2}} の分割規則は universal Fix_k 分割式（ad+b=k）に由来。L(k) が k=4..16 の全 published 値と一致することで規則を確認。"
  - type: related
    target: K1542
    note: "nsD(k) = {d ≥ 2: d \\| k}・GSPLIT の ε = 2[2d\\|p∓1]−1 倍の構造を引用。GSPLIT パターンの 5 状態模型（A±/B±・符号は r mod 2d）は ε 構造の直接の翻訳。"
  - type: extended_by
    target: K1568
    note: "k=17..20 の条件付き予測 16 値（周期 8 + 崩壊 8）が多項式エンジンによる厳密導出で全項目的中し、確定値に昇格。単射性と merge（A_k = B_k・項別商 8/17・1/6・9/19・1/5）の機械検証範囲が k=4..20（崩壊数・周期ともに計 68 値）に拡大。k=19 の半減 2907 は第4 parity 事例として、崩壊 12 は k=11 と同型として、ともに予言どおり確認。"
  - type: extended_by
    target: K1569
    note: "k=21..24 の条件付き予測 16 値も全項目的中し、確定値に昇格。単射性と merge（項別商 2/7・5/22・11/23・1/6）の機械検証範囲が k=4..24（計 84 値）に拡大。k=23 の半減 5313 は第5 parity 事例として予言どおり。**k=23 の崩壊 16 も予言どおり**: 素数 k でも k=11/19 型の相関（d9=A ⟹ d3=A 等）が存在せず崩壊は 16 のまま、「素数 k ⟹ 崩壊 12」が一般則でないことがパターン計算の予測を通じて確定。"
  - type: extended_by
    target: K1570
    note: "k=25..28 の条件付き予測 16 値も全項目的中し、確定値に昇格。単射性と merge（項別商 2/5・3/13・1/3・3/14）の機械検証範囲が k=4..28（計 100 値）に拡大。k=27 の半減 8775 は第6 parity 事例として予言どおりで、**初の奇素数冪 k**（27=3³・v2(L(27))=1）: 半減の決定因が k の素因数構造でなく v2(L(k)) であることを支持。k=27 の崩壊 36（nsD={3,9,27} の両側座標 d=3/9 と merge 座標 d=27）も予言どおり。"
  - type: extended_by
    target: K1571
    note: "k=29..32 の条件付き予測 16 値も全項目的中し、確定値に昇格。単射性と merge（項別商 14/29・2/15・15/31・1/4）の機械検証範囲が k=4..32（計 116 値）に拡大。k=31 の半減 13485 は第7 parity 事例として予言どおり（素数 k では4例目）。**k=31 の崩壊 16 も予言どおり**: 素数 k でも k=11/19 型の強制相関が存在せず崩壊は 16 のまま（d3=d6・d5=d10・d15=d30=d3∧d5 の従属で独立座標 4 個 → 2⁴）で、「素数 k ⟹ 崩壊 12」が一般則でないことの第2確認。"
  - type: extended_by
    target: K1572
    note: "k=33..35 の条件付き予測 12 値も全項目的中し、確定値に昇格。単射性と merge（項別商 10/33・4/17・12/35）の機械検証範囲が k=4..35（計 128 値）に拡大。k=35 の半減 19635 は第8 parity 事例として予言どおり（奇半素数では k=15 に次ぐ第2事例）。**k=35 の崩壊 72/144 も予言どおり**: k=4..35 で最大の崩壊数で、nsD={5,7,35} の両側座標構造（k=27 の 36/72 と同型）。"
artifacts:
  - path: research/experiments/w92-pattern-collapse-20261203/proof.md
    role: proof
    note: "§0 枠組み（パターン定義・merge 座標・自明方向の無条件帰結）・§1 主結果（52 値機械検証・単射性の解釈）・§2 構造（parity 半減の独立再証明・周期の無条件上界・k=11 の 12 の正体・崩壊数の一般則）・§3 k=17..20 予測（k=19 半減 2907・崩壊 12 = k=11 と同型）・§4 検証 4 系統・§5 限界（単射性の一般証明は未解決・merge の k ≥ 17 は予想）。"
  - path: research/experiments/w92-pattern-collapse-20261203/pattern.js
    role: verifier
    note: "4 モード（check/predict/patterns/dump）。純組み合わせ論実装（BigInt 有理多項式演算なし・各 k 数ミリ秒）: 互素類上の状態ベクトル列挙・定数座標の除外・distinct パターン計数・M の約数昇順での fiber-constancy 判定による最小周期。check は published 52 値（K1564/K1562/K1565/K1566）と照合。"
  - path: research/experiments/w92-pattern-collapse-20261203/outputs/w92_check.txt
    role: data
    note: "52 値チェック結果（26 崩壊数 + 26 最小周期・k=4..16・ALL PASS）。各行に L/M/互素類数/有効座標/パターン数/published 値/最小 T/published 周期/判定。"
  - path: research/experiments/w92-pattern-collapse-20261203/outputs/w92_predict.txt
    role: data
    note: "k=17..20 予測: NPGL 周期 4080/2448/2907（半減）/3420・GSPLIT 8160/4896/11628/6840・崩壊 NPGL 32/32/12/36・GSPLIT 40/40/24/72（単射性と merge の k ≥ 17 継続を仮定した条件付き予測）。"
  - path: research/experiments/w92-pattern-collapse-20261203/outputs/w92_k11_npgl_patterns.txt
    role: data
    note: "k=11 NPGL の 12 パターン全列挙（状態ベクトル・類数・代表類。合計 480 ✓）。k=11 の崩壊 12 の構造的同定の根拠。"
  - path: research/experiments/w92-pattern-collapse-20261203/outputs/w92_k19_npgl_patterns.txt
    role: data
    note: "k=19 NPGL の予測 12 パターン全列挙（合計 3456 ✓）。k=11 との同型性（素数 k・nsD={k}・実質座標 4 個）の根拠。"
  - path: research/log/2026-12-03-w92-pattern-collapse.md
    role: log
scope: "素数 p > k、k = 4..16（検証範囲）・k = 17..20（予測範囲）に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) k 点部分集合軌道数・分裂軌道数の類別多項式の崩壊数と最小周期の、published 項分解上のパターン理論。素数冪は含まない"
evidence: "無条件部分（同一パターン ⟹ 同一クラス多項式・パターン fiber-constant な T は真の周期・parity 半減の再導出）は K1541/K1542/K1543/K1560 定理A の published 分解からの演繹。機械検証部分: 崩壊数 26 値と最小周期 26 値（k=4..16・NPGL/GSPLIT）が、純組み合わせ論的なパターン計算（状態列挙・fiber-constancy 判定）で published の多項式エンジン値（K1564・K1562・K1565・K1566）と完全一致。崩壊数の一致は単射性（パターン分割 = 多項式分割）の機械検証、周期の一致は最小性の第3独立経路による確認（witness 法と異なる実装）。k=17..20 の予測は条件付き（単射性と merge の k ≥ 17 継続は予想）"
---

# 崩壊数と最小周期のパターン理論

## 命題

p > k 素数、D(k) = splitD ∪ nsD（splitD = {d ≥ 2: ad+b=k, b ∈ {0,1,2}}
の解 d}・nsD = {d ≥ 2: d\|k}）、L = lcm(D)、M = 2L とする。
各 d ∈ D の**状態**を、存在する側（split → A: r ≡ 1 (d)、
ns → B: r ≡ d−1 (d)）のみを取り、

- NPGL: d=2 は定数（除外）・d ≥ 3 は {0, A, B}（存在側のみ）・
  merge 座標 d=k（A_k = B_k・k=4..16 で観察）は {0, 1}。
- GSPLIT: d=2 は {P, M}（r mod 4）・d ≥ 3 は {0, A±, B±}
  （符号は r mod 2d）・merge 座標は {0, +, −}。

とし、互素類上で定数となる座標を除外したベクトルを
互素類 r の**パターン**とする。このとき:

1. **パターン表現（無条件）**: クラス多項式 Q_r はパターンの
   確定関数。よって distinct 多項式数 ≤ distinct パターン数、
   かつパターンが T-fiber-constant（r ≡ r′ (T) ⟹ パターン一致）
   なら T は真の周期。
2. **単射性（k=4..16 機械検証）**: distinct 多項式数 =
   distinct パターン数（26 値すべて一致）。すなわち
   **崩壊数は純組み合わせ論的な量**で、NPGL
   2/8/8/8/16/24/27/12/16/16/24/24/48・GSPLIT
   8/12/12/16/24/32/36/24/32/24/36/48/64 がすべて
   O(φ(M)·\|D\|) の状態列挙で計算できる。
3. **最小周期（k=4..16 機械検証）**: 最小周期 = パターンが
   fiber-constant になる最小の M の約数（26 値すべて一致・
   witness 法に次ぐ独立第3経路）。
4. **parity 半減の独立再証明**: v2(L(k)) = 1 ⟹ 表の全 d が
   d = m（奇）か 2m の形で、奇 r の状態は r mod m で決まる。
   よって NPGL は p mod L/2 で決まる（K1565 補題の別証明）。
   GSPLIT は d=2 座標（r mod 4）ゆえ半減しない。
5. **k=11 の 12 の正体**: 実質座標 (d3, d5, d9, d11)
   （d10 は d5 と冗長）で、d9=A ⟹ d3=A の相関により
   16 組合せが 12 に減る（パターン全列挙つき）。
6. **k=17..20 の予測（条件付き）**: NPGL 周期 4080/2448/2907/3420
   （19 は第4 parity 事例・半減）・GSPLIT 8160/4896/11628/6840・
   崩壊 NPGL 32/32/12/36・GSPLIT 40/40/24/72。
   k=19 の 12 は k=11 と同型（素数 k・nsD={k}・実質座標 4 個）。

## 現在の根拠と限界

- 無条件部分は published 分解（K1560 定理A・K1541/K1542/K1543）
  からの演繹。機械検証は 52 値の published 値との完全一致
  （純組み合わせ論実装・多項式エンジンと独立）。
- 限界: 単射性の一般 k 証明は未解決（k=4..35 で機械検証・
  一般 k では予想。対称差の {−1,0,1} 線形関係の非消滅を
  次数群ごとの最高次係数で示す方向が自然だが未達）。
  merge（A_k = B_k）も k=4..35 で機械検証止まり（一般 k では
  予想）。k=17..20 の値は **K1568 で**、k=21..24 の値は
  **K1569 で**、k=25..28 の値は **K1570 で**、k=29..32 の値は
  **K1571 で**、k=33..35 の値は **K1572 で**、それぞれ予測どおり
  確定済み（計 76 値全項目的中・独立素数掃引つき）。
  素数のみ（素数冪は残課題）。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体がなく
  未実行（慣例的開示）。
