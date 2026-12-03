---
id: K1570
title: "k=25..28 の PGL/PSL k 点軌道数・分裂軌道数の厳密準多項式: NPGL 最小周期 13800/7800/8775（parity 半減・第6事例・初の奇素数冪 k=27=3³）/9828・GSPLIT=NPSL 27600/15600/35100/19656・崩壊数 NPGL 60/54/36/48・GSPLIT 80/72/72/96・merge 商 2/5・3/13・1/3・3/14・定理B（k=25: 16|p−1 の880類・k=27: 4|p−1 の4320類）と補題E（k=26/28）の記号確認・w92/K1567 予測 16 値の全的中・単射性と merge の機械検証範囲を k=4..28 に拡大（計 100 値）・215,688 評価の独立素数掃引"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, parity-halving]
aliases: [w95, k2528-quasipolynomial]
relations:
  - type: resolves
    target: K1567
    note: "K1567 の条件付き予測（k=25..28 の 16 予測値: NPGL 周期 13800/7800/8775/9828・GSPLIT 27600/15600/35100/19656・崩壊 NPGL 60/54/36/48・GSPLIT 80/72/72/96）が多項式エンジンによる厳密導出で全項目的中し、予測から確定値に昇格。単射性（崩壊数 = パターン数）と merge（A_k = B_k・項別商 2/5・3/13・1/3・3/14）の機械検証範囲が k=4..28（崩壊数・周期ともに計 100 値）に拡大。"
  - type: extends
    target: K1564
    note: "補題M の予想表 k=25..28 行が確定値に変わる（NPGL 13800/7800/8775/9828・GSPLIT=NPSL 27600/15600/35100/19656）。k=27 の 8775 は parity 半減の第6事例（k=5/10/15/19/23 に次ぐ・v2(L(27))=1）で初の奇素数冪 k。k ≥ 29 は引き続き予想。"
  - type: extends
    target: K1569
    note: "w94 の多項式エンジン（PHI/PHI2 Ramanujan 和明示表・BigInt 有理演算・活性項の p^3−p 整除検証・全互素類 fiber-constancy 掃引 + witness 反例）を k=25..28 に直接拡張。PHI 表を d ≤ 28 まで・MINP 31・FSCRIT k=25→16・k=27→4・26/28→0（補題E）。w93/w94 と同じ 4 系統の検証構造。"
  - type: extends
    target: K1560
    note: "定理B（full split ⟺ 2^(v2(k−1)+1) | p−1）の適用範囲が k=25・k=27 に拡大し、記号レベルで機械確認: k=25 は 16|p−1 の 880/7040 類、k=27 は 4|p−1 の 4320/8640 類がちょうど G_split = N_PGL。k=26/28 は補題E（偶数 k は full split なし）を記号確認。"
  - type: related
    target: K1565
    note: "k=27 の parity 半減 8775 は半減補題（v2(L)=1 ⟹ NPGL は p mod L/2 で決まる）の第6適用事例として、多項式エンジンによる独立確認（M の約数掃引で最小周期が 8775 = 17550/2 = L(27)/2・M/4）。初の奇素数冪 k（27=3³）で、半減の決定因が k の素因数構造でなく v2(L(k)) であることを支持。"
  - type: related
    target: K1541
    note: "splitD(k) = {d ≥ 2: ∃(a,b), ad+b=k, b ∈ {0,1,2}} の分割規則（universal Fix_k 分割式）。TAB を規則から機械生成し、split/ns の d 集合・(a,b) 対・L(k) = 13800/7800/17550/9828 が w92 pattern.js の独立計算とすべて一致することを事前検証。"
  - type: related
    target: K1542
    note: "nsD(k) = {d ≥ 2: d | k}・GSPLIT の ε = 2[2d|p∓1]−1 倍の構造を使用。merge 商（split d=k 項 = ns d=k 項の p^3−p 商: 2/5・3/13・1/3・3/14）が k=25..28 でも一致し、A_k = B_k が k=4..28 の全範囲で機械検証済みに。"
  - type: extended_by
    target: K1571
    note: "w95 のエンジンが k=29..32 に直接拡張され、予想表の 29..32 行も確定（NPGL 21924/12180/13485/14880・GSPLIT=NPSL 43848/24360/53940/29760・崩壊 NPGL 32/48/16/64・GSPLIT 48/72/32/80・merge 商 14/29・2/15・15/31・1/4）。k=31 の 13485 は parity 半減の第7事例（素数 k では4例目）。k=31 の崩壊 16 は k=23 型の第2事例（「素数 k ⟹ 崩壊 12」否定の再確認）。単射性と merge の機械検証範囲が k=4..32（計 116 値）に拡大。k ≥ 33 は予想のまま。"
artifacts:
  - path: research/experiments/w95-k2528-quasipolynomial-20261203/proof.md
    role: proof
    note: "§0 設定（M/互素類数/次数/MINP/FSCRIT・TAB の事前検証）・§1 主結果（16 確定値の表・w92 予測との照合・k=27 半減と崩壊 36 の構造・merge 商・定理B/補題E）・§2 導出の仕組み・§3 独立検証（215,688 評価）・§4 根拠の強度・§5 限界。"
  - path: research/experiments/w95-k2528-quasipolynomial-20261203/w95.js
    role: verifier
    note: "w94.js の k=25..28 拡張（2 モード: derive/verify）。derive: 全互素類のクラス多項式を BigInt 有理演算で厳密導出（活性項 26544/18272/25152/24480 がすべて p^3−p の正確倍数）・distinct 多項式計数・M の約数昇順 fiber-constancy 掃引 + witness 反例・定理B/補題E の記号確認・EXPECT（w92 予測値）との照合。verify: p < 200000 の 17974 素数 × 3 量 = 215,688 評価を w87 エンジン（独立実装）と照合し整値性 + full-split 判定を主張。"
  - path: research/experiments/w95-k2528-quasipolynomial-20261203/predict95.js
    role: verifier
    note: "w92 pattern.js の predict モードの k リストを 25..28 に差し替えたもの（予測値の出所）。patterns モードで k=27 の崩壊 36 のパターン全列挙にも使用。"
  - path: research/experiments/w95-k2528-quasipolynomial-20261203/outputs/w95_predict.txt
    role: data
    note: "k=25..28 予測表（L/M/互素類数/実質座標/パターン数/予測最小周期）。derive 実測 16 値と全項目一致。"
  - path: research/experiments/w95-k2528-quasipolynomial-20261203/outputs/w95_derive.txt
    role: data
    note: "全導出（55.2s）: universal 部・全項別商（k=25..28 × split/ns × d）・NPGL/GSPLIT/NPSL の最小周期と witness 反例・distinct 多項式 518 本の代表類つき全列挙・定理B/補題E の記号確認。"
  - path: research/experiments/w95-k2528-quasipolynomial-20261203/outputs/w95_verify.txt
    role: data
    note: "215,688 評価 ALL OK（70.6s）+ 周期再主張（NPGL(27)=8775 は parity 半減予言の確認・第6事例・初の奇素数冪 k）。"
  - path: research/experiments/w95-k2528-quasipolynomial-20261203/outputs/w95_k27_npgl_patterns.txt
    role: data
    note: "k=27 NPGL の 36 パターン全列挙（状態ベクトル・類数・代表類。合計 8640 ✓）。崩壊 36 の構造（nsD={3,9,27} の d=3/9 が split/ns 両側座標・d=27 merge 座標）の根拠。"
  - path: research/experiments/w95-k2528-quasipolynomial-20261203/outputs/w95_k27_gsplit_patterns.txt
    role: data
    note: "k=27 GSPLIT の 72 パターン全列挙（合計 8640 ✓）。"
  - path: research/log/2026-12-03-w95-k2528-quasipolynomial.md
    role: log
scope: "素数 p > k、k = 25..28 に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) k 点部分集合軌道数・分裂軌道数の類別多項式の最小周期・崩壊数・merge・定理B/補題E の適用。素数冪は含まない。k=29..32 は K1571 で確定済み・k ≥ 33 は予想のまま"
evidence: "全互素類（7040/3840/8640/5184 類）のクラス多項式を BigInt 有理演算で厳密導出し、活性項の p^3−p 整除性・distinct 多項式計数・M の約数全掃引による fiber-constancy + witness 反例による最小性・定理B/補題E の記号確認を実施。独立検証として p < 200000 の 17974 素数 × 3 量 = 215,688 評価が w87 準多項式エンジン（独立実装）と完全一致（整値性・full-split 判定込み・ALL OK）。w92/K1567 の純組み合わせ論的パターン計算による 16 予測値が derive 実測と全項目一致し、予測が確定値に昇格。merge 商（2/5・3/13・1/3・3/14）により A_k = B_k が k=4..28 全範囲で機械検証済み。k=27 の崩壊 36 はパターン全列挙で構造的に同定。単射性の一般 k 証明は未解決のまま（k=4..28 機械検証止まり）"
---

# k=25..28 の厳密準多項式（w95）

## 命題

素数 p > k、k ∈ {25, 26, 27, 28} とする。
PGL(2,p) の P¹(F_p) k 点部分集合軌道数 N_PGL・分裂軌道数
G_split・PSL(2,p) 軌道数 N_PSL の、p mod M(k)（M = 2·lcm(D)・
D = splitD ∪ nsD）類別の値は以下の厳密準多項式で与えられ
（M(25)=27600・M(26)=15600・M(27)=35100・M(28)=19656）:

| k | 量 | 最小周期 | 崩壊数 |
|---|---|---|---|
| 25 | N_PGL | 13800 | 60 |
| 25 | G_split = N_PSL | 27600 | 80 |
| 26 | N_PGL | 7800 | 54 |
| 26 | G_split = N_PSL | 15600 | 72 |
| 27 | N_PGL | **8775**（半減） | **36** |
| 27 | G_split = N_PSL | 35100 | 72 |
| 28 | N_PGL | 9828 | 48 |
| 28 | G_split = N_PSL | 19656 | 96 |

さらに:

1. **merge**: 各 k で split d=k 項と ns d=k 項の p³−p 商は
   同一の定数 2/5・3/13・1/3・3/14。よって A_k = B_k。
2. **定理B**: k=25 は 16 | p−1 の 880/7040 類が、k=27 は
   4 | p−1 の 4320/8640 類が、ちょうど G_split = N_PGL
   （full split）。k=26/28 は full split なし（補題E）。
3. **k=27 の半減**: NPGL 最小周期 8775 = L(27)/2・M/4 で、
   parity 半減（v2(L)=1）の第6事例（k=5/10/15/19/23 に次ぐ）。
   **初の奇素数冪 k**（27=3³・L(27)=2·3³·5²·13=17550）。
4. **k=27 の崩壊 36**: 実質座標 d=3/5/9/13/25/26/27 で
   nsD={3,9,27} により d=3/9 が split/ns 両側の 3 状態座標・
   d=27 は merge 座標。パターン全列挙で 36 を構造的に同定
   （合計 8640 類 ✓・最大ファイバー 1980 類）。

## 現在の根拠と限界

- 上記は全互素類の厳密導出（活性項 26544/18272/25152/24480 が
  すべて p³−p の正確倍数・witness 反例つき最小周期）と
  215,688 評価の独立素数掃引（w87 エンジンと ALL OK）による
  **機械検証済み確定値**。
- w92/K1567 の 16 予測値が全項目的中し、単射性と merge の
  機械検証範囲が k=4..28（計 100 値）に拡大。
- 限界: 単射性・merge の一般 k 証明は未解決（機械検証止まり）。
  k=29..32 も K1571 で確定済み（29: 21924・30: 12180・31 は半減で
  13485〔第7 parity 事例・素数 k では4例目〕・32: 14880）。
  k ≥ 33 は予想のまま（K1564 予想表参照）。素数のみ。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体が
  なく未実行（慣例的開示）。
