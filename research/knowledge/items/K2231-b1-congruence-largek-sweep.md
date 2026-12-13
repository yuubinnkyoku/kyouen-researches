---
id: K2231
title: "budget-1 モーメント掃引の二次合同式直接求解による 94,906,268 までの延伸: 4≤k≤94,906,268 の生存盤を18盤に確定し新規6盤（22576, 25723, 25884, 34095, 2837612, 4616155）を hybrid kill（q=2: 25723/34095/4616155・q=3: 22576/25884/2837612・q=3 は tri[0] の c1 厳密二次式構造を利用）。K2230 の4盤と K2228 の k=56 は第三アルゴリズム（直接 c[0] 列挙）で第三者検証。budget-1 境界盤は k=4（実在）を除き 4≤k≤94,906,268 で完全閉鎖、先験的連鎖は s=13..94,906,269 まで無段差（n≥71,236,640,181,327,615,922,291 ⟹ s≥94,906,269・組み立て機械検証済み）"
kind: computation
status: computed
date: 2026-12-13
experiment: research/experiments/parabola-b1-congruence-0315z-20261213/
topics: [geometry, maximal-safe, counting-bounds, verification, parabola]
aliases:
- quadratic-congruence direct solve of 2A*S^2 = -N (mod D): O(1) per board, no factorization
- moment sweep extended from 10^4 to 94,906,268 (JS Number limit D <= 2^53-1), 18 survivors total
- hybrid kills of the 6 new large-k survivors (q=2 and q=3)
- tri[0] is an exact quadratic in c1 at q=3 (cubic terms cancel)
- third-system verification of K2230 (143,1362,2679,7887) and K2228 (56)
- budget-1 boundary boards closed for all 4<=k<=94,906,268 except k=4 (real)
- a priori chain gapless for every s=13..94,906,269
relations:
- type: extends
  target: K2226
  note: "K2226 §6 の次回課題「生存盤の数論的特徴づけ（二次合同式 2A·S²≡−N (mod D) の直接求解）」を実行。g=gcd(2A,D) はつねに 2^a·7^b（奇素数 p|D かつ p|A は p=7 のみ・v₇(D)=1 常に成立）なので j 走査は微小。掃引は k=4..94,906,268 で生存18盤（k≤10⁴ は出版と完全一致・10⁴..94,906,268 は新規・2実装一致）。出版 pin（b1moment.mjs・S反復）との処女地比較 k=10001..12000 で1500盤 verdict 完全一致"
- type: extends
  target: K2230
  note: "K2230 §5 の次回課題「k>10⁴ の生存盤リスト」を確定（新規6盤）しその全てを hybrid kill。K2230 の4盤（143,1362,2679,7887・出版 q=2 kill）を直接 c[0] 列挙（第三系統）で第三者検証（kill 再現・出版2実装と合わせ3系統）。k=56 も q=2 可行1件 c=[28,28]・q=3 kill まで完全再現"
- type: related
  target: K2223
  note: "k≡1 (mod 4) 側は K2223 紙証明（K2229 により天井なし）で全範囲kill。k=5 は完全列挙。連鎖組み立ては両側の台帳から機械検証"
- type: related
  target: K2227
  note: "hybrid kill は K2227 の正確勘定補題（紙証明）+ K2226 モーメント補題を使用。q=3 の二次式構造（tri[0](c1) が厳密二次）は本項の新観察で、O(k) 完走を可能にした"
- type: related
  target: K2228
  note: "k=56 の q=3 kill を本キットの二次式解法で再現（第三系統）。k=4 正の対照は q=2 で7 feasible（出版値と一致）"
- type: related
  target: K2229
  note: "D の奇素因数は (−7|p)=1 の素数（判別式 −7）に限る = Q(√−7) の分裂素数+{2,7}。K2229 の UFD 解析と同じ数体の構造観察（本項の判定には未使用）"
artifacts:
- path: research/experiments/parabola-b1-congruence-0315z-20261213/README.md
  role: proof
  note: "§1 アルゴリズム（合同式解法・g=2^a·7^b 構造・(−7|p) 観察・範囲チェック不適用の議論）・§2 掃引結果（2実装+pin 処女地一致・生存18盤表）・§3 新規6盤の q=2 kill・§4 q=3 二次式構造・§5 K2230/K2228 第三者検証・§6 連鎖延伸・§7 バグ開示4件・§8 エピステミクス"
- path: research/experiments/parabola-b1-congruence-0315z-20261213/scripts/b1fast_scan.mjs
  role: verifier
  note: "主スキャナ（合同式直接求解・Number+BigInt・D≤2⁵³−1 で精確）"
- path: research/experiments/parabola-b1-congruence-0315z-20261213/scripts/b1fast_scan.py
  role: verifier
  note: "独立 Python 実装（K2226 補題文のみから・コード無共有・ネイティブ多倍長）・全範囲で JS と一致"
- path: research/experiments/parabola-b1-congruence-0315z-20261213/scripts/b1moment_pin.mjs
  role: verifier
  note: "出版 pin（main@06130da0・未改変）・処女地 k=10001..12000 で1500盤 verdict 完全一致の基準系"
- path: research/experiments/parabola-b1-congruence-0315z-20261213/scripts/verdict_xcheck.py
  role: verifier
  note: "pin ログと合同式スキャナの per-k verdict 比較（不一致 0）"
- path: research/experiments/parabola-b1-congruence-0315z-20261213/scripts/hybrid_q2.mjs
  role: verifier
  note: "q=2 直接 c[0] 列挙（第三系統）・増分更新二項係数・k=4.6e6 まで完走"
- path: research/experiments/parabola-b1-congruence-0315z-20261213/scripts/hybrid_q3.mjs
  role: verifier
  note: "q=3 厳密二次式解法（判別式+BigInt isqrt・退化ケース処理）+ brute 検証モード"
- path: research/experiments/parabola-b1-congruence-0315z-20261213/scripts/chain_assembly_large.py
  role: verifier
  note: "連鎖組み立て機械検証（KMAX=94,906,268）: KMAX 境界算術・未kill空・n_b 全範囲単調・s=13..94,906,269 無段差・6盤の n_b 算術一致（失敗 0）"
- path: research/experiments/parabola-b1-congruence-0315z-20261213/output/
  role: data
  note: "掃引 JSONL 5本+Python 4本（生存盤レコード・S候補・Σt² 文字列）・verdict_xcheck_10001_12000.log（処女地1500盤の per-k 比較表・不一致 0・生ファイルは出版スクリプトから決定的再生成可能で sha256 は実験 README §2 に記載）・hybrid ログ6本・chain_assembly_large.log・MANIFEST-sha256"
scope: "放物線零和盤 board(n)=[−n,n] の budget-1 境界盤（k≢1 mod 4・n_b(k)=(C(k,3)+k−2)/2）における飽和 k 点集合の不可能性（K2226/K2227 紙証明補題 + 合同式求解・有限完全列挙・無条件）+ 4≤k≤94,906,268 の境界盤閉鎖と先験的連鎖の組み立て"
evidence: "掃引: 71,179,699 budget-1 盤（4≤k≤94,906,268）を JS（合同式直接求解・Number+BigInt）と Python（独立実装）で走査し生存18盤: k=4,8,11,12,16,19,28,56,143,1362,2679,7887,22576,25723,25884,34095,2837612,4616155。k≤10⁴ は出版 K2226（7486 kill・生存12盤）と完全一致、処女地 k=10001..12000 では出版 pin（S反復・未改変）と1500盤 verdict 完全一致。新規6盤の hybrid kill: q=2 で 25723（S=±4304・可行0）・34095（S=±16301・可行0）・4616155（S=±772406・可行0）、q=3 で 22576（S=±10694・可行0）・25884（S=±10910・可行0）・2837612（S=±259722・可行0）。q=3 は tri[0](c1) = C(c0,3)+C(c1,3)+C(m−c1,3)+c0·c1·(m−c1)（m=k−c0）の c1³ 項相殺による厳密二次式を判別式で解く第三アルゴリズム（brute 全走査と k=4..143,22576 で完全一致）。K2230 の4盤は q=2 直接 c[0] 列挙で kill 再現（3系統）、k=56 は q=2 可行1件 c=[28,28]・q=3 kill を再現。連鎖: kill台帳（K2223/K2227/K2228/K2230/K2231+掃引）から k=5..94,906,268 の未kill空・n_b 全範囲単調増加・s=13..94,906,269 無段差を chain_assembly_large.py が機械検証（失敗 0・46秒）"
solution:
  board: 放物線零和盤 board(n) = [−n,n]（零和4点 = 共円4点と同値・飽和 = 極大安全）
  level: strong
  outcome: computed
  classification: [counting-bounds, maximal-safe]
  coverage: "4≤k≤94,906,268 の budget-1 境界盤（k=4 を除く全 k）+ k≡1 mod 4 側は K2223 で全範囲。JS Number 精度上限（D≤2⁵³−1）まで"
  conditions: 標準の飽和・安全定義（K2200 と同一）・budget-1（外点数 = C(k,3)−1）
  verification: [paper-proof, machine-check, independent-implementation]
  certificate: K2226/K2227 の紙証明補題 + 合同式求解の2実装交叉 + 出版 pin との処女地 verdict 一致 + hybrid kill の3系統 + 連鎖組み立て機械検証
  independent_check: "b1fast_scan.py（独立実装・全範囲一致）+ b1moment_pin.mjs（出版 pin・処女地1500盤 verdict 完全一致）+ hybrid_q2 直接 c[0] 列挙（出版 joint-DP・出版 Python 列挙と無共有の第三系統で K2230 の4盤を第三者検証）+ hybrid_q3 brute 全走査との完全一致回帰（k=4,8,11,12,16,19,28,56,143,22576・失敗 0）。第三者検証（0250z続き・parabola-b1ext-1e6-0250z キット）: アルゴリズム系統が異なる独立掃引（一般因数分解+Tonelli-Shanks+Hensel+CRT・g=2^a·7^b 構造と j 走査に依存しない）が 10⁴..10⁶ の窓で生存4盤（22576/25723/25884/34095・S・Σt² 全桁一致）と 2·10⁵<k≤10⁶ の生存0を再現。q=3 kill の2盤は tri[1] 三次系（tri[0] 二次式と別の対称性・出版8盤+fuzz400 検証）でも KILL。K2230 の4盤と k=56 は解析ソルバ・第一原理全列挙・MITM でも再確認（4系統目）。連鎖は chain_ext.py が k=5..10⁶ の自立台帳（999,996 kill・生存0・例外5盤も自前再導出）で。第三者検証（0330z・parabola-b1cong-1e7-0330z-20261213 キット）: 一般根-篩い系統の独立掃引が 10⁴..10⁷（(10⁶,10⁷] を含む）で生存6盤を再現（S・Σt² 全桁一致）、巨大2盤は別系統で kill（2837612: q3crt/q3crt2・4616155: q2exact BigInt）、4中位盤は3実装 q=3 kill（25723/34095 は本項の q=2 とは別の法）、出版 pin の Number 精度エラータを発見（k≥13,779 で auto モード無効・出版結果には無影響・→ K2227 §8）、最終アンカー n_b(94,906,268) と KMAX 境界 D を算術検証、連鎖 k≤10⁷ 部分を独立組み立て（s=13..10,000,001 無段差・ALL PASS）"
  note: "k>94,906,268 は未掃引（JS Number 上限）・BigInt-D 版への延伸が次回候補。バグ4件（BigInt リテラル接尾辞 `n` と変数 `n` の衝突による初版全結果破損→出版値比較で発見修正・q3 判別式0重解の二重カウント・q3 brute の第2モーメント検査漏れ・q3 退化二次式 c0=(k−2)/3）はすべて発見・修正・回帰確認済みで実験 README §7 に開示。counting-feasible は存在主張ではない。11×11 空盤の勝敗には影響しない（放物線盤の計数下界）"
---

# K2231: 合同式直接求解による掃引の 94,906,268 までの延伸と境界盤の完全閉鎖

## 1. アルゴリズム

K2226 補題のkill条件「|S| ≤ Smax 内に D | N + 2A·S² かつ偶奇条件を満たす
整数 S が存在するか」を、S 反復（O(k)/盤・出版は 10⁴ で打ち切り）から
**二次合同式 2A·S² ≡ −N (mod D) の直接求解**に置き換えた:

- g = gcd(2A, D)。g ∤ N なら即kill（約14%）。
- S² ≡ c (mod D′)、D′ = D/g、c = (−N/g)·(2A/g)⁻¹ mod D′。
- 範囲内解は S² = c + j·D′（j ≤ ⌊(Smax²−c)/D′⌋ ≈ g/4）の完全平方判定で
  列挙。**因数分解・篩・Tonelli–Shanks 不要**で O(1)/盤。

g はつねに 2^a·7^b（奇素数 p が D と A の両方を割るには p=7 のみ
（k ≡ 5/2 (mod p) で D = 7/4）、かつ 7 | D ⟹ v₇(D) = 1
（D(6+w) = w²+7w+14・w=7m で 7(7m²+7m+2)・括弧内 ≡ 2 mod 7））。
D の奇素因数は (−7|p)=1 の素数に限る（判別式 −7）——K2229 の Q(√−7)
UFD 解析と同じ数体（構造観察・判定には未使用）。

## 2. 掃引結果（生存18盤・2実装+処女地 pin 一致）

71,179,699 盤（4 ≤ k ≤ 94,906,268・D(k) ≤ 2⁵³−1 の最大 k）を
JS（Number+BigInt）と独立 Python（ネイティブ多倍長）で走査:
**生存18盤** = 12盤（出版 K2226 と完全一致）+ 新規6盤
22576, 25723, 25884, 34095, 2837612, 4616155。
出版 pin（b1moment.mjs・S反復・未改変）を処女地 k=10001..12000 で
実行し1500盤全て verdict 完全一致（第三の系統）。

## 3. 新規6盤の hybrid kill

| k | n | kill q | S候補 | 備考 |
|---|---|---|---|---|
| 22576 | 958,742,622,687 | 3 | ±10,694 | q=2 は平衡分布1件で生存 |
| 25723 | 1,418,185,232,971 | 2 | ±4,304 | |
| 25884 | 1,444,982,522,483 | 3 | ±10,910 | q=2 は平衡分布1件で生存 |
| 34095 | 3,302,574,522,754 | 2 | ±16,301 | |
| 2837612 | 1,904,045,538,129,526,515 | 3 | ±259,722 | q=2 は平衡分布1件で生存 |
| 4616155 | 8,197,088,439,093,158,419 | 2 | ±772,406 | |

q=2 は直接 c[0] 列挙（第三系統）。q=3 は tri[0](c1) が c1 の厳密二次式
になる構造（C(c1,3) と C(m−c1,3) の c1³ 項相殺・2·tri[0] =
(m−2−2c0)c1² + (2m(c0+1)−m²)c1 + 2C(c0,3)+2C(m,3)）を判別式+BigInt isqrt
で厳密求解（brute 全走査と10盤で完全一致・k=2837612 まで O(k) 完走）。

## 4. K2230・K2228 の第三者検証

- 143, 1362, 2679, 7887（K2230・出版 q=2 kill）: 直接 c[0] 列挙で
  同じく q=2 kill。出版2実装と合わせ**3系統**。
- 56（K2228・出版 q=3 kill）: q=2 可行1件 c=[28,28]（出版値と一致）・
  q=3 kill を再現。3系統。
- 4（正の対照）: q=2 で7 feasible（出版値と一致）。

## 5. 境界盤の完全閉鎖と連鎖延伸

kill台帳（K2223: k≡1 mod 4・k≥9 紙証明／k=5 完全列挙、K2227/K2228/K2230:
11盤、K2231: 6盤、掃引: 残り全budget-1盤）から
**4 ≤ k ≤ 94,906,268 の境界盤は k=4（実在6件の正の対照）を除き全kill**。
chain_assembly_large.py が KMAX 境界算術（D(94,906,268) ≤ 2⁵³−1 <
D(94,906,269)）・未kill空・n_b 全範囲単調・s=13..94,906,269 無段差・
6盤の n_b 算術一致を機械検証（失敗 0）。アンカー:

n ≥ 958,742,622,687 ⟹ s ≥ 22577 ／ n ≥ 1,904,045,538,129,526,515 ⟹
s ≥ 2837613 ／ n ≥ 8,197,088,439,093,158,419 ⟹ s ≥ 4616156 ／
**n ≥ 71,236,640,181,327,615,922,291 ⟹ s ≥ 94,906,269**（最終列は
k=94,906,268 がモーメント整数性でkill済みによる）。

## 6. エピステミクス

- kill は紙証明補題+有限完全列挙の無条件結果。掃引2実装+pin 処女地一致、
  hybrid 3系統。counting-feasible は存在主張ではない。
- **11×11 空盤は UNKNOWN のまま**（放物線盤の計数下界のみに影響）。
- k > 94,906,268 は未掃引（JS Number 上限）。BigInt-D 版延伸と
  budget-b (b≥2) 一般化が次回候補。K番号は仮番号（統合時に再掃番されうる）。
- バグ4件（BigInt リテラル `2n` と変数 `n` の衝突による初版全結果破損・
  q3 重解二重カウント・q3 brute 第2モーメント検査漏れ・q3 退化二次式）は
  すべて発見・修正・回帰確認済み（実験 README §7 に開示）。


## 7. 第三者確認（0250z続き・amend）

並走の 0250z続きセッション（キット `parabola-b1ext-1e6-0250z-20261213`）
が本項と独立に同じ課題を実施し、以下を確認した（数値はすべて本項と
完全一致）:

- **独立アルゴリズム系統の掃引**: 一般因数分解 + Tonelli-Shanks +
  Hensel + CRT による根列挙（本項の g=2^a·7^b 構造 + j 走査とは原理が
  独立）で 10⁴..10⁶ を走査し、生存4盤（22576・25723・25884・34095・
  S・Σt² 全桁一致）・2·10⁵<k≤10⁶ 生存0・kill q 同一を再現。
  本項が 10⁶ 超で発見した2盤（2837612・4616155）は同窓の外で矛盾しない。
- **q=3 kill の独立系統**: tri[1] の正確勘定等式が c₁ の三次式に還元
  されることを利用した tri[1] 三次系（出版8盤の q=3 判定と全一致 +
  O(k²) 全分布列挙との fuzz400 全一致）でも 22576・25884 は KILL。
  q=3 kill は3系統確認となった。
- **K2230 の4盤 + K2228 の k=56**: 解析ソルバ（q2 三次/q3 tri[1] 三次）
  ・第一原理全分布列挙・出版 MITM エンジンの3系統で可行0を再確認
  （kill5_crosscheck・失敗0）。本項の直接 c[0] 列挙と合わせ4系統。
- **連鎖の独立組み立て**: chain_ext.py が k=5..10⁶ の kill 台帳を外部
  ログ非依存で再導出（999,996 kill・生存0・k=5 完全列挙と k=8/11/16/19
  の hybrid kill も自前再実行）し、無段差 s=13..1,000,002 を独立に
  機械検証（chain_assembly_large の k≤10⁶ 部分の交叉確認）。

## 8. 第三者確認（0330z・amend）

並走の 0330z セッション（キット `parabola-b1cong-1e7-0330z-20261213`・
0250z に続き3系統目）が本項を独立に交叉確認した（数値はすべて本項と
完全一致）:

- **掃引窓 (10⁶,10⁷] の系統をまたいだ確認**: 一般根-篩い因数分解
  （D(k) の素因数 p は k ≡ (5±√−7)/2 (mod p) を満たすことから素数表で
  篩い出し、Tonelli-Shanks・Hensel・素数冪 residue-class・CRT で求解。
  本項の g=2^a·7^b 構造 + j 走査とは無共有）で 10⁴<k≤10⁷ を走査
  （7,492,500 盤・moment kill 7,492,494・生存はちょうど新規6盤・
  S 候補と Σt² は本項の掃引 JSONL と全桁一致）。0250z は 10⁶ で
  停止していたため、(10⁶,10⁷] の生存2盤（2837612・4616155）は
  b1fast_scan 系統に加えて一般根列挙系統でも確認された。較正:
  k=4..10⁴ は出版 b1moment.mjs 忠実移植（b1direct.py）と 7498 盤
  全一致（不一致 0）。
- **巨大2盤の別系統 kill**: 2837612 は q3crt/q3crt2（tri[1]/tri[2] の
  正確勘定等式を c₁ の整数三次方程式として素数 p≥5 で解き CRT で
  O(1) 候補に持ち上げる箱走査なし系統・mod 3 は moment class で拘束）、
  4616155 は q2exact（c₁ 全列挙・Python + JS BigInt）で kill。
  いずれも本項の tri[0] 二次式・直接 c[0] 列挙とコード・原理が無共有。
  4中位盤（22576・25723・25884・34095）も3実装（q3exact 全列挙・
  q3crt・q3crt2）で q=3 kill（較正: k=16/19 生存・k=12/28/56 kill が
  出版 pin と完全一致）。25723・34095 は本項の q=2 とは別の法での
  kill で二重に頑健。
- **出版 pin エラータの発見（→ K2227 §8）**: 出版 `modpigeon_b1.mjs`
  の momentCandidates が A を Number 精度で計算し、k≥13,779 で偽の
  integrality kill を返す（k=22576 で発火実証: 出版関数は候補なし、
  真は S=±10694 の生存盤）。出版済み kill はすべて k≤7887 で
  無影響。本項の処女地 pin 比較窓 k=10001..12000 も閾値未満で無影響。
  b1fast_scan は BigInt ベースで無影響。
- **最終アンカーの算術検証**: n_b(94,906,268) =
  71,236,640,181,327,615,922,291 が桁単位で一致。
  D(94,906,268) = 9,007,199,231,156,492 ≤ 2⁵³−1 <
  D(94,906,269) = 9,007,199,420,969,024 で KMAX 主張を確認。
- **連鎖の独立組み立て**: chain_assembly_1e7.py が kill 台帳から
  s=13..10,000,001 の無段差を独立に機械検証（ALL PASS・最終アンカー
  n≥83,333,308,333,339,999,999 ⟹ s≥10,000,001・本項の
  chain_assembly_large の k≤10⁷ 部分の交叉確認）。
## 9. 0410z 高速レーン amend（BigInt 延伸・連鎖 10⁸・新 survivor・g=2^a·7^b の定理化）

並走の 0410z セッション（キット
`research/experiments/parabola-b1-bigint-1e8-0410z-20261213/`・K2235）
が本項を延伸した（数値はすべて上記と整合）:

- **BigInt 延伸**: 独立 Python 実装（本項の JS キットとコード無共有・
  K2226 補題文のみから再実装・ネイティブ多倍長）で較正窓 (4,10⁷] の
  生存18盤を S 候補・Σt² 全桁で完全再現し、新窓 (94,906,268,10⁸] を
  3,820,300 kill・生存 0 で閉鎖。**b1 境界盤は 4≤k≤10⁸ で k=4（実在）
  を除き完全閉鎖**（出版 JS・0330z 一般根-篩い・0410z BigInt の3系統）。
- **連鎖 10⁸**: K2234 の b2 60 kill（57 NEW+3 CONFIRM）を sub-boundary
  台帳に統合し、s=13..100,000,001 無段差を機械検証（fails=0）。
  最終アンカーは **n ≥ 83,333,330,833,333,399,999,999 ⟹ s ≥ 100,000,001**
  （n_b(10⁸)・本項のアンカー n_b(94,906,268) から更新）。
- **新 survivor**: (10⁸,10⁹] 窓の掃引中に **k=115,965,452** で19番目の
  moment-survivor を発見。D = 2²×11×7001×43,656,053,933 は
  **奇素因数3個**で、本項の18生存盤の「≤2分裂素数」パターンを破る
  最初の生存盤。Theorem C（K2233）QR 条件は全素因数 PASS・
  S 候補 ±10,614,118。**hybrid kill は open**（D~1.3×10¹⁶ で BigInt 必要）。
- **g=2^a·7^b の定理化**: 本項 §1 の観察（g の奇部分は {1,7}・D の奇素因数は
  (−7|p)=1・Q(√−7) と同じ数体）は **K2233** として Theorem A/B/C に
  記号証明で定式化された（4A ≡ −8(2k−5) (mod D)・v₇(D)=1・
  生存盤の QR 必要条件）。18生存盤は Theorem C を全 PASS。
