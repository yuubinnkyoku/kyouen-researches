---
id: K3109
title: "接線 t 値予想(奇数 q ノルム模型): 非対称 M-対 rep 線 j の接線類対 τ_j(線 j に両クラスが接する唯一の類対 {i,d−i}、双璧線は接線クラスを持たない)は、ペア t 値(K3071 Thm 4.1 / K3099 の閉形式 t_P=Tr(m²ζ^{i(P)})/2)が線 t 値 t_j(K3077 デッキ側、K3111 と同じ定義)に一致する唯一の類対、すなわち t_P(τ_j)=t_j。τ の全単射性(2210z キットで証明済み)と K3099 の t_P 相異なる性(R4)から、j↦τ_j は t 値の唯一のマッチングであり、{t_P}={t_j: 非対称 rep 線}、双璧 rep 線の t 値はちょうど χ=+1 側(双璧値)を取ることも従う。q≤31 の全非対称 rep 線で検証済み(証明は未)"
kind: proposition
status: conjectured
topics: [geometry, number-theory]
aliases:
- Tangent t-value conjecture: for every odd prime q and every asymmetric M-pair rep line j, the tangent class pair tau_j (the unique class pair {i, d-i} both of whose classes are tangent to j; twin rep lines have no tangent class) is the unique class pair P with t_P = t_j, where t_P is the pair t-value (K3071 Thm 4.1, closed form t_P = Tr(m^2 zeta^{i(P)})/2 of K3099) and t_j is the line t-value (K3077 deck side, t = Tr_K(n n^q - 4 Nu Nv^q)/2). Given the bijectivity of tau (proved in the 2210z oddcase kit) and the distinctness of t_P (K3099 R4), the single identity t_P(tau_j) = t_j implies: the matching j -> tau_j is the unique t-value matching, {t_P} = {t_j : asym rep lines}, and twin rep lines take exactly the chi = +1 (twin) values. Verified for all asymmetric rep lines at q in {5,7,11,13,17,19,23,29,31}
scope: 全奇素数 q を想定した予想。現時点の根拠は q≤31 の完全検証(全非対称 rep 線・全類対)。証明未。t_P(τ_j)=t_j 単独でもとの同定式(他の帰結は τ 全単射・R4・計数から従う)。
evidence: research/experiments/oddq-bridge-2215z-20261223/。delta_probe.py の tP・tang データで q∈{5,7,11,13,17,19,23,29,31} の全非対称 rep 線について (i) t_P(τ_j)=t_j、(ii) t_P=t_j となる類対は τ_j のみ(R4 と整合)、(iii) {t_P}=非対称 rep 線の t 値集合、(iv) 双璧 rep 線の t 値は tP 集合と素で全て相異なる(h−1 個)、を全確認。parity_check_fast.py の P4(τ 全単射)も q≤31 で再確認(2210z キットの独立実装による別検証)。
relations:
- type: related
  target: K3111
  note: K3111(ブリッジ恒等式)と本予想を仮定すると、K3077 Thm SZ から K3099 ペアレベル Lemma TWIN が条件的に従う。線レベル t とペアレベル t_P を結ぶ同定
- type: related
  target: K3099
  note: ペア t 値 t_P の閉形式・相異なる性(R4)・双璧/非対称の χ 二分法を使用。本予想はその t_P と線 t 値の対応を与える
- type: related
  target: K3078
  note: z-system の接線ペア τ_j(C' 解析の構造素)と同じ τ。τ の全単射性は 2210z キット(research/experiments/oddq-zkill-oddcase-2210z-20261223/)で証明済み
artifacts:
- path: research/experiments/oddq-bridge-2215z-20261223/scripts/delta_probe.py
  role: verifier
  note: tP・tang(接線クラス)データ収集と t 値マッチング検証(q≤31)
- path: research/experiments/oddq-bridge-2215z-20261223/scripts/parity_check_fast.py
  role: verifier
  note: P4: τ 全単射の独立再検証(サブセットマスク DP、q≤31)
- path: research/experiments/oddq-bridge-2215z-20261223/outputs/delta_probe_main.json
  role: data
  note: q≤19 の tP・tang・t データ
- path: research/experiments/oddq-bridge-2215z-20261223/outputs/delta_probe.json
  role: data
  note: q=23,29,31 の tP・tang・t データ
---

# 接線 t 値予想

線レベルの t 値(K3077 デッキ側、K3111 で使用)とペアレベルの t 値
(K3071 Thm 4.1、K3099 の閉形式)は別個の不変量だが、非対称 rep 線 j
では接線類対 τ_j がちょうど両者を結ぶ:

$$t_P(\tau_j) = t_j$$

- τ_j の定義: 非対称 rep 線 j に対し、両クラスが接線(プロファイル1、
  クラス内の点対のちょうど1点が線上)となる類対 {i, d−i} はただ1つ。
  双璧 rep 線は接線クラスを持たない(空の tang リスト)。
- τ の全単射性は 2210z キットで証明済みなので、予想の本体は上記
  単一の同定式。R4(t_P 相異なる)と計数から次が従う:
  - t_P = t_j を満たす類対は τ_j のみ(マッチングの一意性)。
  - {t_P : 全類対} = {t_j : 非対称 rep 線}(集合として一致)。
  - 双璧 rep 線の t 値は tP 集合と素・相異なる h−1 個で、
    χ_q(t²−N(m²))=+1 側(双璧値)をちょうど埋める。

検証状況(q∈{5,7,11,13,17,19,23,29,31}、全非対称 rep 線で全確認):

| 検証項目 | 結果 |
|---|---|
| t_P(τ_j) = t_j | 全 q で True |
| t_P=t_j の一意性 | 全 q で True |
| tP 集合 = 非対称線 t 集合 | 全 q で True |
| 双璧線 t 値と tP 集合の素性 | 全 q で True |

意義: K3111(ブリッジ恒等式)は線レベルで「双璧 ⟺ χ_q(t²−N(m²))=+1」
を証明した。本予想が成立すれば、この線レベル二分法と K3099 の
ペアレベル二分法が t 値を通じて厳密に同一視され、K3077 Thm SZ から
K3099 Lemma TWIN を導出する条件的別証明路線が完成する。

未解決: 証明。方針候補は Tr(m²·N(r±)^{q−1}) = 2t_j(r± は ι の不動点、
ζ^{cls(r)} = N(r)^{q−1} という観測付き、q≤31 で確認)だが未完了。
