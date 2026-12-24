---
id: K3164
title: det E・det F 証明書の q<=53 拡大と ker B 次元データ (q=41,43,47,53 達成・q=47/53はGF4LiteでOOM障害を解消)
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
    note: "det(F) != 0 (q=1 mod 4) を q=41,53 で追加 (U2 の有限証明書を q<=53 に拡大)"
  - type: related
    target: K3138
    note: "dim ker2 B(E_q) の再発テスト (q=43,47,53 は 3∤h/3|h に関わらず 0 を確認)"
  - type: depends_on
    target: K3162
    note: "dim ker B = v2(det C) の検証データとしても使用"
  - type: related
    target: K3175
    note: "q=47/53 の抽出は 0630z キット (GF4Lite低メモリfield・extract_lowmem.py) による。0400z の memcg OOM 障害を解消"
artifacts:
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/cprime_extend.py
    role: verifier
    note: "拡張ドライバ: extract -> det E -> v2 -> B(E) -> ker -> det F (q=1 mod 4)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/ext_seq.json
    role: data
    note: "q=41,43 の全データ (E, T, sec, det, ker)"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/cprime_core_q47.json
    role: data
    note: "q=47 の全データ (0630z・GF4Lite): det E = 2^23·1649², dim ker B = 0, corank, 抽出時間 414s・peak RSS 536MB"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/cprime_core_q53.json
    role: data
    note: "q=53 の全データ (0630z・GF4Lite): det E = −2^26·7·17²·1297², dim ker B = 0, corank, 抽出時間 734s・peak RSS 817MB"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/outputs/detF_q53.json
    role: data
    note: "q=53 の det F = 5866165579982498 ≠ 0 (保存データから cprime_full.build_F で計算・U2 を q=53 に拡大)"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/extract_lowmem.py
    role: verifier
    note: "低メモリ抽出ドライバ (GF4Lite・0400zパイプラインを変更なしで実行)"
  - path: research/experiments/oddq-deck-tclosed-0630z-20261224/scripts/detF_from_data.py
    role: verifier
    note: "保存済み抽出データから det F をオフライン計算 (抽出の再実行不要)"
date: 2026-12-24
---

# 証明書の拡大 (computed)

## 主張 (有限範囲)

q ∈ {41, 43, 47, 53} (と既存の q ≤ 37) について達成:
- det(E_q) ≠ 0 (U1 の有限証明書を q ≤ 53 に拡大)。
- q ≡ 1 mod 4 の q=41, 53: det(F_q) ≠ 0 (U2 の有限証明書を q ≤ 53 に拡大)。
- v2(det E_q) = (h−1) + dim ker2 B(E_q) (Lemma SNF の等号、41/43/47/53 で確認)。
- dim ker2 B(E_q) の値と ker サポート (影例外の有無)。
  q=43 (h=22) は 3 ∤ h で ker B = 0 (予想どおり)。
  **q=47 (h=24) と q=53 (h=27) は 3 | h だが ker B = 0**
  (3|h 不十分性の 4・5 例目)。

## 結果 (実測、ext_seq.json・cprime_core_q47.json)

| q | h | det E (v2) | dim ker2 B | det F | 影例外 |
|---|---|---|---|---|---|
| 41 | 21 | 338249646080 = 2^22·5·127² (v2=22) | **2** | −271368064900 ≠ 0 | **はい (3例目)** |
| 43 | 22 | 2351916122112 = 2^21·1059² (v2=21) | **0** | — (q≡3 mod 4) | いいえ |
| 47 | 24 | 22810311262208 = 2^23·1649² (v2=23) | **0** | — (q≡3 mod 4) | いいえ (**3\|h なのに**) |
| 53 | 27 | −228378766106165248 = −2^26·7·17²·1297² (v2=26) | **0** | 5866165579982498 ≠ 0 | いいえ (**3\|h なのに**) |

- q=41: v2(det E)=22=(h−1)+dim ker B=20+2 ✓ (Lemma SNF 等式)。
  det C = det E / 2^20 = 2²·5·127² = 322580、v2(det C)=2=dim ker B ✓
  (K3162 の帰結の q=41 での最初の検証)。
- **q=41 は q=17 以来の影例外素数** (ker B ≠ 0)。零和 3 分割構造は
  再現するが一意性は崩壊 (詳細は K3163)。
- q=43: v2(det E)=21=(h−1)+dim ker B=21+0 ✓。det C = −1059² = −(3·353)²
  で奇数部が再び平方 (K3162 の SNF γ=δ と整合、[1^19, 1059, 1059])。
  3 ∤ h で ker B = 0 は K3163 の「3|h 必要条件」予想と整合。
- **q=47 (0630z・GF4Lite)**: v2(det E)=23=(h−1)+dim ker B=23+0 ✓。
  det C = det E / 2^23 = 1649² = 17²·97² (奇数部平方の継続・97 は
  det C_29 = 97² の再出現)。dim ker B = 0 = v2(det C) ✓ (CR3 を q=47 に
  拡大)。**3 | h (h=24) にもかかわらず影例外でない** — 3|h は
  不十分 (4 例目: 23, 29, 47)。影例外は q ≤ 47 で {11, 17, 41} のまま。
- q=47 の抽出は 0400z には memcg OOM (RSS≈1.03GB) で不可能だったが、
  0630z キットの GF4Lite 低メモリ field (gf4_lite.py・テーブルを
  array('i') 化して約8分の1) + extract_lowmem.py (0400z パイプラインを
  変更なしで実行) で 414s・peak RSS 536MB に解消。
- **q=53 (0630z・GF4Lite)**: v2(det E)=26=(h−1)+dim ker B=26+0 ✓。
  det C = det E / 2^26 = 3403108807 = 7·17²·1297² = 7·22049²
  (奇数部は非完全平方・q=29/41 型の「単一小素数因子 × 平方」形)。
  dim ker B = 0 = v2(det C) ✓ (CR3 を q=53 に拡大)。
  **3 | h (h=27) にもかかわらず影例外でない** (5 例目: 23, 29, 47, 53)。
  det F = 5866165579982498 ≠ 0 (q≡1 mod 4・保存抽出データから
  cprime_full.build_F で計算、detF_from_data.py) で U2 を q=53 に拡大。
  抽出は 734s・peak RSS 817MB。影例外は q ≤ 53 で {11, 17, 41} のまま。

## 運用上の注意

- 0400z の「extract 中は他の計算を一切走らせない」規則はオリジナル
  GF4 (~1GB) 向け。GF4Lite では peak RSS が約半分 (536MB) になり、
  軽量プローブ (数MB) との並行は実測で問題なかったが、重い解析との
  並行は引き続き避けること。
- 04:58Z にサンドボックスがリセットされローカルデータを失ったが、
  main push 済みの K 項目・log と旧キットから完全復旧し、q=41 は
  同一結果 (det E = 338249646080 等) を再計算で確認した。
