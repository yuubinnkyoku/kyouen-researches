---
id: K8130
title: CAPS 対角閾値の正確な超越定数による O(1) 両側窓 — 定理EC (t_d(d) − 2(e−1)d − β(e) ∈ (−1−2ε, 1+2ε] for d₀(ε) ≤ d ≤ D(ε) ~ ε·10^869。補題ESC: BETA-KF + drift 条件 2·tailb(KF)·d + (29/9)·tailb(KF) ≤ ε で正確な α・β に張り替え。打ち切りラダー KF=100/200/400 で 29/29 ゲート PASS・定数同一 (新規: KF=200/400)。K8128 §9 切片極限計画の修正版としての最強の真の2次主張)
kind: theorem
status: proved
topics: [fixed-width, caps-counting, asymptotics, number-theory, verification]
aliases: [caps-exactwin]
relations:
- type: extends
  target: K8128
  note: 定理BETA (有理定数 A± = 2e±−2・B± = β(e∓) の幅 2+2ε 窓) を、d 依存の打ち切り選択 KF(d) で正確な超越定数 α = 2(e−1)・β = β(e) に張り替える。BETA の 29 ゲート機構は打ち切り KF でパラメータ化可能で、KF=200 (54 秒)・KF=400 (158 秒) でも 29/29 PASS・サイズ定数同一 (K=18/25・κ=126/341・C_u=187/100・C_l=393/100)・d₀ 表同一・sup 同一・C(KF) 単調非増加を確認。
- type: related
  target: K8129
  note: 定理NL (osc E ≥ 1) と合わせ、E(d) := t_d − αd − β の2次挙動が確定: E ∈ [−1,1] (レンジ内漸近、EC) かつ幅 1 以上で稠密振動 (NL)。切片極限は存在しないが E の値域は幅 2 の窓に閉じ込められ、予想 (ceil 恒等式 + CF) では幅 1 ちょうど。
- type: related
  target: K8118
  note: drift 上界 tailb(KF) = (KF+2)/((KF+1)(KF+1)!) と |β'| ≤ 29/9 が K8118/K8128 の正規化機構 (B = (d−2)(t−1)/t、R = C(N,t)/C(n,t)) の外側の純代数部分。定理CF の α・β と同じ閉形式の定数が「証明済み窓」に初めて登場。
artifacts:
- path: research/experiments/caps-exactwin-20261230/README.md
  role: proof
  note: 補題ESC (純代数、全称) + 定理EC (ラダーレンジ制限付き全称) の完全手証明。drift 条件・被覆レンジ表 (ε=1/100 で KF=100 → 10^157、KF=400 → 10^869)。全称化の残課題 (無限ラダー or box-uniform ゲート (y,u,v 3変数展開)、後者が本命) を正直に開示。
- path: research/experiments/caps-exactwin-20261230/scripts/escalate_verify.py
  role: verifier
  note: E0–E5b fail-closed 機械検証 9/9 PASS (~1 秒)。E1 は e ∈ (S₄₀₀, S₄₀₀+tailb(400)) を完全有理数で機械証明 (部分和 60 項 + 幾何テール) し e_lo(KF) ≤ e ≤ e_hi(KF) を導く。E4a は BETA-KF100 の実データインスタンス 2400 点を完全 Fraction で検証。
- path: research/experiments/caps-exactwin-20261230/scripts/beta_derive_kf.py
  role: audit
  note: K8128 の beta_derive.py を打ち切り KF でパラメータ化 (他の行は無変更)。KF=100 は K8128 出版状態の回帰 (定数・d₀ 表・sup すべて一致)、KF=200/400 が新規ラング。
- path: research/experiments/caps-exactwin-20261230/output/exactwin_verification.json
  role: evidence
  note: 9/9 ゲート PASS + D(ε) の正確な整数ペア (D_100 グリッド)・D_400(1/100) 桁数 869。
- path: research/experiments/caps-exactwin-20261230/output/kf200_run.log
  role: evidence
  note: KF=200 ランダグの実行ログ (29/29 PASS、54 秒、巨大整数は elide・決定論的再生成可能)。
- path: research/experiments/caps-exactwin-20261230/output/kf400_run.log
  role: evidence
  note: KF=400 ランダグの実行ログ (29/29 PASS、158 秒)。
- path: research/experiments/caps-exactwin-20261230/output/constants_beta_kf400.slim.json
  role: data
  note: KF=400 の正確な定数 (C・KE の整数ペア厳密、e/A/B ペアは再計算可能のため省略)。KF=100/200 の slim JSON も同梱。
scope: 補題ESC・定理EC は d₀(ε) ≤ d ≤ D(ε) := (ε−(29/9)tailb(400))/(2·tailb(400)) のレンジで全称・厳密 (D(1/100) ~ 10^869)。「全ての d ≥ d₀(ε)」への全称化は残課題 (無限ラダー: 各ラングは有限機械検証で指数倍増、または box-uniform ゲート拡張)。BETA-KF の 29 ゲート自体は K8128 の既出版機構の再実行。ceil 恒等式・幅 1 窓は予想 (3次解析必要)。11×11 判定には主張しない。check.py/build.py 未実行 (PC到達不可、標準開示)。
evidence: 手証明 (キット README §1–§2: drift 3リンクの各有理不等式) + 9 ゲート機械検証 ALL PASS + ラダー 3 実行 (29/29 × 3) + C(KF) 単調非増加の完全 Fraction 検証。
---
