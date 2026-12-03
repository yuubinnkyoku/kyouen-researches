---
id: K1571
title: "k=29..32 の PGL/PSL k 点軌道数・分裂軌道数の厳密準多項式: NPGL 最小周期 21924/12180/13485（parity 半減・第7事例・素数 k では4例目）/14880・GSPLIT=NPSL 43848/24360/53940/29760・崩壊数 NPGL 32/48/16（k=31 は素数 k でも崩壊 16 の k=23 型・「素数 k ⟹ 崩壊 12」否定の第2確認）/64・GSPLIT 48/72/32/80・merge 商 14/29・2/15・15/31・1/4・定理B（k=29: 8|p−1 の3024類・k=31: 4|p−1 の6720類）と補題E（k=30/32）の記号確認・w92/K1567 予測 16 値の全的中・単射性と merge の機械検証範囲を k=4..32 に拡大（計 116 値）・215,676 評価の独立素数掃引"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, parity-halving]
aliases: [w96, k2932-quasipolynomial]
relations:
  - type: resolves
    target: K1567
    note: "K1567 の条件付き予測（k=29..32 の 16 予測値: NPGL 周期 21924/12180/13485/14880・GSPLIT 43848/24360/53940/29760・崩壊 NPGL 32/48/16/64・GSPLIT 48/72/32/80）が多項式エンジンによる厳密導出で全項目的中し、予測から確定値に昇格。単射性（崩壊数 = パターン数）と merge（A_k = B_k・項別商 14/29・2/15・15/31・1/4）の機械検証範囲が k=4..32（崩壊数・周期ともに計 116 値）に拡大。"
  - type: extends
    target: K1564
    note: "補題M の予想表 k=29..32 行が確定値に変わる（NPGL 21924/12180/13485/14880・GSPLIT=NPSL 43848/24360/53940/29760）。k=31 の 13485 は parity 半減の第7事例（k=5/10/15/19/23/27 に次ぐ・v2(L(31))=1・素数 k では4例目）。k ≥ 33 は引き続き予想。"
  - type: extends
    target: K1570
    note: "w95 の多項式エンジンを k=29..32 に直接拡張。PHI 表を d ≤ 32 まで・MINP 37・FSCRIT k=29→8・k=31→4・30/32→0（補題E）・witness ell リストに 29/31 を追加（Tmin の素因数が従来リストの範囲外になるのは初めて）。w93..w95 と同じ 4 系統の検証構造。"
  - type: extends
    target: K1560
    note: "定理B（full split ⟺ 2^(v2(k−1)+1) | p−1）の適用範囲が k=29・k=31 に拡大し、記号レベルで機械確認: k=29 は 8|p−1 の 3024/12096 類、k=31 は 4|p−1 の 6720/13440 類がちょうど G_split = N_PGL。k=30/32 は補題E（偶数 k は full split なし）を記号確認。"
  - type: related
    target: K1565
    note: "k=31 の parity 半減 13485 は半減補題（v2(L)=1 ⟹ NPGL は p mod L/2 で決まる）の第7適用事例として、多項式エンジンによる独立確認（M の約数掃引で最小周期が 13485 = 26970/2 = L(31)/2・M/4）。素数 k では k=5/19/23/31 の4例目。"
  - type: related
    target: K1569
    note: "k=31 の崩壊 16 は k=23 の崩壊 16 と同型（素数 k・強制相関なし）の第2事例。k=31 の実質座標 d=3/5/6/10/15/29/30/31 は d3=d6・d5=d10・d15=d30=d3∧d5 の従属で独立座標 4 個 → 2^4 = 16。「素数 k ⟹ 崩壊 12」が k=11/19 の偶然であることの再確認。"
  - type: related
    target: K1541
    note: "splitD(k) = {d ≥ 2: ∃(a,b), ad+b=k, b ∈ {0,1,2}} の分割規則（universal Fix_k 分割式）。TAB を patch スクリプト内で規則から機械生成し、split/ns の d 集合・(a,b) 対・L(k) = 21924/12180/26970/14880 が w92 pattern.js の独立計算とすべて一致することを事前検証。"
  - type: related
    target: K1542
    note: "nsD(k) = {d ≥ 2: d | k}・GSPLIT の ε = 2[2d|p∓1]−1 倍の構造を使用。merge 商（split d=k 項 = ns d=k 項の p^3−p 商: 14/29・2/15・15/31・1/4）が k=29..32 でも一致し、A_k = B_k が k=4..32 の全範囲で機械検証済みに。"
  - type: extended_by
    target: K1572
    note: "w96 のエンジンが k=33..35 に直接拡張され、予想表の 33..35 行も確定（NPGL 32736/17952/19635・GSPLIT=NPSL 65472/35904/78540・崩壊 NPGL 60/60/72・GSPLIT 72/72/144・merge 商 10/33・4/17・12/35）。k=35 の 19635 は parity 半減の第8事例（奇半素数では k=15 に次ぐ第2事例）。k=35 の崩壊 72/144 は k=4..35 で最大。単射性と merge の機械検証範囲が k=4..35（計 128 値）に拡大。k=36 は L=235620 で重く延期、k ≥ 36 は予想のまま。"
artifacts:
  - path: research/experiments/w96-k2932-quasipolynomial-20261203/proof.md
    role: proof
    note: "§0 設定（M/互素類数/次数/MINP/FSCRIT・TAB の事前検証）・§1 主結果（16 確定値の表・w92 予測との照合・k=31 半減と崩壊 16 の構造・merge 商・定理B/補題E）・§2 導出の仕組み（ell リスト拡張）・§3 独立検証（215,676 評価）・§4 根拠の強度・§5 限界。"
  - path: research/experiments/w96-k2932-quasipolynomial-20261203/w96.js
    role: verifier
    note: "w95.js の k=29..32 拡張（2 モード: derive/verify）。derive: 全互素類のクラス多項式を BigInt 有理演算で厳密導出（活性項 32784/34688/38336/43456 がすべて p^3−p の正確倍数）・distinct 多項式計数・M の約数昇順 fiber-constancy 掃引 + witness 反例（ell に 29/31 追加）・定理B/補題E の記号確認・EXPECT（w92 予測値）との照合。verify: p < 200000 の 17973 素数 × 3 量 = 215,676 評価を w87 エンジン（独立実装）と照合し整値性 + full-split 判定を主張。"
  - path: research/experiments/w96-k2932-quasipolynomial-20261203/predict96.js
    role: verifier
    note: "w92 pattern.js の predict モードの k リストを 29..32 に差し替えたもの（予測値の出所）。patterns モードで k=31 の崩壊 16 のパターン全列挙にも使用。"
  - path: research/experiments/w96-k2932-quasipolynomial-20261203/outputs/w96_predict.txt
    role: data
    note: "k=29..32 予測表（L/M/互素類数/実質座標/パターン数/予測最小周期）。derive 実測 16 値と全項目一致。"
  - path: research/experiments/w96-k2932-quasipolynomial-20261203/outputs/w96_derive.txt
    role: data
    note: "全導出（117.4s）: universal 部・全項別商（k=29..32 × split/ns × d）・NPGL/GSPLIT/NPSL の最小周期と witness 反例・distinct 多項式 496 本の代表類つき全列挙・定理B/補題E の記号確認。"
  - path: research/experiments/w96-k2932-quasipolynomial-20261203/outputs/w96_verify.txt
    role: data
    note: "215,676 評価 ALL OK（136.8s）+ 周期再主張（NPGL(31)=13485 は parity 半減予言の確認・第7事例・素数 k では4例目）。"
  - path: research/experiments/w96-k2932-quasipolynomial-20261203/outputs/w96_k31_npgl_patterns.txt
    role: data
    note: "k=31 NPGL の 16 パターン全列挙（状態ベクトル・類数・代表類。合計 13440 ✓）。崩壊 16 の構造（d3=d6・d5=d10・d15=d30=d3∧d5 の従属で独立座標 d3/d5/d29/d31 の 4 個 → 2^4）の根拠。"
  - path: research/experiments/w96-k2932-quasipolynomial-20261203/outputs/w96_k31_gsplit_patterns.txt
    role: data
    note: "k=31 GSPLIT の 32 パターン全列挙（合計 13440 ✓）。"
  - path: research/log/2026-12-03-w96-k2932-quasipolynomial.md
    role: log
scope: "素数 p > k、k = 29..32 に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) k 点部分集合軌道数・分裂軌道数の類別多項式の最小周期・崩壊数・merge・定理B/補題E の適用。素数冪は含まない。k=33..35 は K1572 で確定済み・k ≥ 36 は予想のまま"
evidence: "全互素類（12096/5376/13440/7680 類）のクラス多項式を BigInt 有理演算で厳密導出し、活性項の p^3−p 整除性・distinct 多項式計数・M の約数全掃引による fiber-constancy + witness 反例による最小性・定理B/補題E の記号確認を実施。独立検証として p < 200000 の 17973 素数 × 3 量 = 215,676 評価が w87 準多項式エンジン（独立実装）と完全一致（整値性・full-split 判定込み・ALL OK）。w92/K1567 の純組み合わせ論的パターン計算による 16 予測値が derive 実測と全項目一致し、予測が確定値に昇格。merge 商（14/29・2/15・15/31・1/4）により A_k = B_k が k=4..32 全範囲で機械検証済み。k=31 の崩壊 16（素数 k でも k=11/19 型の 12 にならない・k=23 型の第2事例）はパターン全列挙で構造的に同定。単射性の一般 k 証明は未解決のまま（k=4..32 機械検証止まり）"
---

# k=29..32 の厳密準多項式（w96）

## 命題

素数 p > k、k ∈ {29, 30, 31, 32} とする。
PGL(2,p) の P¹(F_p) k 点部分集合軌道数 N_PGL・分裂軌道数
G_split・PSL(2,p) 軌道数 N_PSL の、p mod M(k)（M = 2·lcm(D)・
D = splitD ∪ nsD）類別の値は以下の厳密準多項式で与えられ
（M(29)=43848・M(30)=24360・M(31)=53940・M(32)=29760）:

| k | 量 | 最小周期 | 崩壊数 |
|---|---|---|---|
| 29 | N_PGL | 21924 | 32 |
| 29 | G_split = N_PSL | 43848 | 48 |
| 30 | N_PGL | 12180 | 48 |
| 30 | G_split = N_PSL | 24360 | 72 |
| 31 | N_PGL | **13485**（半減） | **16** |
| 31 | G_split = N_PSL | 53940 | 32 |
| 32 | N_PGL | 14880 | 64 |
| 32 | G_split = N_PSL | 29760 | 80 |

さらに:

1. **merge**: 各 k で split d=k 項と ns d=k 項の p³−p 商は
   同一の定数 14/29・2/15・15/31・1/4。よって A_k = B_k。
2. **定理B**: k=29 は 8 | p−1 の 3024/12096 類が、k=31 は
   4 | p−1 の 6720/13440 類が、ちょうど G_split = N_PGL
   （full split）。k=30/32 は full split なし（補題E）。
3. **k=31 の半減**: NPGL 最小周期 13485 = L(31)/2・M/4 で、
   parity 半減（v2(L)=1）の第7事例（k=5/10/15/19/23/27 に次ぐ）。
   素数 k では k=5/19/23/31 の4例目（L(31)=2·3·5·29·31=26970）。
4. **k=31 の崩壊 16**: 実質座標 d=3/5/6/10/15/29/30/31 は
   d3=d6・d5=d10・d15=d30=d3∧d5 の従属で独立座標が
   d3/d5/d29/d31 の 4 個 → 2⁴ = 16。
   **「素数 k ⟹ 崩壊 12」否定の第2確認**
   （k=23 に次ぐ。k=11/19 型の強制相関は存在しない）。

## 現在の根拠と限界

- 上記は全互素類の厳密導出（活性項 32784/34688/38336/43456 が
  すべて p³−p の正確倍数・witness 反例つき最小周期）と
  215,676 評価の独立素数掃引（w87 エンジンと ALL OK）による
  **機械検証済み確定値**。
- w92/K1567 の 16 予測値が全項目的中し、単射性と merge の
  機械検証範囲が k=4..32（計 116 値）に拡大。
- 限界: 単射性・merge の一般 k 証明は未解決（機械検証止まり）。
  k=33..35 も K1572 で確定済み（33: 32736・34: 17952・35 は半減で
  19635〔第8 parity 事例・奇半素数では第2事例〕）。
  k ≥ 36 は予想のまま（K1564 予想表参照）。素数のみ。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体が
  なく未実行（慣例的開示）。
