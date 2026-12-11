---
id: K2147
title: "e15 共役軌道の内部構造: 単元行列定理 T_B=T_A^T（ステップ行列は対称なので逆順積は転置）・イベント位置法則 j↦λ−1−j（符号保存、機構は σ(x_{j+1})=(s,±1)）・equal-λ census（S1 57分岐1933周期の same-branch equal-λ 20,976 対中 σ-共役は 776 対=3.7%）→ λ 一致は共役の必要条件であって十分条件ではない。K2145 残課題「共役周期対の判定カテゴリ対応による判定費用半減」は不支持と裁定: S1 の 776 共役対は全て events=0・principal-zero で count-level テストは vacuous（informative 0/776）、対照群（equal-λ 非共役 20,200 対）でも count 一致 10,438 対と頻出、production w6g (6,14) は groups 71 vs 75 不一致。正当な応用は「T・イベント列・stride の逆行関係からの導出」（歩行計算量削減）であって判定件数半減ではない。事前登録: (6,14) が共役なら #14 の events は 1、events=0 なら偶然一致"
kind: proposition
status: proved
topics: [geometry, verification, algebra]
aliases: [e15-conjugate-orbit-structure]
relations:
  - {type: extends, target: K2145, note: σ 共役定理（τστσ=id）の共役軌道対の内部構造を確定: 単元行列は互いに転置（T_B=T_A^T、mod P 97/97・λ≤5000 厳密整数 39/39・独立 BigInt 実装でも 97/97）、イベント（Q=±1 状態）は位置 j↦λ−1−j・符号保存で全単射（57/57 eventful cycle）→ 共役対のイベント数は等しい。また K2145 が残した応用上の未解決「判定カテゴリ対応による判定費用半減」を S1 機械データで裁定し不支持とした（判定データの導出による歩行削減は正当な応用として残る）。K2145 の系「完全一致 λ 重複は偶然ではない」に caution を追加: λ 一致⟸共役は偽（20,976 対中 776 のみ）で、w6g の非連続重複対 (6,14)(10,31)(11,33)(12,32) 等の共役性は witness 目撃でのみ確定できる推定に留める}
  - {type: depends_on, target: K2038, note: ステップ写像 τ と reduced 状態の定義は pinned e15_block_flat.js / e17_main_resume.js の実装定義を前提。D 導出は published e11 の式（P=pq, C=p∓q, aL=9P±2C², D=aL·P）。S1 record 抽出は pinned e17w6g_wave6g.js（sha 04869e4f）の recording 追加版 e17s1_conj_probe.js が S1 gate（57/57・neither=412・boundD3=5032）通過後に 1933 cycles・36920 judged records を生成}
  - {type: supports, target: K2039, note: 判定歩行 census の解釈を強化: equal-λ 重複の大多数（96.3%）は共役でない偶然一致であり、重複 λ の構造的意味付けは σ-witness 目撃（step-sum signature 法を含む）で行うべき。イベント数の系は w6g (6,14) に対する裁定可能な予測を与える（#14 events=1 ⟺ 共役の強証拠）}
artifacts:
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/README.md, role: experiment-doc, note: 4 主張（T^T 定理・イベント位置法則・equal-λ census・判定カテゴリ対応の裁定）+ 代数証明 2 件 + 機構 + 事前登録 + V1-V5 検証 + Number 倍精度バグの教訓 + エピステミック状態}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/scripts/e17s1_conj_probe.js, role: data-generator, note: pinned e17w6g_wave6g.js への recording 追加版。S1 gate（57/57 分岐 e12 機械列再現・neither=412・boundD3=5032）通過後に 1933 cycles・36920 judged-class records を抽出}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/scripts/conj_pair_analyze.js, role: verifier, note: equal-λ 対 20,976 の σ-共役判定（軌道集合の σ-像一致）776 共役/20,200 非共役・判定 count 対応・対照群・witness 計数}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/scripts/conj_orbit_events.js, role: verifier, note: v3 BigInt。97 orbit の共役 spot-check・イベント写像 census（lam-1-j kept 57/57）・T-relation mod P 97/97・λ≤5000 厳密 Z 39/39}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/scripts/conj_T_bigint.js, role: verifier, note: 独立実装による T_B=T_A^T 交叉検証 97/97（v2 の Number 倍精度バグ修正版）}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/scripts/conj_domain_scan.js, role: verifier, note: v2 T-NONE 対象 10 orbit の領域/reduced 違反スキャン 0（失敗が領域違反でないことを確認）}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/scripts/conj_chain_check.js, role: verifier, note: 状態レベル chain σ(x_i)=y_{(λ−i) mod λ} を 3 orbit で全数検証（58,102+188,754+197 states・0 bad）}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/output/conj-pairs.json, role: data, note: 776 共役対の slim 証拠表（λ・events・groups・判定 count・witness 数。prinLive/fh・per-class corr 行を含む全文は conj_pair_analyze.js の再実行で決定論的に再生成可能）}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/output/conj-orbit-events.json, role: data, note: イベント写像・T-relation census の機械可読出力}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/output/s1-cycles-summary.json, role: data, note: 1933 cycles の slim サマリー（br/idx/lam/nev/entryKey）。7.6MB の全 records は e17s1_conj_probe.js の再実行で再生成可能}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/output/s1-probe.stdout.log, role: data, note: S1 gate 通過ログ（57/57 MATCH・neither=412・boundD3=5032）}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/output/conj-verify-rerun.log, role: data, note: 出版日再実行ログ（V1-V5 + census、全 exit 0）}
  - {path: research/experiments/e15-conjugate-orbit-structure-20261211/MANIFEST.md, role: manifest, note: 全 12 成果物の sha256 ピン}
date: 2026-12-11
---

# e15 共役軌道の内部構造と判定カテゴリ対応の裁定（2026-12-11）

## 主張

K2145（σ(P,Q)=(P,(D−P²)/Q) は τ を τ⁻¹ に共役、τστσ=id）の上に立ち、
共役軌道対の内部構造を 3 つの機械検証済みの事実として確定し、K2145 が残した
応用仮説を裁定した。

1. **単元行列定理 T_B = T_A^T**（mod P=10⁹+7 で 97/97、うち λ≤5000 の 39 対は
   厳密整数でも、独立 BigInt 実装でも 97/97）。証明: σ(x_i)=y_{λ−i}（chain 全数検証
   247,053 states・0 bad）より B のステップ列は A の逆順で、ステップ行列
   M_j=[[a_j,1],[1,0]] は対称なので逆順積は転置。
2. **イベント位置法則 j ↦ λ−1−j（符号保存）**（eventful 57/57）。機構:
   x_j=(P,+1) ⟹ x_{j+1}=(s, D−s²) ⟹ σ(x_{j+1})=(s,+1)（(P,−1) も同様に
   σ(x_{j+1})=(s+1,−1)）。**系: 共役対のイベント数は等しい。**
3. **equal λ ⇏ conjugacy**: S1（57 分岐・1933 周期）の same-branch equal-λ 対
   20,976 中、σ-共役は 776（3.7%）のみ。K2145 の系は λ 重複が偶然でないことを
   云うが、逆は偽であり、λ 一致だけでの共役判定は不可（w6g 非連続重複対は
   witness 目撃待ちの推定）。

## 裁定: 判定カテゴリ対応（catMain/catFlip）は不支持

- S1 の 776 共役対は全て events=0・principal-zero（informative 0/776）で
  count-level テストは vacuous。判定 count 一致（776/776）は対照群（equal-λ
  非共役）でも 10,438/20,200 と頻出し、弁別力なし。
- production w6g (6,14)=1,107,244,314 は groups 71 vs 75（entry-state 対応は 1:1 でない）。
- σ-witness は sparse（142/776 対に ≥1、総 391）。witnessed 562 class-対の
  (prin,hits,ph) 一致 562/562 は正の事実だが principal class を含まない。
- **正当な応用**: T・イベント列・stride は逆行関係から相手側の歩行なしに構築可能
  （歩行計算量の削減）。判定件数の半減ではない。

## 事前登録

(6,14) が σ-共役なら **#14 の events は 1**（#6 は events=1、イベント数の系）。
#14 の events は census で null（旧観測）。pair/main chain が #14 の events を
観測した時点で裁定: events=1 ⟹ 共役の強証拠、events=0 ⟹ 20,200/20,976 型の偶然一致。

## エピステミック状態

11×11 空盤は **UNKNOWN**。verdict 不消費・WIN/LOSS 裁定は chain owner 専限。
実装教訓: mod-P 行列累算の Number（倍精度）使用は積 ~1e18 > 2^53 で静かに壊れる
（v2 の 6 T-NONE はこのバグ、BigInt 化で 0、domain scan は領域違反 0 で整合）。
check.py/build.py は checkout なしで未実行（慣例開示）。

## Amendment 1（2026-12-11 夜）: 事前登録の裁定 — (6,14) は偶然一致

principal orbit 定理（K2149）により (s,1) を含む軌道は常に自己共役である。
w6g cycle#6 が principal orbit と三方向一致で同定された
（period 1,107,244,314 = lam(#6)、events=1、pool hits 71 = #6 の groups 71
ちょうど、#14 の 75 状態は 0 hits）ため、**#6 と共役な軌道は #6 自身のみ**で
あって、本 item の事前登録の前提「(6,14) が σ-共役」は偽と確定した。

**(6,14) は equal-λ 非共役型（20,200/20,976 型）の production 第一例と
裁定する。** 帰結: pair 歩行が #14 を再導出した際の events は共役性からは
制約されない（events=1 なら #6 とは別の第二 eventful 軌道という新事実、
events=0 なら偶然一致と整合。いずれも観測として記録される）。

- 参照: K2149（定理・同定の全文と機械検証）、
  e15-principal-orbit-20261211 kit（周期歩行・pool 検定の生ログ）。
- 11×11 空盤は UNKNOWN のまま。verdict 不消費・WIN/LOSS 裁定は chain owner 専限。
