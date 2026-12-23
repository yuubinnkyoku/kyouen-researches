---
id: K3053
title: "奇数 q ノルム模型の線側 census m=(q+1)/2 のクラス崩壊定理: 拡散列はラベルパリティの指示関数 (各パリティの全点軌道に 1 点ずつ、N(wk) = N(w)k² より label = u₀+2dlog(k))、双璧対の 2 軌道は同一の列 (col(Mj) = swap(col(j)) = col(j)) でメンバー選択は自由、M 構造化された m-被覆の census 方程式 2(q+1) 本は quadric 類ごとに一致し q+1 本の類方程式 m = [par(i)=par(s)] + h_i + 2F_i + Σ_a profile_i(a) と同値。類体系は (拡散パリティ, 半分双璧対) のみに依存し |F|+|FA| = m−1。予想 C は類体系の一意解性と同値"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- spread columns are parity indicators: the spread line wK has q+1 points <wk> with N(wk) = N(w)k^2, labels u_0 + 2 dlog(k) over k in K*/GF(q)*, one point in each point orbit of one label parity; the two spread orbits realize the two parities
- twin members have identical columns (col(Mj) = swap(col(j)) = col(j) for twins), so the halved-twin member choice is free: swapping the member preserves all census sums
- class-collapse: for an M-structured line-side m-cover at m=(q+1)/2 (one spread orbit, one halved twin member, full M-pairs otherwise), the two per-orbit census equations of each quadric class coincide and equal the class equation m = [par(i)=par(s)] + h_i + 2F_i + sum_{a in FA} profile_i(a); the census system is equivalent to the q+1 class equations
- the class system depends only on (spread parity, halved twin), and the orbit budget gives |F| + |FA| = m-1 = (q-1)/2; Conjecture C (K3052) is equivalent to existence and uniqueness of the class system solution per (parity, twin), verified by complete census enumeration at q in {3,5,7,11,13,17} with the forced rest unique on all q-1 realized signatures
relations:
- type: extends
  target: K3052
  note: "K3052 の予想 C を、類方程式体系の一意解性という純組合せ的な問題に帰約した。メンバー自由 (×2 因子) は全奇数 q で証明に昇格"
- type: related
  target: K1822
  note: "線側 census m=(q+1)/2 の 2(q−1) 個の説明の内部構造: 2 拡散 × (q−1)/2 双璧 × 2 メンバーのうちメンバー因子が証明済み、残るは類体系の一意解性"
- type: extends
  target: K3051
  note: "拡散列のラベル計算 N(wk) = N(w)k² は K3051 §2 のラベル理論の補完"
artifacts:
- path: research/experiments/oddq-norm-model-1400z-20261223/notes/class-collapse.md
  role: proof
  note: "Lem 10.1 (CC1), 11.1 (CC2), 12.1 (CC0), Thm 12.2 (class-collapse), Cor 11.2, 12.3 の証明 (§10-13)"
- path: research/experiments/oddq-norm-model-1400z-20261223/scripts/class_collapse.py
  role: verification-script
  note: "CC0-CC3 (拡散列パリティ指示・双璧同一列・類寄与均等・解分解と類方程式・forced rest 一意性) の機械検証 (q = 3,5,7,11,13,17)"
- path: research/experiments/oddq-norm-model-1400z-20261223/outputs/class_collapse.log
  role: log
  note: "class_collapse.py 全出力 (全 q PASS)"
---

# 線側 census m=(q+1)/2 のクラス崩壊定理 (K3052 追補 2)

## 命題 (status: proved、一意解性の帰約は verified)

K3052 の予想 C (m=(q+1)/2 線側解のシグネチャ構造) を、**類方程式体系**
という純組合せ的な問題に帰約する。

1. **拡散列 = パリティ指示関数 (Lem 10.1、全奇数 q 証明)**:
   拡散線 wK の点は <wk> (k ∈ K*/GF(q)*)、N(wk) = N(w)k² より
   ラベル = u₀ + 2 dlog(k)。k が K*/GF(q)* を走るとき 2 dlog(k) は
   2Z_{q+1} をちょうど 1 回ずつ走る → 拡散列は「ラベルパリティが
   u₀ と一致する全点軌道」に各 1 点を持つ。2 つの拡散軌道が
   両パリティを実現する。
2. **双璧メンバーの同一列と自由性 (Lem 11.1 + Cor 11.2、全奇数 q 証明)**:
   col(Mj) = swap(col(j)) (Cor 6.5) と双璧の定義 col(j) = swap(col(j))
   より col(Mj) = col(j)。
   K3052 で「incidence twins」と検証済みだった事実が Cor 6.5 から
   直接証明に昇格。**メンバー選択の自由性 (Cor 11.2) も全奇数 q で
   証明** (census 値 2(q−1) の ×2 因子が確定)。
3. **クラス崩壊定理 (Thm 12.2、全奇数 q 証明)**: M 構造化された
   m-被覆 T = {s} + {t の片割れ} + F + FA に対し、各 quadric 類 i の
   2 本の軌道方程式は一致し、census は q+1 本の類方程式
   **m = [par(i) = par(s)] + h_i + 2F_i + Σ_{a∈FA} profile_i(a)**
   と同値。類体系は (拡散パリティ par(s), 半分双璧対 t) のみに依存し、
   予算 |F| + |FA| = m − 1 = (q−1)/2。
4. **予想 C の帰約 (Cor 12.3)**: 予想 C ⟺ 各 (パリティ, 双璧対) に
   対する類体系の解の存在と一意性。q = 3,5,7,11,13,17 の完全
   census 列挙で、実現される全 q−1 個のシグネチャについて
   forced rest (F, FA) が一意であることを検証済み。
   メンバー自由 (証明済み) と合わせて census 値
   2·(q−1)/2·2 = 2(q−1) を再導出。

## 根拠

- 証明: notes/class-collapse.md (§10-13)。
- 機械検証: class_collapse.py が CC1 (拡散列パリティ指示)、CC2 (双璧
  同一列)、CC0 (類内寄与均等)、および全解の分解・類方程式・予算
  恒等式・forced rest 一意性を q = 3,5,7,11,13,17 で検証、ALL PASS。

## 限界・今後

- 類体系の解の存在・一意性は q ≤ 17 の有限検証 (予想 C の q ≥ 19
  と同値)。類体系は (q−1)/2 双璧対と (q+1)/2 非対称対からの
  選択問題で、元の census より小さい: 一意性の全称証明が次の標的。
- (par(s), t) → (F, FA) の閉形式表は table モードで q ≤ 13 まで
  出力可能だが、パターンの予想はまだない。
