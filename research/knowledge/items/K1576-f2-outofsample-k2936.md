---
id: K1576
title: "f=2 (q=p²) 崩壊・周期表の k=29..36 out-of-sample 確定（多項式レベル検証込み）と QR-fiber 規準（定理 Q）: collapse_f2 = 「f=1 パターン繊維が QR(M) と交わる」パターン数（M = L / 2L・定理 F の集合論的帰結・f=1 表から素数掃引なしで f=2 崩壊数を予言する予言可能形）を k=4..36 両側 66/66 で機械検証。新行: NPGL 18/5481・8/1015・8/4495・12/2480・12/5456・18/2992・16/6545・16/5355・GSPLIT 18/5481・8/1015・8/4495・16/4960・16/10912・24/5984・16/6545・16/5355（k=36 行は完全新規・k=29..35 は並走 w99 の f=2 列と node-exact 収束 7/7）。k=29 は f=2 でも merge（raw 18 → merged 12・両側 6 対・k=5/13/17 家族の延長）。多項式レベル検証: 定理 P 違反 0・f-普遍性 230/230・engine 4676 評価 0 失敗・symbolic-vs-fit 230/230・単射性・merge 完全一致"
kind: proposition
status: proved
topics: [pgl2-psl2-combinatorics, orbit-counting, quasi-polynomial, verification, combinatorial-patterns]
aliases: [w100, f2-outofsample-k2936, qr-fiber-criterion]
relations:
  - type: extends
    target: K1573
    note: "f=2 表を k=4..28 から k=29..36 に延長し、多項式レベル検証（w95b は k=4..28 で fit 検証）を symbolicX2 で実施。f=2 merge 家族（k=5/13/17）に k=29 を追加（raw 18 → merged 12・両側 Merge-Lemma フリップ 6 対）。"
  - type: extends
    target: K1574
    note: "定理 F/P の f=2 での out-of-sample 追証。定理 Q（QR-fiber 規準）は定理 F の集合論的帰結として導出し、一般系（系 G: collapse_f = 繊維が f 乗像と交わるパターン数）で f=2（QR 像）と f=3（cube 像・K1575）を統一。"
  - type: extends
    target: K1575
    note: "k=36 f=1 行（64/21420・128/42840）と 33/33 クロスチェックで一致。k=29..35 の f=2 パターンレベル値は並走 w99 実験の f=2 列と node-exact 収束（独立実行再現）。f=3 cube-fiber 規準を本レーンの独立実装で再検証 66/66。"
  - type: related
    target: K1567
    note: "f=1 パターン空間（post-merge 表）が QR-fiber 規準経由で f=2 崩壊数を予言する（f=1 表 + 平方剰余判定のみ・素数掃引不要）。"
artifacts:
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/proof.md
    role: proof
    note: "§0 規約（K1574/K1575 継承）・§1 定理 Q の証明と系 G・§2 命題 R（dead-forcing 符号規則・証明つき十分条件）と starvation 反例（k=4 NPGL 010・繊維 {5}）・§3 予想 L（素局所性・有限検証）・§4 f=2 表 k=29..36・§5 多項式レベル検証・§6 限界・§7 再現コマンド。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/w100.js
    role: verifier
    note: "w99.js 全モード維持 + patterns2（f=2 表 k=4..36・F1PUB 33/33・F2PUB 25/25・w99 収束 7/7・定理 F 恒等式 33/33）+ qrfiber（QR-fiber 規準 66/66・cube 再検証 66/66・per-k 死亡内訳・witness 素数解析）+ symbolicX2（f=2 多項式レベル検証・Burnside 項構成・fit 恒等）。全 BigInt 厳密計算。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_patterns2.txt
    role: data
    note: "f=2 表 k=4..36（NPGL over L raw+merged・GSPLIT over L/over 2L 両規約）・f=1 アンカー 33/33・f=2 公表 25/25・w99 収束 7/7・定理 F 恒等式 33/33。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_qrfiber.txt
    role: data
    note: "QR-fiber 規準 66/66・cube-fiber 再検証 66/66・per-k 死亡内訳（k=29 は forcing 0/30・54 全 starvation・k=36 NPGL は 48/48 全 forcing など）・starvation 死 1187 個の全列挙（witness 素数つき）・prime-locality 2432/2432。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_symbolicX2_k29.txt
    role: data
    note: "k=29: f-普遍性 36/36・engine 586/586・fit 36/36・merge 6+6 対（raw 18 → merged 12 両側）。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_symbolicX2_k30_32.txt
    role: data
    note: "k=30..32: f-普遍性 60/60・engine 1754・fit 60/60・merge なし・単射性 clean。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_symbolicX2_k33.txt
    role: data
    note: "k=33（PMAXFIT=600000・稀 GSPLIT パターン 111111111000 は 200000 で 19 点不足）: f-普遍性 28/28・fit 28/28。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_symbolicX2_k34.txt
    role: data
    note: "k=34: f-普遍性 42/42（N 18 + G 24）・fit 42/42・merge なし。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_symbolicX2_k35.txt
    role: data
    note: "k=35: f-普遍性 32/32・fit 32/32・merge なし。"
  - path: research/experiments/w100-f2-outofsample-k2936-20261203/outputs/w100_symbolicX2_k36.txt
    role: data
    note: "k=36: f-普遍性 32/32・fit 32/32・merge なし・f=1 パターン 64/128（K1575 k=36 行と一致）。"
---

## 命題

1. **定理 Q（QR-fiber 規準）**: M = L(k)（NPGL）/ 2L(k)（GSPLIT）、QR(M) = (Z/M)* の平方元集合とするとき、
   collapse_f2(k)（raw・w95b 規約の over-L も同値）= #{f=1 パターン P : fiber(P) ∩ QR(M) ≠ ∅}。
   証明: 定理 F（pattern_2(p) = pattern_1(p² mod M)）と「p² の像 = QR(M)」から 3 行（実験 proof.md §1）。
   系 G（任意 f）: collapse_f(k) = #{P : fiber(P) ∩ im(f 乗写像) ≠ ∅}。f=3 は K1575 cube-fiber、f=2 は本項。
   **f=1 表があれば f=2 崩壊数は素数掃引なしで予言できる**（K1575 次候補「予言可能形」への f=2 回答）。
2. **f=2 崩壊・最小周期表 k=29..36**（raw over L・新規）:
   NPGL 18/5481・8/1015・8/4495・12/2480・12/5456・18/2992・16/6545・16/5355、
   GSPLIT 18/5481・8/1015・8/4495・16/4960・16/10912・24/5984・16/6545・16/5355。
   k=36 行は完全新規（f=1 行 64/21420・128/42840 のクロスチェック込み）。
   k=29..35 は並走 w99 の f=2 列と node-exact 収束（7/7）。
   **k=29 は f=2 でも merge する**（raw 18 → merged 12・両側 6 対・k=5/13/17 家族の延長）。k=30..36 は merge なし。
3. **多項式レベル検証（k=29..36・w95b の k=4..28 fit 検証の out-of-sample 延長）**:
   定理 P（f=1・f=2 とも違反 0）・f-普遍性 230/230（f=2 多項式 === f=1 構成多項式・係数比較）・
   engine 照合 4676 評価 0 失敗（q = p²・p < 2000）・symbolic-vs-fit 230/230（Lagrange fit・次数 k−3）・
   単射性（予想外等式 0）・merge expected=observed・broken 0。

## 根拠

実験 `research/experiments/w100-f2-outofsample-k2936-20261203/`（検証器 w100.js・全 BigInt 厳密計算・
再実行 byte-exact 決定性確認済み）。定理 Q・系 G は証明つき（proof.md §1）。
表の値は (a) 純パターン空間列挙、(b) symbolicX2 の多項式レベル（Burnside 項構成・全互素類）、
(c) engine と fit の 3 独立経路で一致。

## 限界

- 定理 Q・系 G は k に依存しない全称（定理 F に基づく）。表の値は有限計算（k=29..36）。
- 死ぬパターンの構造（命題 R・予想 L）は K1577 に分離。
- 11×11 盤面探索への直接的効果なし（PGL(2,q) 軌道理論レーン）。
