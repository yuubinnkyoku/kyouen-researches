---
id: K3164
title: det E・det F 証明書の q<=43 拡大と ker B 次元データ (q=41 達成・q=43 達成、q=47,53 は環境制約で未抽出)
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
    note: "det(F) != 0 (q=1 mod 4) を q=41 で追加 (q=53 は未抽出)"
  - type: related
    target: K3138
    note: "dim ker2 B(E_q) の再発テスト (q=43 は 3∤h で 0 を確認、q=47,53 は 3|h だが未抽出)"
  - type: depends_on
    target: K3162
    note: "dim ker B = v2(det C) の検証データとしても使用"
artifacts:
  - path: research/experiments/oddq-cprime-core-0400z-20261224/scripts/cprime_extend.py
    role: verifier
    note: "拡張ドライバ: extract -> det E -> v2 -> B(E) -> ker -> det F (q=1 mod 4)"
  - path: research/experiments/oddq-cprime-core-0400z-20261224/outputs/ext_seq.json
    role: data
    note: "q=41,43 の全データ (E, T, sec, det, ker)。q=47,53 は memcg OOM で抽出不能"
date: 2026-12-24
---

# 証明書の拡大 (computed)

## 主張 (有限範囲)

q ∈ {41, 43} (と既存の q ≤ 37) について達成、q ∈ {47, 53} は未達:
- det(E_q) ≠ 0 (U1 の有限証明書を q ≤ 43 に拡大)。
- q ≡ 1 mod 4 の q=41: det(F_q) ≠ 0 (U2 の有限証明書を拡大)。
  q=53 (≡1 mod 4) は未抽出。
- v2(det E_q) = (h−1) + dim ker2 B(E_q) (Lemma SNF の等号、41/43 で確認)。
- dim ker2 B(E_q) の値と ker サポート (影例外の有無)。
  q=43 (h=22) は 3 ∤ h で ker B = 0 (予想どおり)。
  q=47 (h=24), q=53 (h=27) は 3 | h (ker B 再発テスト) だが
  環境制約 (memcg OOM) で extract 不可能、次回実行に委ねる。

## 結果 (実測、ext_seq.json)

| q | h | det E (v2) | dim ker2 B | det F | 影例外 |
|---|---|---|---|---|---|
| 41 | 21 | 338249646080 = 2^22·5·127² (v2=22) | **2** | −271368064900 ≠ 0 | **はい (3例目)** |
| 43 | 22 | 2351916122112 = 2^21·1059² (v2=21) | **0** | — (q≡3 mod 4) | いいえ |
| 47 | 24 | **抽出不能** (memcg OOM、RSS≈1.03GB で kill) | 未測定 | — (q≡3 mod 4) | 未測定 |
| 53 | 27 | **抽出不能** (同上の制約見込み) | 未測定 | (q≡1 mod 4) 未測定 | 未測定 |

- q=41: v2(det E)=22=(h−1)+dim ker B=20+2 ✓ (Lemma SNF 等式)。
  det C = det E / 2^20 = 2²·5·127² = 322580、v2(det C)=2=dim ker B ✓
  (K3162 の帰結の q=41 での最初の検証)。
- **q=41 は q=17 以来の影例外素数** (ker B ≠ 0)。零和 3 分割構造は
  再現するが一意性は崩壊 (詳細は K3163)。
- q=43: v2(det E)=21=(h−1)+dim ker B=21+0 ✓。det C = −1059² = −(3·353)²
  で奇数部が再び平方 (K3162 の SNF γ=δ と整合、[1^19, 1059, 1059])。
  3 ∤ h で ker B = 0 は K3163 の「3|h 必要条件」予想と整合。
- q=47 は単独実行でも extract 時に OOM kill (RSS≈1.03GB > memcg ≈1GB)。
  q=53 も同様と見込まれる。サンドボックスのメモリ上限を上げるか、
  ストリーミング抽出器 (E をメモリに全展開しない) の実装が必要。

## 運用上の注意

- q ≥ 41 の extract はサンドボックスの memcg メモリ上限に近い。
  2 レーン並走・重い解析ジョブとの並行はもちろん、「軽い」計算
  (数百 MB 以下) との並行でも OOM kill される (0400z に 3 回失敗、
  3 回目は extract RSS ≈ 1.0GB の時点で memcg OOM)。
  1 本ずつ逐次で実行し、extract 中は他の計算を一切走らせないこと。
- 04:58Z にサンドボックスがリセットされローカルデータを失ったが、
  main push 済みの K 項目・log と旧キットから完全復旧し、q=41 は
  同一結果 (det E = 338249646080 等) を再計算で確認した。
