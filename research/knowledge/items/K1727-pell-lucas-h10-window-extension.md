---
id: K1727
title: "K1725 の {1,2,5} Pell 交叉 H=10 一意性予想の還元窓を拡大: メモリ効率化（Uint32Array ワード表現）と greedy 法順序（ピーク class 数を W=10^15 で n 側 933,120→1,920・m 側 404,352→185 に削減・最終 survivor 集合は順序非依存）により survivor 掃討の窓を n 側 10^15→10^22・m 側 10^15→10^24 に拡げ、追加解は n > 10^22 かつ m > 10^24 に還元。全 survivor 580,086 + 549,577 個を法 M ∈ [311,422]（n 側 12 法）・[311,353]（m 側 7 法）で個別撃殺（未撃殺 0）。毒入り class 1 内の追加解は n > Λ_A(300) ≈ 4.13×10^30・m > Λ_B(300) ≈ 5.75×10^31。個数公式 2(m−10) の有効範囲は 2·(3+2√2)^{10^22+1} に自動拡大"
kind: proposition
date: 2026-12-06
experiment: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/
topics: [geometry, rectangles, verification]
aliases:
- window extension of the H=10 Pell-Lucas uniqueness reduction to n > 10^22 and m > 10^24 by memory-efficient survivor sweep
- greedy modulus ordering reduces peak survivor class count by two orders of magnitude with order-independent final set
- all 580,086 n-side and 549,577 m-side window survivors killed by moduli in [311,422] and [311,353]
- additional solutions inside the poisoned class 1 are pushed beyond Lambda_A(300) ~ 4.13e30 and Lambda_B(300) ~ 5.75e31
relations:
- type: extends
  target: K1725
  note: "K1725 が survivor class 掃討（M ∈ [2,300]・窓 10^15）で還元した「追加解は n, m > 10^15」を、メモリ効率化（Uint32Array ワード表現・8〜16B/class）と greedy 法順序によって窓を n 側 10^22・m 側 10^24 に拡大し、「追加解は n > 10^22 かつ m > 10^24」に強化。還元の論法（Λ > W ゆえ n ≤ W なら n = rep・rep ごとの kill witness）と障害補題（毒入り class 1）は K1725 から継承し、class 1 内の追加解の下界 n > Λ_A(300)・m > Λ_B(300) を明示化。K1725 の全検証設定（K=120 フル・K=300 W=10^15 自然順）を本実装で完全再現"
- type: related
  target: K1724
  note: "K1724 の個数公式 2(m−10) の有効範囲が K1725 の 10^15 に代わり 10^22 経由で 11 ≤ m ≤ 2·(3+2√2)^{10^22+1} に自動拡大（K1725 と同一の L3 議論・u₁ > 3 で適用）"
artifacts:
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/README.md
  role: proof
  note: "主張（10^22/10^24 還元・class 1 下界）・還元の論法・greedy 法順序の正当化（順序非依存の交叉検証）・本番結果表・検証スタック・負の対照 4 種・範囲と限界（10^23/10^25 は OOM・H=10 は予想のまま・11×11 は全 UNKNOWN）"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/h10win_scanw.js
  role: verifier
  note: "動的ワード幅 survivor スキャナ（主実装・本番使用）: 窓付き ancestor–descendant 列挙・greedy/自然順両対応"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/h10win_kill.js
  role: verifier
  note: "kill witness 検索（法 M > 300 で rep を数として撃殺）+ verify モード（全 survivor の基礎 299 法通過・全 kill の直接反復再検証・class 1 毒入りの M ≤ 2000 機械検証）"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/independent_scan.py
  role: verifier
  note: "Python 独立スキャン実装（数学的記述のみから再実装）: K=120 フル・K=300 W=10^15 自然順（ともに 144th 出版値と一致）・W=10^18 greedy・W=10^22 n 本番・W=10^24 m 本番（ともに JS と完全一致）"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/scripts/independent_verify.py
  role: verifier
  note: "Python 独立検証: 両側 passAll・killsOk・サンプル 20,000 件の直接二進累乗・poisonOk すべて true"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/certificate_w1e22_w1e24.json
  role: data
  note: "コンパクト証明書: 両側の survivor 数・最小 rep≥2・ピーク class 数・kill 法の範囲とヒストグラム全文・大型成果物（本番出力 16MB 級・kill 証明書 20MB 級・M 配列 2.7〜2.9MB）の sha256 pin・再現コマンド"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/controls_summary.json
  role: data
  note: "負の対照 4 種（フィルタ改ざん・窓境界・kill 改ざん・偽 survivor 注入）全部発火の記録"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/verify_n_w1e22.json
  role: data
  note: "JS verify（n 側）: 全 survivor 基礎 299 法通過・全 kill 直接再検証・class 1 毒入り確認、全 PASS"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/verify_m_w1e24.json
  role: data
  note: "JS verify（m 側）: 同上、全 PASS"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/pyverify_n_w1e22.json
  role: data
  note: "Python 独立検証（n 側）: passAll・killsOk・サンプル直接二進累乗 20,000 件・poisonOk"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/output/pyverify_m_w1e24.json
  role: data
  note: "Python 独立検証（m 側）: 同上"
- path: research/experiments/pell-lucas-h10-survivor-window-extension-20261206-one-hundred-forty-fifth-host/MANIFEST-sha256
  role: data
  note: "実験一式の sha256 正本（自ファイルを除く 12 ファイル）"
status: proved
---

# K1727: Pell–Lucas 交叉 H=10 還元窓の拡大

## 主張

K1724/K1725 の {1,2,5} Pell 交叉について:

1. **還元の強化（機械検証済み）**: 追加解は **n > 10^22 かつ m > 10^24**。
   M ∈ [2,300] の 299 法の survivor を窓 [0,10^22]（n 側）・[0,10^24]（m 側）まで
   列挙し、rep ≥ 2 の全 survivor（n 側 580,086・m 側 549,577 個）を
   法 M ∈ [311,422]（n 側 12 法）・[311,353]（m 側 7 法）で個別撃殺。
   未撃殺 0。K1725 の 10^15 から n 側 10^7 倍・m 側 10^9 倍。
2. **毒入り class 1 内の下界**: class 1（n ≡ 1 mod Λ_A(300)）内の追加解は
   n > Λ_A(300) ≈ 4.13×10^30、m 側は m > Λ_B(300) ≈ 5.75×10^31。
3. **公式の自動拡大**: K1724 の個数公式 2(m−10) の有効範囲は
   11 ≤ m ≤ 2·(3+2√2)^{10^22+1}（K1725 と同一の L3 議論）。

## 実装上の進展

- **メモリ効率化**: 144th の BigInt オブジェクト配列を Uint32Array ワード表現
  （8〜16B/class）に再実装。grow のコピー長バグ・バッファエイリアスバグを
  発見修正。64bit 固定版と動的ワード幅版が W=10^18 で完全一致。
- **greedy 法順序**: 処理順を f_M·d_M 最小の法から選ぶと、最終 survivor 集合は
  全法の交わりで順序非依存（W=10^15 で自然順・greedy とも survivor {1}・
  K=120 自然順フルは 144th 出版値と完全一致で交叉検証）なまま、
  ピーク class 数が W=10^15 で n 側 933,120 → 1,920・m 側 404,352 → 185。
  これが 10^22/10^24 到達の鍵。

## 検証

決定性（2 回実行 byte 同一・異なるのは elapsed_ms のみ）・JS verify 両側 PASS・
Python 独立実装が本番両設定を含む 5 設定すべてで JS/出版値と完全一致・
Python 独立検証両側 PASS（サンプル直接二進累乗 各 20,000 件）・
負の対照 4 種全部発火（フィルタ改ざん・窓境界・kill 改ざん・偽 survivor 注入）。

## 範囲と限界

- **H=10 一意性は依然として予想（UNKNOWN）**。還元先は n > 10^22 ∧ m > 10^24。
  10^23/10^25 は本環境で OOM（exit 137）。拡大の壁はメモリであり、
  次は survivor のストリーミング書き出し・外部ソート。
- 障害補題により毒入り class 1 は法を増やしても残る（M ≤ 2000 で機械確認）。
  合同法単独では一意性を証明できない。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN。verdict 不消費。
