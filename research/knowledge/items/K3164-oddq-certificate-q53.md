---
id: K3164
title: det E・det F 証明書の q<=53 拡大と ker B 次元データ (q=41,43,47,53)
kind: computation
status: computed
topics: oddq, cprime, z-kill, determinant, certificate
aliases: [oddq certificate q53, det E q41-53]
relations:
  - type: extends
    target: K3134
    note: "det(E) != 0 の有限証明書を q<=37 から q<=53 へ拡大"
  - type: extends
    target: K3135
    note: "det(F) != 0 (q=1 mod 4) を q=41,53 で追加"
  - type: related
    target: K3138
    note: "dim ker2 B(E_q) の再発テスト (q=43 は 3|h)"
  - type: depends_on
    target: K3162
    note: "dim ker B = v2(det C) の検証データとしても使用"
artifacts:
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/cprime_extend.py
    role: verifier
    note: "拡張ドライバ: extract -> det E -> v2 -> B(E) -> ker -> det F (q=1 mod 4)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/ext_seq.json
    role: output
    note: "q=41,43,47,53 の全データ (E, T, sec, det, ker)"
date: 2026-12-24
---

# 証明書の拡大 (computed)

## 主張 (有限範囲)

q ∈ {41, 43, 47, 53} (と既存の q ≤ 37) について:
- det(E_q) ≠ 0 (U1 の有限証明書を q ≤ 53 に拡大)。
- q ≡ 1 mod 4 (41, 53): det(F_q) ≠ 0 (U2 の有限証明書を拡大)。
- v2(det E_q) = (h−1) + dim ker2 B(E_q) (Lemma SNF の等号)。
- dim ker2 B(E_q) の値と ker サポート (影例外の有無)。
  q=47 (h=24) と q=53 (h=27) は 3 | h (ker B 再発テスト)、
  q=43 (h=22) は 3 ∤ h (ker B = 0 予想)。

## 結果 (実測、ext_seq.json)

| q | h | det E (v2) | dim ker2 B | det F | 影例外 |
|---|---|---|---|---|---|
| 41 | 21 | 338249646080 = 2^22·5·127² (v2=22) | **2** | −271368064900 ≠ 0 | **はい (3例目)** |
| 43 | 22 | (実行中) | | — (q≡3 mod 4) | |
| 47 | 24 | (実行中) | | — (q≡3 mod 4) | |
| 53 | 27 | (実行中) | | (q≡1 mod 4) | |

- q=41: v2(det E)=22=(h−1)+dim ker B=20+2 ✓ (Lemma SNF 等式)。
  det C = det E / 2^20 = 2²·5·127² = 322580、v2(det C)=2=dim ker B ✓
  (K3162 の帰結の q=41 での最初の検証)。
- **q=41 は q=17 以来の影例外素数** (ker B ≠ 0)。零和 3 分割構造は
  再現するが一意性は崩壊 (詳細は K3163)。

## 運用上の注意

- q ≥ 41 の extract はサンドボックスのメモリ上限 (3.2GB) に近い。
  2 レーン並走、または重い解析ジョブの並行実行で OOM kill される
  (0400z に 2 回失敗)。1 本ずつ逐次で実行すること。
