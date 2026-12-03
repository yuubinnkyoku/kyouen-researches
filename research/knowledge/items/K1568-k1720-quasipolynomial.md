---
id: K1568
title: "k=17..20 の PGL/PSL k 点軌道数・分裂軌道数の厳密準多項式: NPGL 最小周期 4080/2448/2907（parity 半減・第4事例）/3420・GSPLIT=NPSL 8160/4896/11628/6840・崩壊数 NPGL 32/32/12（k=11 と同型）/36・GSPLIT 40/40/24/72・merge 商 8/17・1/6・9/19・1/5・定理B（k=17: 32|p−1 の128類・k=19: 4|p−1 の1728類）と補題E（k=18/20）の記号確認・w92/K1567 予測 16 値の全的中・単射性と merge の機械検証範囲を k=4..20 に拡大・215,718 評価の独立素数掃引"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, parity-halving]
aliases: [w93, k1720-quasipolynomial]
relations:
  - type: resolves
    target: K1567
    note: "K1567 の条件付き予測（単射性と merge の k ≥ 17 継続を仮定した k=17..20 の 16 予測値: NPGL 周期 4080/2448/2907/3420・GSPLIT 8160/4896/11628/6840・崩壊 NPGL 32/32/12/36・GSPLIT 40/40/24/72）が多項式エンジンによる厳密導出で全項目的中し、予測から確定値に昇格。単射性（崩壊数 = パターン数）と merge（A_k = B_k・項別商 8/17・1/6・9/19・1/5）の機械検証範囲が k=4..16 から k=4..20 に拡大（崩壊数・周期ともに計 68 値が published/パターン計算と一致）。"
  - type: extends
    target: K1564
    note: "補題M の予想表 k=17..20 行が確定値に変わる（NPGL 4080/2448/2907/3420・GSPLIT=NPSL 8160/4896/11628/6840）。k=17 の 4080 は M*_pgl(k) = lcm{μ(d)} と等号（上界に達する事例）。k=19 の 2907 は parity 半減の第4事例（k=5/10/15 に次ぐ・v2(L(19))=1）。k ≥ 21 は引き続き予想。"
  - type: extends
    target: K1566
    note: "w91 の多項式エンジン（PHI/PHI2 Ramanujan 和明示表・BigInt 有理演算・活性項の p^3−p 整除検証・全互素類 fiber-constancy 掃引 + witness 反例）を k=17..20 に直接拡張。PHI 表を d ≤ 20 まで・MINP 17/18→19・19/20→23・FSCRIT k=17→32・k=19→4・18/20→0（補題E）。w91 と同じ 4 系統の検証構造。"
  - type: extends
    target: K1560
    note: "定理B（full split ⟺ FSCRIT | p−1）の適用範囲が k=17・k=19 に拡大し、記号レベルで機械確認: k=17 は 32|p−1 の 128/2048 類、k=19 は 4|p−1 の 1728/3456 類がちょうど G_split = N_PGL。k=18/20 は補題E（偶数 k は full split なし）を記号確認。"
  - type: related
    target: K1565
    note: "k=19 の parity 半減 2907 は K1565/K1567 の半減補題（v2(L)=1 ⟹ NPGL は p mod L/2 で決まる）の第4適用事例として、多項式エンジンによる独立確認（M の約数掃引で最小周期が 2907 = 11628/4 = L(19)/2・M/4）。"
  - type: related
    target: K1541
    note: "splitD(k) = {d ≥ 2: ∃(a,b), ad+b=k, b ∈ {0,1,2}} の分割規則（universal Fix_k 分割式）は w91 TAB と同一の機械生成表を使用。k=17..20 の L(k) が 4080/2448/5814/3420 とパターン理論（K1567）の独立計算と一致。"
  - type: related
    target: K1542
    note: "nsD(k) = {d ≥ 2: d | k}・GSPLIT の ε = 2[2d|p∓1]−1 倍の構造を使用。merge 商（split d=k 項 = ns d=k 項の p^3−p 商: 8/17・1/6・9/19・1/5）が k=17..20 でも一致し、A_k = B_k が k=4..20 の全範囲で機械検証済みに。"
  - type: extended_by
    target: K1569
    note: "w93 エンジンを k=21..24 に直接拡張した後継。k=21..24 の周期・崩壊数（NPGL 7980/4620/5313/6072・崩壊 48/48/16/32・GSPLIT 15960/9240/21252/12144・72/72/32/48）・merge 商（2/7・5/22・11/23・1/6）が確定し、単射性と merge の機械検証範囲が k=4..24 に拡大。k=23 は parity 半減の第5事例で、崩壊 16 は素数 k でも k=11/19 型の 12 にならない新構造。"
artifacts:
  - path: research/experiments/w93-k1720-quasipolynomial-20261203/proof.md
    role: proof
    note: "§0 設定（M/互素類数/次数/MINP/FSCRIT）・§1 主結果（16 確定値の表・w92 予測との照合・k=19 半減と崩壊 12 の構造・merge 商・定理B/補題E）・§2 導出の仕組み・§3 独立検証（215,718 評価）・§4 根拠の強度（確定 vs 機械検証事実 vs 予想の区別）・§5 限界。"
  - path: research/experiments/w93-k1720-quasipolynomial-20261203/w93.js
    role: verifier
    note: "w91.js の k=17..20 拡張（2 モード: derive/verify）。derive: 全互素類のクラス多項式を BigInt 有理演算で厳密導出（活性項 5888/8608/8664/9744 がすべて p^3−p の正確倍数）・distinct 多項式計数・M の約数昇順 fiber-constancy 掃引 + witness 反例・定理B/補題E の記号確認・EXPECT（w92 予測値）との照合。verify: p < 200000 の 17977 素数 × 3 量 = 215,718 評価を w87 エンジン（独立実装）と照合し整値性 + full-split 判定を主張。"
  - path: research/experiments/w93-k1720-quasipolynomial-20261203/outputs/w93_derive.txt
    role: data
    note: "全導出（5.7s）: universal 部・全項別商（k=17..20 × split/ns × d）・NPGL/GSPLIT/NPSL の最小周期と witness 反例・distinct 多項式 464 本の代表類つき全列挙・定理B/補題E の記号確認。"
  - path: research/experiments/w93-k1720-quasipolynomial-20261203/outputs/w93_verify.txt
    role: data
    note: "215,718 評価 ALL OK（14.7s）+ 周期再主張（NPGL(19)=2907 は parity 半減予言の確認）。"
  - path: research/log/2026-12-03-w93-k1720-quasipolynomial.md
    role: log
scope: "素数 p > k、k = 17..20 に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) k 点部分集合軌道数・分裂軌道数の類別多項式の最小周期・崩壊数・merge・定理B/補題E の適用。素数冪は含まない。k ≥ 21 は予想のまま"
evidence: "全互素類（2048/1536/3456/1728 類）のクラス多項式を BigInt 有理演算で厳密導出し、活性項の p^3−p 整除性・distinct 多項式計数・M の約数全掃引による fiber-constancy + witness 反例による最小性・定理B/補題E の記号確認を実施。独立検証として p < 200000 の 17977 素数 × 3 量 = 215,718 評価が w87 準多項式エンジン（独立実装）と完全一致（整値性・full-split 判定込み・ALL OK）。w92/K1567 の純組み合わせ論的パターン計算による 16 予測値（周期 8 + 崩壊 8）が derive 実測と全項目一致し、予測が確定値に昇格。merge 商（8/17・1/6・9/19・1/5）により A_k = B_k が k=4..20 全範囲で機械検証済み。単射性の一般 k 証明は未解決のまま（k=4..20 機械検証止まり）"
---

# k=17..20 の厳密準多項式（w93）

## 命題

素数 p > k、k ∈ {17, 18, 19, 20} とする。
PGL(2,p) の P¹(F_p) k 点部分集合軌道数 N_PGL・分裂軌道数
G_split・PSL(2,p) 軌道数 N_PSL の、p mod M(k)（M = 2·lcm(D)・
D = splitD ∪ nsD）類別の値は以下の厳密準多項式で与えられ
（M(17)=8160・M(18)=4896・M(19)=11628・M(20)=6840）:

| k | 量 | 最小周期 | 崩壊数 |
|---|---|---|---|
| 17 | N_PGL | 4080 | 32 |
| 17 | G_split = N_PSL | 8160 | 40 |
| 18 | N_PGL | 2448 | 32 |
| 18 | G_split = N_PSL | 4896 | 40 |
| 19 | N_PGL | **2907**（半減） | **12** |
| 19 | G_split = N_PSL | 11628 | 24 |
| 20 | N_PGL | 3420 | 36 |
| 20 | G_split = N_PSL | 6840 | 72 |

さらに:

1. **merge**: 各 k で split d=k 項と ns d=k 項の p³−p 商は
   同一の定数 8/17・1/6・9/19・1/5。よって A_k = B_k。
2. **定理B**: k=17 は 32 | p−1 の 128/2048 類が、k=19 は
   4 | p−1 の 1728/3456 類が、ちょうど G_split = N_PGL
   （full split）。k=18/20 は full split なし（補題E）。
3. **k=19 の半減**: NPGL 最小周期 2907 = L(19)/2・M/4 で、
   parity 半減（v2(L)=1）の第4事例（k=5/10/15 に次ぐ）。
   崩壊 12 は k=11 と同型（実質座標 d=3/6/9/17/18/19 で
   d3・d6・d9 がタイド、d17=A・d18=A ⟹ d3=A により
   16 − 4 = 12）。

## 現在の根拠と限界

- 上記は全互素類の厳密導出（活性項 5888/8608/8664/9744 が
  すべて p³−p の正確倍数・witness 反例つき最小周期）と
  215,718 評価の独立素数掃引（w87 エンジンと ALL OK）による
  **機械検証済み確定値**。
- w92/K1567 の 16 予測値が全項目的中し、単射性と merge の
  機械検証範囲が k=4..20（計 68 値）に拡大。
- 限界: 単射性・merge の一般 k 証明は未解決（機械検証止まり）。
  k=21..24 も **K1569 で確定済み**（21: 7980・22: 4620・
  23 は半減で 5313〔第5 parity 事例〕・24: 6072）。
  k ≥ 25 は予想のまま（K1564 予想表参照）。素数のみ。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体が
  なく未実行（慣例的開示）。
