---
id: K3014
title: "K3013 の W(E8) 特性多項式サンプリングは **vacuous** (撤回): 有理表現 rho: G→GL_n(Q) では、位数と互いに素な任意の m について **charpoly(rho(g^m)) = charpoly(rho(g)) が常に成立** (固有値は 1 の冪根で Galois 安定、ζ↦ζ^m は Galois 自己同型)。実例: **A5 は非 rational** (K3009) だが 5 点置換表現では 60 元・152 組の coprime 冪で charpoly は全て一致 (不一致 0)。よって **E8 のサンプリングは E8 の rationality について何の証拠にもならない** → E8 は依然未判定 (証拠なし)。"
kind: verification
status: verified
topics: [geometry, verification]
aliases:
- "retraction: char-poly sampling cannot detect non-rationality (rational representations are Galois-stable)"
- "A5 is non-rational yet its permutation-representation char polys are invariant under coprime powers"
- "W(E8) remains undetermined; K3013 sampling is no evidence"
relations:
- type: refutes
  target: K3013
  note: "K3013 の E8 サンプリングの解釈 (rational 予想を支持) を撤回; 検定は原理的に vacuous"
- type: extends
  target: K3009
  note: "A5 非 rational を実例に、char poly テストの vacuity を示す"
- type: related
  target: K3012
  note: "E7 等の全数計算 (本物の証拠) は有効; E8 は未判定のまま"
artifacts:
- path: research/experiments/w3q-sixer-stabilizer-20261218/e8_invariant_vacuity.py
  role: solver
  note: "A5 (60 元) の 5 点置換表現で gcd(m,|g|)=1 の全 m (152 組) の char poly を比較 → 不一致 0; K3009 A5 非 rational と併せて vacuity を実証"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/e8_invariant_vacuity.json
  role: data
  note: "theorem, A5_charpoly_check {elements 60, coprime_pairs_checked 152, mismatches 0}, E8_probe, checks 4 個 all True, retraction"
- path: research/experiments/w3q-sixer-stabilizer-20261218/output/e8_invariant_vacuity.log
  role: log
  note: "実行ログ: A5 elements 60, coprime pairs 152, mismatches 0, checks all True"
- path: research/experiments/w3q-sixer-stabilizer-20261218/run.py
  role: verifier
  note: "E8VAC/* 2 ゲート"
---

## 内容

K3013 は W(E8) の乱択 100 元について「gcd(m,|g|)=1 の全ての m で char poly(g^m)=char poly(g)
→ 反例なし → rational 予想を支持」と書いたが、**この検査は原理的に何も検出できない**:

**命題**: 有限群 G の有理表現 ρ: G → GL_n(Q) と g ∈ G、gcd(m,|g|)=1 に対し
`charpoly(ρ(g^m)) = charpoly(ρ(g))`。

**理由**: ρ(g) の固有値は 1 の冪根で、char poly は Q 係数 → 固有値の重複度付き集合は
Galois 安定。gcd(m,|g|)=1 のとき ζ ↦ ζ^m は Q(ζ_{|g|}) の Galois 自己同型なので、
固有値の集合は m 乗で不変 → char poly は同じ。

**実例 (計算)**: A5 は非 rational (K3009: 5-サイクルが 2 類に分裂、g^2 は g に非共役)。
しかし A5 の 5 点置換表現 (有理表現) では、60 元すべてについて gcd(m,|g|)=1 の全 m
(152 組) で char poly が一致 (不一致 0; char poly はサイクル型から ∏(x^ℓ−1))。
→ char poly テストは非 rational 群 A5 も「通してしまう」。

## 帰結

- **K3013 の E8 サンプリングの解釈を撤回**: E8 の rationality についての証拠はない。
- **W(E8) は依然未判定**。K3009–K3012 の全数計算 (S_n, B_n, D_n, F4, E6, E7, H4 等) は
  本物の証拠 (非 rational の反例・rational の全数確認) だが、E8 には使えない。
- 教訓: 有理表現の char poly・巡回部分群の軌道型など「g と g^m が同じ部分群を生成する」
  ことから自動的に従う不変量では rationality を検出できない。

## 検証

- ゲート `E8VAC/*` 2 個、テスト E8VacuityTests 2 個; checks 4 個 all True。
- lead 計算 (subagent なし)。


## 追記 (round 71, K3019): E8 rationality は文献で決着 (rational)

- K3014 で「E8 は未判定・証拠なし」としたが、文献定理「(結晶的) Weyl 群はすべて rational」
  (MO 134581; Humphreys §8.10) により **W(E8) は rational** と決着 (K3019)。
  char-poly サンプリングの撤回自体は有効。
