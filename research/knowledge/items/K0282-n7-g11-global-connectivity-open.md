---
id: K0282
title: 11石を許したG11で最大由来八成分が全て接続するか未確定
kind: question
status: open
topics:
- maximum-safe
- reconfiguration
aliases: []
relations:
- type: depends_on
  target: K0270
  note: ''
- type: depends_on
  target: K0272
  note: ''
- type: related
  target: K2024
  note: 残件（G_10以下のテスト・小成分の調査）を完了した計算項目
- type: related
  target: K2025
  note: G_3普遍連結定理により本項目の「最小k」の枠組みを修正
- type: related
  target: K2026
  note: stranded極大11石の幾何学的特徴付け（55 D4軌道）と小盤G_kセンサス
- type: related
  target: K2027
  note: 臨界点定理とstranded全数のminBlock>=2
artifacts:
- path: research/log/discovery-cycles/DISCOVERY_CORNER_GATE_AND_COMPONENTS.md
  role: source
  note: 命題・対象範囲・根拠を記した出典
  commit: 9a574ca80380e35ef46fbbc99324218a38c7551e
- path: research/experiments/g-reconfiguration-census-20261209/README.md
  role: source
  note: 2026-12-09 G_9/G_10全成分センサス・G_11独立再検証（K2024）
---

# 11石を許したG11で最大由来八成分が全て接続するか未確定

G12の最大配置を含む八成分と各903局面は証明済み。他ペアの間の移動には少なくとも一度十一石以下が必要。十一石まで下げれば全八成分をつなげるか、最大を含まない成分も含めた全体分類は出典の残件。

代表U内の幅11経路一つが存在することは、全盤全ペアのG11接続証明ではない。

## 2026-10-17 bounded advance

New finite evidence: full enumeration of safe subsets size>=11 on 7x7 (3,886,980 vertices): 14-stone maxima (16) all in a single connected component of G_11; 13-stone all in main component; 12-stone 5,816 outside. G_11 overall has 2,136,309 components. Thus the 8 G_12 maximum-derived components merge in G_11.

Scope clarification: result limited to maximum-derived components; G_11 overall not connected. n<=10 not tested for this question.

Next steps: test G_10 and below; investigate small components. Status remains open (question kind does not allow proved/computed).

統合監査（2026-10-20）: 上記2026-10-17の追記はローカル研究時点の報告であり、今回すべての探索・測定を再実行したものではない。再検証の範囲は `research/experiments/local-main-integration-20261020/README.md` に記す。既存の未解決性・量化の限界を維持する。


## 2026-12-09 bounded advance

New finite evidence (K2024, independent implementation): the 2026-10-17 G_11 numbers are now independently re-verified bit-exact (3,886,980 vertices / 2,136,309 components / 5,816 twelve-stone outside main / 16 maxima in one component). The flagged next steps are settled for n=7 and n=6: G_10 fully classified (27,365,848 vertices, 4,745,717 components = main 22,615,424 containing all size>=12 and all but 428 of the 3,707,028 size-11 + 4,745,296 isolated maximal-10 + 412 twelve-vertex stars + 8 twenty-three-vertex double stars around exactly the 428 stranded maximal-11), G_9 fully classified (82,539,172 vertices, 1,295,821 components = single 81,243,352 component containing ALL size>=10 subsets + 1,295,820 isolated maximal-9; bridge unions 4,745,716 = G_10 components - 1), and n=6 tested down to G_7 (main 3,713,368 containing all size>=8 + 3,952 isolated maximal-7; G_8..G_11 bit-exact vs batch-07).

Scope clarification: n=7 G_8 remains uncomputed (memory bound); maximal subsets of size < 9 (n=7) / < 7 (n=6) are out of scope (s_7=7). Status remains open (question kind); the n=6,7 finite cases of "G_10 and below / small components" are settled, other boards and n=7 G_8 remain.

Next steps: n=7 G_8 (external-memory union-find). Update (same day, K2025/K2026/K2027): the geometric characterization of the 428 stranded maximal-11 is complete (55 D4 orbits = 52x8 + 3x4 with r180 stabilizer, 8 double-star pairs, all minBlock>=2), and the minimal-k framing is corrected: G_3 is connected on every board (K2025 proof), so the property holds from k=3; the correct invariant is k*(n)=max{k: P(k)} = 5 (n=4), 7 (n=5), 8 (n=6), >=9 (n=7, G_8 uncomputed).
