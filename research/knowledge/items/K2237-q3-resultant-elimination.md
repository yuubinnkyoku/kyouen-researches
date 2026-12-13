---
id: K2237
title: "q=3 正確勘定の b-終結式消去: moment 拘束系 (E1: b 二次式・E2: b 三次式) を c0 の一変数多項式に帰着させ、その整数根を厳密発見する O(1) 代数的手法。機械検証恒等式 R_A = p2²·R_B（R_A 次数11・R_B 次数9・spurious な p2 根の二重因子）。19番目 survivor k=115,965,452 に適用し S=±10,614,118 の両方で R_B の [0,k] 整数根は空 → KILL（K2236 の2実装に加え本キット3系統・repo 全体で7実装系統が一致・0547z/0600z 第三者独立実装が全主張再現・0600z は恒等式を記号のまま全 k で係数ごと検証）。アンカー9盤は出版判定と完全一致・k≤60 は brute 全分布列挙とも一致"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-q3-resultant-0410z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- q=3 exact accounting reduced to a univariate polynomial in c0 via b-resultant elimination: O(1) algebra replacing the published O(k) per-board scan
- machine-verified identity R_A = p2^2 * R_B asserted every run (R_A carries the spurious p2-root double factor)
- survivor k=115,965,452 killed by Systems A/B (resultant) and System C (exact port of the published O(k) scan): repo-wide 5 implementation lineages agree
- integer roots found by two independent algorithms (Sturm chain / modular CRT) cross-asserted on every run
relations:
- type: extends
  target: K2236
  note: "survivor k=115,965,452 の q=3 kill 自体は K2236 が2実装（hybrid_q3_big.mjs・q3_check.py）で先に確定済み（発見・kill の優先は K2236）。本項の独自価値は (1) 盤あたり O(k) の出版走査を c0 一変数多項式の整数根発見に帰着させる O(1) 代数的新手法（b-終結式消去・還元恒等式による候補生成の完全性）、(2) 同一盤の kill 判定が本キット3系統（System A/B・System C）で独立に一致し repo 全体で6実装系統になったこと（0547z 第三者独立実装が追加）→ 0600z 追加で7実装系統、(3) 将来の巨大生存盤（k ≫ 10⁹）の高速 kill レパートリー。判定は K2236 と完全一致"
- type: related
  target: K2227
  note: "正確勘定補題（E1: tri[0](a,b) = B[0]−a+[su=0]・E2: tri[1](a,b) = B[2]−c2+[su=1]・budget-1 では s=2 の式が従属）を多項式系として使用。su = S·k·(k−3)/2 mod 3・(a,b) = (c0,c1)・c2 = k−a−b"
- type: related
  target: K2231
  note: "出版 hybrid_q3.mjs（K2230/K2231 系統）は moment クラス内の c0 を全走査し tri[0] の二次式を毎回解く O(k)/盤（k=1.16×10⁸ で約3.9×10⁷ 反復・約82秒/S）。System C はこの出版アルゴリズムの Python bigint 完全移植（移植バグ2件を開示・修正の上で全走査完了・feasible=0）、Systems A/B は同じ入力多項式から終結式消去で O(1) に帰着"
- type: related
  target: K2235
  note: "適用対象の survivor は K2235 の発見（19番目・D の奇素因数3個で「≤2分裂素数」パターンを破る最初の生存盤）。moment 候補 (S,Q) は cong_solver.py が二次合同式 2A·S² ≡ −N (mod D) を厳密求解（K2231 と同一の数学・Miller-Rabin + Pollard-Brent + Tonelli-Shanks + Hensel + CRT）"
artifacts:
- path: research/experiments/parabola-q3-resultant-0410z-20261213/README.md
  role: proof
  note: "§1 手法（多項式形・還元恒等式・R_A/R_B・完全性・根発見器2系統）・§2 結果（kill・アンカー・System C）・§3 バグ開示3件・§4 エピステミクス・§5 再現・§6 ファイル一覧"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/scripts/q3_resultant.py
  role: verifier
  note: "主検証器（System A: 還元恒等式による R_A = p0·L²−p1·L·M+p2·M²・System B: Sylvester 5×5 行列式による R_B・毎 run assert R_A = p2²·R_B・整数根は Sturm と modular-CRT の2独立アルゴリズムで交叉 assert・根候補は完全必要条件チェーンで検証・brute モード付き）"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/scripts/cong_solver.py
  role: verifier
  note: "二次合同式ソルバ（moment 候補導出・300 乱数剰余で全解一致検証・k=115,965,452 の D = 2²×11×7001×43,656,053,933 因数分解検証・S = ±10,614,118 再現）"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/scripts/q3_published_scan.py
  role: verifier
  note: "System C（出版 hybrid_q3.mjs の O(k) 走査の Python bigint 完全移植・全走査完了・feasible=0）"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/logs/anchors.log
  role: data
  note: "9盤アンカー（k=4,12,16,19,28,56,22576,25884,2837612・出版判定と完全一致・ALL ANCHORS PASS）"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/logs/q3_resultant_115965452.log
  role: data
  note: "本命盤の System A/B 結果（両 S で R_B 整数根なし・R_A の唯一の整数根は spurious）"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/logs/q3scan_115965452.log
  role: data
  note: "System C 結果（S 毎約82〜83秒・feasible=0・KILLED）"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/logs/q3scan_state.log
  role: data
  note: "System C チェックポイント進行記録（3×10⁶ 刻み・DONE 行で完了確認）"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/logs/q3scan_state_final.log
  role: data
  note: "System C 最終チェックポイント（両 S 完了）"
- path: research/experiments/parabola-q3-resultant-0410z-20261213/MANIFEST-sha256
  role: data
  note: "全ファイルの SHA-256"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck-0547z-20261213/README.md
  role: proof
  note: "0547z 長期レーン第三者検証キット（出版キットのコード一切不使用・出版テキストのみから書下ろした独立実装）。系統差分表（moment 候補=全域増分走査・終結式=Bareiss+Lagrange 補間・根発見=modular ウォーク）・検証結果5項・自前バグ4件開示・エピステミクス・再現手順"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck-0547z-20261213/scripts/q3_sieve_xcheck.py
  role: verifier
  note: "独立検証器（sha256 ecae540d）。三重一致 selftest・恒等式係数単位検証・アンカー9盤・本命盤 kill・spurious 根検証をすべて実行可能"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck-0547z-20261213/output/selftest.log
  role: data
  note: "三重一致（8盤×3su×30点）・R_A=p2²·R_B 係数単位一致（3盤）・Bareiss 較正 ALL PASS"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck-0547z-20261213/output/anchors_run.log
  role: data
  note: "9盤アンカー（出版判定と完全一致・k=4 は brute 一致つき正の対照）"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck-0547z-20261213/output/survivor_run.log
  role: data
  note: "本命盤 k=115,965,452（両 S で R_B mod 101 根なし→KILL・25.6秒・moment S-候補リスト全桁一致）"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck-0547z-20261213/output/spurious_root_check.log
  role: data
  note: "退化点 a₀=38,655,150 の検証（p2=0・R_A=0・R_B≠0・E1_6 非零定数→b について解なし）"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck-0547z-20261213/MANIFEST-sha256
  role: data
  note: "第三者検証キット全ファイルの SHA-256"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck2-0600z-20261213/README.md
  role: proof
  note: "0600z 長期レーン第三者検証キット第2組（出版キット・0547z キットのコード一切不使用）。独自価値はパラメトリック記号検証 S1-S4（k・B0・B2・e0・e1 を記号のまま ℚ[a,b,k,B0,B2,e0,e1] 上で係数ごと照合・全 k 成立を機械検証）。系統差分表・検証結果・自前バグ4件開示・エピステミクス・再現手順"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck2-0600z-20261213/scripts/xcheck_k2237.py
  role: verifier
  note: "独立検証器（sha256 c08bc2b6）。記号検証 S1-S4・moment 候補独立再構成（Qmin/Qmax フィルタ+residue-step 掃引）・3モード交差（brute/kscan/roots）・本命盤 kill・spurious 根検証をすべて実行可能・Python 3 標準ライブラリのみ"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck2-0600z-20261213/output/run_stdout.log
  role: data
  note: "全検証の stdout（ALL_OK=True・wall 213.5s）"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck2-0600z-20261213/output/xcheck_k2237_run.log
  role: data
  note: "詳細ログ（アンカー9盤×3モードの判定・根・例証分布・本命盤フィルタ掃引 99.6s）"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck2-0600z-20261213/output/xcheck_k2237_summary.json
  role: data
  note: "機械可読サマリ（記号検証 S1-S4・アンカー・本命盤・R_A 根・ALL_OK）"
- path: research/experiments/parabola-q3-resultant-0410z-thirdparty-xcheck2-0600z-20261213/MANIFEST-sha256
  role: data
  note: "第三者検証キット第2組全ファイルの SHA-256"
scope: "放物線零和盤 board(n)=[−n,n] の budget-1 境界盤における q=3 moment 拘束下の正確勘定を、c0 の一変数多項式（終結式消去）への帰着で O(1) 代数的に実行する手法の確立と、19番目 survivor k=115,965,452 への適用（kill・K2236 とは独立系統）。kill は必要条件の不成立による無条件結果"
evidence: "多項式形 E1_6 = 6·E1 = p2(a)·b²+p1(a)·b+p0(a)（p2 = 3(k−3a−2)）と E2m = −2·E2 = b³+q2·b²+q1(a)·b+q0(a)（monic・q2 = −(k+1)）を、それぞれ直接組合せ勘定と300乱数点で一致 assert。還元恒等式 p2²·E2m − (L(a)·b+M(a)) = E1_6·(p2(a)·b+p2(a)·q2−p1(a))（L = p1²−p0·p2−q2·p1·p2+q1·p2²・M = p1·p0−q2·p0·p2+q0·p2²）を係数ごとに証明し数値 assert。帰結: すべての整数解 (a,b) は R_A(a) = Res_b(E1_6, Lb+M) = p0·L²−p1·L·M+p2·M² = 0 を満たす（p2(a)=0 の退化ケースも L = p1²・M = p1·p0 が強制され同様）。系 B として還元に依存しない R_B(a) = det(Sylvester_5(E1_6, E2m))（次数9）を独立計算し、機械検証恒等式 R_A = p2²·R_B を毎 run assert（R_A は spurious な p2 根の二重因子を運ぶ・次数11）。整数根は Sturm 分離（正確分数算術・負スカラー倍規則）と modular-CRT（素数積 > k・CRT 合成・正確整数判定）の2独立アルゴリズムで発見し交叉 assert。根候補は完全必要条件チェーン（容量 c_r ≤ B[r]・第一モーメント b+2c2 ≡ S (mod 3)・第二モーメント b+c2 ≡ Q (mod 3)・直接組合せ勘定 tri[s] = ext[−s]+[s=su]）で検証。k=115,965,452（n_b=129,958,478,442,598,773,954,675・S=±10,614,118・Q%3=2・c0class=0）: S=−10,614,118 (su=1) と S=+10,614,118 (su=2) の両方で R_B の [0,k] 整数根は空（実解候補なし）→ KILLED。R_A の唯一の整数根 a=38,655,150=(k−2)/3 は p2=0 の spurious 点（退化ケース・b について解なし）。System C（出版 O(k) 走査の移植）も全走査で feasible=0。アンカー9盤は出版判定と完全一致（k=4 は7 feasible の正の対照・k=16 は c=(4,6,6)・k=19 は c=(5,7,7) 生存）・k≤60 は brute 全 (c0,c1) 分布列挙と完全一致"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "q=3 moment 拘束チェックの手法一般（budget-1・k 任意）+ 適用実績: k=115,965,452（K2236 が先に2実装で kill 済み・本項は独立系統による一致）+ アンカー9盤 + k≤60 brute 回帰。O(1)/盤（多項式整数根発見・係数は k の多項式）で精度上限なし（Python bigint）"
  conditions: 標準の飽和・安全定義（K2200 と同一）・budget-1（外点数 = C(k,3)−1）・moment 拘束下の正確勘定（K2227 補題）
  verification: [machine-check, independent-implementation]
  certificate: 多項式形・還元恒等式・R_A = p2²·R_B を毎 run 数値 assert（各300乱数点・直接組合せ勘定との一致含む）+ 整数根2独立アルゴリズム交叉 + System C（出版アルゴリズムの独立移植）との判定一致 + アンカー9盤の出版判定一致 + brute 回帰 + K2236 の2実装との一致 + 0547z 第三者独立実装（出版コード不使用・Bareiss+補間+modular ウォーク）の全主張再現 + 0600z 第三者検証（出版コード不使用・パラメトリック記号検証 S1-S4: 恒等式を k・B0・B2・e0・e1 記号のまま係数ごと照合し全 k 成立を機械検証）（repo 全体で7実装系統）
  independent_check: "System C は出版 hybrid_q3.mjs（K2231 系統）の O(k) 走査を入力多項式の共有なしに補題文から移植した独立実行で feasible=0 を再現（両 S・全走査）。K2236 の hybrid_q3_big.mjs・q3_check.py も同一盤で kill 済み。System A と System B は入力多項式形式を共有するが、終結式の計算経路（還元恒等式 vs Sylvester 行列式）と根発見器（Sturm vs modular-CRT）は独立で、全 run で交叉 assert。0547z 長期レーンの第三者検証（q3_sieve_xcheck.py・出版キットのコード一切不使用・出版テキストのみから書下ろし）も全主張を再現: moment 候補は全域増分走査（因数分解不使用・|S|k(k−3)/2≤3n−3 境界・パリティ Q≡S mod 2）・R_B は Bareiss 5×5 終結式+整数点評価→Lagrange 補間・整数根は modular レジデュア集合の [0,k] ウォーク（Sturm 不使用）で、多項式形の三重一致（自前導出 vs 出版形 vs 直接組合せ勘定）・R_A=p2²·R_B の係数単位一致（3盤）・アンカー9盤の出版判定完全一致・本命盤 kill（R_B が mod 101 で根なし→整数根なし・25.6秒・出版の Sturm+CRT より強い単一素数証拠）・spurious 根 a₀=38,655,150 の非解性（E1_6 は非零定数）まで完全再現。survivor kill は repo 全体で6実装系統目。検証過程で自前バグ4件（Lagrange 項順序・Sylvester 係数順序・アンパック順序誤り・disc=0 二重カウント=出版キット開示バグ#2 の独立再発）を検出・修正・開示。さらに 0600z 長期レーンの第三者検証第2組（xcheck_k2237.py・出版キットと 0547z キットのコード一切不使用）も全主張を再現: 恒等式 S1-S4 をパラメトリックに記号のまま（ℚ[a,b,k,B0,B2,e0,e1] 上の辞書多項式）導出し出版形と係数ごと照合（E1_6 18項・E2m 17項・還元恒等式・R_A=p2²·R_B・R_B 247項・R_A 466項・全 k 成立・sym 0.0s）という 0547z の数値検証にはない系統で §4 の形式的検証課題を前進。moment 候補は Qmin/Qmax フィルタ（k個の平方数の和の下限/上限）+合同 residue-step 掃引（アンカー9盤は全掃引・本命盤は 99.6s・フィルタ集合 {11:[2,9], 7001:[602,6399]}）で独立再構成し出版候補リストと全桁一致、根発見は modular scan+exact lift、brute O(k²)（k≤56）・kscan O(k)・roots の3モード交差でアンカー9盤の判定・feasible 数・例証分布まで完全一致、本命盤は両 S で R_B 整数根なし→KILL、R_A 根 = {(k−2)/3} の spurious p2=0 点で E1=0 の整数 b なし（非解性も再現・wall 213.5s）。survivor kill は repo 全体で7実装系統目。検証過程で自前バグ4件（e0 符号・S3 右辺 q2/q1 取り違え・qmin_qmax 未使用巨大リスト・奇数 k の moment_params assert 誤り）を検出・修正・開示（出版物への影響なし）"
  note: "kill 判定の優先は K2236（2実装・05:20Z 出版）。本項は O(1) 代数的手法の確立と独立一致が主張。恒等式類の「証明」は係数ごとの手計算ベースで機械 assert で補強（形式的証明器による検証は今後の課題。ただし 0600z パラメトリック記号検証で恒等式の全 k 成立は機械閉包済み・証明支援系への移植は残課題）。バグ3件（Sturm 連鎖の負スカラー倍規則・System C の c0class 初期化と disc=0 二重カウント・R_A/R_B 比の p2⁵→p2² 誤推定）は発見・修正・回帰確認済みで実験 README §3 に開示。counting-feasible は存在主張ではない。11×11 空盤は UNKNOWN のまま（放物線盤の計数下界のみに影響）。K番号は仮番号"
---

# K2237: q=3 正確勘定の b-終結式消去（O(1) 代数）と survivor 115,965,452 への適用

## 1. 手法（出版アルゴリズムとの差分）

出版 hybrid_q3.mjs（K2231 系統）は moment クラス内の c0 を全走査し
tri[0] の二次式を毎回解く O(k)/盤（k=1.16×10⁸ で約82秒/S）。
本キットは系を c0 の一変数多項式に消去し、その整数根を厳密に
発見する（盤あたり数秒・O(1) 代数）。

moment 候補 (S, Q)（cong_solver.py が二次合同式 2A·S² ≡ −N (mod D)
を厳密求解・K2231 と同一の数学）ごとに su = S·k·(k−3)/2 mod 3 とし、
正確勘定系（K2227 補題・(a,b) = (c0,c1)・c2 = k−a−b）:

- E1: tri[0](a,b) = B[0] − a + [su=0]（b について厳密二次式・b³ 相殺）
- E2: tri[1](a,b) = B[2] − c2 + [su=1]（b について三次式）
- （s=2 の式は従属: budget-1 では e0+e1+e2 = 0 が恒等式）

多項式形（Z[a] 係数・300 乱数点で直接組合せ勘定と一致 assert）:

```
E1_6 = 6·E1 = p2(a)·b² + p1(a)·b + p0(a)
  p2 = 3(k − 3a − 2)
  p1 = −9a² + (12k−6)a + (−3k²+6k)
  p0 = (3k−6)a² + (−3k²+6k+6)a + (k³−3k²+2k−6B[0]−6[su=0])
E2m = −2·E2 = b³ + q2·b² + q1(a)·b + q0(a)  （monic）
  q2 = −(k+1)
  q1 = −3a² + (2k−1)a + (k+2)
  q0 = −a³ + (2k−1)a² + (−k²+k+2)a + (2B[2]−2k+2[su=1])
```

還元恒等式（b について係数ごとに証明・数値 assert）:

```
p2²·E2m − (L(a)·b + M(a)) = E1_6 · (p2(a)·b + p2(a)·q2 − p1(a))
  L = p1² − p0·p2 − q2·p1·p2 + q1·p2²
  M = p1·p0 − q2·p0·p2 + q0·p2²
```

候補生成の完全性:

- p2(a) ≠ 0 なら (a,b) 解は E1_6 と (Lb+M) の共通根を持つので
  R_A(a) = Res_b(E1_6, Lb+M) = p0·L² − p1·L·M + p2·M² = 0。
- p2(a) = 0（a = (k−2)/3・整数 ⟺ k ≡ 2 mod 3）でも恒等式より
  L = p1²・M = p1·p0 が強制され R_A(a) = 0。
- よって**すべての整数解が R_A(a) = 0 を満たす**（R_A は a の次数11）。

系 B（独立な代数・還元恒等式に依存しない）:
R_B(a) = det(Sylvester_5(E1_6, E2m))（Laplace 展開・5×5）。
終結式の性質より共通根存在には det = 0 が無条件に必要
（p2 = 0 の退化レイアウトは縮小 Sylvester 行列式に帰着し直接確認済み）。
R_B は次数9。機械検証恒等式（毎 run assert）: **R_A = p2² · R_B**
（R_A は spurious な p2 根の二重因子を運ぶ・比は厳密に p2²）。

整数根発見は2独立アルゴリズムで交叉 assert:

- Sturm 分離（正確分数算術・連鎖は剰余の**負スカラー倍**で更新・
  二分法で符号変化数を数え区間内の根を正確に隔離）
- modular-CRT（k 超の素数積で剰余根を列挙・CRT 合成・正確整数判定）

根候補は各 a について b を厳密に解き（二次式・退化線形/定数ケース
処理・定数ケースは三次式の Sturm にフォールバック）、完全必要条件
チェーン（容量・第一/第二モーメント mod 3・直接組合せ勘定）で検証。
brute モード（小 k）は全 (c0,c1) 分布の列挙による第三チェック。

## 2. 結果

- **k = 115,965,452**（n_b = 129,958,478,442,598,773,954,675・
  S = ±10,614,118・Q%3 = 2・c0class = 0）:
  S = −10,614,118 (su=1) と S = +10,614,118 (su=2) の両方で
  R_B の [0,k] 整数根は**空**（共通根が存在しない・整数解どころか
  実解候補なし）。R_A の唯一の整数根 a = 38,655,150 = (k−2)/3 は
  spurious な p2 = 0 点（退化ケース・b について解なし）。
  **KILLED at q=3**（K2236 の2実装と判定一致・実行時間数秒/盤）。
- アンカー9盤（k = 4, 12, 16, 19, 28, 56, 22576, 25884, 2837612）:
  出版判定と完全一致（k=4 は7 feasible・実在盤の正の対照・
  k=16 は c=(4,6,6)・k=19 は c=(5,7,7) が生存）。k ≤ 60 は
  全分布 brute とも完全一致。ALL ANCHORS PASS。
- System C（出版 O(k) 走査の Python bigint 完全移植）:
  同一盤で S 毎に全走査完了（約82〜83秒）・feasible = 0・KILLED。
  本キット内で3系統（A/B/C）、K2236 の2実装と合わせ repo 全体で
  5実装系統が同一盤の q=3 kill で一致。
- 0547z 長期レーンの第三者検証（出版キットのコード一切不使用・出版
  テキストのみから書下ろし）: moment 候補は全域増分走査（因数分解
  不使用）・R_B は Bareiss 5×5 + Lagrange 補間・整数根は modular
  レジデュア集合の [0,k] ウォーク（Sturm 不使用）という別系統で、
  多項式形の三重一致・恒等式の係数単位一致・アンカー9盤完全一致・
  本命盤 kill（mod 101 で根なし・25.6秒）・spurious 根の非解性まで
  全主張を再現。6実装系統目。自前バグ4件を開示（うち disc=0 二重
  カウントは出版キット開示バグ #2 の独立再発・検証側からも裏付け）。
- 0600z 長期レーンの第三者検証第2組（出版キット・0547z キットの
  コード一切不使用・K2237 本文と K2227 補題文のみから書下ろし）:
  恒等式 S1-S4 を**パラメトリック記号検証**（k・B0・B2・e0・e1 を
  記号のまま係数ごと照合・全 k 成立）で再現（0547z の数値検証に
  ない系統）。moment 候補は Qmin/Qmax フィルタ+residue-step 掃引
  （本命盤 99.6s）・根発見は modular scan+exact lift・brute/kscan/roots
  の3モード交差。アンカー9盤完全一致・本命盤 kill（両 S で R_B 整数
  根なし）・spurious 根の非解性まで再現（wall 213.5s）。
  7実装系統目。自前バグ4件を開示（出版物への影響なし）。

## 3. バグ開示（本セッションで発見・修正）

1. **Sturm 連鎖の符号規則**: s_{i+1} は剰余の**負スカラー倍**
   （`Fraction(−c)/abs(lc)`）でなければならない。正のスカラーで
   monic 化すると V(x) が非単調になり無限再帰に陥る。
2. **System C 移植バグ2件**:
   (a) 二項係数を C(0,·) で初期化していたが走査開始は
   c0class = (k−Q) mod 3（k=19 のクラス2で発覚）。
   (b) disc = 0 の重解を二重カウント（出版キットのバグ #2 の再発・
   `dict.fromkeys` で重複除去して修正）。
3. R_A と R_B の関係は当初 p2⁵ と誤推定 → 実測で **p2²** に確定
   （商が厳密に p2²・全係数比 1:1）。

## 4. エピステミクス

- kill は moment 拘束下の正確勘定による**無条件**結果
  （必要条件の不成立 = 飽和配置の不存在の証明）。
  kill 判定の優先は K2236（2実装が先行）。本項は手法と独立一致。
- 生存（feasible > 0）は必要条件の通過のみで**存在主張ではない**
  （counting-feasible）。
- 恒等式類（多項式形・還元恒等式・R_A = p2²·R_B）は毎 run の数値
  assert（各300乱数点・直接組合せ勘定との一致含む）で補強されるが、
  「証明」は係数ごとの手計算ベースで、形式的証明器による検証は
  今後の課題。ただし 0600z 第三者検証が恒等式類（多項式形・還元
  恒等式・R_A = p2²·R_B）を記号のまま全 k で係数ごと機械検証
  しており、恒等式レベルの検証は閉じた（証明支援系への移植は
  残課題）。p2 = 0 退化ケースの非存在は代数的に処理済みかつ
  System C の全走査が独立に裏付ける。
- 環境リセットにより旧セッションの b1 (10⁸,10⁹] 掃引状態と
  b2 (1001,10⁴] 掃引状態（スクリプト含む）は喪失。
  b1 側は K2236 が独立に完走したため影響なし。b2 側は
  0535z fastlane（parabola-b2ext-3e4-0535z-20261213）が
  k≤3×10⁴ に拡張完了し解決済み（0547z 時点）。
- 11×11 空盤は UNKNOWN のまま（放物線盤の計数下界のみに影響）。
  K番号は仮番号。

## 5. 再現

```
python3 scripts/q3_resultant.py selftest        # 根発見器2系統の交叉
python3 scripts/q3_resultant.py anchors         # 9盤アンカー（ALL PASS）
python3 scripts/q3_resultant.py 115965452      # 本命盤（kill・数秒）
python3 scripts/q3_resultant.py 19 brute       # brute 回帰
python3 scripts/q3_published_scan.py 115965452 # System C（約166秒）
```

依存: Python 3 標準ライブラリのみ（fractions・math・random）。
