---
id: K1572
title: "k=33..35 の PGL/PSL k 点軌道数・分裂軌道数の厳密準多項式: NPGL 最小周期 32736/17952/19635（parity 半減・第8事例・奇半素数では k=15 に次ぐ第2事例）・GSPLIT=NPSL 65472/35904/78540・崩壊数 NPGL 60/60/72・GSPLIT 72/72/144（k=35 の 72/144 は k=4..35 で最大・nsD={5,7,35} の両側座標構造）・merge 商 10/33・4/17・12/35・定理B（k=33: 64|p−1 の600類・FSCRIT=64 は最大規模・k=35: 4|p−1 の7680類）と補題E（k=34）の記号確認・w92/K1567 予測 12 値の全的中・単射性と merge の機械検証範囲を k=4..35 に拡大（計 128 値）・161,757 評価の独立素数掃引"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, parity-halving]
aliases: [w97, k3335-quasipolynomial]
relations:
  - type: resolves
    target: K1567
    note: "K1567 の条件付き予測（k=33..35 の 12 予測値: NPGL 周期 32736/17952/19635・GSPLIT 65472/35904/78540・崩壊 NPGL 60/60/72・GSPLIT 72/72/144）が多項式エンジンによる厳密導出で全項目的中し、予測から確定値に昇格。単射性（崩壊数 = パターン数）と merge（A_k = B_k・項別商 10/33・4/17・12/35）の機械検証範囲が k=4..35（崩壊数・周期ともに計 128 値）に拡大。"
  - type: extends
    target: K1564
    note: "補題M の予想表 k=33..35 行が確定値に変わる（NPGL 32736/17952/19635・GSPLIT=NPSL 65472/35904/78540）。k=35 の 19635 は parity 半減の第8事例（k=5/10/15/19/23/27/31 に次ぐ・v2(L(35))=1・奇半素数では k=15 に次ぐ第2事例）。k ≥ 36 は引き続き予想。"
  - type: extends
    target: K1571
    note: "w96 の多項式エンジンを k=33..35 に直接拡張。PHI 表を d ≤ 35 まで・MINP 37・FSCRIT k=33→64・k=35→4・34→0（補題E）。w93..w96 と同じ 4 系統の検証構造。k=36 は L=235620・互素類 92160 で derive が重く次回に延期（初の k 範囲の部分実行）。"
  - type: extends
    target: K1560
    note: "定理B（full split ⟺ 2^(v2(k−1)+1) | p−1）の適用範囲が k=33・k=35 に拡大し、記号レベルで機械確認: k=33 は 64|p−1 の 600/19200 類（FSCRIT=64 はこれまでで最大の full-split 基準で full-split 類の割合 1/32 は最小）、k=35 は 4|p−1 の 7680/15360 類がちょうど G_split = N_PGL。k=34 は補題E（偶数 k は full split なし）を記号確認。"
  - type: related
    target: K1565
    note: "k=35 の parity 半減 19635 は半減補題（v2(L)=1 ⟹ NPGL は p mod L/2 で決まる）の第8適用事例として、多項式エンジンによる独立確認（M の約数掃引で最小周期が 19635 = 39270/2 = L(35)/2・M/4）。奇半素数では k=15 に次ぐ第2事例（35=5·7）。"
  - type: related
    target: K1570
    note: "k=35 の崩壊 72/144（k=4..35 で最大）は k=27 の崩壊 36/72 と同型の nsD 重複構造（nsD={5,7,35} により d=5/7 が split/ns 両側の 3 状態座標・d=35 は merge 座標）。nsD の重複が崩壊数を増やす方向に働くことの第2事例。パターン全列挙で構造的に同定。"
  - type: related
    target: K1541
    note: "splitD(k) = {d ≥ 2: ∃(a,b), ad+b=k, b ∈ {0,1,2}} の分割規則（universal Fix_k 分割式）。TAB を patch スクリプト内で規則から機械生成し、split/ns の d 集合・(a,b) 対・L(k) = 32736/17952/39270 が w92 pattern.js の独立計算とすべて一致することを事前検証。"
  - type: related
    target: K1542
    note: "nsD(k) = {d ≥ 2: d | k}・GSPLIT の ε = 2[2d|p∓1]−1 倍の構造を使用。merge 商（split d=k 項 = ns d=k 項の p^3−p 商: 10/33・4/17・12/35）が k=33..35 でも一致し、A_k = B_k が k=4..35 の全範囲で機械検証済みに。"
artifacts:
  - path: research/experiments/w97-k3335-quasipolynomial-20261203/proof.md
    role: proof
    note: "§0 設定（M/互素類数/次数/MINP/FSCRIT・TAB の事前検証）・§1 主結果（12 確定値の表・w92 予測との照合・k=35 半減と崩壊 72/144 の構造・merge 商・定理B/補題E）・§2 導出の仕組み・§3 独立検証（161,757 評価）・§4 根拠の強度・§5 限界。"
  - path: research/experiments/w97-k3335-quasipolynomial-20261203/w97.js
    role: verifier
    note: "w96.js の k=33..35 拡張（2 モード: derive/verify）。derive: 全互素類のクラス多項式を BigInt 有理演算で厳密導出（活性項 62800/39296/41344 がすべて p^3−p の正確倍数）・distinct 多項式計数・M の約数昇順 fiber-constancy 掃引 + witness 反例・定理B/補題E の記号確認・EXPECT（w92 予測値）との照合。verify: p < 200000 の 17973 素数 × 3 k × 3 量 = 161,757 評価を w87 エンジン（独立実装）と照合し整値性 + full-split 判定を主張。"
  - path: research/experiments/w97-k3335-quasipolynomial-20261203/predict97.js
    role: verifier
    note: "w92 pattern.js の predict モードの k リストを 33..35 に差し替えたもの（予測値の出所）。patterns モードで k=35 の崩壊 72/144 のパターン全列挙にも使用。"
  - path: research/experiments/w97-k3335-quasipolynomial-20261203/outputs/w97_predict.txt
    role: data
    note: "k=33..35 予測表（L/M/互素類数/実質座標/パターン数/予測最小周期）。derive 実測 12 値と全項目一致。"
  - path: research/experiments/w97-k3335-quasipolynomial-20261203/outputs/w97_derive.txt
    role: data
    note: "全導出（168.3s）: universal 部・全項別商（k=33..35 × split/ns × d）・NPGL/GSPLIT/NPSL の最小周期と witness 反例・distinct 多項式 378 本の代表類つき全列挙・定理B/補題E の記号確認。"
  - path: research/experiments/w97-k3335-quasipolynomial-20261203/outputs/w97_verify.txt
    role: data
    note: "161,757 評価 ALL OK（181.3s）+ 周期再主張（NPGL(35)=19635 は parity 半減予言の確認・第8事例・奇半素数では第2事例）。"
  - path: research/experiments/w97-k3335-quasipolynomial-20261203/outputs/w97_k35_npgl_patterns.txt
    role: data
    note: "k=35 NPGL の 72 パターン全列挙（状態ベクトル・類数・代表類。合計 15360 ✓）。崩壊 72 の構造（nsD={5,7,35} の d=5/7 両側座標・d=35 merge 座標）の根拠。"
  - path: research/experiments/w97-k3335-quasipolynomial-20261203/outputs/w97_k35_gsplit_patterns.txt
    role: data
    note: "k=35 GSPLIT の 144 パターン全列挙（合計 15360 ✓）。k=4..35 で最大の崩壊数。"
  - path: research/log/2026-12-03-w97-k3335-quasipolynomial.md
    role: log
scope: "素数 p > k、k = 33..35 に限る。PGL(2,p)/PSL(2,p) の P¹(F_p) k 点部分集合軌道数・分裂軌道数の類別多項式の最小周期・崩壊数・merge・定理B/補題E の適用。素数冪は含まない。k ≥ 36 は予想のまま"
evidence: "全互素類（19200/10240/15360 類）のクラス多項式を BigInt 有理演算で厳密導出し、活性項の p^3−p 整除性・distinct 多項式計数・M の約数全掃引による fiber-constancy + witness 反例による最小性・定理B/補題E の記号確認を実施。独立検証として p < 200000 の 17973 素数 × 3 k × 3 量 = 161,757 評価が w87 準多項式エンジン（独立実装）と完全一致（整値性・full-split 判定込み・ALL OK）。w92/K1567 の純組み合わせ論的パターン計算による 12 予測値が derive 実測と全項目一致し、予測が確定値に昇格。merge 商（10/33・4/17・12/35）により A_k = B_k が k=4..35 全範囲で機械検証済み。k=35 の崩壊 72/144（k=4..35 で最大・nsD 重複構造は k=27 と同型）はパターン全列挙で構造的に同定。単射性の一般 k 証明は未解決のまま（k=4..35 機械検証止まり）"
---

# k=33..35 の厳密準多項式（w97）

## 命題

素数 p > k、k ∈ {33, 34, 35} とする。
PGL(2,p) の P¹(F_p) k 点部分集合軌道数 N_PGL・分裂軌道数
G_split・PSL(2,p) 軌道数 N_PSL の、p mod M(k)（M = 2·lcm(D)・
D = splitD ∪ nsD）類別の値は以下の厳密準多項式で与えられ
（M(33)=65472・M(34)=35904・M(35)=78540）:

| k | 量 | 最小周期 | 崩壊数 |
|---|---|---|---|
| 33 | N_PGL | 32736 | 60 |
| 33 | G_split = N_PSL | 65472 | 72 |
| 34 | N_PGL | 17952 | 60 |
| 34 | G_split = N_PSL | 35904 | 72 |
| 35 | N_PGL | **19635**（半減） | **72** |
| 35 | G_split = N_PSL | 78540 | **144** |

さらに:

1. **merge**: 各 k で split d=k 項と ns d=k 項の p³−p 商は
   同一の定数 10/33・4/17・12/35。よって A_k = B_k。
2. **定理B**: k=33 は 64 | p−1 の 600/19200 類が、k=35 は
   4 | p−1 の 7680/15360 類が、ちょうど G_split = N_PGL
   （full split）。k=34 は full split なし（補題E）。
   FSCRIT=64（k=33）はこれまでで最大の full-split 基準。
3. **k=35 の半減**: NPGL 最小周期 19635 = L(35)/2・M/4 で、
   parity 半減（v2(L)=1）の第8事例（k=7/11/15/19/23/27/31 に次ぐ）。
   **k=35=5·7 は奇半素数では k=15 に次ぐ第2事例**
   （L(35)=2·3·5·7·11·17=39270）。
4. **k=35 の崩壊 72/144 は k=4..35 で最大**: 実質座標
   d=3/5/7/11/17/33/34/35 で nsD={5,7,35} により d=5/7 が
   split/ns 両側の 3 状態座標・d=35 は merge 座標。
   k=27 の崩壊 36/72 と同型の nsD 重複構造の第2事例。
   パターン全列挙で構造的に同定（合計 15360 類 ✓）。

## 現在の根拠と限界

- 上記は全互素類の厳密導出（活性項 62800/39296/41344 が
  すべて p³−p の正確倍数・witness 反例つき最小周期）と
  161,757 評価の独立素数掃引（w87 エンジンと ALL OK）による
  **機械検証済み確定値**。
- w92/K1567 の 12 予測値が全項目的中し、単射性と merge の
  機械検証範囲が k=4..35（計 128 値）に拡大。
- 限界: 単射性・merge の一般 k 証明は未解決（機械検証止まり）。
  k ≥ 36 は予想のまま（K1564 予想表参照。k=36 は L=235620・
  互素類 92160 で derive が重く次回に延期）。素数のみ。
- 標準 11×11 空盤・19 roots・closure class は全時点 UNKNOWN・
  verdict 不消費。check.py/build.py は sandbox に repo 全体が
  なく未実行（慣例的開示）。
