---
id: K2066
title: "3×m・q=4 δ₃ の次数決定: **δ₃ = (27/2)/m² + O(m⁻³) は誤りで正しくは δ₃ = Θ(m⁻²)（無条件・両側）— K2057 の予想 δ₃ = O(m⁻³) を反証、κ₃ = lim δ₃·m³ = +∞**・T(2,2,2)|220³ = Σ_k N(k)³ の全閉形式（等列和 triple の全単射・紙証明+機械検証 m=4..26）・T(0,3,3)型 = C(m,3)（3長方形族・紙証明）・T(1,2,3)型 = 2(m−15)（m≥16・位相転移）・δ₃ 厳密値 m=19..26（m≤18 から拡張）・IE 階層の再組織化（深さ≥2 はすべて m⁻² に寄与・per-depth κ_k は k≥3 で非存在）・δ₃ m=27..30（単調減少継続）"
kind: theorem
date: 2026-12-10
experiment: research/experiments/three-row-q4-delta3-order-20261210/
topics: [rectangles, generalization, q4, asymptotics, inclusion-exclusion, refutation, closed-form, verification]
aliases: [q4 delta3 order, kappa3 infinite, 222 triples equal column sum, delta3 = Theta(m^-2), IE hierarchy reorganization]
relations:
- type: extends
  target: K2057
  note: "K2057 の次課題 1『κ₃ の厳密値・δ₃ の m>18 拡張（per-point 索引で高速化）』を実行した結果、同 item の予想『δ₃ = Θ(m⁻³)（O 側は予想）』を反証し『κ₃ = lim δ₃·m³ > 0』を κ₃ = +∞ に確定した。δ₃ 厳密値を m=18 → m=30 に拡張（m=27..30 はラウンド3 で再実行・K2068）。K2057 の『κ₃ は未確定（Richardson ~1400-1800 不安定）』の不安定の原因は極限の非存在と判明"
- type: depends_on
  target: K1671
  note: "モデル規約（3×m 行フル・D=C(m,3)³・原子=共円4点）と厳密 δ 表（深さ3 Bonferroni 検証 m≤20）を継承"
- type: related
  target: K2054
  note: "T₂₁₁ = Θ(m²) 無条件（211 成分の次数解析の入力）"
artifacts:
- {path: research/experiments/three-row-q4-delta3-order-20261210/scripts/verify_q4_delta3_fast.js, role: fast-exact-verifier}
- {path: research/experiments/three-row-q4-delta3-order-20261210/scripts/bijection_check.js, role: closed-form-verifier}
- {path: research/experiments/three-row-q4-delta3-order-20261210/scripts/extrapolate_test.js, role: out-of-sample-test}
- {path: research/experiments/three-row-q4-delta3-order-20261210/output/q4_delta3_fast_consolidated.json, role: primary-output}
- {path: research/experiments/three-row-q4-delta3-order-20261210/output/bijection_check.txt, role: identity-check-log}
- {path: research/experiments/three-row-q4-delta3-order-20261210/scripts/round2_identity_check.js, role: identity-verifier-r2}
- {path: research/experiments/three-row-q4-delta3-order-20261210/scripts/template_family_scan.js, role: structure-scanner}
- {path: research/experiments/three-row-q4-delta3-order-20261210/output/fast_27_30.log, role: exact-d3-log}
- {path: research/experiments/three-row-q4-delta3-order-20261210/output/round2_identity_check.txt, role: identity-check-log-r2}
- {path: research/experiments/three-row-q4-delta3-order-20261210/output/template_family_scan.txt, role: structure-scan-log}
---

## 主結果

3×m・q=4 行フルモデル（K1671/K2057 と同一規約・原子 = 220 弦整列
[2+2+0・等列和] + 211 det4=0 [2+1+1]）の第3次包含排除項 δ₃:

1. **定理 A（無条件・紙証明+機械検証）: T(2,2,2)|comp=3
   = Σ_k N(k)³ = m²(m²−2m+4)/16（m 偶数）/ (m−1)²(m²+3)/16（m 奇数）、
   N(k) = #{a<b ∈ [0,m): a+b=k}。**
   全単射: (2,2,2)-union の all-220 triple ⟺ 3行がそれぞれ 1 つの列ペアを
   持ち、3 ペアの列和がすべて等しい構造。証明: 各行の union 2 点は各 2 回
   被覆 → 各行を覆う原子はちょうど 2 個、220 原子はちょうど 2 行を覆う
   → 行-原子接続は 2-正則二部グラフ（3+3 頂点）→ 三角形
   A={r0,r1}, B={r1,r2}, C={r0,r2} に強制（2 原子が同じ行対を覆うと
   第3行が 1 原子しか得られず矛盾）。各行のペアはその 2 原子で共有。
   A・B の弦整列（等列和）から 3 ペアの列和がすべて一致。逆に共通列和 k
   の 3 行ペアから A=P0∪P1, B=P1∪P2, C=P0∪P2 はすべて弦整列原子
   （円の中心が x=k/2 上に存在）。よって列和 k ごとに N(k)³ 個。
2. **定理 B（無条件・紙証明+機械検証）: T(0,3,3) = T(3,0,3) = T(3,3,0)
   = C(m,3)（comp=3 のみ）。**
   3長方形族: 3 列 {x,y,z} を選ぶと 2 行上の 6 点が 3 つの 2×2 長方形を
   持ち、その triple が (0,3,3)。証明: 各行 3 点を各原子が 2+2 で覆い
   各原子が各行の 1 点を欠く。欠く列を p_i（行 r）・q_i（行 s）とすると
   弦整列から T_r − p_i = T_s − q_i（∀i）。i について総和すると
   Σp_i = T_r・Σq_i = T_s（各列はちょうど 1 原子に欠かれる）より
   2T_r = 2T_s → T_r = T_s → q_i = p_i。ゆえに 2 行は同じ 3 列を持ち
   原子は 3 長方形に限る。シフト c ≠ 0 の構形は弦整列により禁止。
3. **系 C（無条件）: δ₃[(2,2,2) 220³] = 216·Σ_k N(k)³/(m³(m−1)³)
   = (27/2)·(m²−2m+4)/(m(m−1)³)（偶数）/ (27/2)·(m²+3)/(m³(m−1))（奇数）
   = (27/2)/m²·(1+O(1/m))。よって:**
   - **κ₃ := lim δ₃·m³ = +∞（~(27/2)m の線形発散）。K2057 の予想
     δ₃ = O(m⁻³) は偽。**
   - **δ₃ = Θ(m⁻²) が無条件に成立**（Ω 側: 系 C。O 側: K2057 の
     config level bound δ₃ ≤ (124/3)δ₂ と δ₂ = (702/5)/m²+O(m⁻³)）。
   - K2057 の予想 β = 9 + 54c₂₁₁ − 702/5 + κ₃ ≈ 49 + κ₃ は κ₃ = ∞ のため
     未定義。**IE 階層の再組織化が必要**: 深さ k ≥ 2 の各項は
     union-(2,2,2) 型構形（対: K2057 OrdIIb ~ (3/8)m⁴、三重: 定理 A
     ~ m⁴/16、四重以上も 6 点集合上の原子数分布次第）を通じて
     すべて m⁻² オーダーに寄与し、per-depth 定数 κ_k = lim δ_k·m^k は
     k ≥ 3 で存在しない。δ = 18/m + β/m² + O(m⁻³) の β は全深さの
     m⁻² 交代和（union-level Euler characteristic 和）として計算
     すべき。IE 級数の「隣接比 ~1.15 の遅い減衰」（K2057 が m=18 で
     観測）はこの構造の帰結。
4. **T(1,2,3) = T(3,2,1) = 2(m−15)（m ≥ 16）・0（m < 16）**
   （機械検証 m=4..26・comp=1 のみ=211 を 1 つ含む。m=16 での出現は
   位相転移; p=1 d=1、9 点の out-of-sample 検証 m=21..26 で一致）。
5. **δ₃ の厳密値を m=18 → m=26 に拡張**（verify_q4_delta3_fast.js:
   per-point gather・|U|≥6 対は単点 gather 完全・|U|=5 対は零重なり
   候補を profile 強制スキャンで補完; m ≤ 8 は素朴全 triple 列挙と
   d3・T(v)・comp 分割すべて厳密一致、m ≤ 18 は出版版
   verify_q4_delta3.js（K2057 キット）の較正値と 6 桁一致、全点で
   δ₃ ≤ (124/3)δ₂・m ≤ 20 で深さ3 Bonferroni（K1671 厳密 δ）OK）:
   m=19: 30410111/33698267（δ₃·m³ = 6189.72）・m=20: 559505771/740772000
   （6042.41）・m=21: 1493772661/2352637000（5880.14）・m=22:
   39781603/73045280（5799.07）・m=23: 236346021/504967001（5694.67）・
   m=24: 837117411/2072867456（5582.75）・m=25: 4284699043/12167000000
   （5502.46）・m=26: 541453381/1757600000（5414.53）・m=27:
   6763021813/25025203125（5319.300）・m=28: 160795975/676127088
   （5220.606）・m=29: 162538079/774399528（5118.987）・m=30:
   15868113/85361500（5019.113）。δ₃·m³ は m=30 まで単調減少。
6. **予測（次回検証可能）**: δ₃·m³ は現在も単調減少（6189.72 → 5414.53）
   だが、発散成分の実測増分（(2,2,2)220³: +13.5/m・(1,2,2)型: +5..10/m）
   に対し残りの減衰が鈍化（−255 → −127/m）している。**δ₃·m³ は
   m ≈ 25-35 で最小値を取り増加に転じる**と予測する。
   また (1,2,2)型（|v|=5・comp∈{0,1} のみ = 211 含む）は
   T/(m² ln m) ≈ 1.34-1.36 が m=16..26 で安定しており（m=26 で
   1.3621）、**T ~ c·m²·ln m
   の対数成長**が疑われる（正しければ δ₃·m³ に ~3·108c·ln m ≈
   440·ln m の成分; 211 の det4=0 完全平方条件に起因と推定）。
   **ラウンド3 追記: 両予測とも更新**。対数成長は K2068 の厳密線形則
   T(1,2,2) = 250(m−14)（m=24..30 の 7 点・両偶奇）で反証。
   転反位置は m ≈ 45-55 に下方修正（comp3 は +13.5/step で増加・
   (1,2,2) は 27000/m で −30/step・comp0/1/2 ブロックは ~10⁶/m² で
   −80/step の釣り合いから）。
7. **方法論的副産物（out-of-sample 検証の必須性）**: (1,3,2)/(2,1,3)/
   (3,1,2)/(2,3,1) 型の系列は in-sample（m=4..20・p=2 d=6・14
   パラメータ・3 点余裕）で厳密準多項式 fit が通るが、**m=21 で全滅**
   （予測値は実際値の 10⁶ 倍オフ）。準多項式同定には独立データでの
   外挿検証が不可欠。真に確定した系列: (0,3,3)型 p=1 d=3（= C(m,3)）・
   (1,2,3)型 p=1 d=1（m≥16）・(2,2,2)|C3 p=2 d=4（定理 A）。
   外挿検証（train m≤20 → test 21..26・analysis_extrapolation.txt）:
   50 系列が全 test 点で厳密一致・8 系列が全 test 点で不一致
   （上記 overfitting 型のみ）。確定系列は test 点 6 点すべてで
   外挿一致（(2,2,2)|C3 は独立 6 点外挿・係数 spare=13）。
8. **準多項式同定表（analysis_fit_table.txt・m=4..26・p≤6・d≤6）**:
   全 (profile, comp) 系列のうち次数どおり（fit d = |v|−3・residue
   間で首項共通）に同定されたのは (0,3,3) 型の 3 順置換のみで、
   δ₃·m³ への定数寄与は各 6・計 **18**（定理 B の系: 216·C(m,3)/
   (m³·6)·m³ → 6）。d=4 の系列は (2,2,2)|C3 のみ（首項 1/16 →
   線形発散係数 27/2 は同定系列内で唯一）。構造的発見: (1,3,2)/
   (2,1,3)/(3,1,2)/(2,3,1) 型は comp=1（211 を 1 つ含む）のみ非零で
   他 comp は ≡ 0（p=1 d=0・lead 0 と同定）、非零の comp=1 系列は
   NO-FIT（in-sample d=6 fit の overfitting 裏付け）。残る未同定
   （NO-FIT）: (1,2,2) 型 comp 0/1（対数成長疑い）・(2,2,2) comp
   0-2・上記 4 型の comp=1 → δ₃·m³ = (27/2)m + 18 +（未同定分:
   log 成分・その他の m⁻² 系列）という分解の確定には次課題 2・4
   が必要。

## 組成分割（m=21 の δ₃、厳密分数）

220³: 28638471/294079625 ≈ 9.7%・220²×211: 45090118/294079625 ≈ 15.3%・
220×211²: 591083391/2352637000 ≈ 25.1%・211³: 156430279/1176318500 ≈
13.3%。m⁻² 発散を担う 220³ は現在 9.7% だが、m⁻² オーダーとして
支配的になる（他成分は m⁻³ 以下に衰えるか対数成長）。

## エピステミック状態

- 定理 A・B・系 C: 紙証明（初等: 被覆計数と弦整列定義からの強制。
  本 item 内に証明骨子を記載・キット README に詳細）+ 機械検証
  （bijection_check.js: 恒等式 A・B と weight assembly 恒等式
  δ₃ = Σ_v T(v)·Π_r C(m−u_r,3−u_r)/C(m,3)³ および d3_comp 分割を
  m=4..26 全点で BigInt 厳密検証・23/23 PASS）。紙証明はキット
  スクリプトの原子定義（220 = 等列和 2+2+0）に依存し、この定義は
  K2057↔K1671 独立幾何（弦整列+det4=0 vs 円カタログ）の
  交叉検証（m=7..23 全一致）で裏付け済み。
- δ₃ 厳密値 m=19..26: naive（m>8）・出版較正（m>18）の対象外のため
  bound_ok（δ₃ ≤ (124/3)δ₂）と weight assembly 恒等式で検証。
- 予測 6（最小値の位置・log 成長）: 未確定・仮説。
- 11×11 空盤は UNKNOWN のまま・verdicts 不消費・WIN/LOSS 裁定は
  chain owner 専限・check.py/build.py 未実行（repo checkout なし・
  慣例開示）・パソコン到達不可（scheduled task 実行）。
- ラウンド3（2026-12-10）: m=27..30 を repo 出版版
  verify_q4_delta3_fast.js で再実行（前セッションの生ログは実行環境
  リセットで喪失・m=30 は喪失前記録 d3 = 15868113/85361500 と全桁一致・
  m=27, 28, 29 も喪失前記録と一致）。comp 分割の閉形式化（構造定理 D・
  テンプレート分解・T(1,2,2) = 250(m−14)・C = 12m−182・f′ = 58m−858）
  と IE 階層への影響の修正は K2068 に分割。
- K2066 は再掃番（2026-12-10 ラウンド2）: 旧 K2065 は GQ レーンの
  K2065-cap-complex-orientation-twist-integral-degree（11:57:59Z 出版）と
  衝突したため、後着（11:59:46Z）の本項目を AGENTS.md 規約により再掃番。
  あわせて初回出版時の UTF-8 二重化（mojibake）を修復した（キット
  README・scripts は MANIFEST-sha256 の pin と一致を確認済み）。

## 次の課題

1. m=27..30 は完了（ラウンド3・上記）。δ₃·m³ の転反検証は
   m ≈ 45-55（K2068 の推定）の直接実行（m=31..40 以降）。
2. (1,2,2)型の対数成長は K2068 で反証（T = 250(m−14)・m=24..30）。
   全称化（すべての m ≥ 24）と機構は K2068 の次課題。
3. δ₄ の m⁻² 係数（6 点 (2,2,2) 集合上の原子数分布と Euler
   characteristic）→ 修正版 β の組立。
4. (2,2,2) の 211 成分（C0/C1/C2）の漸近次数（m⁻² への追加寄与の有無）。
5. 定理 A/B の紙証明の LaTeX 化（各半見程度・初等）。
