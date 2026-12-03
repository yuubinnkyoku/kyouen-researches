---
id: K1560
title: "k=8/k=9 部分集合軌道数の Burnside/twisted-Burnside 閉形式（安定化群分類不要）と完全分裂規準の一般形（補題E: 偶数 k は全分裂なし・定理B: 奇数 k は 2^{v₂(k−1)+1} | q−1・k=9 は 16|q−1）・準多項式の上位係数普遍性と周期の構造"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, k8-k9-subsets, full-split-criterion, finite-geometry, quasi-polynomial]
aliases: [w87, k89-burnside, general-full-split-criterion]
relations:
  - type: extends
    target: K1559
    note: "K1559 の twisted Burnside（補題TB）を k=8/k=9 に拡張し、さらに一般 k に一般化。k=6 では G_split の型別分解（K1557）が必要だったのに対し、類解析 + Fix_k 分割表だけで N^PGL/N^PSL/G_split が閉じ、安定化群分類が不要であることを確定。完全分裂規準も twisted 和の Σ_off Fix = 0 判定から一般形（定理B）で閉じた。"
  - type: extends
    target: K1557
    note: "k=6 → k=8/k=9 のラダー拡張。K1557 が 13 型目録を経由したのに対し、本項は型目録なしで計数を完結（k=8 の型目録は未分類のまま計数だけ確定）。k=6 の定理P1（w85/K1558: 全分裂も全不分裂の剰余類もなし）は本項補題E と整合（偶数 k は完全分裂なし）。"
  - type: related
    target: K1554
    note: "k=7 型別閉形式との対比。定理B は K1555 の全分裂則（4|q−1）を奇数 k の一般形の下に回収。"
  - type: related
    target: K1555
    note: "k=7 の全分裂則 q≡1(4) が定理B（2^{v₂(6)+1} = 4）として回収される。"
  - type: related
    target: K1556
    note: "k=5 のトリコトミー（定理W(a): q≡1(8) 全分裂）が定理B（2^{v₂(4)+1} = 8）として回収される。"
  - type: related
    target: K1543
    note: "定理1（Stab ⊆ PSL ⟺ 2 分裂）が補題E・定理B の証明の根拠（Γ⁺ 外の元が k 集合を固定すればその軌道は非分裂）。"
  - type: related
    target: K1558
    note: "E0（subset-partition）と twisted Burnside の2経路の対比を k=8/9 でも確認: 本項は twisted 単一和だけで閉じ、E0 のような軌道分割定理を経由しない。定理P1（k=6 の 0 < G_split < N）と補題E（偶数 k 完全分裂なし）は相互に整合。"
  - type: related
    target: K1541
    note: "NPGLbig（Burnside 級数）の k=8/9 値。本項の閉形式は類目録の明示和として独立実装。"
  - type: related
    target: K1542
    note: "NPSLbig の k=8/9 値。direct/census が閉形式と全一致。"
  - type: extended_by
    target: K1562
    note: "K1560 §4 の限界欄の残課題（周期の最小性の類間多項式比較による厳密証明）を解決。類別多項式が記号導出に格上げされ、最小周期 N_8^PGL=168・G_split(8)/N_8^PSL=336・N_9^PGL=504・G_split(9)/N_9^PSL=1008 が全約数比較+witness で厳密確定。distinct 多項式 16/24/24（k=8）・24/32/32（k=9）。補題E・定理B の記号交叉検証つき。"
  - type: extended_by
    target: K1565
    note: "定理B の新規予言だった k=11（⟺ 4|q−1）・k=13（⟺ 8|q−1）が記号類別多項式で交叉検証され（G_split = N_PGL は各 240 類ちょうど）、k=10..13 の素数準多項式（項別商 38 本・最小周期 NPGL 360/495/660/1716・GSPLIT=NPSL 720/1980/1320/3432・distinct 多項式 27/12/16/16・36/24/32/24）が確定。"
artifacts:
  - path: research/experiments/w87-k89-burnside-20261203/proof.md
    role: proof
    note: "§0 類解析（類目録・Fix_k 分割式・PSL 所属）・§1 定理A（k=8/9 分割表つき閉形式・d≤k 打ち切りの正当化・k=2 例外の指摘）・§2 補題E（偶数 k 完全分裂なし・対合論法）・§3 定理B（奇数 k: 完全分裂 ⟺ 2^{v₂(k−1)+1}|q−1 の一般形証明・系B1: k=9 ⟺ 16|q−1・系B2: k=5/7/3 の回収・系B3: k=11/13 の新規予言）・§4 準多項式（項別次数評価による上位係数普遍性の構造導出・d=3 補完性 (q²−11q+28)/162 vs (q²−7q+10)/162・対合 twisted キャンセル・周期 168/336/504/1008 と機械検出 840/1680/2520/5040 の差の説明）・§5 検証5系統・§6 数値・§7 限界。"
  - path: research/experiments/w87-k89-burnside-20261203/README.md
    role: summary
    note: "実行記録（5系統検証表・ファイル一覧・実装メモ・限界開示・次候補）。"
  - path: research/experiments/w87-k89-burnside-20261203/w87.js
    role: verifier
    note: "k=8/9 検証器。5モード: sweep（全素数冪で整数性・非負性・twisted 恒等式・完全分裂規準）、direct（42 素数冪 q≤125 の全要素掃引・GF(p^f) log/exp 表つき自己検証・det 平方 PSL 判定・類解析分子と厳密一致）、census（combinadic 全 subset 軌道 BFS・n>32 ガード）、fits（素数 78,496 個の類別 degree-(k−3) 有理数 Lagrange フィット+ホールドアウト+最小周期+上位係数普遍性抽出）、values。"
  - path: research/experiments/w87-k89-burnside-20261203/w87g.js
    role: verifier
    note: "一般 k（3..13）検証器。gsweep: 全素数冪 q≤10⁶ × k∈{3..13} の 866,074 検査で補題E・定理B（2^{v₂(k−1)+1}|q−1 規準）を全数検証。gvalues: 奇数 k ラダー（k=3,5,7,9,11,13）の完全分裂実例。k=2 は d≤k 打ち切りが不正確な特異ケースとして除外（2 重可迁性から N_2=1・G_split=0 は自明）。"
  - path: research/experiments/w87-k89-burnside-20261203/outputs/w87_sweep.txt
    role: data
    note: "系統1: 全素数冪 q≤10⁶（78,734 体）× k∈{8,9} 157,468 検査 0 失敗（631ms）。"
  - path: research/experiments/w87-k89-burnside-20261203/outputs/w87_direct.txt
    role: data
    note: "系統2: 42 素数冪 q≤125（char 2/3/5/7/11、q=121,125 含む）の全要素掃引ログ。要素数・PSL 要素数・ΣFix が類解析分子と厳密一致、84/84 OK。"
  - path: research/experiments/w87-k89-burnside-20261203/outputs/w87_census.txt
    role: data
    note: "系統3: 24 体（k=8: q≤31・k=9: q≤29）の全 subset 軌道 BFS。NPGL/NPSL/Gsplit 全一致。q=32 k=8 は 32bit mask 限界で SKIPPED（direct が代替）。"
  - path: research/experiments/w87-k89-burnside-20261203/outputs/w87_fits.txt
    role: data
    note: "系統4: 素数 5≤q≤10⁶ の類別フィット。k=8 384/386 類・k=9 1152/1154 類（点数 1 の {5},{7} 類を除外）、ホールドアウト全点 0 不一致、最小周期 NPGL(8):840/NPSL(8):1680/NPGL(9):2520/NPSL(9):5040、上位係数普遍性（NPGL(8) x⁵..x²・NPGL(9) x⁶..x²・Gsplit(8) x⁵..x³・Gsplit(9) x⁶..x⁴ が類非依存）、サンプル多項式。"
  - path: research/experiments/w87-k89-burnside-20261203/outputs/w87_gsweep.txt
    role: data
    note: "系統5: 全素数冪 q≤10⁶ × k∈{3..13} 866,074 検査 0 失敗（2,321ms）。補題E・定理B の全数検証。"
  - path: research/experiments/w87-k89-burnside-20261203/outputs/w87_gvalues.txt
    role: data
    note: "奇数 k ラダーの代表値（k=3: q=5,9,17 で完全分裂・q=7 で非分裂、k=5: q=9,17 完全分裂、k=7: q=9,17、k=9: q=17、k=11: q=17、k=13: q=17）。"
  - path: research/log/2026-12-03-w87-k89-burnside.md
    role: log
scope: "全素数冪 q。PGL(2,q) の P¹(F_q) 8/9 点部分集合軌道の PSL 分裂計数（安定化群分類不要の Burnside/twisted-Burnside 閉形式）と、一般 k の完全分裂規準。sweep/gsweep は q ≤ 10⁶ の全素数冪 78,734 体、direct は q ≤ 125 の 42 体全要素掃引、census は n ≤ 32 の 24 体全数、fits は素数 q ≤ 10⁶"
evidence: "全称証明（定理A: 類解析 + Burnside + Fix_k 分割表、補題E: 両対合の Fix>0 と 4|q∓1 排他性、定理B: twisted Burnside の Σ_off Fix = 0 判定 + split 偶数 d|k−1 のみが条件を破りうる解析 + 連鎖 2^s→2^{s+1}、§4 上位係数普遍性は項別次数評価 + d=3 補完性の構造導出）+ 機械検証 5 系統（sweep 157,468 検査・direct 42 体全要素掃引 84/84・census 24 体全数 BFS・fits 1,536 類ホールドアウト 0 不一致・gsweep 866,074 検査 0 失敗）。機械検証は実装検証であり主張の根拠は証明（proof.md §0–§4）"
---

# k=8/k=9 の Burnside 閉形式と完全分裂規準の一般形

## 命題

q を素数冪、Γ = PGL(2,q)、Γ⁺ = PSL(2,q)、X = P¹(F_q)。

1. **定理 A（閉形式、全称）**: k=8, k=9 に対し N_k^PGL・N_k^PSL・
   G_split は安定化群分類なしの Burnside/twisted-Burnside 単一和の
   明示閉形式で書ける（proof.md §1 の分割表: k=8 は split d∈{2,3,4,6,7,8}・
   ns d∈{2,4,8}・parabolic char∈{2,7}、k=9 は split d∈{2,3,4,7,8,9}・
   ns d∈{3,9}・parabolic char∈{2,3}）。各項は q の多項式で
   分母は q³−q のみ。k=6（K1557 の 13 型目録）・k=7（K1554 の型別解析）
   と違い、型目録を確定しなくても計数が完結する。
   ただし d ≤ k 打ち切りは k ≥ 3 でのみ正当（k=2 は任意の位数の
   split 元が 2 不動点対を固定するため例外。k=2 は 2 重可迁性から
   N_2 = 1・G_split = 0 が自明）。
2. **補題 E（偶数 k、全称）**: k ≥ 4 偶数、q 奇素数冪、q+1 ≥ k なら
   G_split(k,q) < N_k^PGL(q)。完全分裂は起きない。
   証明: split/ns 両対合が Fix_k > 0（分割 2·(k/2) と 2·((k−2)/2)+2）で、
   4\|q−1 と 4\|q+1 は排他的にちょうど一方が成立するため、
   ちょうど一方の対合類が Γ⁺ 外にあり、それが固定する k 集合の軌道は
   非分裂（K1543 定理1 の対偶）。
3. **定理 B（奇数 k の完全分裂規準、全称・主結果）**:
   k ≥ 3 奇数、q 奇素数冪、q ≥ k のとき
   **G_split(k,q) = N_k^PGL(q) ⟺ 2^{v₂(k−1)+1} \| q−1**。
   証明: twisted Burnside で完全分裂 ⟺ Σ_{g∉Γ⁺} Fix_k(g) = 0。
   k 奇では ns は [d\|k] で d 奇のみ・split 奇数 d も自動的に Γ⁺ 所属
   （d\|q∓1 奇 ⟹ d\|(q∓1)/2）なので、条件を破るのは split 偶数 d のみ、
   その分割は ad+b = k から b=1・ad = k−1 と定まり d \| k−1。
   (⟸) v₂(q−1) ≥ v₂(k−1)+1 なら全条件成立。(⟹) s = v₂(q−1) ≤ v₂(k−1)
   のとき d* = 2^s が条件を破り、Fix_k = 2C((q−1)/d*, (k−1)/d*) > 0
   （q ≥ k）。
   **系**: k=9 ⟺ 16\|q−1、k=7 ⟺ 4\|q−1（K1555 回収）、
   k=5 ⟺ 8\|q−1（K1556 定理W(a) 回収）、k=3 ⟺ 4\|q−1、
   k=11 ⟺ 4\|q−1、k=13 ⟺ 8\|q−1（後半 3 件は新規予言。k=11/13 は K1565 で記号交叉検証済み）。
4. **準多項式構造（構造導出 + 機械抽出）**: 素数上で
   N_k^PGL = P₀ + Σ[d\|q−1]P_d + Σ[d\|q+1]Q_d に分解し、
   類依存項の次数は k=8 で ≤ 1（d∈{3,4} が次数 1、d∈{6,7,8} が 0）、
   k=9 で d=3 が次数 2（split/ns の x² 係数が補完性で一致:
   (q²−11q+28)/162 と (q²−7q+10)/162）・d=4 が 1・d∈{7,8,9} が 0。
   よって **N_8^PGL の x⁵..x²・N_9^PGL の x⁶..x² は類非依存**。
   G_split 側は k=8 で split/ns 対合の twisted x³ 寄与が
   ε_split+ε_ns = 0 でキャンセル（依存は x² から、x³ = 31/8064 は
   恒等元項そのもの）、k=9 は ns 対合不在で ε_split(d=2) の反転が
   x³ に直接現れる。周期は構造的には 168/336（k=8）・504/1008（k=9）、
   機械検出値 840/1680・2520/5040 は点数不足で除外された
   単点類 {5},{7} の store 欠落の反映（5 倍）。
   周期の最小性と類別係数は K1562 で記号導出により厳密確定
   （全 19 本の項別商の閉形式・distinct 多項式 16/24/24・24/32/32・
   witness 付き最小周期 168/336/504/1008）。

## 数値（代表値、q: NPGL/NPSL/Gsplit）

- k=8: 13: 5/7/2、17: 17/27/10、25: 131/234/103、29: 289/531/242、
  32: 481/481/0、49: 4828/9403/4575、121: 547887/1091496/543609。
- k=9: 13: 3/5/2、17: 17/34/17（16\|16 完全分裂）、
  41: 6606/13211/6605（16\|40）、49: 21541/43082/21541（16\|48）、
  81: 552697/1105394/552697、
  121: 6889289/13778577/6889288（16∤120・非分裂軌道ちょうど 1）。
- 一般 k: k=3: q=5,9,17 で 1/2/1（完全分裂）・q=7 で 1/1/0、
  k=5: q=9: 2/4/2・q=17: 4/8/4、k=7: q=9: 1/2/1、
  k=11: q=17: 10/20/10、k=13: q=17: 4/8/4。

## 現在の根拠と限界

- proof.md §0–§3 が全称証明（類解析は K1559 §2 と同一の独立再実装、
  PSL 所属は w80 L1 の導出再掲）。機械検証 5 系統は実装の正しさの確認:
  sweep（全素数冪 q≤10⁶ × k∈{8,9}・157,468 検査・0 失敗）、
  direct（42 素数冪 q≤125 の全要素掃引・類解析分子と厳密一致・84/84）、
  census（24 体の全 subset 軌道 BFS・q=32 k=8 は 32bit 限界で SKIPPED
  を direct が代替）、fits（素数 78,496 個・1,536 類の
  degree-(k−3) 有理数フィット・ホールドアウト全点 0 不一致）、
  gsweep（全素数冪 × k∈{3..13}・866,074 検査・0 失敗）。
- 限界: §4 の周期の最小性は K1562 で解決済み（類間記号多項式比較により
  N_8^PGL=168・G_split(8)/N_8^PSL=336・N_9^PGL=504・
  G_split(9)/N_9^PSL=1008 が witness 付きで厳密確定・類別多項式は
  記号導出に格上げ・distinct 多項式 16/24/24・24/32/32・完全分裂
  規準の記号交叉検証つき）。上位係数普遍性は素数 q ≥ 11（k=8）/
  q ≥ 5（k=9）の構造導出で、全素数冪（char p ≤ k の parabolic 項を
  含む）への拡張は未整備。census は n ≤ 32。k=2 の閉形式は
  未整備（自明）。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体がなく
  未実行（慣例的開示）。
