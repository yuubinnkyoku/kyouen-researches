---
id: K1569
title: "k=21..24 の PGL/PSL k 点軌道数・分裂軌道数の厳密準多項式: NPGL 最小周期 7980/4620/5313（parity 半減・第5事例）/6072・GSPLIT=NPSL 15960/9240/21252/12144・崩壊数 NPGL 48/48/16（k=23 は素数 k でも k=11/19 型の 12 にならない新構造）/32・GSPLIT 72/72/32/48・merge 商 2/7・5/22・11/23・1/6・定理B（k=21: 8|p−1 の864類・k=23: 4|p−1 の2640類）と補題E（k=22/24）の記号確認・w92/K1567 予測 16 値の全的中・単射性と merge の機械検証範囲を k=4..24 に拡大・215,700 評価の独立素数掃引"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, parity-halving]
aliases: [w94, k2124-quasipolynomial]
relations:
  - type: resolves
    target: K1567
    note: "K1567 の条件付き予測（k=21..24 の 16 予測値: NPGL 周期 7980/4620/5313/6072・GSPLIT 15960/9240/21252/12144・崩壊 NPGL 48/48/16/32・GSPLIT 72/72/32/48）が多項式エンジンによる厳密導出で全項目的中し、予測から確定値に昇格。単射性（崩壊数 = パターン数）と merge（A_k = B_k・項別商 2/7・5/22・11/23・1/6）の機械検証範囲が k=4..24（崩壊数・周期ともに計 84 値）に拡大。"
  - type: extends
    target: K1564
    note: "補題M の予想表 k=21..24 行が確定値に変わる（NPGL 7980/4620/5313/6072・GSPLIT=NPSL 15960/9240/21252/12144）。k=23 の 5313 は parity 半減の第5事例（k=5/10/15/19 に次ぐ・v2(L(23))=1）。k ≥ 25 は引き続き予想。"
  - type: extends
    target: K1568
    note: "w93 の多項式エンジン（PHI/PHI2 Ramanujan 和明示表・BigInt 有理演算・活性項の p^3−p 整除検証・全互素類 fiber-constancy 掃引 + witness 反例）を k=21..24 に直接拡張。PHI 表を d ≤ 24 まで・MINP 29・FSCRIT k=21→8・k=23→4・22/24→0（補題E）・witness ell リストに 23 を追加。w93 と同じ 4 系統の検証構造。"
  - type: extends
    target: K1560
    note: "定理B（full split ⟺ 2^(v2(k−1)+1) | p−1）の適用範囲が k=21・k=23 に拡大し、記号レベルで機械確認: k=21 は 8|p−1 の 864/3456 類、k=23 は 4|p−1 の 2640/5280 類がちょうど G_split = N_PGL。k=22/24 は補題E（偶数 k は full split なし）を記号確認。"
  - type: related
    target: K1565
    note: "k=23 の parity 半減 5313 は半減補題（v2(L)=1 ⟹ NPGL は p mod L/2 で決まる）の第5適用事例として、多項式エンジンによる独立確認（M の約数掃引で最小周期が 5313 = 10626/2 = L(23)/2・M/4）。"
  - type: related
    target: K1541
    note: "splitD(k) = {d ≥ 2: ∃(a,b), ad+b=k, b ∈ {0,1,2}} の分割規則（universal Fix_k 分割式）。TAB を規則から機械生成し、split/ns の d 集合・(a,b) 対・L(k) = 7980/4620/10626/6072 が w92 pattern.js の独立計算とすべて一致することを事前検証。"
  - type: related
    target: K1542
    note: "nsD(k) = {d ≥ 2: d | k}・GSPLIT の ε = 2[2d|p∓1]−1 倍の構造を使用。merge 商（split d=k 項 = ns d=k 項の p^3−p 商: 2/7・5/22・11/23・1/6）が k=21..24 でも一致し、A_k = B_k が k=4..24 の全範囲で機械検証済みに。"
  - type: extended_by
    target: K1570
    note: "w94 のエンジンが k=25..28 に直接拡張され、予想表の 25..28 行も確定（NPGL 13800/7800/8775/9828・GSPLIT=NPSL 27600/15600/35100/19656・崩壊 NPGL 60/54/36/48・GSPLIT 80/72/72/96・merge 商 2/5・3/13・1/3・3/14）。k=27 の 8775 は parity 半減の第6事例で初の奇素数冪 k。単射性と merge の機械検証範囲が k=4..28（計 100 値）に拡大。k ≥ 29 は予想のまま。"
artifacts:
  - path: research/experiments/w94-k2124-quasipolynomial-20261203/proof.md
    role: proof
    note: "§0 設定（M/互素類数/次数/MINP/FSCRIT・TAB の事前検証）・§1 主結果（16 確定値の表・w92 予測との照合・k=23 半減と崩壊 16 の構造・merge 商・定理B/補題E）・§2 導出の仕組み・§3 独立検証（215,700 評価）・§4 根拠の強度・§5 限界。"
  - path: research/experiments/w94-k2124-quasipolynomial-20261203/w94.js
    role: verifier
    note: "w93.js の k=21..24 拡張（2 モード: derive/verify）。derive: 全互素類のクラス多項式を BigInt 有理演算で厳密導出（活性項 12720/8208/10776/22864 がすべて p^3−p の正確倍数）・distinct 多項式計数・M の約数昇順 fiber-constancy 掃引 + witness 反例・定理B/補題E の記号確認・EXPECT（w92 予測値）との照合。verify: p < 200000 の 17975 素数 × 3 量 = 215,700 評価を w87 エンジン（独立実装）と照合し整値性 + full-split 判定を主張。"
  - path: research/experiments/w94-k2124-quasipolynomial-20261203/predict94.js
    role: verifier
    note: "w92 pattern.js の predict モードの k リストを 21..24 に差し替えたもの（予測値の出所）。patterns モードで k=23 の崩壊 16 のパターン全列挙にも使用。"
  - path: research/experiments/w94-k2124-quasipolynomial-20261203/outputs/w94_predict.txt
    role: data
    note: "k=21..24 予測表（L/M/互素類数/実質座標/パターン数/予測最小周期）。derive 実測 16 値と全項目一致。"
  - path: research/experiments/w94-k2124-quasipolynomial-20261203/outputs/w94_derive.txt
    role: data
    note: "全導出（19.8s）: universal 部・全項別商（k=21..24 × split/ns × d）・NPGL/GSPLIT/NPSL の最小周期と witness 反例・distinct 多項式 592 本の代表類つき全列挙・定理B/補題E の記号確認。"
  - path: research/experiments/w94-k2124-quasipolynomial-20261203/outputs/w94_verify.txt
    role: data
    note: "215,700 評価 ALL OK（32.5s）+ 周期再主張（NPGL(23)=5313 は parity 半減予言の確認・第5事例）。"
  - path: research/experiments/w94-k2124-quasipolynomial-20261203/outputs/w94_k23_npgl_patterns.txt
    role: data
    note: "k=23 NPGL の 16 パターン全列挙（状態ベクトル・類数・代表類。合計 5280 ✓）。崩壊 16 の構造（d3 と d7 が独立で k=11/19 型の相関が存在しない）の根拠。"
  - path: research/experiments/w94-k2124-quasipolynomial-20261203/outputs/w94_k23_gsplit_patterns.txt
    role: data
    note: "k=23 GSPLIT の 32 パターン全列挙（合計 5280 ✓）。"
  - path: research/log/2026-12-03-w94-k2124-quasipolynomial.md
    role: log
scope: "素数 p > k、k = 21..24 に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) k 点部分集合軌道数・分裂軌道数の類別多項式の最小周期・崩壊数・merge・定理B/補題E の適用。素数冪は含まない。k=25..28 は K1570 で確定済み・k ≥ 29 は予想のまま"
evidence: "全互素類（3456/1920/5280/3520 類）のクラス多項式を BigInt 有理演算で厳密導出し、活性項の p^3−p 整除性・distinct 多項式計数・M の約数全掃引による fiber-constancy + witness 反例による最小性・定理B/補題E の記号確認を実施。独立検証として p < 200000 の 17975 素数 × 3 量 = 215,700 評価が w87 準多項式エンジン（独立実装）と完全一致（整値性・full-split 判定込み・ALL OK）。w92/K1567 の純組み合わせ論的パターン計算による 16 予測値が derive 実測と全項目一致し、予測が確定値に昇格。merge 商（2/7・5/22・11/23・1/6）により A_k = B_k が k=4..24 全範囲で機械検証済み。k=23 の崩壊 16（素数 k でも k=11/19 型の 12 にならない）はパターン全列挙で構造的に同定。単射性の一般 k 証明は未解決のまま（k=4..24 機械検証止まり）"
---

# k=21..24 の厳密準多項式（w94）

## 命題

素数 p > k、k ∈ {21, 22, 23, 24} とする。
PGL(2,p) の P¹(F_p) k 点部分集合軌道数 N_PGL・分裂軌道数
G_split・PSL(2,p) 軌道数 N_PSL の、p mod M(k)（M = 2·lcm(D)・
D = splitD ∪ nsD）類別の値は以下の厳密準多項式で与えられ
（M(21)=15960・M(22)=9240・M(23)=21252・M(24)=12144）:

| k | 量 | 最小周期 | 崩壊数 |
|---|---|---|---|
| 21 | N_PGL | 7980 | 48 |
| 21 | G_split = N_PSL | 15960 | 72 |
| 22 | N_PGL | 4620 | 48 |
| 22 | G_split = N_PSL | 9240 | 72 |
| 23 | N_PGL | **5313**（半減） | **16** |
| 23 | G_split = N_PSL | 21252 | 32 |
| 24 | N_PGL | 6072 | 32 |
| 24 | G_split = N_PSL | 12144 | 48 |

さらに:

1. **merge**: 各 k で split d=k 項と ns d=k 項の p³−p 商は
   同一の定数 2/7・5/22・11/23・1/6。よって A_k = B_k。
2. **定理B**: k=21 は 8 | p−1 の 864/3456 類が、k=23 は
   4 | p−1 の 2640/5280 類が、ちょうど G_split = N_PGL
   （full split）。k=22/24 は full split なし（補題E）。
3. **k=23 の半減**: NPGL 最小周期 5313 = L(23)/2・M/4 で、
   parity 半減（v2(L)=1）の第5事例（k=5/10/15/19 に次ぐ）。
4. **k=23 の崩壊 16**: 実質座標 d=3/7/11/21/22/23 で
   d3 と d7 が独立（k=11 の d9=A ⟹ d3=A・k=19 の
   d17=A ⟹ d3=A に対応する相関が存在しない）。
   **「素数 k ⟹ 崩壊 12」は k=11/19 の偶然で一般則でない**
   ことが確定（w92 予測はこの点も正しく予言）。

## 現在の根拠と限界

- 上記は全互素類の厳密導出（活性項 12720/8208/10776/22864 が
  すべて p³−p の正確倍数・witness 反例つき最小周期）と
  215,700 評価の独立素数掃引（w87 エンジンと ALL OK）による
  **機械検証済み確定値**。
- w92/K1567 の 16 予測値が全項目的中し、単射性と merge の
  機械検証範囲が k=4..24（計 84 値）に拡大。
- 限界: 単射性・merge の一般 k 証明は未解決（機械検証止まり）。
  k=25..28 も K1570 で確定済み（25: 13800・26: 7800・27 は半減で
  8775〔第6 parity 事例・奇素数冪初〕・28: 9828）。
  k ≥ 29 は予想のまま（K1564 予想表参照）。素数のみ。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体が
  なく未実行（慣例的開示）。

