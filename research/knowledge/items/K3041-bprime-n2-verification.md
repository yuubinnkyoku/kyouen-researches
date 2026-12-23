---
id: K3041
title: "定理B′ n²項の数値監査と勝者構造の厳密確認 [COMPUTED]: 同一mod-4ペア根差は √2((n+4)²−n²)φ² に収束（(0,4)/(1,5)/(2,6) → 16√2/24√2/32√2、t=10⁶ で相対偏差 1.7e-6/6.5e-8/4.7e-7、φ線形収束）+ ペア窓内レイの不一致パターン dD を予言し厳密整数スイープで 35/35 確認（t=68: 3ペア同時、t=75: (1,5)(2,6)、t=1410: (2,6) 上端マージン 1.7e-6、コントロール t=61/1184 整合）+ C₂ は equidistribution では検証不可能の定量負結果（C₂テスト期待本数 Σ[13,2e5]=0.1597、±50%で0.0011 → 証明からのみアクセス可能、0652zレジューム(a)クローズ）+ 604レコードの60桁固定小数点 s* 再検証（minTT 偏差 7.9e-9 → 2.05e-13、残差は出版量子化器 rf(a,b)=(a<<64)//b/2^64 のfloorで全件説明: 相対誤差は 2⁻⁶⁴/(a/b) であって 2⁻⁶⁴ ではない、tiny-s* 比率~1e-7 で ~2e-13、超過0件・max (dev−2.3e-16)·ratio=5.06e-20≤2⁻⁶⁴=5.42e-20、Wdiag 2.177e-15 → 1.555e-15 は rf floor 以上の本物の閉形式残差、verdict 125/125）+ tiny-s* 4レイの独立 bigint 二進累乗検証（2|Im((t−i)^{2k})|/N^k が精密s*モデル 2sin(4s*φ) と17桁一致・rf量化で出版floatとbit一致、4/4）+ Wdiag 値公式は s*∈(0,1/4) 外の40件でもそのまま成立（max rel dev 1.732e-16、μ公式は u=s*/4 の代数的式で値はμのみに依存）+ minTT のσ対称拡張 583/604（σ=dist(s,ℤ)≤1/4 の全レコード PASS: in-range 564 + s<0 8件 σ=1−s*=|s| + s*≥3/4 11件、21 FAIL はすべて σ∈(1/4,1/2] で第二最小|rung|が half−n*±1 に移るレジーム変化）+ [CONJECTURE] minTT = 2N^k sin(4σφ) for σ≤1/4（0652z補題の s*∈(0,1/4) と s<0 レイを包括、証明は次回課題）"
kind: computation
status: computed
topics:
- k-ladder
- resonance-rays
- theorem-tt
- eps1
- numerical-audit
aliases: []
relations:
- type: extends
  target: K3039
  note: 0652z レジューム (a) C₂の検証可能性算術（定量負結果でクローズ）、(c) tiny-s* の s 高精度再計算（60桁固定小数点で 7.9e-9 → 2.05e-13、残差は rf 量化 floor で完全説明）、(d) 定理B′ n²項の直接検証（根差 6桁確認 + 勝者不一致レイ 35/35 厳密確認）を実行。定理A/B/B′・minTT補題・tp包絡補題はすべて K3039 の [PROVED] をそのまま使用し本キットは再証明しない。
- type: related
  target: K3031
  note: b_n = √2/8 全称 [CONJECTURE] は本キットでは触れず不変。
artifacts:
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/notes/bprime-n2-analysis.md
  role: analysis
  note: 全Part詳細（A監査・E算術・B/C不一致レイ・D精密再検証・F σ拡張）・エピステミック状態・再現手順。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/bprime_model.py
  role: verifier
  note: モデルライブラリ（K3039閉形式、CM_NUM=(−1,3,−5,7)）。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/bprime_audit.py
  role: verifier
  note: Part A1/A2/A3 根差監査 + Part E 期待値算術。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/mismatch_scan.py
  role: verifier
  note: ペア窓スキャン（t∈[21,100000]、INSIDE 6本）。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/mismatch_sweep.py
  role: verifier
  note: 0421z厳密整数スイープによる35件勝者検証。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/tiny_s_recalc.py
  role: verifier
  note: 60桁固定小数点 s 再計算 + P4 rf floor 検証。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/minTT_direct_verify.py
  role: verifier
  note: 独立 bigint 二進累乗検証（tiny-s* 4/4）。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/scripts/sigma_extension_check.py
  role: verifier
  note: σ拡張 583/604・範囲外 Wdiag 40/40。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/bprime-audit.txt
  role: certificate
  note: A1/A2/A3 表 + E 期待本数。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/mismatch-scan.txt
  role: certificate
  note: INSIDE 6本 + near-miss。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/mismatch-verification.txt
  role: certificate
  note: 35/35 勝者分類表。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/mismatch-sweeps-slim.jsonl
  role: certificate
  note: 35レコード slim 化スイープ出力（sha256+digits慣行）。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/tiny-s-recalc.txt
  role: certificate
  note: 精密s*再検証 + P4 rf floor。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/minTT-direct-verify.txt
  role: certificate
  note: bigint 直接検証 4/4。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/sigma-extension.txt
  role: certificate
  note: σ拡張 583/604 + s<0 8件表 + Wdiag 40/40。
- path: research/experiments/ktpi-bprime-n2-verification-0853z-20261223/outputs/MANIFEST-sha256.txt
  role: manifest
  note: キット内全ファイル sha256。
---

## 概要

0853z 高速レーンセッション。K3039（0652z）のレジューム項目 (a)(c)(d) を実行し、
定理B′の n²項を「根上の係数確認」から「厳密整数スイープによる勝者構造確認」へ
昇格した。さらに 0652z が除外した理論範囲外40レコードの挙動を測定し、
minTT の σ 対称拡張を [CONJECTURE] として分離した。

## 主結果（詳細は実験キットの notes/README 参照）

1. **[COMPUTED] n²係数6桁確認**: 同一mod-4ペア (n,n+4) の遷移方程式の数値根差は
   √2((n+4)²−n²)φ² にφ線形収束。t=10⁶ で (0,4)/(1,5)/(2,6) の相対偏差
   1.7e-6/6.5e-8/4.7e-7。
2. **[COMPUTED] 勝者不一致レイ 35/35**: n²項の帰結としてペア窓
   (s*_n, s*_{n+4}) 内のレイは dD パターン（バンドn斜め窓勝ち・バンドn+4
   D_nディップ窓勝ち）を示す。6本の INSIDE レイ（t=68 3ペア同時、t=75、
   t=1410 上端マージン1.7e-6）を発見し、0421z出版の厳密整数スイープで
   t∈{68,75,1410} 全バンド + コントロール t=61/1184 の 35/35 分類が一致。
3. **[HEURISTIC→定量負結果] C₂はレイ検証不可能**: equidistribution 期待本数
   Σ[13,2e5]=0.1597（C₂±50%で0.0011）。C₂は閉形式証明からのみアクセス可能
   （K3039 定理Bで既に証明済みなので損失なし）。n²不一致窓は期待
   1.10/1.65/2.21 本で観測6本と整合的。
4. **[COMPUTED] 604レコード精密再検証**: 60桁固定小数点 s* で minTT 偏差
   2.05e-13。残差は出版floatの量子化器 rf(a,b)=(a<<64)//b/2^64 のfloor
   （相対誤差 2⁻⁶⁴/(a/b)、tiny-s* で ~2e-13）で全件説明、超過0件。
   0652zの「2.05e-13の謎」は解決、minTT モデルは厳密に正しい。
   Wdiag は 1.555e-15 の本物の閉形式残差が残る（rf floor 以上、誠実に記録）。
   band-0 verdict 125/125（t<13 3件は従来通り除外）。
5. **[COMPUTED] 独立bigint検証 4/4**: tiny-s* 4レイで
   2|Im((t−i)^{2k})|/N^k を直接二進累乗で計算し、精密s*モデルと17桁一致、
   rf量化で出版floatとbit一致。恒等式 2|sin(2kφ)|=2sin(4s*φ) は厳密。
6. **[COMPUTED] Wdiag値公式の範囲外成立**: 0652z除外40件（s<0 8件、
   s*∈[1/4,1) 29件、t<13 3件）すべてで max rel dev 1.732e-16。
7. **[COMPUTED] σ対称拡張 583/604**: minTT = 2N^k sin(4σφ)、
   σ=dist(s,ℤ)。σ≤1/4 の全レコード（564+8+11）で PASS（s<0 8件は
   rf floor まで8/8）、21 FAIL はすべて σ∈(1/4,1/2]（第二最小|rung|が
   half−n*±1 に移るレジーム変化、rung分析と整合）。
8. **[CONJECTURE 新設]**: minTT = 2N^k sin(4σφ) for σ≤1/4。
   0652z補題（s*∈(0,1/4)）と s<0 レイを包括。証明は次回課題。
   σ∈(1/4,1/2] の窓解析も未解決。

## エピステミック状態

- K3039 の [PROVED] 群はすべて不変・不消費。本 item は computation
  （計算検証・監査）で、新規全称主張は [CONJECTURE] σ対称 minTT のみ。
- 負結果の記録: C₂レイ検証不可能（定量）、naive minTT は σ∈(1/4,1/2] に
  拡張しない。前セッション記録の「j=1 で Wdiag 8.6e-4ずれ」は再検証で
  再現せず誤り（実際 dev=0）と訂正済み。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・adoption-pending scratch 不変。
  不一致窓は O(φ²) スケールの精密化で、11×11 枝刈り（3窓厳密評価）は不変。

## 次の候補

- σ対称 minTT 補題の証明（[CONJECTURE]→[PROVED] 候補）。
- σ∈(1/4,1/2] レジームの窓解析（第二最小 rung の half 族内移動の定量式）。
- Wdiag 1.555e-15 残差の正体（定理A閉形式の高次項か、別構造か）。
